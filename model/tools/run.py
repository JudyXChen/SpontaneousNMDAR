"""Run one seed of one condition and write the result under results/ (or anywhere else).

    python model/tools/run.py model/calcium_total/clamped/cytosolic_buffer/1_cluster/1x10_500g.blend \
        results/calcium_total/spont_cytosol/runs/1x10_500g/seed_00001 --seed 1
    python model/tools/run.py CONDITION.blend RUN_DIR --iterations 2000      # short test

The model is the condition's CellBlender export, <case>_files/mcell/output_data/ next to the
.blend. RUN_DIR must not exist. It receives a copy of that export (model/), MCell's output
(react_data/, viz_data/), simulation.log, run_settings.json, status.json and, on success, DONE.
Every run also writes ryr_open.csv: each open RyR (RyR_O, any binding state) at every viz frame
(10 us in calcium_track, 1 ms in calcium_total), with its MCell id and position; only a header if
none opened. RyR_O is added to the viz output at launch, so RUN/model/ stays the scene export.
calcium_track runs are then turned into voxel counts (spatial/, validation.json) and a clean
Ca_A/Ca_B movie (blender_ca_only/); viz_data/ is deleted afterwards unless --keep-viz (about
2.5 GB per 100 ms run). Needs MCELL_PATH and PYTHON (source run/runtime.sh).
"""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

TOOLS = Path(__file__).resolve().parent
REPO = TOOLS.parents[1]
sys.path.insert(0, str(TOOLS))
from paths import settings_from_data_model  # noqa: E402

# Run the model in the run folder with an optional run-length override (MCell's own hook), with
# open RyRs added to the scene's viz output (MCell allows only one). MCell needs fully qualified
# species: RyR_O in all 5 x 5 binding states.
LAUNCH = '''import os, runpy, sys
sys.path.insert(0, {model!r})
sys.path.append(os.path.join(os.environ['MCELL_PATH'], 'lib'))
import mcell as m
import shared
{override}initialize = m.Model.initialize
def initialize_with_open_ryrs(model):
    for viz in model.viz_outputs:
        viz.species_list = list(viz.species_list) + [
            m.Species(f'RyR_O(a~{{a}},i~{{i}})') for a in range(5) for i in range(5)]
    initialize(model)
m.Model.initialize = initialize_with_open_ryrs
sys.argv = ['model.py', '-seed', {seed!r}]
runpy.run_path({model!r} + '/model.py', run_name='__main__')
'''


def collect_open_ryrs(run, seed, dt):
    """Copy the open-RyR rows of every viz frame into ryr_open.csv; returns the number of rows."""
    rows = 0
    with (run / 'ryr_open.csv').open('w') as out:
        out.write('iteration,time_s,species,id,x_um,y_um,z_um\n')
        for frame in sorted((run / f'viz_data/seed_{seed:05d}').glob('Scene.ascii.*.dat')):
            iteration = int(frame.name.split('.')[-2])
            with frame.open() as lines:
                for line in lines:
                    if line.startswith('RyR_O'):
                        name, ident, x, y, z = line.split()[:5]
                        out.write(f'{iteration},{iteration * dt:.9g},"{name}",{ident},{x},{y},{z}\n')
                        rows += 1
    return rows


def model_folder(condition):
    condition = Path(condition).resolve()
    if condition.suffix == '.blend':
        return condition.with_name(condition.stem + '_files') / 'mcell/output_data'
    return condition


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('condition', type=Path, help='a condition .blend (or its _files/mcell/output_data folder)')
    parser.add_argument('run_directory', type=Path)
    parser.add_argument('--seed', type=int, default=1)
    parser.add_argument('--iterations', type=int, help='run only this many timesteps (a test, not a result)')
    parser.add_argument('--keep-viz', action='store_true', help='calcium_track: keep viz_data after export')
    args = parser.parse_args()
    source = model_folder(args.condition)
    if not (source / 'model.py').is_file():
        parser.error(f'{source} has no model.py; export the scene first (tools/scenes.py export)')
    if not os.environ.get('MCELL_PATH'):
        parser.error('MCELL_PATH is not set; source run/runtime.sh first')
    run = args.run_directory.resolve()
    run.mkdir(parents=True, exist_ok=False)
    shutil.copytree(source, run / 'model',
                    ignore=shutil.ignore_patterns('react_data', 'viz_data', '*.main.mdl', '__pycache__'))
    settings = settings_from_data_model(run / 'model', args.iterations)
    (run / 'run_settings.json').write_text(json.dumps(settings, indent=2) + '\n')
    revision = subprocess.run(['git', '-C', str(REPO), 'rev-parse', 'HEAD'], capture_output=True, text=True)
    edited = subprocess.run(['git', '-C', str(REPO), 'status', '--porcelain', '--', str(source)],
                            capture_output=True, text=True)
    (run / 'input_reference.json').write_text(json.dumps(dict(
        input_directory='model', condition=os.path.relpath(source.parents[1], REPO).removesuffix('_files') + '.blend',
        git_revision=revision.stdout.strip(), uncommitted_edits=bool(edited.stdout.strip())), indent=2) + '\n')

    override = (f"shared.parameter_overrides['ITERATIONS'] = {args.iterations}\n"
                if args.iterations is not None else '')
    (run / 'launch.py').write_text(LAUNCH.format(model=str(run / 'model'), override=override, seed=str(args.seed)))
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1')
    started = time.monotonic()
    status = dict(state='running', model=settings['model'], seed=args.seed,
                  start_utc=datetime.now(timezone.utc).isoformat(), python=sys.executable,
                  mcell_path=os.environ['MCELL_PATH'], pid=os.getpid())

    def save():
        status['elapsed_s'] = round(time.monotonic() - started, 1)
        (run / 'status.tmp').write_text(json.dumps(status, indent=2) + '\n')
        (run / 'status.tmp').replace(run / 'status.json')

    save()
    try:
        with (run / 'simulation.log').open('w') as log:
            code = subprocess.run([sys.executable, '-B', 'launch.py'], cwd=run, env=env,
                                  stdout=log, stderr=subprocess.STDOUT).returncode
        status['simulation_returncode'] = code
        if code:
            raise RuntimeError('MCell failed; see simulation.log')
        status['ryr_open_rows'] = collect_open_ryrs(run, args.seed, settings['time_step_s'])
        if settings['model'] == 'calcium_track':
            status['state'] = 'analyzing'
            save()
            with (run / 'analysis.log').open('w') as log:
                for script in ('analyze.py', 'export_clean_viz.py'):
                    subprocess.run([sys.executable, '-B', str(TOOLS / 'analysis' / script), str(run),
                                    '--seed', str(args.seed)], stdout=log, stderr=subprocess.STDOUT, check=True)
            if not args.keep_viz:
                shutil.rmtree(run / 'viz_data')
                status['viz_data'] = 'deleted after export; free Ca_A/Ca_B positions are in blender_ca_only/frames'
        status['state'] = 'complete'
        (run / 'DONE').touch()
    except BaseException as error:
        status.update(state='failed', error=repr(error))
        raise
    finally:
        status['end_utc'] = datetime.now(timezone.utc).isoformat()
        save()


if __name__ == '__main__':
    main()

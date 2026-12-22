"""Run one seed of one condition and write the result under results/ (or anywhere else).

    python model/tools/run.py model/calcium_total/1_cluster/1x10_500g.blend \
        results/calcium_total/spont_cytosol/runs/1x10_500g/seed_00001 --seed 1
    python model/tools/run.py CONDITION.blend RUN_DIR --iterations 2000      # short test

The model is the condition's CellBlender export, <case>_files/mcell/output_data/ next to the
.blend. RUN_DIR must not exist. The run is made in RUN_DIR.running and renamed to RUN_DIR only when
it has finished and passed its checks, so an existing RUN_DIR is a complete run. It holds a copy of
that export (model/), MCell's own output (react_data/, viz_data/, reports/, data_layout.json) and
MCell's console output (simulation.log).
Every run also writes ryr_open.csv: each open RyR (any molecule matching RyR_O) at every viz frame
(10 us in calcium_track, 1 ms in calcium_total), with its MCell id and position; only a header if
none opened. It is recorded through the MCell API at launch (the run advances one viz interval at a
time), so RUN/model/ stays the scene export.
calcium_track runs are then checked and turned into voxel counts (spatial/) and a clean
Ca_A/Ca_B movie (blender_ca_only/); viz_data/ is deleted afterwards unless --keep-viz (about
2.5 GB per 100 ms run). Needs MCELL_PATH and PYTHON (source run/runtime.sh).
"""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(TOOLS / 'analysis'))
from paths import settings_from_data_model  # noqa: E402
from analyze import analyze  # noqa: E402
from export_clean_viz import export  # noqa: E402

# Run the model in the run folder with an optional run-length override (MCell's own hook). The
# run is advanced one viz interval at a time and at every viz frame (iteration 0, n, 2n, ...) each
# molecule matching RyR_O (the pattern of the RyR_O_World count) goes to ryr_open.csv; reading
# molecules does not touch the random stream. (Adding RyR_O to the viz output does not work:
# opening, RyR_C(a~4) -> RyR_O(a~4), makes species named 'RyR_O(a~4)' with no i state, which
# viz species 'RyR_O(a~A,i~I)' never match.)
LAUNCH = '''import os, runpy, sys
sys.path.insert(0, {model!r})
sys.path.append(os.path.join(os.environ['MCELL_PATH'], 'lib'))
import mcell as m
import shared
{override}run_iterations = m.Model.run_iterations
def run_iterations_recording_open_ryrs(model, iterations):
    open_ryr = m.Complex('RyR_O')
    with open('ryr_open.csv', 'w') as out:
        out.write('iteration,time_s,species,id,x_um,y_um,z_um\\n')
        def record(iteration):
            for ident in model.get_molecule_ids(pattern=open_ryr):
                molecule = model.get_molecule(ident)
                x, y, z = molecule.pos3d
                out.write(f'{{iteration}},{{iteration * {dt!r}:.9g}},"{{model.get_species_name(molecule.species_id)}}",'
                          f'{{ident}},{{x:.9g}},{{y:.9g}},{{z:.9g}}\\n')
        done = 0
        record(done)
        while done < iterations:
            step = min({every}, int(iterations) - done)
            run_iterations(model, step)
            done += step
            if done % {every} == 0:
                record(done)
    return done
m.Model.run_iterations = run_iterations_recording_open_ryrs
sys.argv = ['model.py', '-seed', {seed!r}]
runpy.run_path({model!r} + '/model.py', run_name='__main__')
'''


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
    final = args.run_directory.resolve()
    if final.exists():
        parser.error(f'{final} already exists')
    run = final.with_name(final.name + '.running')  # renamed to RUN_DIR only once everything succeeded
    run.mkdir(parents=True, exist_ok=False)
    shutil.copytree(source, run / 'model',
                    ignore=shutil.ignore_patterns('react_data', 'viz_data', '*.main.mdl', '__pycache__'))
    settings = settings_from_data_model(run / 'model', args.iterations)
    override = (f"shared.parameter_overrides['ITERATIONS'] = {args.iterations}\n"
                if args.iterations is not None else '')
    launch = LAUNCH.format(model=str(run / 'model'), override=override, seed=str(args.seed),
                           dt=settings['time_step_s'], every=settings['viz_every_n_timesteps'])
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1')
    with (run / 'simulation.log').open('w') as log:
        code = subprocess.run([sys.executable, '-B', '-c', launch], cwd=run, env=env,
                              stdout=log, stderr=subprocess.STDOUT).returncode
    if code:
        sys.exit(f'MCell failed (exit {code}); see {run}/simulation.log')
    if settings['model'] == 'calcium_track':
        analyze(run, args.seed)  # raises if the run fails a check
        export(run, args.seed, frames_dir=final / 'blender_ca_only/frames')
        if not args.keep_viz:
            shutil.rmtree(run / 'viz_data')
    run.rename(final)


if __name__ == '__main__':
    main()

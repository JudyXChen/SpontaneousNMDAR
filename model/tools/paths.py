"""Where a run's inputs live, and the run settings the calcium_track analysis needs."""
import json
from pathlib import Path


def inputs_for(run):
    """The frozen model a run was made from (run/model/), or an older run's recorded inputs."""
    run = Path(run).resolve()
    reference = run / 'input_reference.json'
    if reference.exists():
        return (run / json.loads(reference.read_text())['input_directory']).resolve()
    return run


def load_settings(run):
    """run_settings.json, written by run.py from the condition's Scene.data_model.json."""
    return json.loads((Path(run) / 'run_settings.json').read_text())


def settings_from_data_model(model_dir, iterations=None):
    """Timestep, length, frame interval and clusters, read from a CellBlender export."""
    dm = json.loads((Path(model_dir) / 'Scene.data_model.json').read_text())['mcell']
    values = {}
    for p in dm['parameter_system'].get('model_parameters', []):
        values[p['par_name']] = eval(p['par_expression'], {'__builtins__': {}}, dict(values))

    def number(text):
        return float(eval(str(text), {'__builtins__': {}}, dict(values)))

    dt = number(dm['initialization']['time_step'])
    iterations = int(iterations if iterations is not None else number(dm['initialization']['iterations']))
    sites = {s['name']: s for s in dm['release_sites']['release_site_list']}
    clusters = []
    for i in range(1, 100):
        site = sites.get(f'NMDAR_cluster_{i}')
        if site is None:
            break
        glutamate = sites.get(f'glutamate_cluster_{i}')
        clusters.append(dict(population=site['molecule'].removesuffix('_0'), receptors=int(number(site['quantity'])),
                             glutamate=int(number(glutamate['quantity'])) if glutamate else 0,
                             release_time_s=0.0))  # no release pattern: released at t = 0
    molecules = {m['mol_name'] for m in dm['define_molecules']['molecule_list']}
    return dict(model='calcium_track' if 'Ca_A' in molecules else 'calcium_total',
                time_step_s=dt, duration_s=round(iterations * dt, 12), iterations=iterations,
                viz_every_n_timesteps=int(number(dm['viz_output']['step'])), voxel_size_um=0.05,
                clusters=clusters)


def position_frames(run, seed):
    """Folder of Scene.ascii.*.dat frames: full viz_data if kept, else the clean free Ca_A/Ca_B frames."""
    run = Path(run)
    full = run / f'viz_data/seed_{seed:05d}'
    return full if any(full.glob('Scene.ascii.*.dat')) else run / 'blender_ca_only/frames'


def repository():
    return next(p for p in Path(__file__).resolve().parents if (p / 'model/tools/run.py').exists())

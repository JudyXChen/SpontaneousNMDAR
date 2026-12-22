"""Run settings, read from a CellBlender export, and where a run's position frames are."""
import json
from pathlib import Path


def load_settings(run):
    """Settings of a finished run: from its model/ export, with the length it actually ran (from react_data)."""
    run = Path(run)
    trace = next((run / 'react_data').glob('seed_*/*.dat'))
    end_s = float(trace.read_text().split()[-2])
    dt = settings_from_data_model(run / 'model')['time_step_s']
    return settings_from_data_model(run / 'model', round(end_s / dt))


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

"""Make and export CellBlender scenes without opening the Blender window.

    python model/tools/scenes.py blends                       # make every missing <case>.blend
    python model/tools/scenes.py export                       # every model/**/*.blend
    python model/tools/scenes.py export model/calcium_track/clamped/cytosolic_buffer/2_clusters_200nm/2x10_200nm_250g.blend
    python model/tools/scenes.py new  Scene.data_model.json  model/.../NEW_CASE.blend

blends  Git tracks each scene as text, <case>_files/mcell/output_data/Scene.data_model.json; the .blend
        is not tracked. This imports each such data model into a new <case>.blend beside <case>_files/
        (File > Import > CellBlender Model and Geometry (JSON), then Save As). Existing .blend files are kept.
export  does what CellBlender's Export button does (Run panel, "MCell Local", export only):
        it rewrites <case>_files/mcell/output_data/ next to each .blend.
new     imports a CellBlender data model (File > Import > CellBlender Model and Geometry (JSON)),
        saves it as a new .blend and exports it.

Blender: $BLENDER, else the Blender 4.4.3 CellBlender bundle in /Applications.
"""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile

MODEL = Path(__file__).resolve().parents[1]
DEFAULT_BLENDER = '/Applications/Blender-4.4.3-CellBlender/Blender.app/Contents/MacOS/Blender'

IN_BLENDER = r'''
import sys, addon_utils, bpy, importlib
args = sys.argv[sys.argv.index('--') + 1:]
name = next(m.__name__ for m in addon_utils.modules() if m.__name__.endswith('cellblender'))
addon_utils.enable(name, default_set=True)
if args[0] == 'new':
    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj)
    importlib.import_module(name + '.data_model').import_datamodel_all_json(args[1], bpy.context)
    bpy.context.scene.mcell.run_simulation.simulation_run_control = 'SWEEP_QUEUE'
    bpy.ops.wm.save_as_mainfile(filepath=args[2])
else:
    run = bpy.context.scene.mcell.run_simulation
    if str(run.simulation_run_control) != 'SWEEP_QUEUE':
        run.simulation_run_control = 'SWEEP_QUEUE'
    bpy.ops.mcell.dm_export_mdl()
print('SCENES_OK')
'''


def blender(*arguments, blend=None):
    exe = os.environ.get('BLENDER', DEFAULT_BLENDER)
    if not Path(exe).exists():
        sys.exit(f'Blender not found at {exe}; set BLENDER')
    with tempfile.TemporaryDirectory() as tmp:
        script = Path(tmp) / 'scenes_in_blender.py'
        script.write_text(IN_BLENDER)
        command = [exe, '-b'] + ([str(blend)] if blend else ['--factory-startup'])
        # Fixed hash seed: otherwise each import orders CellBlender's parameter ids differently.
        result = subprocess.run(command[:2] + ['--python-use-system-env'] + command[2:]
                                + ['--python', str(script), '--', *map(str, arguments)],
                                capture_output=True, text=True, env=dict(os.environ, PYTHONHASHSEED='0'))
    if 'SCENES_OK' not in result.stdout or 'Conversion of data model' in result.stdout:
        sys.exit('CellBlender export failed:\n' + result.stdout[-4000:] + result.stderr[-2000:])


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest='mode', required=True)
    export = sub.add_parser('export')
    export.add_argument('blends', nargs='*', type=Path)
    sub.add_parser('blends')
    new = sub.add_parser('new')
    new.add_argument('data_model', type=Path)
    new.add_argument('blend', type=Path)
    args = parser.parse_args()
    if args.mode == 'new':
        blend = args.blend.resolve()
        if blend.exists():
            sys.exit(f'{blend} exists')
        blend.parent.mkdir(parents=True, exist_ok=True)
        blender('new', args.data_model.resolve(), blend)
        blender('export', blend=blend)  # fresh session, as when the .blend is opened in CellBlender
        print(f'wrote {blend} and {blend.stem}_files/mcell/output_data/')
        return
    if args.mode == 'blends':
        for data_model in sorted(MODEL.rglob('*_files/mcell/output_data/Scene.data_model.json')):
            files = data_model.parents[2]
            blend = files.with_name(files.name.removesuffix('_files') + '.blend')
            if not blend.exists():
                blender('new', data_model, blend)
                print(f'made {blend.relative_to(MODEL.parent)}')
        return
    blends = [b.resolve() for b in args.blends] or sorted(MODEL.rglob('*.blend'))
    for blend in blends:
        blender('export', blend=blend)
        print(f'exported {blend}')


if __name__ == '__main__':
    main()

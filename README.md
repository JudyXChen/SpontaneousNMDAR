# NMDAR clusters in a dendritic spine: MCell models

MCell4 simulations of glutamate release, NMDAR activation and calcium entry in a
mushroom spine, testing how far apart two NMDAR clusters must be to signal independently.

## Layout

```text
model/calcium_total/   calcium as one species
  {1_cluster, 2_clusters_50nm, 2_clusters_100nm, 2_clusters_200nm}/   (clamped, cytosolic buffer)
model/calcium_track/   calcium labeled by entry cluster (Ca_A, Ca_B)
  {clamped, evoked}/{membrane_buffer, cytosolic_buffer}/2_clusters_<d>nm/
model/tools/           run.py, batch.py, scenes.py (+ calcium_track analysis)
run/                   launchers
results/               run output (not in Git)
```

Each condition is `<case>_files/mcell/output_data/`: the CellBlender export, made of `Scene.data_model.json` and the MCell4
files. `1x10_500g` means 1 cluster of 10 NMDARs with 500 glutamate above it. `2x10_100nm_250g` means
2 clusters 100 nm apart with 250 glutamate each. Values are named parameters, for example `n_glu_cluster_1` and `Bf_IC`.

## Edit in CellBlender

The `.blend` files are not in Git. Make them from the data models with
`python model/tools/scenes.py blends`, or in CellBlender use
File → Import → CellBlender Model and Geometry (JSON) and save the scene as `<case>.blend` next to `<case>_files/`.

1. Open `<case>.blend` in Blender 4.4 with CellBlender.
2. Edit the model.
3. In the Run panel ("MCell Local"), use Export or Run.

Export rewrites `<case>_files/mcell/output_data/`, including `Scene.data_model.json`. 
For a new condition, Save As a new name first. To export without opening Blender: 
`python model/tools/scenes.py export [CASE.blend ...]`.

## Run

Requires MCell4 and its Python, as shipped with CellBlender. `run/runtime.sh` finds a local
Blender 4.4.3 CellBlender install; elsewhere set `MCELL_PATH` and `PYTHON`.

```sh
source run/runtime.sh
bash run/run_spont_cytosol.sh --seeds "1 2 3" 12        # all calcium_total scenes (--smoke to test)
bash run/run_track_cytosol.sh --jobs 10        # calcium_track 2x10_200nm_1000g 100 ms, seeds 1-20
$PYTHON -B model/tools/batch.py --output results/calcium_track/my_test --seeds 1 2 3 --jobs 3 \
  model/calcium_track/clamped/cytosolic_buffer/2_clusters_200nm/2x10_200nm_250g.blend
$PYTHON -B model/tools/run.py model/calcium_total/1_cluster/1x10_500g.blend \
  results/scratch/1x10_500g_s1 --seed 1 [--iterations 2000]
```

Without these tools, a condition runs the usual MCell4 way, as in the SpineApparatus repository:
`cd <case>_files/mcell/output_data && $PYTHON model.py -seed N`, or Run in CellBlender. This writes
`react_data/`, `viz_data/`, `reports/` and `data_layout.json` there. `run.py` gives the same `react_data/`
for the same seed (checked 2026-12-21), and also does the calcium_track analysis.

A condition is named by its `.blend` path, which works whether or not the `.blend` exists.
Each run goes to `OUTPUT/<case>/seed_NNNNN/`, which holds:

- `model/`, a copy of the export;
- MCell's output: `react_data/`, `reports/`, `data_layout.json`, and its console output in `simulation.log`;
- `ryr_open.csv`, the open RyRs at each viz frame.

A run is made in `seed_NNNNN.running/` and renamed to `seed_NNNNN/` only when it has finished and passed
its checks, so an existing `seed_NNNNN/` is complete; `batch.py` skips it and restarts any `.running` one.

calcium_track runs also write voxel counts (`spatial/`) and a clean Ca_A/Ca_B movie (`blender_ca_only/`).

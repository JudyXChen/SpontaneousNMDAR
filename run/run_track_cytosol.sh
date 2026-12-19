#!/usr/bin/env bash
# Step 3: calcium_track (Ca labeled by cluster, Ca_A/Ca_B) at constant voltage (-67 mV, 1 mM Mg) with the
# Bartol et al. 2015 immobile cytosolic buffer (78.7 uM), 100 ms, glutamate at t = 0, seeds 1-20.
# Default condition: model/calcium_track/clamped/cytosolic_buffer/2_clusters_200nm/2x10_200nm_1000g_100ms.blend;
# give other calcium_track .blend files as arguments to run those instead.
# Output: results/calcium_track/clamped/track_cytosol/runs/CASE/seed_NNNNN. Each run is analyzed (spatial/,
# validation.json, blender_ca_only/) and its viz_data (~2.5 GB) deleted unless --keep-viz. Finished runs
# (DONE) are skipped, so the same command resumes after an interruption.
# Usage: bash run/run_track_cytosol.sh [--smoke] [--seeds "1 2 3"] [--jobs 10] [--keep-viz] [CASE.blend ...]
#   --smoke runs each condition for 0.2 ms into .../runs_smoke. Do this first on a new machine.
# Elsewhere than this Mac, set MCELL_PATH and PYTHON first.
set -euo pipefail
repo="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repo"
source run/runtime.sh
[[ -f "${MCELL_PATH:-}/lib/mcell.so" ]] || { echo 'Set MCELL_PATH to the folder containing lib/mcell.so' >&2; exit 1; }
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1

extra=(); suffix=''; seeds="$(seq -s ' ' 1 20)"; jobs=10
while [[ $# -gt 0 ]]; do
    case "$1" in
        --smoke) extra+=(--iterations 2000); suffix=_smoke; shift ;;
        --seeds) seeds="$2"; shift 2 ;;
        --jobs) jobs="$2"; shift 2 ;;
        --keep-viz) extra+=(--keep-viz); shift ;;
        *) break ;;
    esac
done
conditions=("$@")
[[ ${#conditions[@]} -gt 0 ]] ||
    conditions=(model/calcium_track/clamped/cytosolic_buffer/2_clusters_200nm/2x10_200nm_1000g_100ms.blend)
out=results/calcium_track/clamped/track_cytosol/runs$suffix
mkdir -p "$out"
[[ -x /usr/bin/caffeinate ]] && keep_awake=(/usr/bin/caffeinate -i) || keep_awake=()
# shellcheck disable=SC2086
"${keep_awake[@]+"${keep_awake[@]}"}" "$PYTHON" -B model/tools/batch.py --output "$out" --seeds $seeds --jobs "$jobs" \
    "${extra[@]+"${extra[@]}"}" "${conditions[@]}" 2>&1 | tee -a "$out.log"

#!/usr/bin/env bash
# calcium_total at constant voltage (-67 mV, 1 mM Mg) with the Bartol et al. 2015 immobile cytosolic
# buffer (78.7 uM), 100 ms, glutamate at t = 0. Scenes: model/calcium_total/clamped/cytosolic_buffer/*/CASE.blend
#   1 vs 2 sites:     1x20_{500,1000,2000}g  vs  2x10_100nm_{250,500,1000}g (same total glutamate)
#   cluster distance: 2x10_{50,100,200}nm_{250,500,1000}g  and  1x10_{250,500,1000}g
# Output: results/calcium_total/spont_cytosol/runs/CASE/seed_NNNNN. Finished runs (DONE) are skipped,
# so the same command resumes after an interruption.
# Usage: bash run/run_spont_cytosol.sh [--smoke] [--seeds "1 2 3"] [JOBS, default 12]
#   --smoke runs every condition for 0.2 ms into .../runs_smoke. Do this first on a new machine.
# Elsewhere than this Mac, set MCELL_PATH and PYTHON first.
set -euo pipefail
repo="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repo"
source run/runtime.sh
[[ -f "${MCELL_PATH:-}/lib/mcell.so" ]] || { echo 'Set MCELL_PATH to the folder containing lib/mcell.so' >&2; exit 1; }
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1

smoke=(); suffix=''; seeds='1 2 3'
while [[ $# -gt 0 ]]; do
    case "$1" in
        --smoke) smoke=(--iterations 2000); suffix=_smoke; shift ;;
        --seeds) seeds="$2"; shift 2 ;;
        --families)  # older form of this script; only the Bartol buffer (spont_cytosol) is kept
            [[ "$2" == spont_cytosol ]] || { echo "Only --families spont_cytosol exists now (got: $2)" >&2; exit 1; }
            shift 2 ;;
        *) break ;;
    esac
done
jobs="${1:-12}"
scenes=model/calcium_total/clamped/cytosolic_buffer
conditions=()
# 1 vs 2 sites first, then the other distances.
for g in 250 500 1000; do
    conditions+=("$scenes/1_cluster/1x20_$((2 * g))g.blend" "$scenes/2_clusters_100nm/2x10_100nm_${g}g.blend"
                 "$scenes/1_cluster/1x10_${g}g.blend")
done
for d in 50 200; do for g in 250 500 1000; do conditions+=("$scenes/2_clusters_${d}nm/2x10_${d}nm_${g}g.blend"); done; done
out=results/calcium_total/spont_cytosol/runs$suffix
mkdir -p "$out"
[[ -x /usr/bin/caffeinate ]] && keep_awake=(/usr/bin/caffeinate -i) || keep_awake=()
# shellcheck disable=SC2086
"${keep_awake[@]+"${keep_awake[@]}"}" "$PYTHON" -B model/tools/batch.py --output "$out" --seeds $seeds --jobs "$jobs" \
    "${smoke[@]+"${smoke[@]}"}" "${conditions[@]}" 2>&1 | tee -a "$out.log"

#!/usr/bin/env bash
# calcium_total at constant voltage (-67 mV, 1 mM Mg) with an immobile cytosolic buffer at two
# affinities, 100 ms, glutamate at t = 0. Conditions: model/calcium_total/spont_cytosol.json
#   1 vs 2 sites:     1x20_{500,1000,2000}g  vs  2x10_100nm_{250,500,1000}g (same total glutamate)
#   cluster distance: 2x10_{50,100,200}nm_{250,500,1000}g  and  1x10_{250,500,1000}g
#   buffers (both 78.7 uM; model/shared/immobile_buffers.json):
#     spont_cytosol      Bartol et al. 2015, Kd 2.1 uM, kappa ~34-37, D_eff ~6 um2/s
#     spont_cytosol_low  Matthews & Dietrich 2015, Kd 5 uM, kappa ~15, D_eff ~14 um2/s
# Output: results/calcium_total/FAMILY/runs/CASE/seed_NNNNN (same layout as spont/runs).
# Finished runs are skipped, so the same command resumes after an interruption.
# Usage: bash run/run_spont_cytosol.sh [--smoke] [--families "spont_cytosol spont_cytosol_low"] [--seeds "1 2 3"] [JOBS, default 12]
#   --smoke runs every condition for 0.2 ms into .../runs_smoke. Do this first.
# Elsewhere than this Mac, set MCELL_PATH and PYTHON first.
set -euo pipefail
repo="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repo"
source run/runtime.sh
[[ -f "${MCELL_PATH:-}/lib/mcell.so" ]] || { echo 'Set MCELL_PATH to the folder containing lib/mcell.so' >&2; exit 1; }
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
suite=model/calcium_total/spont_cytosol.json

if [[ "${1:-}" == --one ]]; then
    family="$2"; case_name="$3"; seed="$4"
    seed_dir="seed_$(printf %05d "$seed")"
    work="$repo/results/calcium_total/$family/runs$SPONT_SUFFIX/$case_name/$seed_dir"
    [[ -e "$work/DONE" ]] && { echo "SKIP  $family $case_name seed $seed"; exit 0; }
    [[ -e "$work" ]] && mv "$work" "$work.partial_$(date +%s)"
    mkdir -p "$work"
    echo "START $family $case_name seed $seed $(date '+%F %T')"
    status=0
    # batch.py builds a frozen snapshot under model/shared/snapshots, runs MCell and validates the traces.
    "$PYTHON" -B model/shared/batch.py --suite-file "$suite" --case "$family/$case_name" --seeds "$seed" \
        --jobs 1 --output "$work/batch" $SPONT_SMOKE > "$work/batch.log" 2>&1 || status=$?
    inner="$work/batch/$case_name/$seed_dir"
    if [[ $status -eq 0 && -d "$inner" ]]; then
        # Flatten to the spont/runs layout: run files in the seed folder, batch records in batch/.
        mv "$inner"/* "$work"/ && rmdir "$inner" "$work/batch/$case_name"
        mv "$work/batch.log" "$work/batch/"
        "$PYTHON" -B - "$work" <<'EOF'
import json, os, sys
from pathlib import Path
work = Path(sys.argv[1])
ref = json.loads((work / 'batch/input_reference.json').read_text())
snapshot = (work / 'batch' / ref['input_directory']).resolve() / work.parent.name
(work / 'input_reference.json').write_text(json.dumps(
    {'input_directory': os.path.relpath(snapshot, work)}, indent=2) + '\n')
EOF
        touch "$work/DONE"
        echo "DONE  $family $case_name seed $seed $(date '+%F %T')"
    else
        echo "FAILED $family $case_name seed $seed (status $status); see $work/batch.log" >&2
    fi
    exit 0
fi

smoke=''; families='spont_cytosol spont_cytosol_low'; seeds='1 2 3'
while [[ $# -gt 0 ]]; do
    case "$1" in
        --smoke) smoke=1; shift ;;
        --families) families="$2"; shift 2 ;;
        --seeds) seeds="$2"; shift 2 ;;
        *) break ;;
    esac
done
jobs="${1:-12}"
export SPONT_SMOKE='' SPONT_SUFFIX=''
[[ -n "$smoke" ]] && export SPONT_SMOKE=--smoke SPONT_SUFFIX=_smoke
mkdir -p results/calcium_total
log="$repo/results/calcium_total/spont_cytosol$SPONT_SUFFIX.log"

queue() {
    # 1 vs 2 sites first, then the other distances; the two buffers alternate so they finish together.
    for g in 250 500 1000; do for seed in $seeds; do
        for c in "1x20_$((2 * g))g" "2x10_100nm_${g}g" "1x10_${g}g"; do
            for f in $families; do echo "$f $c $seed"; done
        done
    done; done
    for d in 50 200; do for g in 250 500 1000; do for seed in $seeds; do
        for f in $families; do echo "$f 2x10_${d}nm_${g}g $seed"; done
    done; done; done
}
total=$(queue | wc -l | tr -d ' ')
echo "$total runs ($families; seeds $seeds), $jobs at a time. Log: $log"
[[ -x /usr/bin/caffeinate ]] && keep_awake=(/usr/bin/caffeinate -i) || keep_awake=()
queue | "${keep_awake[@]+"${keep_awake[@]}"}" xargs -P "$jobs" -L 1 bash "$repo/run/run_spont_cytosol.sh" --one 2>&1 | tee -a "$log"
done_count=$(queue | while read -r f c seed; do
    if [[ -e "results/calcium_total/$f/runs$SPONT_SUFFIX/$c/seed_$(printf %05d "$seed")/DONE" ]]; then echo; fi
done | wc -l | tr -d ' ')
echo "Finished: $done_count of $total runs. Failures, if any: grep FAILED $log"

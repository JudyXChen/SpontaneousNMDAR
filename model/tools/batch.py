"""Run many (condition, seed) pairs, a fixed number at a time; rerunning resumes.

    python model/tools/batch.py --output results/calcium_total/spont_cytosol/runs \
        --seeds 1 2 3 --jobs 12 model/calcium_total/clamped/cytosolic_buffer/*/*.blend

Each run goes to OUTPUT/<case>/seed_NNNNN, where <case> is the .blend name (see run.py). A run with DONE is
skipped; an unfinished one is renamed to *.partial_<time> and started again. Order: for each
seed, the conditions in the order given. Prints START / DONE / FAILED lines; exits 1 if any failed.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
import subprocess
import sys
import threading
import time

RUN = Path(__file__).resolve().with_name('run.py')


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('conditions', nargs='+', type=Path, help='condition .blend files')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--seeds', nargs='+', type=int, default=[1])
    parser.add_argument('--jobs', type=int, default=1)
    parser.add_argument('--iterations', type=int, help='short test runs of this many timesteps')
    parser.add_argument('--keep-viz', action='store_true')
    args = parser.parse_args()
    names = [c.resolve().stem for c in args.conditions]
    if len(set(names)) != len(names):
        parser.error('condition names must be unique within one output folder')
    jobs = [(c.resolve(), seed) for seed in args.seeds for c in args.conditions]
    lock = threading.Lock()
    failed = []

    def say(text):
        with lock:
            print(f'{text} {datetime.now():%F %T}', flush=True)

    def one(job):
        condition, seed = job
        run = args.output.resolve() / condition.stem / f'seed_{seed:05d}'
        label = f'{condition.stem} seed {seed}'
        if (run / 'DONE').exists():
            say(f'SKIP   {label}')
            return
        if run.exists():
            run.rename(run.with_name(f'{run.name}.partial_{int(time.time())}'))
        run.parent.mkdir(parents=True, exist_ok=True)
        (run.parent / f'{run.name}.error.log').unlink(missing_ok=True)
        say(f'START  {label}')
        command = [sys.executable, '-B', str(RUN), str(condition), str(run), '--seed', str(seed)]
        command += ['--iterations', str(args.iterations)] if args.iterations else []
        command += ['--keep-viz'] if args.keep_viz else []
        result = subprocess.run(command, capture_output=True, text=True)
        if result.returncode:
            (run.parent / f'{run.name}.error.log').write_text(result.stdout + result.stderr)
            with lock:
                failed.append(label)
            say(f'FAILED {label}; see {run}.error.log')
        else:
            say(f'DONE   {label}')

    print(f'{len(jobs)} runs, {args.jobs} at a time -> {args.output}', flush=True)
    with ThreadPoolExecutor(args.jobs) as pool:
        list(pool.map(one, jobs))
    print(f'Finished: {len(jobs) - len(failed)} of {len(jobs)} ok' + (f'; failed: {failed}' if failed else ''))
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()

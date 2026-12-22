"""Run many (condition, seed) pairs, a fixed number at a time; rerunning resumes.

    python model/tools/batch.py --output results/calcium_total/spont_cytosol/runs \
        --seeds 1 2 3 --jobs 12 model/calcium_total/*/*.blend

Each run goes to OUTPUT/<case>/seed_NNNNN, where <case> is the .blend name (see run.py). A run that
exists is complete and skipped; an unfinished one (seed_NNNNN.running) is deleted and started again.
Order: for each seed, the conditions in the order given. Prints START / DONE / FAILED lines; exits 1 if any failed.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
import subprocess
import sys
import shutil
import threading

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
        if run.exists():  # run.py creates it only when the run is complete
            say(f'SKIP   {label}')
            return
        unfinished = run.with_name(run.name + '.running')
        if unfinished.exists():  # left by an interrupted run; cannot be resumed
            shutil.rmtree(unfinished)
        run.parent.mkdir(parents=True, exist_ok=True)
        (run.parent / f'{run.name}.error.log').unlink(missing_ok=True)
        say(f'START  {label}')
        command = [sys.executable, '-B', str(RUN), str(condition), str(run), '--seed', str(seed)]
        command += ['--iterations', str(args.iterations)] if args.iterations else []
        command += ['--keep-viz'] if args.keep_viz else []
        result = subprocess.run(command, capture_output=True, text=True)
        if result.returncode:
            with lock:
                failed.append(label)
            try:
                (run.parent / f'{run.name}.error.log').write_text(result.stdout + result.stderr)
                say(f'FAILED {label}; see {run}.error.log')
            except OSError as error:  # e.g. disk full: still report, and keep the other runs going
                say(f'FAILED {label}; could not write {run}.error.log ({error}); last output:\n'
                    + (result.stdout + result.stderr)[-2000:])
        else:
            say(f'DONE   {label}')

    print(f'{len(jobs)} runs, {args.jobs} at a time -> {args.output}', flush=True)
    with ThreadPoolExecutor(args.jobs) as pool:
        list(pool.map(one, jobs))
    print(f'Finished: {len(jobs) - len(failed)} of {len(jobs)} ok' + (f'; failed: {failed}' if failed else ''))
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()

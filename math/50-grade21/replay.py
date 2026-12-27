"""Verify the product test reaching U(191,21) on the overlap of two signed windows."""
import argparse
import gzip
import json
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / '41-incoming37'))
import verify as primary
from high_driver import run, tables

primary.stems = (183, 206)
primary.grades = (11, 27)
widths = (17, 16, 14, 12, 10, 8, 6, 5, 4, 3, 2)


def combine():
    # Avoid duplicating the two resolution and chart files. At grade 18
    # use the earlier resolution to retain the full incoming differential.
    lo, hi = primary.stems
    first, last = primary.grades
    cols = {}
    parts = {2: {}, 3: {}}
    for folder, suffix in [('45-no15', ''), ('44-doubling', '28')]:
        root = HERE.parent / folder
        source = root / f'primary{suffix}.json.gz'
        for n, s, i, terms in json.loads(gzip.decompress(source.read_bytes())):
            if not (lo <= n <= hi and first <= s <= last):
                continue
            row = [[d,j,v] for d,j,v in terms if s > first and d <= 21 and n+1-d >= lo]
            key = s,n,i
            if key in cols:
                if s != 18:
                    assert cols[key] == row
            else:
                cols[key] = row
        gap = 2
        for line in (root / f'ordinary{suffix}.txt').read_text().splitlines():
            if line == '-1':
                gap += 1
                continue
            n, s = map(int, line.split()[:2])
            if lo < n <= hi and first <= s <= last-gap:
                parts[gap].setdefault((n,s), []).append((suffix, line))
        assert gap == 4
    lines = []
    for gap in (2, 3):
        for key, values in sorted(parts[gap].items()):
            early = [line for suffix, line in values if not suffix]
            late = [line for suffix, line in values if suffix]
            if early and late:
                assert early == late
            lines.extend(early or late)
        lines.append('-1')
    return [[n,s,i,terms] for (s,n,i),terms in sorted(cols.items())], '\n'.join(lines)+'\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path, help='Rebuild the ordinary columns')
    inputs = parser.add_mutually_exclusive_group()
    inputs.add_argument('--from-dg', type=Path, help='Compare with compact generator files')
    inputs.add_argument('--recompute', type=Path, metavar='ARCHIVE',
                        help='Regenerate both the resolution and the ordinary columns')
    parser.add_argument('--threads', type=int, default=1)
    args = parser.parse_args()
    assert args.threads > 0
    algebra = primary.Algebra(22)
    columns, charts = combine()
    archive = args.archive or args.recompute
    if archive:
        script = HERE.parent / '42-two-obstructions/chart.py'
        out = subprocess.check_output(
            [sys.executable, '-B', str(script), str(archive.resolve()),
             *map(str, (*primary.stems, *primary.grades, 34, 32))], text=True)
        assert out == charts
        print('Reconstructed the ordinary columns', flush=True)

    with tempfile.TemporaryDirectory() as td:
        work = Path(td)
        if args.recompute:
            primary.regenerate(work, args.recompute.resolve(), args.threads,
                               last=primary.grades[1])
        if args.from_dg or args.recompute:
            assert primary.extract(args.from_dg or work, algebra) == columns
            print('Reconstructed the primary strip', flush=True)
        path = work / 'input'
        with path.open('w') as f:
            tables(f, algebra)
            primary.primary(f, columns, algebra, charts=charts)
        run(path, HERE / 'target.hpp', stems=primary.stems, grades=primary.grades,
            widths=widths, max_gap=len(widths), extended=True, charts=True)


if __name__ == '__main__':
    main()

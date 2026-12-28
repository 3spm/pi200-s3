"""Check the lift of the mask 25 through grade 20."""
import argparse
import gzip
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
from change import change
sys.path.insert(0, str(here.parent / '41-incoming37'))

stems, grades = (170, 197), (12, 22)
widths, limit = (14, 13, 11, 9, 7, 5), 17
basis = (185, 14, 1, 25)


def archived_columns(archive):
    sys.path.insert(0, str(here.parent / '62-lambda'))
    from signed import ordinary
    return [[n, s, i, sorted([d, j, v] for d, j, v in r
                             if s > grades[0] and n+1-d >= stems[0] and d <= limit)]
            for n, s, i, r in ordinary(archive)
            if stems[0] <= n <= stems[1] and grades[0] <= s <= grades[1]]


def archived_chart(archive):
    # As in section 42, with the extra test for missing third rows
    # needed when the left edge of the window is below 182.
    sys.path.insert(0, str(archive / 'bounds_20261220/proofs'))
    sys.argv[1:] = [str(archive)]
    import chartcalc as c
    rows = []
    for gap in (2, 3):
        for n in range(stems[0]+1, stems[1]+1):
            for s in range(grades[0], grades[1]+1-gap):
                if (0, n, s) not in c.t.m or not c.P.dim.get((n, s), 0):
                    continue
                if gap == 2:
                    items = [(i, c.d2(n, s, 1 << i)) for i in range(c.P.dim[n, s])]
                    tail = ()
                else:
                    if (0, n, s) not in c.t.alloc:
                        continue
                    inputs, values, boundaries = c.third(n, s)
                    items = zip(inputs, values, strict=True)
                    tail = (len(boundaries), *boundaries)
                for x, col in items:
                    terms = [v for pair in sorted(col.items()) for v in pair]
                    rows.append((n, s, x, len(col), *terms, *tail))
        rows.append((-1,))
    return ''.join(' '.join(map(str, row)) + '\n' for row in rows)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--archive', type=Path)
    p.add_argument('--extract-chart', type=Path, help=argparse.SUPPRESS)
    args = p.parse_args()
    if args.extract_chart:
        print(archived_chart(args.extract_chart.resolve()), end='')
        return
    import verify as primary
    from high_driver import run, tables
    columns = json.loads(gzip.decompress((here / 'primary.json.gz').read_bytes()))
    chart = (here / 'ordinary.txt').read_text()
    if args.archive:
        root = args.archive.resolve()
        assert columns == archived_columns(root)
        assert chart == subprocess.check_output(
            [sys.executable, '-B', str(Path(__file__).resolve()),
             '--extract-chart', str(root)], text=True)
        print("PASS primary window and both ordinary charts from archive", flush=True)
    transformed = change(columns, chart, basis)
    assert change(*transformed, basis) == (columns, chart)
    assert len(columns) == 1213
    primary.stems, primary.grades = stems, grades
    with TemporaryDirectory() as td:
        path = Path(td) / 'input'
        with path.open('w') as f:
            algebra = primary.Algebra(22)
            tables(f, algebra)
            primary.primary(f, transformed[0], algebra, charts=transformed[1], limit=limit)
        run(path, here / 'check.hpp', stems=stems, grades=grades, widths=widths,
            max_gap=len(widths), limit=limit, extended=True, charts=True)


if __name__ == '__main__':
    main()

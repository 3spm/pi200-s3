"""Check the grade-23 endpoint and the joint rank test at grade 21."""
import argparse
import gzip
import json
from pathlib import Path
import sys
import tempfile

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '41-incoming37'))
import verify as primary
from high_driver import run, tables

early = here.parent / '45-no15'
late = here.parent / '44-doubling'


def read_columns(folder, suffix):
    return json.loads(gzip.decompress((folder / f'primary{suffix}.json.gz').read_bytes()))


def combined():
    """Restrict the two checked input files to a single window across grade 18."""
    lo, hi = primary.stems
    first, last = primary.grades
    columns = {}
    charts = {2: {}, 3: {}}
    for folder, suffix in [(early, ''), (late, '28')]:
        for n, s, i, terms in read_columns(folder, suffix):
            if not (lo <= n <= hi and first <= s <= last):
                continue
            key = s, n, i
            row = sorted([d, j, v] for d, j, v in terms
                         if s > first and d <= 21 and n + 1 - d >= lo)
            # The second file begins at 18. Use the first for the arrows to 17.
            if s == 18 and suffix:
                assert key in columns and not row
            else:
                previous = columns.setdefault(key, row)
                assert previous == row
        gap = 2
        for line in (folder / f'ordinary{suffix}.txt').read_text().splitlines():
            if line == '-1':
                gap += 1
                continue
            n, s, x, *_ = map(int, line.split())
            if lo < n <= hi and first <= s <= last - gap:
                previous = charts[gap].setdefault((n, s, x), line)
                assert previous == line
        assert gap == 4
    lines = []
    for gap in (2, 3):
        lines.extend(charts[gap].values())
        lines.append('-1')
    rows = [[n, s, i, row] for (s, n, i), row in sorted(columns.items())]
    return rows, '\n'.join(lines) + '\n'


def check(window):
    if window == 'early':
        primary.stems, primary.grades = (182, 212), (9, 22)
        widths, limit = (22, 20, 18, 16, 14, 11, 8), 27
        algebra = primary.Algebra(27)
        columns, charts = read_columns(early, ''), (early / 'ordinary.txt').read_text()
        assert len(columns) == 1432
    else:
        primary.stems, primary.grades = (185, 209), (11, 28)
        widths, limit = (19, 18, 16, 14, 12, 10, 8, 6, 4, 2), 21
        algebra = primary.Algebra(22)
        columns, charts = combined()
        assert len(columns) == 1796
    print(f'{window} window, {len(columns)} primary columns', flush=True)
    with tempfile.TemporaryDirectory() as td:
        path = Path(td) / 'input'
        with path.open('w') as f:
            tables(f, algebra)
            primary.primary(f, columns, algebra, charts=charts, limit=limit)
        run(path, here / f'{window}.hpp', stems=primary.stems, grades=primary.grades,
            widths=widths, max_gap=len(widths), limit=limit, extended=True, charts=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--window', choices=('early', 'late'), help='Default runs both')
    args = parser.parse_args()
    for window in ([args.window] if args.window else ['early', 'late']):
        check(window)


if __name__ == '__main__':
    main()

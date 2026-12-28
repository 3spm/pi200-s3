"""Check ordinary signed tests for the incoming image at grade 32."""
from pathlib import Path
import gzip
import json
import sys
import tempfile

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
math = here.parent
sys.path.insert(0, str(math / '41-incoming37'))
from high_driver import run, tables
import verify as primary


def inputs(folder, suffix, count):
    source = math / folder
    raw = json.loads(gzip.decompress((source / f'primary{suffix}.json.gz').read_bytes()))
    lo, hi = primary.stems
    first, last = primary.grades
    columns = [
        [n, s, i, sorted([d, j, v] for d, j, v in row
                         if s > first and d <= 21 and n + 1 - d >= lo)]
        for n, s, i, row in raw
        if lo <= n <= hi and first <= s <= last
    ]
    columns.sort(key=lambda r:(r[1],r[0],r[2]))
    assert len(columns) == count
    gap = 2
    lines = []
    for line in (source / f'ordinary{suffix}.txt').read_text().splitlines():
        if line == '-1':
            gap += 1
            lines.append(line)
        else:
            n, s = map(int, line.split()[:2])
            if lo < n <= hi and first <= s <= last-gap:
                lines.append(line)
    assert gap == 4
    return columns, '\n'.join(lines) + '\n'


def check(header, stems, grades, widths, folder, suffix, count):
    primary.stems, primary.grades = stems, grades
    columns, chart = inputs(folder, suffix, count)
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / 'input'
        algebra = primary.Algebra(22)
        with path.open('w') as f:
            tables(f, algebra)
            primary.primary(f, columns, algebra, charts=chart)
        run(path, here / header, stems=stems, grades=grades,
            widths=widths, max_gap=len(widths), extended=True, charts=True)


if __name__ == '__main__':
    check('low.hpp', (184, 209), (10, 22), (18, 17, 15, 13, 11, 9, 7),
          '45-no15', '', 1255)
    check('check.hpp', (187, 209), (19, 34), (15, 14, 12, 10, 8, 6, 4, 2, 0),
          '44-doubling', '28', 1732)

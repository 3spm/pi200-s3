"""Check both restriction cokernels in the same tower through 36."""
import gzip
import json
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Use assertions")

here = Path(__file__).resolve().parent
source = runpy.run_path(str(here.parent / '52-middle/replay.py'))
primary = source['primary']
primary.stems = lo, hi = (178, 213)
primary.grades = first, last = (26, 36)
widths = (22, 20, 18, 16, 14, 12)
src = here.parent / '70-grade21'


def main():
    raw = json.loads(gzip.decompress((src / 'primary.json.gz').read_bytes()))
    extra = json.loads(gzip.decompress((here.parent / '73-doubles/extra.json.gz').read_bytes()))
    assert len(raw) == 2703 and len(extra) == 823
    columns = [[n, s, i, [[d, j, v] for d, j, v in row
                          if d <= 24 and n+1-d >= lo and s > first]]
               for n, s, i, row in raw + extra if lo <= n <= hi and first <= s <= last]
    columns.sort(key=lambda r: (r[1], r[0], r[2]))
    assert len(columns) == 2171
    gap = 2
    lines = []
    for line in (src / 'ordinary.txt').read_text().splitlines():
        if line == '-1':
            gap += 1
            lines.append(line)
            continue
        n, s = map(int, line.split()[:2])
        if lo < n <= hi and first <= s <= last-gap:
            lines.append(line)
    chart = '\n'.join(lines)+'\n'
    with TemporaryDirectory() as td:
        path = Path(td) / 'input'
        alg = primary.Algebra(24)
        with path.open('w') as f:
            source['tables'](f, alg)
            primary.primary(f, columns, alg, charts=chart, limit=24)
        source['run'](path, here / 'shared.hpp', stems=primary.stems, grades=primary.grades,
                      widths=widths, max_gap=len(widths), extended=True, charts=True,
                      limit=24, stage_equations=here.parent / '73-doubles/last-stage.hpp')


if __name__ == '__main__':
    main()

"""Construct a Moore lift with prescribed bottom and top obstruction bits."""
from pathlib import Path
from tempfile import TemporaryDirectory
import gzip
import json

import u

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
root = here.parent
lo, hi = u.primary.stems = (182, 211)
first, last = u.primary.grades = (27, 36)
files = [root / '70-grade21/primary.json.gz', root / '73-doubles/extra.json.gz']
columns = [
    [n, s, i, sorted(c for c in terms if s > first and n+1-c[0] >= lo)]
    for path in files
    for n, s, i, terms in json.loads(gzip.decompress(path.read_bytes()))
    if lo <= n <= hi and first <= s <= last
]
chart = ''.join(line+'\n' for line in (root/'70-grade21/ordinary.txt').read_text().splitlines()
                if line == '-1' or
                (lo < int(line.split()[0]) <= hi and int(line.split()[1]) >= first))
assert len(columns) == 1711
data = u.change(columns, chart, (199, 28, 4, 6))
assert u.change(*data, (199, 28, 4, 6)) == (columns, chart)
with TemporaryDirectory() as td:
    path = Path(td) / 'input'
    alg = u.primary.Algebra(27)
    with path.open('w') as f:
        u.source['tables'](f, alg)
        u.primary.primary(f, data[0], alg, charts=data[1], limit=27)
    u.source['run'](path, here/'adj201r-lift.hpp', stems=u.primary.stems,
                    grades=u.primary.grades, widths=(20,19,17,15,13,11,9,7),
                    max_gap=8, extended=True, charts=True, limit=27,
                    stage_equations=root/'67-chi/refine.hpp')

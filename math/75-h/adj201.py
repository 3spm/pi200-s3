"""Check the cone of eta and short scalar columns in the degree-201 test."""
from pathlib import Path
from tempfile import TemporaryDirectory
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '41-incoming37'))
import verify as w

lo, hi = w.stems = (184, 209)
first, last = w.grades = (24, 38)
primary = here.parent / '49-targets/primary.json.gz'
columns = [
    [n, s, i, [[d, j, v] for d, j, v in terms if s > first and n+1-d >= lo]]
    for n, s, i, terms in json.loads(gzip.decompress(primary.read_bytes()))
    if lo <= n <= hi and first <= s <= last
]
with TemporaryDirectory() as td:
    path = Path(td) / 'input'
    alg = w.Algebra(22)
    with path.open('w') as out:
        w.tables(out, alg)
        w.primary(out, columns, alg)
    w.run(path, here/'adj201.hpp', stems=w.stems, grades=w.grades,
          widths=(18, 17, 15, 13, 11, 9), max_gap=6, extended=True)

sys.path.insert(0, str(here.parent / '60-targets15'))
import upper

dim, matrix = upper.compare()
assert dim[201,23] == 6 and dim[200,23] == 5
for i, col in [(1,0), (3,0), (5,16)]:
    for j in range(dim[200,23]):
        assert matrix[201,23,j,i] == ((col >> j) & 1)
print("PASS primary R takes every raw cycle at 23 into the known incoming line")

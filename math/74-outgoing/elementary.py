"""Check the primary obstruction on the cone of bar-eta in layers 19 and 20."""
import gzip
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

math = Path(__file__).resolve().parent.parent


def check(source):
    columns = json.loads(gzip.decompress((math / source).read_bytes()))
    rows = {(n, s, i): w for n, s, i, w in columns}
    assert len(rows) == len(columns)
    assert (198, 19, 4) in rows  # T19[16]
    assert [(n, i) for n, s, i in sorted(rows) if s == 20 and n in (199, 200)] == [
        (n, i) for n, d in ((199, 3), (200, 4)) for i in range(d)]
    # Entries are (operation degree, zero-based input index, Milnor mask).
    # For the two possible output degrees the input stem is n + 1 - degree.
    for n in (199, 200):
        assert all(i != 4 for (k, s, _), w in rows.items() if (k, s) == (n, 20)
                   for d, i, _ in w if d == n + 1 - 198)
    print('PASS no primary entry from T19[16] to Y20 or X20 in', source)


if __name__ == '__main__':
    for source in ('45-no15/primary.json.gz', '44-doubling/primary28.json.gz',
                   '71-unit2/primary.json.gz'):
        check(source)

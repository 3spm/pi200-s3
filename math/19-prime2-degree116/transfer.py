"""Moore comparison from 116 to 179. Pass the unpacked archive directory."""

from functools import cache
from pathlib import Path
from zipfile import ZipFile
import sqlite3
import struct
import sys

if not __debug__:
    raise ValueError("Enable assertions.")
root = Path(sys.argv[1]).resolve()

with ZipFile(root / 'lower_20261215/inputs/kervaire_database.zip') as z:
    M = sqlite3.connect(':memory:')
    M.deserialize(z.read('kervaire/C2_AdamsSS_t200.db'))

def chart(n, s):
    return M.execute('select base, diff, level from C2_AdamsE2_ss '
                     'where s=? and t=? order by id', (s, n+s)).fetchall()

assert chart(63, 1) == [('0', None, 9000)]
assert not chart(62, 3)
assert chart(62, 4) == [('0', '1', 9998)]
print("Both possible targets vanish on the required pages.")

@cache
def count(d, bound):
    """Admissible words of total degree d with first entry at most bound."""
    if not d:
        return 1
    return sum(count(d-i, i//2) for i in range(min(d, bound), (d+1)//2-1, -1))

def generators(s):
    index = 0
    with (root / f'work/wide/dg{s}.bin').open('rb') as f:
        while header := f.read(16):
            a, t, i, size = struct.unpack('<4I', header)
            assert (a, i) == (s, index)
            yield t-s, int.from_bytes(f.read(8*size), 'little')
            index += 1

def h6(n, s):
    """Read Sq^64, the first word in each degree-64 block."""
    t = n+s+64
    rows = [v for m, v in generators(s+1) if m == n+63]
    offset = 0
    columns = []
    for m, _ in generators(s):
        if m > n:
            break
        if m == n:
            assert t//2 >= 64
            columns.append(sum(((v >> offset) & 1) << j for j, v in enumerate(rows)))
        offset += count(n+64-m, t//2)
    return columns

assert h6(116, 14) == [2, 2]
assert h6(115, 17) == [0, 16, 0]
print("Right h6 columns verified.")

proofs = root / 'bounds_20261220/proofs'
sys.path[:0] = [str(proofs), str(proofs.parent/'source/work/secondary')]
sys.argv[1] = str(proofs.parent / 'source')
from chartcalc import D, B, span, d2
assert not d2(179, 15, 2)
assert D(179, 15, 2) == {727: 16}
assert span(B(179, 15)) == {0, 4}
print("The weight-16 reading is p727 with no boundary ambiguity.")

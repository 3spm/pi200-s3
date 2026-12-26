"""python3 -B moore.py ARCHIVE"""
from functools import cache
from pathlib import Path
from zipfile import ZipFile
import sqlite3
import struct
import sys

if not __debug__:
    raise RuntimeError("Enable assertions.")
root = Path(sys.argv[1]).resolve()

with ZipFile(root / 'lower_20261215/inputs/kervaire_database.zip') as z:
    db = sqlite3.connect(':memory:')
    db.deserialize(z.read('kervaire/C2_AdamsSS_t200.db'))
def moore(n, s):
    return db.execute('select base,diff,level from C2_AdamsE2_ss where s=? and t=? order by id', (s, n+s)).fetchall()
assert moore(63, 1) == [('0', None, 9000)]
assert not moore(62, 3)
assert moore(62, 4) == [('0', '1', 9998)]

@cache
def word_count(d, bound):
    if d == 0:
        return 1
    return sum(word_count(d-i, i//2) for i in range((d+1)//2, min(bound, d)+1))

def rows(s):
    with (root / f'work/wide/dg{s}.bin').open('rb') as f:
        index = 0
        while header := f.read(16):
            r, t, i, count = struct.unpack('<4I', header)
            assert (r, i) == (s, index)
            yield t-s, int.from_bytes(f.read(8*count), 'little')
            index += 1

def h6(n, s):
    target = [v for m, v in rows(s+1) if m == n+63]
    bound = (n+s+64)//2
    assert bound >= 64
    out = []
    offset = 0
    for m, _ in rows(s):
        if m > n:
            break
        if m == n:
            out.append(sum((v >> offset & 1) << j for j, v in enumerate(target)))
        offset += word_count(n+64-m, bound)
    return out

assert h6(73, 11) == [5, 0]
assert h6(72, 14) == [8, 2]
def sq1(n,s):
    target=[v for m,v in rows(s+1) if m==n]
    offset=sum(word_count(n+1-m,(n+s+1)//2) for m,_ in rows(s) if m<n)
    return sum((v>>offset&1)<<j for j,v in enumerate(target))
assert sq1(73,11)==0
print("The primary Sq¹ column is zero, and the Sq⁶⁴ columns are [5,0] and [8,2].")
print("The stable Moore class exists and survives the second and third differentials.")

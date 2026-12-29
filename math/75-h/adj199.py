"""Conditional projection when the degree-199 double through 35 is nonzero."""
import csv
import gzip
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError('Use assertions')

math = Path(__file__).resolve().parents[1]
raw = json.loads(gzip.decompress((math / '44-doubling/primary28.json.gz').read_bytes()))
x20 = [row for n,s,i,row in raw if (n,s) == (200,20)]
assert len(x20) == 4 and not any(d == 1 for row in x20 for d,_,_ in row)
print('PASS primary doubling from X19 is zero')

with (math / '74-global/late_signatures.csv').open() as fp:
    rows = list(csv.DictReader(fp))
pairs = [set(),set()]
counts = [0,0]
assert len(rows) == 981
for row in rows:
    s = row['state']
    a,b = int(row['a']),int(row['b'])
    assert int(row['r']) == 1
    m,n = int(row['A30']),int(row['A32'])
    if s[2] != 'S' or (m and (n or s[4] != 'I')):
        continue
    assert a+b >= 27 and a >= 25 and b <= 4
    counts[m] += 1
    pairs[m].add((a,b))
assert counts == [225,72]
assert pairs[1] <= pairs[0] and list(map(len,pairs)) == [26,17]
print('PASS conditional on a nonzero double, 26 pairs, 17 if A30=1')

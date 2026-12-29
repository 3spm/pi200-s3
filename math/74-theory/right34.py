"""Primary products of the grade 34 endpoint and short incoming tests."""
from pathlib import Path
from collections import Counter, defaultdict
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent/'74-rank'))
import primary as pro

v = pro.v
math = pro.math


def columns():
    alg = pro.Algebra(21)
    change = {}
    for d in range(1, 22):
        for j, w in enumerate(v.basis[d]):
            op, mask = alg.sq(w), 1 << j
            while (d, op.bit_length()) in change:
                q, r = change[d, op.bit_length()]
                op, mask = op ^ q, mask ^ r
            assert op
            change[d, op.bit_length()] = op, mask
        assert len(v.basis[d]) == len(alg.base[d])
    def admissible(d, op):
        out = 0
        while op:
            q, r = change[d, op.bit_length()]
            op, out = op ^ q, out ^ r
        return out
    data = json.loads(gzip.decompress((math/'41-incoming37/primary.json.gz').read_bytes()))
    out, groups = {}, defaultdict(list)
    for n,s,i,terms in data:
        if n < 200 or s < 34:
            continue
        assert i == len(groups[n,s])
        key = n,s,i
        groups[n,s].append(key)
        out[key] = [((n+1-d,s-1,j), d, admissible(d,op))
                    for d,j,op in terms if n+1-d >= 200 and d <= 21]
    return groups,out


def products():
    groups, edges = columns()
    dims = Counter()
    for row in (math.parent/'data/resolutions/lin45.ids').read_text().splitlines():
        stem,grade,*_ = map(int,row.split())
        dims[stem,grade] += 1
    assert len(groups[200,34]) == 4
    births, values = defaultdict(list), {}
    entries = {(200,34,1):1, (200,34,2):1}
    for t in range(22):
        size = len(v.basis[t])
        v.offsets[0,t] = [(0,0,(1<<size)-1)]
        kernel = [1<<i for i in range(size)] if t else []
        for r in range(1,t+1):
            solve,kernel,first = v.extend(t,r,births[r],kernel)
            m = t-r
            assert len(v.matrices[r,t])-first == dims[m,r]
            if m > 14 or r > 7:
                continue
            for j in range(dims[m,r]):
                values[m,r,j] = 0
            for y in groups[200+m,34+r]:
                rhs = 0
                for p,d,op in edges[y]:
                    if a := entries.get(p):
                        rhs ^= v.multiply(r-1,t-d,d,op,a)
                residual,value = solve(rhs)
                assert not residual
                if value:
                    entries[y] = value
                for j in v.bits(value>>first):
                    values[m,r,j] ^= 1<<y[2]
    assert {k:b for k,b in values.items() if b} == {
        (0,1,0):64, (1,1,0):256, (2,2,0):64, (9,5,0):256,
        (10,6,0):512, (14,4,0):48}
    print('PASS',len(values),'primary right products, six nonzero')
    print('Dimensions on the nonzero tests', [dims[m,r] for m,r,j in values if values[m,r,j]])


if __name__ == '__main__':
    products()

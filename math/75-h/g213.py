"""Move the product of the partial lift in stem 193 off grade 23."""
import gzip
import json
from collections import defaultdict
from tempfile import TemporaryDirectory
import g212 as g

if not __debug__:
    raise RuntimeError('Keep assertions enabled')


def load():
    S = g.load()
    A = g.st.Algebra(22)
    data = json.loads(gzip.decompress((g.here/'lin-216-19.gz').read_bytes()))
    assert len(data) == 191
    last = -1
    for serial, k, n, s, i, col in data:
        assert serial > last and 210 <= n <= 216 and 19 <= s <= 23
        last = serial
        if s == 23:
            assert (n,s,i) in S.d and not S.d[n,s,i]
        else:
            assert len(S.rows[n,s]) == i
            S.rows[n,s].append((n,s,i))
        assert sum(len(S.rows[m,s]) for m in range(n)) + i == k
        assert col == sorted(col) and (s > 19 or not col)
        S.d[n,s,i] = {(n+1-d,s-1,j):v for d,j,v in col}
        assert len(S.d[n,s,i]) == len(col)
        for d,j,v in col:
            assert 1 <= d <= 21 and 0 < v < 1 << len(A.base[d])
            assert (n+1-d,s-1,j) in S.d
    for (n,s,i), col in S.d.items():
        if not (210 <= n <= 216 and 21 <= s <= 24):
            continue
        row = defaultdict(int)
        for z,q in col.items():
            for y,r in S.d[z].items():
                if n+2-y[0] <= 22:
                    row[y] ^= A.mulvec(q,r,n+1-z[0],z[0]+1-y[0])
        assert not any(row.values())
    prod = g.st.Product.__new__(g.st.Product)
    prod.A = g.st.Algebra(21)
    prod.M = S
    prod.S = g.st.Resolution(g.st.res/'lin38.res',hi=20)
    assert prod.multiply(193,19,1,20,4) == 24
    print('PASS lower rows and product from 19',flush=True)
    return S


def run():
    e = g.base.e
    e.load = load
    e.stems = (173,216)
    e.grades = (19,37)
    e.moore.changes.append((195,20,0,2))
    e.widths = (19,18,16,14,12,10,9)
    with TemporaryDirectory() as td:
        tmp = g.Path(td)
        g.base.source(tmp)
        e.st.run.__globals__['source'] = tmp
        e.run(g.here/'g213.hpp')


if __name__ == '__main__':
    run()

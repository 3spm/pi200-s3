"""Stable signed window with primary columns through stem 205."""
from collections import defaultdict
import gzip
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import moore

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

st = moore.st
here = Path(__file__).resolve().parent
stems = (172, 205)
grades = (17, 36)
widths = (17, 16, 14, 12, 10, 8, 6, 4, 2)


def rows(file):
    return json.loads(gzip.decompress((here / file).read_bytes()))


def load():
    S = st.Resolution(st.res / 'lin38.res')
    A = st.Algebra(22)
    high = {(n,s,i):(serial,k,col)
            for serial,k,n,s,i,col in rows('lin-high.json.gz')
            if 199 <= n <= 205 and 27 <= s <= 36}
    indices = {}
    for line in (st.res / 'lin38.ids').read_text().splitlines():
        n,s,i,_,k = map(int, line.split())
        indices[n,s,i] = k
    previous = -1
    matched = 0
    added = []
    for serial,k,n,s,i,col in rows('lin-e.json.gz'):
        assert previous < serial and 195 <= n <= 205 and 17 <= s <= 36
        previous = serial
        g = (n,s,i)
        assert col == sorted(col)
        v = {}
        for d,j,m in col:
            f = (n+1-d,s-1,j)
            assert 1 <= d <= 21 and f not in v and 0 < m < 1 << len(A.base[d])
            v[f] = m
        if n <= 198:
            assert indices[g] == k and s <= 27
            assert v == {f:m for f,m in S.d[g].items() if n+1-f[0] <= 21}
            matched += 1
            continue
        if s >= 27:
            shared = [q for q in col if s > 27 and n+1-q[0] >= 193]
            assert high.pop(g) == (serial,k,shared)
        assert len(S.rows[n,s]) == i and g not in S.d
        S.rows[n,s].append(g)
        S.d[g] = v
        indices[g] = k
        added.append(g)
    assert not high and matched == 90 and len(added) == 620
    for s in range(17,37):
        keys = [indices[g] for n in range(206) for g in S.rows[n,s]]
        assert keys == list(range(len(keys)))
    for g in added:
        if g[1] == 17:
            continue
        v = defaultdict(int)
        for z,a in S.d[g].items():
            for h,b in S.d[z].items():
                if g[0]+2-h[0] <= 22:
                    v[h] ^= A.mulvec(a,b,g[0]+1-z[0],z[0]+1-h[0])
        assert not any(v.values())
    print('PASS 620 added primary columns, 90 low and 320 high overlaps, primary square',
          flush=True)
    return S


def write(path):
    S = load()
    def keep(n,s):
        return stems[0] <= n <= stems[1] and grades[0] <= s <= grades[1]
    cells = sorted(((n,s,len(row)) for (n,s),row in S.rows.items()
                    if keep(n,s) and row), key=lambda t:(t[1],t[0]))
    original = {(n,s,i,m,j):h
                for (m,t,j),v in S.d.items() if keep(m,t)
                for (n,s,i),h in v.items() if keep(n,s) and m+1-n <= 21}
    edges = moore.change(original, moore.changes)
    assert moore.change(edges, reversed(moore.changes)) == original
    with path.open('w') as f:
        st.tables(f, st.Algebra(22))
        print(len(cells), file=f)
        for row in cells:
            print(*row, file=f)
        print(len(edges), file=f)
        for key in sorted(edges, key=lambda k:(k[1],k[3],k[4],k[0],k[2])):
            print(*key, edges[key], file=f)
        print(-1,-1, file=f)


def run(check_hpp):
    with TemporaryDirectory() as td:
        path = Path(td) / 'inputs'
        write(path)
        st.run(path, Path(check_hpp), stems=stems, grades=grades, widths=widths,
               max_gap=len(widths), extended=True)


if __name__ == '__main__':
    load()

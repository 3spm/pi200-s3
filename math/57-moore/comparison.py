"""The one-loop Moore comparison on a strip of the ordinary resolution."""
from collections import Counter
from functools import reduce
import gzip
import json
from operator import xor
import os
from pathlib import Path
import subprocess
import tempfile

here = Path(__file__).resolve().parent
data = here.parents[1] / 'data/resolutions'
width = 12
last = 21


def compact(archive):
    """Drop unused grades and operations from full21.res."""
    path = archive / 'bounds_20261220/source/bockstein_20261214/left/full21.res'
    with path.open() as source:
        assert tuple(map(int, next(source).split()[:4])) == (0, 46, 3, 204)
        index, rows = [], []
        for line in source:
            n, s, i, count, *terms = map(int, line.split())
            assert len(terms) == 2*count
            index.append((n, s, len(rows)))
            if s > last:
                continue
            keep = []
            for v, b in zip(terms[::2], terms[1::2]):
                m, t, j = index[v]
                assert t == s-1 and n >= m
                if n+1-m <= width:
                    keep.extend((j, b))
            rows.append(' '.join(map(str, [n, s, i, len(keep)//2, *keep])))
    return ('\n'.join(rows)+'\n').encode()


def resolution(path, archive):
    raw = gzip.decompress((here/'lower.res.gz').read_bytes())
    if archive is not None:
        assert raw == compact(archive)
        print('PASS comparison input matches the archived resolution')
    rows = raw.decode().splitlines()
    keys, ix, vectors, dim = [], {}, {}, Counter()
    for line in rows:
        n, s, i, count, *terms = map(int, line.split())
        assert 3 <= n <= 204 and s <= last and i == dim[n,s]
        dim[n,s] += 1
        assert len(terms) == 2*count
        vec = []
        for u, b in zip(terms[::2], terms[1::2]):
            m, t, j = keys[u]
            assert s == t+1 and 1 <= n+1-m <= width
            if m >= 182 and t >= 9:
                vec.append((n+1-m, j, b))
        if n >= 182 and s >= 9:
            vectors[n,s,i] = sorted(vec)
        ix[n,s,i] = len(keys)
        keys.append((n,s,i))
    # Match the complete overlap. Extend the high end using the signed input.
    signed = here.parent/'45-no15/primary.json.gz'
    for n,s,i,raw_vec in json.loads(gzip.decompress(signed.read_bytes())):
        if s > last:
            continue
        vec = sorted(tuple(t) for t in raw_vec if t[0] <= width)
        if n <= 204:
            assert vectors.pop((n,s,i)) == vec
            continue
        assert 205 <= n <= 212 and 9 < s and i == dim[n,s]
        terms = [(ix[n+1-d,s-1,j], b) for d,j,b in vec]
        dim[n,s] += 1
        ix[n,s,i] = len(rows)
        rows.append(' '.join(map(str, [n,s,i,len(terms),*(x for a in terms for x in a)])))
    assert not vectors
    path.write_text(f'0 {last} 3 212 {len(rows)}\n'+'\n'.join(rows)+'\n')
    return dim


def powers(path, algebra):
    # matrix.inc reads a pair algebra. Only matvec's ordinary product is used.
    basis = [x for block in algebra.base for x in block]
    with path.open('w') as out:
        print(width, 0, file=out)
        print(*(len(v) for v in algebra.base), file=out)
        for x in basis:
            print(0, file=out)
            for y in basis:
                if algebra.deg[x]+algebra.deg[y] > width:
                    break
                print(algebra.mul(x,y), 0, 0, file=out)


def read(out):
    forms, cells, free = {0:1}, {}, 0
    for line in out.read_text().splitlines():
        v,n,s,j,i,*row = map(int, line.split())
        if row:
            assert row.pop() == v
            value = reduce(xor, (forms[k] for k in row), 0)
        else:
            free += 1
            value = 1 << free
        assert v not in forms and (n,s,j,i) not in cells
        forms[v] = value
        cells[n,s,j,i] = value
    return cells


def compare(algebra, archive=None):
    with tempfile.TemporaryDirectory() as tmp:
        exe, out, alg, src = (Path(tmp)/n for n in ('compare','rows','alg','input'))
        dim = resolution(src, archive)
        powers(alg, algebra(width))
        subprocess.run([os.environ.get('CXX','c++'), '-std=c++17', '-O2',
                        '-I', data/'baer', here/'compare.cc', '-o', exe], check=True)
        subprocess.run([exe, alg, src, src, '211', '20', str(width),
                        '4', '1', '64', out], check=True)
        cells = read(out)
    assert cells[6,2,0,0] == 1

    def column(n,s,mask):
        assert 0 < mask < 1 << dim[n,s]
        def value(j):
            return reduce(xor, (cells[n,s,j,i] for i in range(dim[n,s])
                                if mask >> i & 1), 0)
        return ([value(1000+j) for j in range(dim[n,s])],
                [value(j) for j in range(dim[n-1,s])])

    tx, bx = column(198,14,4)
    ty, by = column(197,17,4)
    t = tx[2]
    assert bx == [0,0,1,0,0] and tx == [0,0,t,0,0,0]
    assert not any(by) and ty == [0,0,t,0,0,0,0,0]
    print('PASS Lx = (4t,4), Ly = (4t,0) with a common coefficient')
    tw, bw = column(202,16,6)
    tv, bv = column(203,14,1)
    assert not any(bw) and tw == [0,t,t,0]
    assert len(bv) == 3 and bv[:2] == [1,1] and tv[0] == (1^t)
    print('PASS normalized image of W16[6] is zero and the top of V14[1] has bit 1')
    x,b = column(190,13,4)
    assert b == [0,0,1,1] and x == [0,0,1^t,1,0,0]
    x,b = column(190,13,8)
    assert not any(b) and x == [0,0,0,t,0,0]
    for m in (1,2,4):
        assert dim[189,17] == 3 and not any(column(189,17,m)[1])
    x,b = column(199,13,2)
    assert b == [1,0,0] and len(x)==5 and x[:4] == [0,1^t,0,0]
    x,b = column(198,16,32)
    assert not any(b) and x == [0]*5+[t]+[0]*5
    print('PASS comparison on U(190,13), U(189,17), Y13[2], U(198,16)[32]')
    def vector(n,s,mask,d):
        assert d in (0,1,2,3)
        return [reduce(xor, (cells[n,s,1000*d+j,i] for i in range(dim[n,s])
                             if mask >> i & 1), 0)
                for j in range(dim[n-1+(d>0)+(d==3),s])]
    for d in range(4):
        v = vector(202,12,2,d)
        first = [1, 1^t, 0, 0][d]
        assert len(v) >= 2 and v == [0, first]+[0]*(len(v)-2)
    for d in (1,2,3):
        assert vector(201,15,8,d)[3] == (t if d==1 else 0)
    for mask in (16,32):
        for d in (0,1):
            assert not vector(202,15,mask,d)[3]
    print('PASS double Moore image at W12 and the two middle and top tests at 15')
    return dim, t, vector

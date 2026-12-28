"""Extend the primary comparison in section 57 to check R through grade 36."""
import argparse
from collections import Counter
from functools import reduce
import gzip
import json
from operator import xor
import os
from pathlib import Path
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
moore = here.parent / '57-moore'
sys.path[:0] = [str(moore), str(here.parent / '41-incoming37')]
import comparison
from verify import Algebra

last, right, width = 37, 209, comparison.width


def resolution(path, archive=None):
    """Keep the old row numbers through 204. Check the overlap before appending."""
    raw = (gzip.decompress((moore / 'lower.res.gz').read_bytes()) +
           gzip.decompress((here / 'upper.res.gz').read_bytes()))
    if archive is not None:
        saved = comparison.last
        try:
            comparison.last = last
            assert comparison.compact(archive) == raw
        finally:
            comparison.last = saved
        print('PASS grades through 37 match the archived resolution')
    rows = raw.decode().splitlines()
    assert len(rows) == 10721
    dim, keys, vectors = Counter(), [], {}
    for row in rows:
        n,s,i,r,*terms = map(int, row.split())
        assert 3 <= n <= 204 and 0 <= s <= last and i == dim[n,s]
        assert len(terms) == 2*r
        v = []
        for j,b in zip(terms[::2], terms[1::2]):
            m,t,h = keys[j]
            assert 1 <= n+1-m <= width and s == t+1
            v.append((n+1-m,h,b))
        vectors[n,s,i] = sorted(v)
        dim[n,s] += 1
        keys.append((n,s,i))
    index = {k:i for i,k in enumerate(keys)}
    for name,lo,first,end in [('45-no15/primary',182,9,22),
                              ('44-doubling/primary28',183,18,34),
                              ('49-targets/primary',181,24,last)]:
        source = here.parent / (name+'.json.gz')
        col = json.loads(gzip.decompress(source.read_bytes()))
        seen = set()
        for n,s,i,w in sorted(col, key=lambda a:(a[1],a[0],a[2])):
            if n > right or s > end:
                continue
            k = n,s,i
            assert k not in seen and lo <= n and first <= s
            seen.add(k)
            v = sorted(tuple(t) for t in w if t[0] <= width)
            if k not in index:
                assert n > 204 and s > first and i == dim[n,s]
                assert n+1-width >= lo
                terms = [(index[n+1-d,s-1,j],b) for d,j,b in v]
                rows.append(' '.join(map(str, [n,s,i,len(terms),*(x for a in terms for x in a)])))
                index[k] = len(rows)-1
                dim[n,s] += 1
                vectors[k] = v
            assert v == [t for t in vectors[k] if s > first and n+1-t[0] >= lo]
        assert seen == {(n,s,i) for n,s,i in index if lo <= n and first <= s <= end}
    path.write_text(f'0 {last} 3 {right} {len(rows)}\n' + '\n'.join(rows) + '\n')
    print('PASS comparison input agrees with the primary windows in 45, 44 and 49')
    return dim


def compare(archive=None):
    with tempfile.TemporaryDirectory() as tmp:
        exe, out, alg, src = (Path(tmp)/n for n in ('compare','rows','alg','input'))
        dim = resolution(src, archive)
        comparison.powers(alg, Algebra(width))
        subprocess.run([os.environ.get('CXX','c++'), '-std=c++17', '-O2',
                        '-I', comparison.data/'baer', moore/'compare.cc', '-o', exe], check=True)
        subprocess.run([exe, alg, src, src, str(right-1), str(last-1), str(width),
                        '4', '1', '64', out], check=True)
        cells = comparison.read(out)
    assert cells[6,2,0,0] == 1

    def value(n,s,mask,out):
        assert 0 < mask < 1 << dim[n,s] and 0 < out < 1 << dim[n-1,s]
        return reduce(xor, (cells[n,s,j,i] for j in range(dim[n-1,s]) if out >> j & 1
                            for i in range(dim[n,s]) if mask >> i & 1), 0)

    def check(n,s,mask,expected,omit=0):
        for j in range(dim[n-1,s]):
            if not (omit >> j & 1):
                assert value(n,s,mask,1 << j) == (expected >> j & 1), (n,s,mask,j)

    assert dim[199,28] == 5 and dim[199,36] == 8
    for i in range(5):
        assert value(199,28,1<<i,4) == (i == 1)
        assert value(199,28,1<<i,8) == (i == 2)
    for i in range(8):
        assert value(199,36,1<<i,8) == (i == 4)
    check(200,23,12,0)
    check(200,29,4,4,8)
    check(200,30,3,3)
    for b in (1,8,16):
        check(200,18,b,0)
    check(200,19,1,8)
    check(200,19,8,0)
    check(200,19,16,23,8)
    print('PASS primary R on Y28 and Y36 and on the sources at 18, 19, 23, 29 and 30')
    return dim,cells


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path)
    compare(parser.parse_args().archive)

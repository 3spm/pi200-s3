"""Replay the primary matrices of the degree-198 Hopf multiplication test."""
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib, os, subprocess, sys

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled")
here = Path(__file__).resolve().parent
base = Path(sys.argv[1]).resolve()
res = base / 'bockstein_20261214' / 'left' / 'full21.res'
assert hashlib.sha256(res.read_bytes()).hexdigest() == 'c7ce21502af83485a1acb22c830100cb482dc87b7024e66a0f31c0c75bfd33e5'
with TemporaryDirectory() as wd:
    exe = Path(wd) / 'left'
    out = Path(wd) / 'out'
    subprocess.run([os.environ.get('CXX','c++'), '-O3', '-std=c++17', str(here/'left_moore.cc'), '-o', str(exe)], cwd=wd, check=True)
    subprocess.run([str(exe), str(here/'power21.alg'), str(res), str(res), '201','15','21','4','1','145',str(out)], cwd=wd, check=True)
    variables = {0: 1}
    free = 0
    lifts = {}
    for line in out.read_text().splitlines():
        index,n,s,j,k,*terms = map(int,line.split())
        if not terms:
            free += 1
            v = 1 << free
        else:
            assert terms.pop() == index
            v = 0
            for x in terms:
                v ^= variables[x]
        variables[index] = v
        lifts[n,s,j,k] = v

dim = defaultdict(int)
primary = defaultdict(int)
rows = []
with res.open() as f:
    next(f)
    for line in f:
        n,s,j,count,*w = map(int,line.split())
        assert dim[n,s] == j and len(w) == 2*count
        dim[n,s] += 1
        for g,v in zip(w[::2],w[1::2],strict=True):
            a,t,k = rows[g]
            if 0 <= n-a <= 2 and v.bit_count()%2:
                primary[a,t,n-a,k] ^= 1 << j
        rows.append((n,s,j))

def right(n,s,a):
    return [primary[n,s,a,k] for k in range(dim[n,s])]

def left(n,s,a,k):
    column = [lifts[n,s,j+1000*(a-1),k] for j in range(dim[n+a,s+1])]
    assert all(v in (0,1) for v in column)
    return sum(v<<j for j,v in enumerate(column))

assert right(198,13,1) == [0,128,0]
assert right(198,13,2) == [0,0,0]
assert [left(198,13,1,k) for k in range(3)] == [0,128,0]
assert [left(198,13,2,k) for k in range(3)] == [0,64,0]
assert not any(right(200,13,0))
assert not any(dim[199,s] for s in range(12))
assert not any(dim[201,s] for s in range(12))
assert right(199,14,1)[7] == left(199,14,1,7) == 256
squares = right(199,15,0)
difference = [x ^ left(199,15,1,k) for k,x in enumerate(right(199,15,1))]
assert squares == [256,0,0,0,0,0,256,0,0]
assert difference == [8,0,0,0,0,0,8,0,0]
print("All primary columns verified. The ordinary d2 and incoming boundary checks use the separate degree-200 certificates.")

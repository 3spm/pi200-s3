"""Rebuild the signed input tables and run the obstruction test at grade 13."""
from pathlib import Path
import subprocess
import sys
import tempfile

from primary214 import install

if not __debug__:
    raise RuntimeError("Use assertions")
if len(sys.argv) != 2:
    raise SystemExit("Run python3 -B run.py ARCHIVE")

here = Path(__file__).resolve().parent
root = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(root / "bounds_20261220/proofs"))
import chartcalc as chart
sys.path.insert(0, str(root / "work/secondary"))
from milnor import Algebra, bits

A = Algebra(22)
coords, dim = chart.primary()
install(coords, dim, A)


def tables(f):
    """Serialize Milnor multiplication, lifted products and left corrections."""
    basis = [w for row in A.base for w in row]
    print(A.M, len(basis), len(A.kl)+1, file=f)
    for row in A.base:
        print(len(row), file=f)
    print(0, *(d for _,_,d in A.kl), file=f)
    for w in basis:
        for v in basis:
            if A.deg[w]+A.deg[v] > A.M:
                break
            yy = A.ycomponent(w, v)
            print(A.mul(w, v), A.two.get((w,v), 0), len(yy),
                  *(a for u,mask in yy for a in (u+1,mask)), file=f)
        print(*(A.correction(w, u) if A.deg[w]+A.corr_deg(u) <= A.M else 0
                for u in range(-1, len(A.kl))), file=f)


def primary(f):
    vertices = sorted((s,n,v) for (n,s),v in dim.items()
                      if 177 <= n <= 214 and 10 <= s <= 26 and v)
    print(len(vertices), file=f)
    for s,n,v in vertices:
        print(n,s,v, file=f)
    edges = {}
    for (n,s,d,i,k),mask in coords.items():
        m = n+d-1
        if n < 177 or m > 214 or s < 10 or s >= 26:
            continue
        assert 1 <= d <= 21
        for j in bits(mask):
            key = n,s,i,m,j
            edges[key] = edges.get(key,0) | (1<<k)
    print(len(edges), file=f)
    for (n,s,i,m,j),v in sorted(edges.items()):
        print(n,s,i,m,j,v, file=f)


def affine(f, n, s, x, q):
    print(n,s,x,len(q),*(k for kv in sorted(q.items()) for k in kv),file=f)


def charts(f):
    # Keep the full affine columns and independent d2-boundary coefficients.
    for n in range(178,205):
        for s in range(11,25):
            if (0,n,s) in chart.t.m:
                for i in range(dim.get((n,s),0)):
                    affine(f,n,s,i,chart.d2(n,s,1<<i))
    print(-1,file=f)
    for n in range(178,204):
        for s in range(12,24):
            if (0,n,s) in chart.t.m and dim.get((n,s),0):
                xs,columns,boundaries = chart.third(n,s)
                for x,q in zip(xs,columns,strict=True):
                    affine(f,n,s,x,q)
                    print(len(boundaries),*boundaries,file=f)
    print(-1,file=f)


def main(*, nu=False):
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        with (directory / "input").open("w") as f:
            tables(f)
            primary(f)
            charts(f)
        exe = directory / "test"
        flags = ["-DPI200_NU"] if nu else []
        subprocess.run(["c++","-std=c++20","-O3",*flags,str(here/"test.cpp"),
                        "-o",str(exe)],check=True)
        with (directory / "input").open() as f:
            subprocess.run([str(exe)],stdin=f,cwd=directory,check=True)


if __name__ == "__main__":
    main()

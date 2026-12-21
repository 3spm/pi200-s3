"""Small exact queries for two-cell and ordinary charts in the supplied resolution.

All masks are in native coordinates. Keep secondary affine coefficients symbolic,
including every free coefficient after the stated linear constraints. No
tertiary specialization or selection of a fourth differential is used.
"""
import sys,io,contextlib
from pathlib import Path
from functools import cache
src=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'source'
sys.path.insert(0,str(src/'batch_20261215/transfer'))
import plane16check as u
if not __debug__:raise RuntimeError("Run the verification with assertions enabled.")
with contextlib.redirect_stdout(io.StringIO()):
 t=u.setup()
# plane16check, delta and projective/p2178 respectively
for v in [1<<1156,1<<2389,(1<<2075)^(1<<2178)]:t.tx.add(v)
V=u.V(t)
P=t.P
R=u.R(u.m)
app=u.apply
rank=u.rank
def parity(x,y):return (x&y).bit_count()&1
def xor(l):
 x=0
 for i in l:x^=i
 return x
def span(cols):
 s={0}
 for a in cols:s|={j^a for j in s}
 return s
def raw(n,s,k=0):return P.raw(k,n,s)[0]
def r(n,s):return u.fixed(R.mat(n,s))
@cache
def primary():
 # Recompute masks independently directly from the supplied full resolution.
 cells=[];coords={};dims={}
 with (src/'bockstein_20261214/left/full21.res').open() as fp:
    nmin,smax,lo,hi,num=map(int,next(fp).split())
    for line in fp:
        n,s,i,lenrow,*row=map(int,line.split())
        assert len(row)==2*lenrow and dims.get((n,s),0)==i
        dims[n,s]=i+1
        for j,val in zip(row[::2],row[1::2],strict=True):
            b,q,m=cells[j]
            assert q+1==s
            for l in u.bits(val):
                key=b,q,n-b+1,m,l
                coords[key]=coords.get(key,0)^(1<<i)
        cells.append((n,s,i))
 assert len(cells)==num
 return coords,dims
@cache
def Q(n,s,h,mask=1):
 D,dims=primary()
 a=[xor(D.get((n,s,h,i,l),0) for l in u.bits(mask))for i in range(dims.get((n,s),0))]
 assert a==P.Q(n,s,h,mask),(n,s,h,mask,a,P.Q(n,s,h,mask))
 return a
def eta(n,s):return Q(n,s,2)
def sig(n,s):return Q(n,s,8)
def nu(n,s):return Q(n,s,4)
ops=dict(u.c.mixedops())
ops.update(A=(1,1,15,1,((0,0,1),(1,1,1),(1,0,1))),dual=(0,1,15,1,((0,0,1),)),alpha=(1,0,14,1,((1,0,1),)))
@cache
def matrix(n,s,name):
 k,l,d,w,terms=ops[name];a=raw(n,s,k);b=raw(n+d,s+w,l)
 cols=P.map(ops[name],n,s)
 for x,y in zip(a,cols,strict=True):
    z=0
    for p,q,mask in terms:
        h=d+w+k*p-l*q
        c=x>>P.dim[n,s] if p else x&((1<<P.dim[n,s])-1)
        z^=app(Q(n-k*p,s,h,mask),c)<<(P.dim[n+d,s+w]if q else 0)
    assert P.project(l,n+d,s+w,z)==y
 return [app(b,y)for y in cols]
def op(n,s,name,x):
 k=ops[name][0];idx=P.project(k,n,s,x)
 assert app(raw(n,s,k),idx)==x,(k,n,s,x)
 return app(matrix(n,s,name),idx)
def nm(n,s,name):
 return {x:y for x,y in zip(raw(n,s,ops[name][0]),matrix(n,s,name),strict=True) if y}
def d(n,s,k=0):return [app(raw(n-1,s+2,k),v)for v in u.fixed(t.m[k,n,s])]
def d2(n,s,x,k=0):
 idx=P.project(k,n,s,x)
 assert app(raw(n,s,k),idx)==x,(n,s,k,x)
 a=raw(n-1,s+2,k)
 col=u.combination(t.m[k,n,s],idx,len(a))
 return {j:app(a,sum(((y>>j)&1)<<i for i,y in enumerate(col)))for j in u.bits(u.symbols([col])|1) if any((y>>j)&1 for y in col)}
def hidden(n,s,k,x):
 assert not app(Q(n,s,k),x)
 return d2(n+k,s,x<<P.dim[n+k,s],k)
@cache
def third(n,s,k=0):
 key=k,n,s;dest=k,n-1,s+3
 z,h=t.spaces(*key)[0]
 a=raw(n,s,k);b=raw(n-1,s+3,k)
 B=[app(b,u0)for u0 in t.target(*dest).boundaries]
 # t.source has the common second cycles, with no missing columns on this basis.
 assert t.source(*key).reps==z
 cols=[{j:app(b,y)for j,y in col.items()if y}for col in u.columns(t,V,key)]
 assert len(cols)==len(z)
 return [app(a,c)for c in z],cols,B
def D(n,s,x,k=0):
 z,cols,B=third(n,s,k)
 w=u.Solver(z).coordinates(x)
 assert app(z,w)==x
 a={}
 for l in u.bits(w):
    for j,q in cols[l].items():a[j]=a.get(j,0)^q
 return {j:q for j,q in a.items()if q}
def B(n,s,k=0):return third(n,s,k)[2]
def equal3(n,s,k=0):
 a,b=t.spaces(k,n,s)[0]
 assert rank(a)==rank(b)==rank(a+b)
 z,cols,B=third(n,s,k)
 return {x:y for x,y in zip(z,cols,strict=True)if y}
def kernel2(n,s,k=0):
 z=raw(n,s,k);return [app(z,c)for c in u.kernel(d(n,s,k))]
def hit(n,s,x,k=0):return {v for v in D(n,s,x,k).values()}|set(B(n,s,k))

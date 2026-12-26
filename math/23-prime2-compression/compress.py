"""Signed combinations for the sparse third-differential argument.

Run python3 -B compress.py ARCHIVE with the extracted project archive.
"""
import json,sys
from collections import defaultdict
from functools import cache
from pathlib import Path
import gzip
if not __debug__:raise RuntimeError('Enable assertions')
root=Path(sys.argv[1])
sys.path.insert(0,str(root/'bounds_20261220/proofs'))
import chartcalc as chart
sys.path.insert(0,str(root/'work/secondary'))
from milnor import Algebra,bits
A=Algebra(22)
coords,dim=chart.primary()
goals={2337:1,2249:1,2182:0,2184:0,2346:1,2347:1}
sums=json.loads(Path(__file__).with_name('sums.json').read_text())

# Polynomials in independent Boolean parameters. A monomial is a tuple of
# distinct labels, with () denoting 1. Nonscalar operations use Milnor indices.
one=frozenset({()})
def xor(rows):
    z=set()
    for t in rows:z.symmetric_difference_update(t)
    return frozenset(z)
def prod(f,g):
    return xor({tuple(sorted(set(a+b)))}for a in f for b in g)
def atom(*a):return frozenset({(a,)})

@cache
def delta(x,y):
    n,s,i=x;m,t,j=y
    if t!=s+1 or m<n:return ()
    d=m+1-n
    return tuple(w for a,w in enumerate(A.base[d]) if coords.get((n,s,d,i,a),0)>>j&1)
def middle(x,y,s):
    # Each compressed arrow can lower the stem by at most one.
    lo=x[0]-(s>x[1]+1)
    hi=y[0]+(s<y[1]-1)
    assert hi<=204
    for m in range(lo,hi+1):
        for h in range(dim.get((m,s),0)):yield m,s,h
@cache
def path(x,y):
    if y[0]<x[0]:return False
    if y[1]==x[1]+1:return bool(delta(x,y))
    return any(delta(x,z) and path(z,y)for m in range(x[0],y[0]+1)
               for h in range(dim.get((m,x[1]+1),0)) for z in [(m,x[1]+1,h)])

def ops(x,y,shifted=False):
    n,s,i=x;m,t,j=y
    if t==s+1:return [(w,one)for w in delta(x,y)]
    assert t-s in (2,3)
    if m<n-1:return []
    d=m+1-n
    side=('v' if shifted else 'u')if t==s+2 else 'W'
    return [(w,atom(side,d,n,s,i,j,a)) for a,w in enumerate(A.base[d])]

def pairs(x,y):
    for s in range(x[1]+1,y[1]):
        for z in middle(x,y,s):
            for a,f in ops(z,y,y[1]-x[1]==4):
                for b,g in ops(x,z):yield a,b,prod(f,g)

@cache
def secondary(x,y):
    # Coordinates of the unreduced product in D_0. The low bits vanish on
    # actual inputs by the two-arrow relation, so only the high bits and Y
    # terms enter the right-linear section. Keep all integer carries.
    d=y[0]+2-x[0]
    if d<0:return ()
    lo=defaultdict(frozenset)
    hi=defaultdict(frozenset)
    for a,b,p in pairs(x,y):
        for i in bits(A.mul(a,b)):
            hi[-1,i]^=prod(lo[i],p)
            lo[i]^=p
        for i in bits(A.two.get((a,b),0)):hi[-1,i]^=p
        for u,v in A.ycomponent(a,b):
            for i in bits(v):hi[u,i]^=p
    return tuple((u,A.base[d-A.corr_deg(u)][i],p)
                 for (u,i),p in hi.items() if p)

@cache
def relation(n,s,d,i,j,k):
    x,y=(n,s,i),(n+d-2,s+4,j)
    assert 0<=i<dim[x[:2]] and 0<=j<dim[y[:2]]
    assert x[0]+d<=205 and d<=20 and not path(x,y)
    row=xor(p for a,b,p in pairs(x,y) if A.mul(a,b)>>k&1)
    for t in (s+2,s+3):
        # Three-arrow paths can lower the stem by two in the first two.
        for m in range(n-2,y[0]+2):
            for h in range(dim.get((m,t),0)):
                z=(m,t,h)
                for a,f in ops(z,y):
                    for u,w,p in secondary(x,z):
                        if A.obstruction(a,[(u,w)])>>k&1:row^=prod(f,p)
    return row

def spherical(n,s,x,j):
    L,C,B=chart.third(n,s)
    col=C[L.index(x)]
    row=xor(atom('p',k)if k else one for k,m in col.items() if m>>j&1)
    row^=xor(atom('b',n,s,x,h)for h,b in enumerate(B)if b>>j&1)
    row^=xor(atom('W',0,n,s,i,j,0)for i in bits(x))
    for h in range(dim.get((n-1,s+2),0)):
        if delta((n-1,s+2,h),(n-1,s+3,j)):
            lo=frozenset()
            for i in bits(x):
                v=atom('u',0,n,s,i,h,0)
                row^=prod(lo,v)
                lo^=v
    return row

def combine(k):
    rows=(spherical(*t[1:])if t[0]=='chart' else relation(*t) for t in sums[str(k)])
    q=xor(rows)^atom('p',k)
    if goals[k]:q^=one
    assert all(a[0]in ('u','v') for m in q for a in m)
    return q

class Linear:
    def __init__(self,difference):
        self.diff=difference
        self.rows={}
    def insert(self,row):
        while row:
            k=max(row)
            assert k
            if k not in self.rows:
                self.rows[k]=tuple(row-{k})
                return
            row.remove(k)
            row.symmetric_difference_update(self.rows[k])
    def var(self,x,y,a):
        if self.diff and not path(x,y):return None
        n,s,i=x;m,t,j=y
        return (m+1-n,s,n,i,j,a)
    def equation(self,n,s,d,i,j,k):
        x=(n,s,i);y=(n+d-2,s+3,j)
        assert n>=181 and n+d<=205 and 1<=d<=21 and 0<=k<len(A.base[d])
        assert 0<=i<dim[x[:2]] and 0<=j<dim[y[:2]]
        row=set()
        for z in middle(x,y,s+2):
            for a in delta(z,y):
                if not self.diff and A.obstruction(a,pair(x,z))>>k&1:row^={()}
                for h,b in enumerate(A.base[z[0]+1-n]):
                    if A.mul(a,b)>>k&1 and (q:=self.var(x,z,h)):row^={q}
        for z in middle(x,y,s+1):
            for b in delta(x,z):
                for h,a in enumerate(A.base[y[0]+1-z[0]]):
                    if A.mul(a,b)>>k&1 and (q:=self.var(z,y,h)):row^={q}
        self.insert(row)
    @cache
    def value(self,k):
        if k is None:return frozenset()
        if not k:return one
        if k in self.rows:return xor(self.value(a)for a in self.rows[k])
        return atom(self.diff,*k)
@cache
def pair(x,y):
    return A.secprod([(a,b)for z in middle(x,y,x[1]+1)
                      for a in delta(z,y)for b in delta(x,z)],y[0]+2-x[0])

def equations():
    V,L=Linear(False),Linear(True)
    path=Path(__file__).with_name('secondary.json.gz')
    columns=json.loads(gzip.decompress(path.read_bytes()))
    for eq,table in zip((V,L),columns,strict=True):
        for spec in table:
            if spec[0]=='chart':
                _,n,s,i,j=spec
                assert not eq.diff
                p=chart.d2(n,s,1<<i)
                q={(-1,k)if k else () for k,m in p.items() if m>>j&1}
                eq.insert(q^{(0,s,n,i,j,0)})
            else:eq.equation(*spec)
        print('independent rows',len(eq.rows),flush=True)
    return V,L

def main():
    V,L=equations()
    @cache
    def value(a):
        side,d,n,s,i,j,k=a
        x=(n,s,i);y=(n+d-1,s+2,j)
        v=V.value(V.var(x,y,k))
        if side=='v':v^=L.value(L.var(x,y,k))
        return v
    def monomial(m):
        f=one
        for a in m:f=prod(f,value(a))
        return f
    for k,v in goals.items():
        q=combine(k)
        assert not xor(monomial(m)for m in q),k
        print(k,v,len(sums[str(k)]),len(q),flush=True)
    # The four second cycles are precisely the four places in the grade
    # allowance.  Neither end of the new differential has a second image.
    assert chart.raw(200,18)==[1,2,4,8,16]
    assert [chart.d2(200,18,x) for x in chart.raw(200,18)]==[{}, {}, {0:1}, {}, {}]
    assert all(not chart.d2(201,16,x) for x in chart.raw(201,16))
    assert all(not chart.d2(200,19,x) for x in chart.raw(200,19))
    basis,cols,boundaries=chart.third(200,18)
    assert basis==[1,2,8,16] and not boundaries
    assert cols==[{}, {2336:4,2337:16}, {}, {}] and goals[2337]==1
    print('Rank one out of filtration 18 for either value of p2336')
if __name__=='__main__':main()

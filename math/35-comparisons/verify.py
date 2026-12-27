"""The second fifth differential into U(200,25).

Run python3 -B verify.py ARCHIVE with archive/pre-simplify extracted.
"""
from collections import defaultdict
from functools import cache, lru_cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Use assertions")
if len(sys.argv) != 2:
    raise SystemExit("Run python3 -B verify.py ARCHIVE")

here = Path(__file__).resolve().parent
base = here.parent
sys.path[:0] = [str(base/'33-secondary'), str(base/'25-prime2-filtration24')]
from fourth import prod, zero, cells
from compress import A, chart, coords, dim, atom, bits, delta, one, path, xor
from primary214 import install

install(coords, dim, A)


class Reduce:
    """Echelon form of affine F2 equations. The empty tuple is one."""

    def __init__(self):
        self.rows = {}

    def add(self,row):
        while row:
            k=max(row)
            assert k
            if k not in self.rows:
                self.rows[k]=tuple(row-{k})
                return
            row.remove(k)
            row.symmetric_difference_update(self.rows[k])


@cache
def lifted(x,z):
    return A.secprod([(a,b)for y in middle(x,z,x[1]+1)
                      for a in delta(y,z)for b in delta(x,y)],z[0]+2-x[0])


@cache
def coeff(h,op,side,k):
    B=A.base[h]
    if side:return [l for l,w in enumerate(B)if A.mul(op,w)>>k&1]
    return [l for l,w in enumerate(B)if A.mul(w,op)>>k&1]


def boundaries(x,y,k,diff,gauge):
    n,s,i=x;m,t,j=y
    def var(u,v):
        if not diff:return True
        return bool(delta(u,v)) if gauge else path(u,v)
    # For the gauge the unknown is a loop on one arrow. Otherwise it
    # is a pair entry across two grades.
    shift=int(not gauge)
    q=set()
    for z in middle(x,y,t-1):
        a,b,c=z
        for w in delta(z,y):
            if not gauge and not diff and A.obstruction(w,lifted(x,z))>>k&1:q^={()}
            if var(x,z):
                for l in coeff(a-n+shift,w,1,k):q^={(a-n+shift,s,n,i,c,l)}
    for z in middle(x,y,s+1):
        a,b,c=z
        for w in delta(x,z):
            if var(z,y):
                for l in coeff(m-a+shift,w,0,k):q^={(m-a+shift,b,a,c,j,l)}
    return q


def secrow(r,diff):
    if r[0]=='chart':
        _,n,s,i,j=r
        assert not diff and 183<=n<=204 and 17<=s<=31
        assert 0<=i<dim[n,s] and 0<=j<dim[n-1,s+2]
        return {(0,s,n,i,j,0)}^{(-1,k)if k else ()for k,v in chart.d2(n,s,1<<i).items()if v>>j&1}
    n,s,d,i,j,k=r
    assert 183<=n and n+d<=213 and 17<=s<=30 and 1<=d<=16 and 0<=k<len(A.base[d])
    assert 0<=i<dim[n,s] and 0<=j<dim[n+d-2,s+3]
    return boundaries((n,s,i),(n+d-2,s+3,j),k,diff,False)


def normalize(choices,diff,L):
    """Prove independence of the chosen zero coordinates before using them."""
    G=Reduce()
    for d,s,n,i,j,k in choices:
        m=n+d-1
        assert 182<=n<=m<=212 and 17<=s<=31 and 1<=d<=15
        assert 0<=i<dim[n,s] and 0<=j<dim[m,s+2] and 0<=k<len(A.base[d])
        x=(n,s,i);y=(m,s+2,j)
        if diff:assert path(x,y)
        G.add(boundaries(x,y,k,diff,True))
        L.add({(d,s,n,i,j,k)})
    assert len(choices)==len(G.rows)==len(L.rows)


def secondary(data):
    """Return the normalized secondary entries and their shifted differences.

    p=0 uses the inhomogeneous equations. The three shifts use independent
    copies of one homogeneous system. Each free coefficient records its p.
    """
    assert len(data) == 2
    normal=[]
    for side,(choices,rows) in enumerate(data):
        L=Reduce();normalize(choices,side,L)
        for r in rows:L.add(secrow(r,side))
        normal.append(L.rows)
    @cache
    def value(p,k):
        if k==():return one
        Q=normal[int(bool(p))]
        if k in Q:return xor(value(p,a)for a in Q[k])
        if k[0]<0:return atom(*k)
        return atom(p,*k)
    return value


def middle(x,y,t):
    # Both operations in a pair have nonnegative degree. A primary
    # cannot lower the stem, and any other entry lowers it by at most one.
    for n in range(x[0]-(t>x[1]+1),y[0]+1+(t<y[1]-1)):
        yield from cells(n,t)


@cache
def edge(x,y):
    g=y[1]-x[1]
    if g==1:return bool(delta(x,y))
    if g==2:return path(x,y) or bool(op(x,y))
    if g==3:return y[0]>=x[0]-1
    assert g>=4
    return True


@cache
def chain(x,y,h):
    """Does a chain of h comparisons connect x to y?

    There are at most two excess grades in the tests below. A step
    thus spans at most three grades. Each drop costs an excess grade.
    """
    g=y[1]-x[1]
    if h>g:return False
    if h==g:return path(x,y)
    if h==1:
        assert g<=3
        return edge(x,y)
    assert g<=h+2
    if y[0]<x[0]+h-g:return False
    for k in range(1,g-h+2):
        for n in range(x[0]-(k>1),y[0]+g-k-h+2):
            for z in cells(n,x[1]+k):
                if edge(x,z) and chain(z,y,h-1):return True
    return False

# Tags 0 to 3 are the secondary coefficients, 4 and 5 are the third
# chart and earlier-boundary coefficients. Unshifted W, Z, T have
# tags 6, 8, 10. The W differences use 13, 14 and the Z difference 9.
Wzero={(1,23,205,2,3,0),(6,23,200,0,3,2)}


@lru_cache(50000)
def op(x,y,p=0):
    """Operation from x to y in placement p, in Milnor coordinates."""
    n,s,i=x;m,t,j=y;d=m+1-n;g=t-s
    if d<0:return ()
    if g==1:return tuple((w,one)for w in delta(x,y))
    assert 2<=g<=5 and p+g<=5 and not chain(x,y,3), (x,y,p)
    out=[]
    for a,w in enumerate(A.base[d]):
        k=d,s,n,i,j,a
        if g==2:
            u=V(0,k)
            if p and path(x,y):u^=V(p,k)
        else:
            u=zero if g==3 and k in Wzero else atom(2*g,*k)
            if p and chain(x,y,2):u^=atom(2*g+p if g==4 else 12+p,*k)
        if u:out.append((w,u))
    return tuple(out)


def pairs(x,y,p=0):
    for t in range(x[1]+1,y[1]):
        for z in middle(x,y,t):
            if not edge(x,z) or not edge(z,y):continue
            for a,v in op(z,y,p+t-x[1]-1):
                for b,w in op(x,z,p):
                    yield a,b,prod(v,w)


@lru_cache(6000)
def section(x,y):
    """Input to the right-linear section, grouped before applying it.

    Low bits vanish on actual choices by the pair null. Keep binary
    carries from the entire sum and the additional Y coordinates.
    """
    d=y[0]+2-x[0]
    assert d>=0 and not chain(x,y,3)
    lo=defaultdict(frozenset);hi=defaultdict(frozenset)
    for a,b,p in pairs(x,y):
        for k in bits(A.mul(a,b)):
            hi[-1,k]^=prod(lo[k],p)
            lo[k]^=p
        for k in bits(A.two.get((a,b),0)):hi[-1,k]^=p
        for u,v in A.ycomponent(a,b):
            for k in bits(v):hi[u,k]^=p
    return tuple((u,A.base[d-A.corr_deg(u)][k],p)
                  for (u,k),p in hi.items() if p)


@lru_cache(128)
def relation(g,shift,n,s,d,i,j):
    """One signed relation, or its difference between two placements."""
    x=(n,s,i);y=(n+d-2,s+g,j)
    assert 4 <= g <= 6 and 0 <= shift <= 6-g
    assert 0 <= d <= {4:13, 5:10, 6:6}[g]
    assert 0<=i<dim[n,s] and 0<=j<dim[y[:2]]
    assert 17<=s<=33-g and 182+(g-1)//2<=n and y[0]<=212-((g-1)//2)
    assert not chain(x,y,4),(x,y)
    out=[zero]*len(A.base[d])
    for p in ((0,shift) if shift else (0,)):
        for a,b,v in pairs(x,y,p):
            for k in bits(A.mul(a,b)):out[k]^=v
    # On a difference row all section terms cancel. Every arrow in
    # their three-step chains is direct.
    if not shift:
        for t in range(s+2,s+g):
            for m in range(n-2,y[0]+2):
                for z in cells(m,t):
                    if m > y[0] + (t < y[1]-1):
                        continue
                    if t < s+5 and not chain(x,z,2):
                        continue
                    if not edge(z,y):
                        continue
                    for a,v in op(z,y):
                        for u,b,w in section(x,z):
                            for k in bits(A.obstruction(a,[(u,b)])):
                                out[k]^=prod(v,w)
    return tuple(out)


def sumrows(g,p,rows):
    return xor(relation(g,p,*r[:-1])[r[-1]]for r in rows)


def scalar(g,n,s,x,t):
    def value(i,j):
        l=op((n,s,i),(n-1,s+g,j))
        return l[0][1] if l else zero
    return xor(value(i,j)for i in bits(x)for j in bits(t))


def six_tests():
    return [
       scalar(5,201,20,24,1),
       scalar(5,201,20,5,1)^one,
       scalar(5,201,20,7,1)^scalar(4,201,21,1,1),
       scalar(5,201,20,24,4)^one,
       scalar(5,201,20,7,4)^scalar(4,201,21,1,4),
    ]


def chartrow(p,n,s,m,j):
    """Raw third evaluation with a full set of earlier-boundary variables."""
    assert 183 <= n <= 204 and 17 <= s <= 30
    xs,cols,B=chart.third(n,s)
    assert m in xs and 0<=j<dim[n-1,s+3]
    row=xor(atom(5,p,n,s,m,l) for l,v in enumerate(B) if v>>j&1)
    if p:
        row^=xor(atom(12+p,0,s,n,i,j,0) for i in bits(m)
                 if chain((n,s,i),(n-1,s+3,j),2))
    else:
        row^=xor(atom(4,k)if k else one for k,v in cols[xs.index(m)].items()if v>>j&1)
        row^=scalar(3,n,s,m,1<<j)
        for z in cells(n-1,s+2):
            if delta(z,(n-1,s+3,j)):
                lo=zero
                for i in bits(m):
                    v=V(0,(0,s,n,i,z[2],0))
                    row^=prod(lo,v);lo^=v
                assert not lo
    return row

shifts={6:(4,0),13:(4,1),14:(4,2),8:(5,0),9:(5,1)}
@lru_cache(100000)
def equation(tag,r):
    g,p=shifts[tag]
    if r[0]=='chart':
        assert g==4
        return chartrow(p,*r[1:])
    return relation(g,p,*r[:-1])[r[-1]]


def transform(q,sub):
    def term(m):
        v=one
        for a in m:
            v=prod(v,sub(a))
            if not v:break
        return v
    return xor(term(m)for m in q)


def lower_tests():
    """Fourth test and scalar entries on all possible intermediate cells."""
    return [
      scalar(4,201,20,2,4)^one,scalar(4,201,20,5,4),scalar(4,201,20,24,4),
      scalar(3,201,21,1,4)^one,scalar(3,201,21,2,4),
      scalar(4,201,21,2,1),scalar(4,201,21,2,4),
      *(scalar(3,201,22,1<<i,t)for i in range(dim[201,22])for t in (1,4)),
    ]


def projection():
    # The two degree-zero loops on the direct two-grade comparisons
    # (a,y), (b,y) act independently on the two Wzero coordinates.
    x=(205,23,2);w=(200,23,0);y=(205,26,3)
    a=(205,24,4);b=(205,24,0)
    assert not path(a,y) and not path(b,y)
    assert A.base[1][0] in delta(x,a) and not delta(x,b)
    assert A.base[6][2] in delta(w,b) and A.base[6][2] not in delta(w,a)
    assert not path(x,y) and not path(w,y)
    # The support of 2,5,24 at grade 20 and the possible corrections
    # u and v in grade 21. The component u is always incomparable.
    xs=[(201,20,i) for i in range(5)]
    u,v=cells(201,21)
    assert all(not delta(k,u)for k in xs)
    for k in xs+[u,v]:
        for z in cells(200,k[1]+2):
            assert not op(k,z)
    for y in [(200,24,2),(200,25,0),(200,25,2)]:
        t=y[1]
        assert all(not delta(z,y)for z in cells(200,t-1))
        assert all(not op(z,y)for z in cells(201,t-2))
        assert all(not op(z,y)for z in cells(200,t-2))
        for z in [u,v]+list(cells(201,22)):
            assert not chain(z,y,2),(z,y)
        for k in xs+[u,v]:
            assert not chain(k,y,3),(k,y)
            for h in range(k[1]+1,t):
                for z in middle(k,y,h):
                    if not (edge(k,z) and edge(z,y)):continue
                    if not 200<=z[0]<=201:continue
                    assert z[0]==201 and (z==v or h==22),(k,z,y)


def verify():
    global V
    data=json.loads(gzip.decompress((here/'rows.json.gz').read_bytes()))
    V=secondary(data['secondary'])
    projection()
    tests=six_tests()
    assert len(data['six']) == len(tests)
    for i,rows in enumerate(data['six']):
        tests[i]^=sumrows(6,0,rows)
    tests.extend(lower_tests())
    for x in (2,5,24):
        for j in range(dim[200,23]):
            tests.append(scalar(3,201,20,x,1<<j))

    # Add signed identities to individual atoms before multiplication.
    # Their effect on monomials can be stronger than on linear terms.
    rows=[(r[0],tuple(r[1:]))for r in data['rows']]
    for tags in ((8,9),(6,13,14)):
        substitutions={}
        for a,ids in data['substitutions']:
            if a[0] in tags:
                substitutions[tuple(a)]=atom(*a)^xor(equation(*rows[j])for j in ids)
        tests=[transform(q,lambda a:substitutions.get(a,atom(*a)))for q in tests]

    # The remaining expression in the fourth test factors through one
    # more sum of four-grade relations.
    factor=xor(equation(row[0],tuple(row[1:]))for row in data['bonus'])
    tests[3]^=prod(factor,atom(6,3,21,197,0,1,0))
    assert not any(tests),[len(q)for q in tests]
    print('Verified the three third cycles, the lift tests and the five signed identities.')
    print('Two independent fifth differentials enter U(200,25).')

if __name__=='__main__':
    verify()

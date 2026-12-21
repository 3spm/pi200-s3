"""Audit the signed raw reduction without importing the supplied project code.
Usage: python3 -B independent.py PATH_TO_ARCHIVE_ROOT PATH_TO_DELTA20_RAW
Reference: C. Nassau, On the secondary Steenrod algebra, §§1–2,
https://arxiv.org/pdf/1011.2471. Monomials are sorted tuples of variable indices.
"""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations_with_replacement
from pathlib import Path
import sys

if not __debug__: raise SystemExit('Assertions required')
root,raw = map(Path,sys.argv[1:3])
terms = [tuple(xs) for size in range(19)
         for xs in combinations_with_replacement(range(1,5),size)
         if sum((1<<x)-1 for x in xs)<=18]
basis = defaultdict(list)
for xs in terms:
    basis[sum((1<<x)-1 for x in xs)].append(xs)
for v in basis.values(): v.sort(key=lambda x:x[::-1])
assert basis[3]==[(1,1,1),(2,)]
def prod(*vs): return tuple(sorted(sum(vs,())))
def x(i,j=1): return (i,)*j if i else ()
@cache
def coproduct(m):
    a = Counter({((),()):1})
    for n in m:
        b = Counter()
        for (u,v),multiplicity in a.items():
            for i in range(n+1):
                b[prod(u,x(n-i,1<<i)),prod(v,x(i))]+=multiplicity
        a=b
    return a

# For arbitrary binary lifts, the coefficients in D0 are paired against
# xi^R and against 2 xi_(n,m) xi^R. Multiplicities are integer counts.
normal=defaultdict(Counter)
cross=defaultdict(Counter)
for t in range(19):
    for w in basis[t]:
        for pair,k in coproduct(w).items(): normal[pair][w]+=k
        for n in range(5):
            for m in range(n+1,5):
                if t+(1<<n)+(1<<m)-1>18: continue
                for j in range(n+1):
                    a=x(n-j,1<<j)+x(m-j,1<<j)
                    for (u,v),k in coproduct(w).items():
                        cross[prod(u,a),prod(v,x(j+1))][n,m,w]+=k
def norm(n): return tuple(t for t,k in n.items() if k%2)
@cache
def D1_action(a,n,m):
    # Order reversed or equal in U_(n-1+i,m-1+j) contributes one kernel term.
    c=Counter()
    for i in range(5):
        for j in range(5):
            if n+i<m+j: continue
            needed=Counter(x(i,1<<n)+x(j,1<<m))
            if needed-Counter(a): continue
            residue=tuple(sorted((Counter(a)-needed).elements()))
            c.update(normal[prod(x(n+i),x(m+j)),residue])
    return norm(c)
def coeff(q,values):
    for m,v in enumerate(values):
        if q&(1<<m): yield v
    assert q<1<<len(values)
G=[]
down=defaultdict(dict)
up=defaultdict(dict)
dims=Counter()
with (root/'bockstein_20261214/left/full21.res').open() as f:
    assert next(f).split()==['0','46','3','204','13670']
    for row in f:
        n,s,i,k,*rest=map(int,row.split())
        y=n,s,i
        assert i==dims[n,s]
        dims[n,s]+=1
        for j,val in zip(rest[::2],rest[1::2],strict=True):
            z=G[j]
            assert n>=z[0] and s==z[1]+1
            down[y][z]=val
            up[z][y]=val
        assert len(down[y])==k
        G.append(y)
assert len(G)==13670
@cache
def power2(y,z):
    square=Counter()
    mixed=Counter()
    for w in down[y].keys()&up[z].keys():
        for a in coeff(down[y][w],basis[y[0]-w[0]+1]):
            for b in coeff(down[w][z],basis[w[0]-z[0]+1]):
                square.update(normal[a,b])
                mixed.update(cross[a,b])
    assert not norm(square)
    return (tuple(v for v,l in square.items() if l%4==2),norm(mixed))
@cache
def correction(a,y,z):
    ordinary,linked=power2(y,z)
    c=Counter()
    if a and a[0]==1:
        for w in ordinary:
            c.update(normal[a[1:],w])
    for n,m,w in linked:
        for lhs in D1_action(a,n,m): c.update(normal[lhs,w])
    return norm(c)
def equation(t,z,h):
    rhs=0
    test=basis[t[0]-z[0]+2][h]
    assert t[1]-z[1]==3
    for a,b in coproduct(test):
        if not coproduct(test)[a,b]%2: continue
        for y,r in down[t].items():
            if t[0]-y[0]+1<=16 and a in coeff(r,basis[t[0]-y[0]+1]):
                yield y,z,b
        for y,r in up[z].items():
            if y[0]-z[0]+1<=16 and b in coeff(r,basis[y[0]-z[0]+1]):
                yield t,y,a
    for y,r in down[t].items():
        if y[0]<z[0]-1: continue
        for a in coeff(r,basis[t[0]-y[0]+1]):
            if test in correction(a,y,z): yield None
totals={}
for row in raw.read_text().splitlines():
    if row.startswith('E'):
        key,val=row.split()
        assert val=='0'
        totals[key]=Counter()
    else:
        n,s,i,m,t,j,h=map(int,row.split())
        totals[key].update(equation((n,s,i),(m,t,j),h))
unit=(201,13,0)
for label,stem in [('Ebottom',202),('Etop',203)]:
    dst=stem,15,0
    assert not down[dst].keys()&up[unit].keys()
    assert set(norm(totals[label]))=={(dst,unit,m) for m in basis[stem-200]}
    print(label,'ok,',len(totals[label]),'distinct terms')
def H(n,s,d,q=1):
    cols = [0]*dims[n,s]
    for i in range(dims[n,s]):
        for y,v in up[n,s,i].items():
            if y[0]==n+d-1 and (v&q).bit_count()%2: cols[i]|=1<<y[2]
    return cols
def E(n,s):
    hip=H(n,s,2)
    lop=H(n,s,3,3)
    return [i*(1<<dims[n+2,s+1])+j for i,j in zip(hip,lop,strict=True)]
assert E(201,13)[0]==0 and E(201,14)==[0,0,0,4096,8192,0,0]
assert E(200,16)==[256,16,32,0]
assert not any(v&1 for v in H(203,14,1)) and not any(v&16 for v in H(202,16,1))
assert dims[201,12]==2 and not any(dims[201,s] for s in range(12))
assert H(185,15,16)==[0,0,12,4,0]
assert H(186,11,16)[0]==2
assert H(201,19,2)==[0,2,2,4,2] and H(202,15,2)==[8,0,0,0,0,0,16]
assert H(188,15,16)[4:6]==[16,24]
assert not any(H(188,16,1)+H(187,18,16)+H(188,18,8))
assert H(186,17,2)[1]==128
assert H(187,19,16)==[0,2,2,2,2]
assert not any(H(202,16,2)+H(202,17,2)+H(201,22,2))
assert H(201,17,2)==[0,32,0] and H(202,18,2)==[0,0,0,0,0,1]
assert H(202,19,2)==[4,8,8,0,16]
assert H(200,20,2)==[0,0,2,0] and H(199,14,4)[5]==32
print('Independent primary checks from full21.res ok')

# Explicit reduced cobar in internal degree 18.
def rank(rows):
    pivots={}
    for v in rows:
        while v:
            leading = min(v)
            if leading in pivots: v=v^pivots[leading]
            else:
                pivots[leading]=v
                break
    return len(pivots)
def cobar(word):
    out=Counter()
    for i,w in enumerate(word):
        for (a,b),k in coproduct(w).items():
            if a and b: out[word[:i]+(a,b)+word[i+1:]]+=k
    return set(norm(out))
L1=[(a,) for a in basis[18]]
L2=[(a,b) for t in range(1,18) for a in basis[t] for b in basis[18-t]]
images=[cobar(w) for w in L1]
g=(x(1,2),x(1,16))
assert not cobar(g) and rank(images+[set([g])])==rank(images)+1==len(L2)-rank(cobar(w) for w in L2)
for v in images: assert not norm(Counter(t for w in v for t in cobar(w)))
print('Cobar Ext^(2,18) over F2 generated by [xi1^2 | xi1^16],',
      len(L1),len(L2),rank(images),len(L2)-rank(images)-1)

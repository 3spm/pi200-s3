"""Audit the i18 certificate using integer coproducts and exponent tuples.

For each output monomial, extract both left terms from its coproduct.
Use exact integer path counts to calculate the right side. Compare
with the primary data and the full secondary sum used by i18.py.
The signed reduction still needs the full i18.py run.
"""
from collections import Counter, defaultdict
from functools import cache
from itertools import product
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError('Enable assertions')
I=runpy.run_path('math/75-h/i18.py')
p=runpy.run_path('math/69-incoming/replay.py')['primary']
A=p.Algebra(35)
deg=[1,3,7,15,31]
nil=(0,)*5

@cache
def plus(a,b):return tuple(x+y for x,y in zip(a,b))

@cache
def minus(a,b):
    t=tuple(x-y for x,y in zip(a,b))
    if min(t)>=0:return t

@cache
def gen(i,shift=0):
    """Exponent vector of xi_i^(2^shift), with xi_0 = 1."""
    assert 0 <= i <= 5
    return tuple((j==i)<<shift for j in range(1,6))

def mlist(d):
    for z5 in range(d//31+1):
        for z4 in range((d-31*z5)//15+1):
            g=d-31*z5-15*z4
            for z3 in range(g//7+1):
                for z2 in range((g-7*z3)//3+1):
                    yield (g-7*z3-3*z2,z2,z3,z4,z5)

basis=[list(mlist(d)) for d in range(36)]
ix={z:k for layer in basis for k,z in enumerate(layer)}

def encode(a):return sum(i<<(6*j) for j,i in enumerate(a))
assert [[encode(z) for z in layer] for layer in basis]==A.base

# Expand the Milnor coproduct over the integers. Its first two binary
# digits give the two multiplication tables used in the signed check.
dual={nil:{(nil,nil):1}}
table=defaultdict(dict)
for layer in basis:
    for z in layer:
        if z!=nil:
            i=max(j+1 for j,n in enumerate(z) if n)
            row=Counter()
            for (left,right),c in dual[minus(z,gen(i))].items():
                for t in range(i+1):
                    row[plus(left,gen(i-t,t)),plus(right,gen(t))]+=c
            dual[z]=dict(row)
        for pair,c in dual[z].items():
            table[pair][z]=c
for (a,b),row in table.items():
    packed=encode(a),encode(b)
    assert sum((c%2)<<ix[z] for z,c in row.items())==A.mm.get(packed,0)
    assert sum(((c//2)%2)<<ix[z] for z,c in row.items())==A.two.get(packed,0)
assert set(A.mm)|set(A.two)<={(encode(a),encode(b)) for a,b in table}
print('PASS all mod-four products through 35,',len(ix),'monomials,',len(table),'product rows',flush=True)

def odd(a,b):
    return (z for z,c in table[a,b].items() if c%2)

def toggle(S,k):
    if k in S:S.remove(k)
    else:S.add(k)

def ys():
    for k,l in product(range(6),repeat=2):
        if k<l and (1<<k)+(1<<l)<=36:yield k,l

@cache
def Y(a,b):
    """Section terms in the Y summands. Keep (k,l) as a tuple."""
    result=set()
    for i in range(5):
        q=minus(b,gen(i+1))
        if q is None:continue
        for k,l in ys():
            if k<i:continue
            r=minus(a,plus(gen(k-i,i),gen(l-i,i)))
            if r is None:continue
            for z in odd(r,q):toggle(result,((k,l),z))
    return frozenset(result)

@cache
def act(a,kl):
    """Left correction for mu_0 (None) or the summand indexed by (k,l)."""
    if kl is None:
        rem=minus(a,gen(1))
        return frozenset([rem]) if rem is not None else frozenset()
    k,l=kl
    out=set()
    for i in range(6-k):
        for j in range(6-l):
            if i+k<j+l:continue
            w=minus(a,plus(gen(i,k),gen(j,l)))
            if w is not None:
                for z in odd(plus(gen(i+k),gen(j+l)),w):toggle(out,z)
    return frozenset(out)

inc=defaultdict(dict)
out=defaultdict(dict)
for m,s,j,col in I['columns'](A,p,None):
    for d,i,v in col:
        x=(m+1-d,s-1,i)
        y=(m,s,j)
        out[x][y]=inc[y][x]=frozenset(z for t,z in enumerate(basis[d]) if (v>>t)&1)

@cache
def sec(x,z):
    """Add counts of all length-two paths before dividing by two."""
    count=Counter()
    terms=set()
    for w in out[x].keys()&inc[z].keys():
        for a,b in product(inc[z][w],out[x][w]):
            count.update(table[a,b])
            terms.symmetric_difference_update(Y(a,b))
    assert all(c%2==0 for c in count.values())
    terms.update((None,z) for z,c in count.items() if (c//2)%2)
    return frozenset(terms)

@cache
def correct(x,y):
    answer=set()
    for z,aa in inc[y].items():
        if x[0]>z[0]:continue
        for a in aa:
            for kl,b in sec(x,z):
                for l in act(a,kl):
                    for c in odd(l,b):toggle(answer,c)
    return frozenset(answer)

# The test is a dual output unit. A left or right factor belonging to
# a primary column contributes its complementary index to the row.
lhs=set()
rhs=0
for h in Path('math/75-h/i18.txt').read_text().splitlines():
    n,s,i,m,t,j,k=map(int,h.split())
    x,y=(n,s,i),(m,t,j)
    test=basis[m+2-n][k]
    rhs+=int(test in correct(x,y))
    for (a,b),mult in dual[test].items():
        if not mult%2:continue
        if a != nil:
            for z,letters in inc[y].items():
                if a in letters:toggle(lhs,(x,z,ix[b]))
        if b != nil:
            for z,letters in out[x].items():
                if b in letters:toggle(lhs,(z,y,ix[a]))
print('Tuple coproduct:',len(lhs),'entries,',rhs,'ones on the right, parity',rhs%2,flush=True)
assert len(lhs) == 7289 and rhs == 377
assert (lhs,rhs%2)==I['secondary'](None)
print('PASS direct coproduct extraction, exact path counts, every secondary coordinate agrees')

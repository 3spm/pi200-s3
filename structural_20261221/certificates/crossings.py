"""Check only the six specified rows of the saved chart. No assertion of geometric realization."""
from verify import artifact, rank, BASE
from itertools import product
import json
if not __debug__:raise RuntimeError('Assertions required')
keyset=[(200,s) for s in range(35,39)]+[(199,s) for s in (39,40)]
def select(data):
    return {f'{n},{s}':v for (k,n,s),v in json.loads(data) if not k and (n,s) in keyset}
c=select(artifact('Pi200-Targets-partial-checks.zip','chart.json'))
for name in ('before','after'):
    assert json.loads((BASE/'evidence'/f'rows-{name}.json').read_text())==c
def row(n,s):
    r=c[f'{n},{s}']
    assert r['raw']==[1<<i for i in range(len(r['raw']))]
    assert [x for x,d in r['2']]==r['raw']
    return r
def exact(n,s,page):
    cols=row(n,s)[str(page)]
    assert all(set(d)<={'0'} for x,d in cols)
    return {x:d.get('0',0) for x,d in cols}
def span(basis):
    a={0}
    for x in basis:a|={i^x for i in a}
    return a
def check3(n,s):
    d2=exact(n,s,2)
    def value(z):
        y=0
        for b,v in d2.items():
            if z&b:y^=v
        return y
    d3=exact(n,s,3)
    assert span(d3)=={x for x in range(1<<len(d2)) if not value(x)}
    return d3
def possible(n,s,x):
    d=dict(row(n,s)['4'])[x]
    return {d.get('0',0)^y for y in span([v for k,v in d.items() if k!='0'])}
def inc(n,s,page):
    a,b=row(n,s)['in'+str(page)]
    assert span(a)==span(b)
    return a
I39=list(exact(200,37,2).values())
I40=list(exact(200,38,2).values())
assert span(I39)==span([108,32])==span(inc(199,39,3))
assert span(I40)==span([2,48,16])==span(inc(199,40,3))
J39=check3(200,36)
J40=check3(200,37)
assert not any(J39.values()) and span(J40.values())=={0,64}
A=check3(199,39)
assert A=={12:0,32:0,64:0,128:2}
K=exact(199,40,2)
assert 2 not in span(K.values())
assert span(I39)<=span(A)
def image(d,x):
    if x==0:return 0
    for mask in product((0,1),repeat=len(d)):
        a=b=0
        for (u,v),f in zip(d.items(),mask):
            if f:a^=u;b^=v
        if a==x:return b
    raise ValueError('not in span')
assert all(image(A,x)==0 for x in I39)
assert all(image(K,x)==0 for x in I40+[64])
assert len(A)-rank(I39)==2 and len(K)-rank(K.values())-rank(I40)==2
assert 64 not in span(I40)
for s,x in [(35,32),(36,64)]:
    assert check3(200,s)[x]==0
    assert x not in span(inc(200,s,4))
assert span(inc(199,39,4))==span(I39)
P=possible(200,35,32)
T=possible(200,36,64)
assert P=={64^x for x in span(I39)} and all(v not in span(I39) for v in P)
assert all(image(A,x)==0 for x in P)
assert T=={128^x for x in span(I40+[64])} and all(v not in span(I40+[64]) for v in T)
assert all(image(K,x)==0 for x in T)
print('Six rows identical across the two saved extracts and the partial-return chart.')
print('Conditional on these rows describing the actual pages, with indicated incoming spaces.')
print('Target 39: d2 rank 2, E3 dim 2, outgoing d3 rank 1, incoming d4 rank 1. Crossing total 3.')
print('Target 40: d2 rank 3 already outside cut, E3 dim 2, incoming d3 and d4 rank 1 each. Crossing total 2.')
print('All',len(P)*len(T),'pairs of fourth outputs checked, allowing independent parameters.')
print('log2 |Q39/Q41| = 5 on these input assumptions. No additional charge against ordinary length.')

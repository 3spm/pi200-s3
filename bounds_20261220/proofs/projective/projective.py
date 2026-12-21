"""Verify the three raw entries and the bottom-to-top bidegree for the projective construction."""
from pathlib import Path
import hashlib,sys
if not __debug__:
    raise RuntimeError("Enable assertions")
r = Path(sys.argv[1])/'bockstein_20261214'/'left'/'full21.res'
assert hashlib.sha256(r.read_bytes()).hexdigest()=='c7ce21502af83485a1acb22c830100cb482dc87b7024e66a0f31c0c75bfd33e5'
rows=[]
out=[]
src=set()
with r.open() as f:
    next(f)
    for line in f:
        n,s,i,count,*a=map(int,line.split())
        if n==198 and s==13:
            out.append([(rows[g],v)for g,v in zip(a[::2],a[1::2],strict=True)if rows[g][0]>=190])
        if n==199 and s<12:src.add(s)
        rows.append((n,s,i))
assert not src
assert out==[[((190,12,1),28)],[((190,12,1),2)],[((190,12,2),1),((191,12,1),1)]]
# A small independent multiplication in the Steenrod algebra using its dual coproduct.
def delta(m):
    v={((),()):1}
    def add(a,k,c):
        if not k:return a
        a=list(a)+(max(0,k-len(a)))*[0]
        a[k-1]+=c
        return tuple(a)
    for n,t in enumerate(m,1):
        for _ in range(t):
            w=set()
            for x,y in v:
                for j in range(n+1):
                    w.symmetric_difference_update([(add(x,n-j,1<<j),add(y,j,1))])
            v=w
    return v
basis=[(9,),(6,1),(3,2),(0,3),(2,0,1)]
def word(m,w):
    if len(w)==1:return int(m==w)
    return sum(word(b,w[1:])for a,b in delta(m)if a==w[:1])%2
mask=lambda w:sum(word(m,w)<<i for i,m in enumerate(basis))
assert mask((9,))==1 and mask((8,1))==3 and mask((6,2,1))==28
print('Only the bottom two cells contribute. The resulting mask is 2+4c when the bottom bit 2 is set.')

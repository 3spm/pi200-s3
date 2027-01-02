"""Evaluate the difference of nulls on the cone of a Hopf map."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Use assertions")
sys.path.insert(0,str(Path.cwd()/'data/resolutions/secondary'))
from milnor import Algebra,add,bits

def check(h):
    n=h+1
    A=Algebra(n)
    # Indices in the packed Milnor basis. Exclude the two factors
    # whose action would violate the zero or loop condition.
    pairs=[(x,y) for d in range(1,n) for x in A.base[d]
           for y in A.base[n-d] if x!=h and y!=h]
    ix={p:1<<i for i,p in enumerate(pairs)}

    def equation(b,c,a):
        v=A.deg[c]+A.deg[a]
        i=add(ix[b,y] for y in A.vec(A.mul(c,a),v))
        i^=add(ix[x,a] for x in A.vec(A.mul(b,c),n-A.deg[a]))
        # Lifted product minus the binary lift of the product.
        out=[(-1,m) for m in A.vec(A.two.get((c,a),0),v)]
        for u,m in A.ycomponent(c,a):
            out.extend((u,y) for y in A.vec(m,v-A.corr_deg(u)))
        return i,A.obstruction(b,out)&1

    def insert(rows,x):
        while x and x.bit_length() in rows:
            x^=rows[x.bit_length()]
        if x:rows[x.bit_length()]=x

    # A functional specified by ordered pairs of degree and
    # zero-based Milnor index, left factor first.
    terms={2:[],4:[(3,0,2,0),(3,1,2,0)],
           8:[(4,0,5,0),(4,0,5,1),(5,0,4,0),
              (6,2,3,0),(6,2,3,1),(7,3,2,0)]}[h]
    scalar=add(ix[A.base[d][i],A.base[e][j]] for d,i,e,j in terms)
    piv={}
    for u in range(1,n-1):
        for v in range(1,n-u):
            for b in A.base[u]:
                for c in A.base[v]:
                    for a in A.base[n-u-v]:
                        x,t=equation(b,c,a)
                        assert not add(A.mul(*pairs[i]) for i in bits(x))
                        assert (x&scalar).bit_count()%2==t
                        insert(piv,x)
    mul={}
    for p in pairs:insert(mul,A.mul(*p))
    sig=len(pairs),len(piv),len(mul)
    assert sig=={2:(0,0,0),4:(6,5,1),8:(34,30,4)}[h]
    assert len(pairs)==len(mul)+len(piv)
    print('PASS',h,'pairs, relation rank, multiplication rank',sig)
    return terms

if __name__=='__main__':
    for h in [2,4,8]:check(h)

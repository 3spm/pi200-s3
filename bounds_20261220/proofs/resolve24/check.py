"""Raw first-page calculation for the joint detector, entirely over F2."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('Use assertions')
sys.path.insert(0,str(here.parent))
from chartcalc import raw,d2,D,B,app,xor,rank,parity,span,Q,primary,u
from right29 import bits
dim=primary()[1]
def units(n,s):return [1<<j for j in range(dim.get((n,s),0))]
def image(ops,n,s,x):
    # The sources and outputs use the same suspension index n and n-1, respectively.
    y={}
    for (a,b),c in ops.items():
        t=app(Q(n+a,s,b-a,c),x.get(a,0))
        if t:y[b]=y.get(b,0)^t
    return {b:t for b,t in y.items()if t}
def rp(a,b):
    # Coefficient in (1+xi1+xi2+...)^(a+1) in this degree.
    x=a+1;d=b-a
    basis={1:[(1,0,0)],2:[(2,0,0)],3:[(3,0,0),(0,1,0)],
           4:[(4,0,0),(1,1,0)],5:[(5,0,0),(2,1,0)],
           6:[(6,0,0),(3,1,0),(0,2,0)],7:[(7,0,0),(4,1,0),(1,2,0),(0,0,1)]}
    def odd(i,j,k):return not (i&j or j&k or i&k or (i|j|k)&~x)
    return sum(1<<i for i,w in enumerate(basis[d])if odd(*w))
def table(L):
    return {(a,b):rp(a,b) for a in L for b in L if a<b and rp(a,b)}
def H(x):return parity(4,x.get(7,0))
def test():
    P=table(range(8));T=table(range(3,8));C=table([4,5,7])
    assert P=={(0,1):1,(0,3):2,(0,7):8,(1,3):1,(1,7):4,(2,3):1,(2,4):1,
            (2,5):3,(2,7):2,(3,7):1,(4,5):1,(4,7):2,(5,7):1,(6,7):1},P
    assert C=={(4,5):1,(4,7):2,(5,7):1}
    assert not image(P,198,14,{0:21,1:1,2:65,4:2,6:2})
    assert not image({(0,2):1},198,14,{0:20})
    print('PASS both primary lifts')
    # In the cofiber, the surviving class of degree zero is the sum of the two degree-zero classes.
    # Its extra Sq2 into the eta cone is recorded by the first summand of h.
    R=[0,1,3,4,5,6,7];V=table(R)
    h0=h2=0
    for a in R:
        for x in units(197+a,17):
            v=H(image(V,197,17,{a:x}))
            if a==0:v^=parity(8,app(Q(197,17,2),x))
            assert not v,(a,x)
    for m in [0,2]:
        h=sum(H(image(P,197,17,{m:x}))*x for x in units(197+m,17))
        assert h=={0:128,2:3}[m],h
        assert all(not parity(h,v)for x in units(198+m,15)for v in d2(198+m,15,x).values())
    print('PASS the functional kills primary boundaries and the secondary indeterminacy')
    assert d2(198,14,1)==d2(200,14,65)=={}
    assert d2(199,14,(21<<dim[199,14])|1,1)=={}
    y=d2(200,14,20<<dim[200,14],2)
    assert y=={0:64,215:144},y
    for a in y.values():
        assert a<1<<dim[199,16] and not d2(199,16,a)
    print('PASS the Moore restriction and eta contribution')
    # Spanning and annihilation on T = desuspended RP8 / RP3.
    def encode(v):return sum(t<<(12*a)for a,t in v.items())
    def cols(n,s):
        return [encode(image(T,n,s,{a:x})) for a in range(3,8)for x in units(n+a,s)]
    Z=cols(197,16);B0=cols(198,15)
    K=[{a:x}for a,X in [(3,[2,4,8]),(4,[4,16]),(5,[1,2,4,8]),(6,[1,2,4,8,16])]for x in X]
    assert all(dim.get((197+a,16),0)<=12 and dim.get((196+a,17),0)<=12 for a in range(3,8))
    assert all(not image(T,197,16,v)for v in K)
    assert len(K)+rank(B0)==rank(B0+list(map(encode,K)))==len(Z)-rank(Z)
    for a,k,X in [(3,4,[2,4,8]),(6,1,[1,2,4,8,16])]:
        for x in X:
            c=x<<dim[204,16]
            assert c in raw(204,16,k) and not d2(204,16,c,k)
    print('PASS tail dimension',len(K),'with three nu, five Moore and six three-cell inputs')
    x=D(198,14,1);y=D(200,14,65)
    assert {t for t,v in x.items() if parity(v,128)}=={2099}
    assert {t for t,v in y.items() if parity(v,3)}=={2315}
    assert all(not parity(128,v)for v in B(198,14))
    assert all(not parity(3,v)for v in B(200,14))
    print('PASS joint differential reads p2099 + p2315')
if __name__=='__main__':test()

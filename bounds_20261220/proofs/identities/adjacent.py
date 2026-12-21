"""Check the filtration-12 loss in the 201-stem and the adjacent-rank calculation."""
import contextlib, hashlib, io, sys
from collections import defaultdict
from pathlib import Path
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
here=Path(__file__).resolve().parent
base=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else next(d/'source' for d in here.parents if (d/'source/bockstein_20261214/left/r16.txt').exists())
sys.path.insert(0,str(base/'batch_20261215/transfer'))
from plane16check import R,m,setup,fixed,compose
sys.path.insert(0,str(base.parent/"proofs"))
from delta_milnor import Algebra

def primary():
    data=(here/'f36.res').read_bytes()
    assert hashlib.sha256(data).hexdigest()=='5a430e16c90ccf07c1305ecb8782808c59919694dc0ee64d77dd5e16cdab9e2a'
    lines=data.splitlines()
    assert list(map(int,lines[0].split()))==[0,14,3,204,1630]
    groups=defaultdict(list)
    coeff={}
    gens=[]
    for line in lines[1:]:
        n,s,i,k,*edges=map(int,line.split())
        assert len(edges)==2*k and i==len(groups[n,s])
        t=n,s,i
        coeff[t]={gens[j]:v for j,v in zip(edges[::2],edges[1::2],strict=True)}
        assert len(coeff[t])==k
        assert all(0<=n-a<36 and b+1==s for a,b,c in coeff[t])
        gens.append(t)
        groups[n,s].append(t)
    assert len(gens)==1630
    def op(n,s,k):
        return [sum((coeff[t].get(z,0)&1)<<t[2] for t in groups[n+k-1,s+1]) for z in groups[n,s]]
    for n,lo in [(131,9),(133,11),(135,10),(136,10),(198,12),(199,12),(200,11),(201,12),(202,12)]:
        assert all(not groups[n,s] for s in range(lo)) and groups[n,lo]
    assert len(groups[131,9])==1
    assert len(groups[136,10])==2
    assert all((131,9,0) not in coeff[t] for t in groups[136,10])
    nu=op(136,11,4)
    h5=op(139,12,32)
    h5b=op(170,13,32)
    assert nu==[4,0,0,0] and h5==[16,16,0,0] and h5b==[0]*5
    assert compose(h5b,compose(h5,nu))==[0]*4
    assert op(200,13,2)==[0,64,0,0,0,64]
    assert op(201,12,1)==[0,0] and op(201,13,1)==[0]*6
    # The two scalar tests of dJ=Jd use operation degrees through 12.
    B=Algebra(12)
    q=200,13,0
    def one(n,h):
        z=n,11,0
        k=200-n
        result=set()
        for degree in range(k):
            for v in groups[199-degree,12]:
                if z not in coeff[v]:continue
                for j in range(len(B.base[degree])):
                    if B.mulvec(1<<j,coeff[v][z],degree,k-degree)>>h&1:
                        result.symmetric_difference_update([(q,v,j)])
        for v,mask in coeff[q].items():
            degree=201-v[0]
            if degree>k:continue
            for j in range(len(B.base[k-degree])):
                if B.mulvec(mask,1<<j,degree,k-degree)>>h&1:
                    result.symmetric_difference_update([(v,z,j)])
        return result
    for i,tests in enumerate([[(188,h)for h in (0,2,3,5)],[(191,1),(191,2),(190,1),(189,2)]]):
        total=set()
        for n,h in tests:total.symmetric_difference_update(one(n,h))
        assert total=={(q,(199,12,i),0)}
    print('PASS the bit-1 row of J from Y12 to X13 vanishes.')
    print('PASS the two degree-six entries and the h2 h5^2 action vanish.')
    print('PASS the only possible eta image of X13 is in the span of 64.')

def check(t):
    P=t.P
    first=R(m).mat(201,12)
    assert len(first)==2 and all(len(c)==2 and c[0]==c[1] for c in first)
    assert first[1]==[0,0]
    assert fixed(t.m[0,202,12])==[0,0,64]
    print('PASS R at Z12 has image in the span of 3 and kills 2. The column 64 in Z14 is paid.')
    assert fixed(R(m).mat(201,13))==[16,16,4,0,0,0]
    assert fixed(R(m).mat(200,13))==[13,4,0,0,0,16]
    assert P.dim[185,11]==0
    assert P.raw(1,187,11)[0]==[1,2,4,8]
    op=1,0,14,1,((1,0,1),)
    assert P.map(op,187,11)[2]==2
    assert fixed(t.m[1,187,11])[2]==0
    assert P.Q(186,11,16)==[2,0]
    assert P.Q(185,12,16)==[24,38,20,4,0]
    assert compose(P.Q(193,12,8),P.Q(186,11,8))==[4,0]
    assert P.Q(198,12,2)==[16]
    assert P.Q(199,12,2)==[32,0]
    print('PASS the bit-1 functional at X13 kills the hidden R ambiguity.')
if __name__=='__main__':
    primary()
    with contextlib.redirect_stdout(io.StringIO()):
        t=setup()
    check(t)

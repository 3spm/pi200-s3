"""Independent products for maps between two Moore spaces.
The inputs are bands of the ordinary three-sphere resolution in admissible words.
"""
from pathlib import Path
from collections import Counter,defaultdict
from functools import cache
import gzip,sys,json
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from right29 import Stable,Solver,words,combine,bits,xor,normal
if not __debug__: raise ValueError('Use assertions')

@cache
def window():
    z=json.loads(gzip.decompress((here/'window.gz').read_bytes()))
    assert len(z['files'])==12
    dim=Counter()
    for s,n,d in z['dims']:
        assert 17<=s<=28 and 156<=n<=203 and d>0 and not dim[n,s]
        dim[n,s]=d
    D=defaultdict(list)
    for s,n,i,m,j,a in z['rows']:
        d=n+1-m
        assert 1<=d and 18<=s<=28 and 0<=i<dim[n,s] and 0<=j<dim[m,s-1]
        a=int(a,16)
        assert a>0 and a.bit_length()<=len(words(d))
        D[n,s,i].append((m,j,a))
    return dim,D

class Moore(Stable):
    """H*M is a cyclic left A-module. Its generator and Sq^1 generate degrees 0,1.
    The only alteration of the free resolution algorithm is the kernel in degree 1.
    """
    def step(self,s,t):
        if (s,t)==(1,1):
            assert not self.F[1]
            self.B[1,1]=[0];self.lifts[1,1]=Solver()
            return
        super().step(s,t)

def right(S):
    # Endomorphisms of M shifted by 33. The two cells in the source give
    # internal degrees 37 and 38 for a cochain on F_4(M).
    assert len(S.G[4,37])==2 and not S.G[4,38]
    assert all(not any((i,(1,)) in S.delta[5][a]for a in S.G[5,38])for i in S.G[4,37])
    return S.G[4,37]

def product(S,n,s,x,w=34,j=4,l=1):
    # n is the top of the left Moore source. The suspended right source has top n-1+w.
    dim,D=window();bottom=n-1
    iB,iT=x>>dim[n,s],x&((1<<dim[n,s])-1)
    assert iB<1<<dim[bottom,s]
    prev={(bottom,i):((0,()),)for i in bits(iB)}
    prev.update({(n,i):((0,(1,)),)for i in bits(iT)})
    for k in range(1,j+1):
        curr={}
        for m in range(bottom,n+w):
            t=m-bottom+k
            for q in range(dim[m,s+k]):
                rhs=0
                for r,i,a in D[m,s+k,q]:
                    h=prev.get((r,i),())
                    if h:
                        for z in bits(a):rhs^=S.apply(k-1,t,h,words(m+1-r)[z])
                if rhs:
                    lift=S.lifts[k,t].lift(rhs)
                    assert combine(S.cols(k,t),lift)==rhs
                    curr[m,q]=S.terms(k,t,lift)
        prev=curr
    def read(m,g,w):return sum(1<<i for i in range(dim[m,s+4])if (g,w)in prev.get((m,i),()))
    return [(read(bottom+w-l,g,())<<dim[bottom+w,s+j])|read(bottom+w,g,(l,))for g in (right(S) if l==1 else S.G[j,w+j-l])]

def calculate(A,B):
    S=Moore(5,38)
    print('Moore generators',list(map(len,(S.G[4,37],S.G[4,38]))))
    return [[product(S,n,s,x)for x in L]for n,s,L in [(170,20,A),(169,23,B)]]
if __name__=='__main__':
    print(calculate([66],[1,2,4,8,16,64,128]))

def sigma(A,B):
    S=Moore(4,31)
    assert len(S.G[3,23])==1 and not S.G[3,31]
    g=S.G[3,23][0]
    assert not any((g,(8,))in S.delta[4][a]for a in S.G[4,31])
    return [[product(S,n,s,x,28,3,8)[0]for x in L]for n,s,L in [(174,20,A),(173,23,B)]]

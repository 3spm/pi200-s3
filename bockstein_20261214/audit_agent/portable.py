"""Replay the source-coefficient scalar equations from the companion JSON.
No third-party packages or archive needed. Run python3 -B portable.py.
Use --rebuild only in the calculation workspace to re-extract original data.
All results inherit the filtered-operation and chart hypotheses. The final
links with R use its filtered lambda_1 H_3 realization.
"""
from pathlib import Path
import json,sys
here=Path(__file__).resolve().parent
path=here/'portable.json'

def bits(x):
    while x:
        yield (x&-x).bit_length()-1
        x&=x-1
def dot(x,y):return (x&y).bit_count()&1
def apply(C,x):
    y=0
    for i in bits(x):y^=C[i]
    return y
def pull(C,test):return sum(dot(y,test)<<i for i,y in enumerate(C))
def span(C,x):return any(apply(C,i)==x for i in range(1<<len(C)))

class Table:
    def __init__(self,raw):self.raw=raw
    def get(self,*key):return self.raw[','.join(map(str,key))]
    def op(self,name,n,s):return self.get('op',name,n,s)
    def cycle(self,k,n,s,x):
        cols=self.get('d2',k,n,s,x)
        assert len(cols)==x.bit_count() and not apply(cols,(1<<len(cols))-1)
    def boundary(self,k,n,s,x):
        if x:assert span(self.get('B2',k,n,s),x)
    def test(self,k,n,s,h):
        assert not any(dot(x,h) for x in self.get('B2',k,n,s))
    def chart(self,n,s,x,h):
        self.cycle(0,n,s,x)
        self.test(0,n-1,s+3,h)
        r=self.get('chart',n,s)
        tests=r['tests'];cycles=r['cycles']
        y=next(i for i in range(1<<len(tests)) if apply(tests,i)==h)
        z=next(i for i in range(1<<len(cycles)) if apply(cycles,i)==x)
        v=0
        for i in bits(z):
            for j in bits(y):
                for e in r['matrix'][i][j]:v^=1<<e
        return v

def verify(A):
    def check_pair(k,n,s,x,u,h):
        # Extension followed by a coordinate test agrees with the
        # compared top inclusion modulo actual second boundaries.
        w=2 if k==1 else 5
        ext='ex2C1' if k==1 else 'ex4C2'
        j='j'+str(k)
        e=apply(A.op(ext,n,s),x)
        a=apply(A.op(j,n+w,s+1),u)
        A.boundary(k,n+w,s+1,e^a)
        A.test(k,n+w-1,s+4,h)
        l=A.chart(n,s,x,pull(A.op(ext,n-1,s+3),h))
        r=A.chart(n+w,s+1,u,pull(A.op(j,n+w-1,s+4),h))
        return l^r
    p=lambda i:1<<i
    # The two eta extensions over the Moore space give the common
    # intermediate chart expression p541+p542 twice.
    assert check_pair(1,169,18,8,16,12)==p(456)^p(541)^p(542)
    assert check_pair(1,171,19,16,16,164)==p(541)^p(542)^p(583)
    # A Moore-source cycle y has y eta = 0 and y sigma = j(32)+ex(2).
    y=9
    A.cycle(1,170,18,y)
    assert apply(A.op('p1',170,18),y)==8
    assert apply(A.op('h2C1',170,18),y)==0
    assert apply(A.op('h8C1',170,18),y)==(apply(A.op('j1',177,19),32)^apply(A.op('ex2C1',175,18),2))
    A.cycle(0,175,18,2)
    A.test(1,176,22,16);A.test(1,170,22,8)
    assert pull(A.op('j1',176,22),16)==16 and pull(A.op('ex2C1',174,21),16)==0
    assert pull(A.op('h8C1',169,21),16)^pull(A.op('h2C1',169,21),8)==pull(A.op('p1',169,21),8)
    assert A.chart(169,18,8,8)==p(456)
    assert A.chart(177,19,32,16)==p(820)
    print('Moore source gives p583 = p456 = p820.')
    # The maps are the adjacent-gap 8,4,2 and 2,4,8 Hopf cofiber
    # operations. Their primary masks are explained in credit2458.py.
    x=256
    A.cycle(8,185,19,x)
    assert apply(A.op('p8',185,19),x)==32
    a='Csigma_to_Ceta';b='Ceta_to_Csigma'
    u=apply(A.op(a,185,19),x)
    assert u==244 and apply(A.op(b,190,20),u)==apply(A.op('j8',201,21),1)==1
    A.test(8,200,24,4)
    assert pull(A.op('j8',200,24),4)==4
    assert pull(A.op(a,184,22),pull(A.op(b,189,23),4))==pull(A.op('p8',184,22),16)==64
    assert A.chart(201,21,1,4)==p(2458)
    print('Sigma and eta cofiber composite gives p820 = p2458.')
    # Other chart bridges in the linked-loss ledger.
    assert check_pair(2,175,18,1,1,1)==p(687)^p(923)
    assert check_pair(2,190,21,1,1,4)==p(1661)^p(687)
    A.cycle(2,198,22,8)
    assert apply(A.op('p2',198,22),8)==2
    assert apply(A.op('co4C2',198,22),8)==1
    assert pull(A.op('p2',197,25),1)==pull(A.op('co4C2',197,25),1)
    assert A.chart(196,22,2,1)==p(2017) and A.chart(201,23,1,1)==p(950)
    print('Eta cofiber gives p1661 = p687 = p923 and p2017 = p950.')
    # Only this part uses R. No choice of a third-page differential.
    x=64
    A.cycle(4,176,19,x)
    assert apply(A.op('p4',176,19),x)==2
    A.boundary(4,175,19,apply(A.op('R',176,19),x)^apply(A.op('j4',175,19),1))
    A.boundary(4,183,20,apply(A.op('h8C4',176,19),x))
    assert not any(A.get('B2',4,182,23))
    A.test(4,174,22,8)
    assert pull(A.op('j4',174,22),8)==8
    assert A.chart(175,19,1,8)==p(694)
    assert A.chart(172,19,2,2)==0 and A.chart(172,19,2,4)==p(583)
    D=A.get('D2',4,175,22)
    R=A.op('R',175,22);sig=A.op('h8C4',175,22);restrict=A.op('p4',175,22)
    assert len(D)==len(R)==len(sig)==len(restrict)==8
    values=set()
    for v in range(256):
        if apply(D,v) or apply(sig,v) or apply(restrict,v)&2:continue
        values.add((dot(apply(restrict,v),4),dot(apply(R,v),8)))
    assert values=={(0,0),(1,1)}
    assert check_pair(2,195,23,4,1,16)==p(694)^p(2364)
    print('With the R action the nu and eta cofibers give p583 = p694 = p2364.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Use Python without -O')
    if '--rebuild' in sys.argv:
        from extract_scalars import Extractor
        A=Extractor()
        verify(A)
        path.write_text(json.dumps(A.raw,sort_keys=True,indent=1)+'\n')
    else:verify(Table(json.loads(path.read_text())))

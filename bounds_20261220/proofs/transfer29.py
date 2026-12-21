"""An independent two-step transfer, the terminal obstruction and rank bookkeeping."""
from chartcalc import *
import right29 as calc
from collections import defaultdict
from d3flags import chart_value
from family import chart_rows
sys.path.insert(0,str(Path(__file__).resolve().parent/'degrees'))
import linmod as L
sys.path.insert(0,str(src/'work/secondary'))
from milnor import Algebra
if not __debug__:raise RuntimeError("Enable checks.")

def compare():
 # Check all overlaps of the admissible rows with the Milnor resolution.
 dim,rows,files=calc.load()
 C,full=primary()
 limit=21
 assert all(dim[n,s]==full.get((n,s),0)for s in range(22,30)for n in range(162,202))
 A=Algebra(limit)
 @cache
 def expand(w):
    if not w:return 1
    a=w[0];tail=w[1:]
    return xor(A.mm[a,A.base[sum(tail)][j]]for j in u.bits(expand(tail)))
 for d0 in range(limit+1):
    mats=[expand(w)for w in calc.words(d0)]
    assert rank(mats)==len(mats)==len(A.base[d0])
 old={k:v for k,v in C.items()if v and 22<=k[1]<29 and 162<=k[0]and k[0]+k[2]-1<=201 and k[2]<=limit}
 new=defaultdict(int);nchecked=0
 for (s,n,i),lst in rows.items():
    for m,q,a in lst:
        g=n+1-m
        if g>limit:continue
        nchecked+=1
        mm=xor(expand(calc.words(g)[j])for j in u.bits(a))
        for l in u.bits(mm):new[m,s-1,g,q,l]^=1<<i
 if old!=new:
    raise ValueError(('Milnor mismatch',len(old),len(new),next(((k,v,old.get(k)) for k,v in new.items()if old.get(k)!=v),None)))
 print('PASS dimensions and',nchecked,'overlapping nonzero blocks, all weights through',limit)
 assert nchecked==21782
 return nchecked

def stable():
 # D M = Sigma^-1 M. Whole source bidegrees survive so no right basis identification is needed.
 for w,j,N in [(15,3,1),(33,4,2)]:
    G=L.ss('C2',w,st='s='+str(j))
    assert sorted(G)==[(j,str(i),None,9000)for i in range(N)]
    assert all(s>j-2 or (d is None and level==9000)for s,b,d,level in L.ss('C2',w+1))
    for i in range(N):L.survives('C2',w,j,str(i))
 print('PASS entire Moore entries at (15,3) and (33,4) survive')
def primitive():
 # For the cochain supported on the bottom cell and the possible top adjustment.
 prod=calc.products()
 expected={(163,22,15,3):[1,2],(162,25,15,3):[0,8,1,2,4,0],
           (168,22,33,4):[0,16,32,0,0,0,0],(167,25,33,4):[0,256,0]}
 for (n,s,w,j),lst in expected.items():
    assert prod[n,s,w,j]==[(a,0)for a in lst]
    assert raw(n,s)==[1<<i for i in range(len(lst))]
    for a in lst:
        assert app(raw(n+w,s+j,1),P.project(1,n+w,s+j,a))==a
 print('PASS independent right products')
 return expected
def ordinary(n,s,x):
 e=chart_rows()[f'{n},{s}']
 assert e['target_B2_is_exact']
 assert x in e['source_cycles']
 zs=[app(raw(n,s),v)for v in t.spaces(0,n,s)[0][0]]
 assert x in span(zs)
 hs=e['quotient_tests'];B=e['target_B2_upper']
 assert rank(hs)+rank(B)==len(raw(n-1,s+3))
 assert not any(parity(b,h)for h in hs for b in B)
 assert all(h>0 and h&(h-1)==0 for h in hs)
 return {h:list(u.bits(t.tx.reduce(chart_value(e,x,h))))for h in hs},B
def top(n,s,x):
 return app(raw(n,s,1),P.project(1,n,s,x))
def chain(prod):
 # R on the two pure tops. A coefficient at M(179,22) is eliminated by this square.
 assert r(179,22)==[0,12,0,0,0]and r(178,25)==[2,1]
 for n,s,x in [(179,22,2),(178,22,12),(178,25,1),(177,25,2)]:
    assert top(n,s,x)==x and not d2(n,s,x,1)
 assert not B(179,22,1)and not B(178,22,1)
 f=D(179,22,2,1)
 assert len(f)==1 and list(f.values())==[1]
 assert not B(177,25,1)
 assert D(178,22,12,1)=={0:2}
 # Hence f is 1, so the next d3 on the pure top 1 vanishes by the third square.
 assert B(178,25,1)==[4,8]
 assert all(not parity(b,2)for b in B(178,25,1))
 assert not d2(163,22,1)
 assert ordinary(163,22,1)==({1:[246],2:[],4:[],8:[0,246],32:[286]},[16])
 a=prod[163,22,15,3];b=prod[162,25,15,3]
 assert app(a,1)==1
 assert [app(b,v)for v in [1,8,32,16]]==[0,2,0,4]
 # The test 2 thus forces 1+p246=0.
 assert not d2(168,22,2)
 assert ordinary(168,22,2)==({1:[],2:[246],4:[246]},[])
 a=prod[168,22,33,4];b=prod[167,25,33,4]
 assert app(a,2)==16 and app(b,6)==256
 assert not d2(201,26,16,1)
 assert B(201,26,1)==[8,272]
 assert 256 not in span(B(201,26,1))and (256^16)in B(201,26,1)
 assert D(201,26,16,1)=={1938:16}==D(201,26,2)
 assert not d2(201,26,2)and B(201,26)==[8]
 assert 16 not in span(B(201,26))
 print('PASS R square, both transfer tests and ordinary incoming at 29')
def terminal():
 assert D(200,24,1)=={0:16}and D(200,24,4)=={2368:16}
 assert not B(200,24)
 for x in (1,4):
    assert not d2(200,24,x)
 assert not any(eta(200,24))and not any(eta(200,25))
 assert not hidden(200,24,2,1)and hidden(200,24,2,4)=={0:2}
 for bit in range(2):
    x=4^bit
    assert (16*bit)^(16*(x&1))==0
    assert hidden(200,24,2,x)=={0:2}
 assert B(201,26)==[8]and D(201,26,2)=={1938:16}
 # Rank accounting at 24 and 29.
 assert len(raw(200,24))==6 and d(200,24)==[0,16,0,0,0,0] and d(201,22)==[57,0,0,0,0]
 assert equal3(201,21)=={1:{0:12}} and B(201,21)==[57]
 assert equal3(200,24)=={1:{0:16},4:{2368:16},8:{2368:16},16:{0:16,2368:16}}
 assert len(raw(200,29))==5 and d(200,29)==[8,0,0,0,0] and d(201,27)==[8,0,0,0]
 assert equal3(200,29)=={2:{0:1}}and equal3(201,26)=={2:{1938:16}}
 assert 1 not in span(B(200,29))
 for bit in (0,1):
    x=4^bit
    assert x not in span([57,12])
    live=set(span(kernel2(200,24)))
    live={y for y in live if not xor(v for i,v in D(200,24,y).items()if i==0 or i==2368 and bit)}
    assert live==span([57,12,x,32])
    assert 32 not in span([57,12,x])
 assert not hidden(200,24,2,32)
 assert span(kernel2(200,29))==span([2,4,8,16])
 assert 4 not in span([8,16])
 print('PASS forced fourth differential at 24 and independent third differential into 29')
if __name__=='__main__':
 compare();stable();chain(primitive());terminal()

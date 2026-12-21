"""Verify the simultaneous James–Hopf rank arithmetic and numerical diagonal inputs."""
from itertools import product
import sys
from pathlib import Path

# Source and target filtration supports of the fourth sphere layers.
# Work with full rows only. The s=5 row of rN210 lacks the incoming
# resolution term and is replaced by the independent relative-bar data.
root=Path(__file__).parent/'stage_data'
def support(m,n):
    rows={s:0 for s in range(8)}
    name= 'rN210.txt' if n==3 else 'rS5.txt'
    for line in (root/name).read_text().splitlines():
        s,t,stem,dim,w,h=map(int,line.split())
        assert stem==t-s-5
        if stem==m and s<5:rows[s]=h
    if n==3:
        checked=set()
        for name in ('pG.txt','pGhigh.txt'):
            for line in (root/name).read_text().splitlines():
                s,t,_,x,o,i,h=map(int,line.split())
                assert h==x-o-i>=0
                if t==m+5+s:
                    if s<5 or s in checked:assert rows[s]==h
                    rows[s]=h
                    checked.add(s)
        assert checked.issuperset([5,6,7]) and m+5+8<179+16*3
    else:
        assert n==5 and m+5+5<212
    return {s:r for s,r in rows.items() if r}
assert support(200,3)=={4:3}
assert support(199,3)=={0:1,3:1,5:1}
assert support(198,5)=={3:2}
assert support(197,5)=={4:1}
assert support(199,5)=={2:1,4:1}
assert support(200,5)=={3:3}
assert support(201,5).get(0,0)==support(201,5).get(1,0)==0
assert min(support(197,5))+2>max(support(199,3))
assert min(support(198,5))+2==max(support(199,3))>max(support(200,3))
print('PASS Moore-source filtration test')
print('PASS sphere 5, degree 200, source F3 rank two')
print('PASS sphere 3, degree 200, target F4 rank three')
assert min(support(198,5))+2>max(support(200,3))
def rank(xs):
    p={}
    for x in xs:
        while x:
            q=x.bit_length()
            if q not in p:p[q]=x;break
            x^=p[q]
    return len(p)
checks=0
for z in range(5):
    for t in range(z+1):
        for f in range(1<<z):
            sub=[x for x in range(1<<z) if not (f & x).bit_count()%2]
            c=z-rank(sub)
            image=[x&((1<<t)-1) for x in sub]
            b=rank(image)
            rho=t-b
            q=z-t
            ds=rank([x for x,y in zip(sub,image) if not y])
            assert 0<=rho<=c and ds==q-c+rho
            for e,tau,da,A in product(range(2),range(2),range(2),range(8)):
                delta=tau+da+c
                if delta>1 or A<da:continue
                k=e+A-da
                if k<b:continue
                G=k+ds
                a=G-b
                L=k+rank(sub)
                assert L==a+2*b==e+A+z+tau-delta
                assert b>=t-1+tau
                assert G>=A+q-1+tau
                assert a>=A+q-t-1+tau
                checks+=1
assert checks
print('PASS',checks,'simultaneous rank configurations')

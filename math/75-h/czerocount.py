"""Apply xi = 0 to all compatible planes, then check a separate late-layer count."""
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path.cwd()/'math/75-h'))
from i18count import project as previous, pairs, factored
from w import current_witnesses

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

def rows():
    for r,planes in previous():
        if any(c==0 for c,m in planes):
            yield r

def check():
    old=[r for r,t in previous()]
    now=list(rows())
    assert len(old)==48 and len(pairs(old))==16
    assert now==list(current_witnesses())==[r for r in old if r[5]==0]
    assert set(now)=={r for r in factored() if r[5]==0}
    assert len(set(now))==len(now)==36
    P=pairs(now)
    assert len(P)==13 and pairs(old)-P=={(26,2),(27,1),(28,0)}
    quad={(a,b,h,s)for (a,b),_,h,s,*_ in now}
    triples={(a,b,h)for a,b,h,s in quad}
    assert len(quad)==21 and len(triples)==16
    assert quad=={(g-b,b,h,s)for s in (0,1) for h in range(s,s+3)
                  for b in range(4-h) for g in range(29+h,30+h+s)}
    assert triples=={(g-b,b,h)for h in range(4) for b in range(4-h)
                     for g in range(29+h,30+h+(h>0))}
    assert P=={(a,b) for b in range(4) for a in range(29-b,34-2*b-(b==3))}
    def conditional(f,N=2):
        return [len(pairs(r for r in now if f(r)==j))for j in range(N)]
    m=lambda r:31-sum(r[0])+r[2]-r[3]
    for r in now:
        (a,b),t,h,s,x,y,state,*rest=r
        assert a+b==30+h-x and 1-s<=x<=1 and y==0
        assert m(r)==1+x-s and (m(r)==2)==(s==0)
        assert t[:3]==(1,1+s,h-s) and t[3]==2+h
        assert b+h<=3 and 26+2*h<=a
    assert conditional(lambda r:r[2],4)==[4,6,4,2]
    assert conditional(lambda r:r[2]>0)==[4,9]
    assert conditional(lambda r:r[3])==[9,9]
    assert conditional(lambda r:r[4])==[6,10]
    assert conditional(m,4)==[6,6,9,0]
    assert conditional(lambda r:r[0][1]>0)==[5,8]
    assert conditional(lambda r:r[0][0]%2)==[6,7]
    assert conditional(lambda r:r[2]>r[3])==[10,8]
    assert conditional(lambda r:r[6][4]=='S')==[12,8]
    assert conditional(lambda r:r[6][2]=='I' or r[6][4]=='I')[1]==8
    d=lambda r:33-sum(r[0])
    rp=lambda r:2-r[2]+r[3]
    assert all(d(r)==3-r[2]+r[4] and d(r)-rp(r)==m(r)
               and 3-(d(r)+rp(r))//2==r[2] for r in now)
    rank_table=[[len(pairs(r for r in now if (rp(r),d(r))==(j,k)))
                 for k in range(5)] for j in range(3)]
    assert rank_table==[[1,1,2,0,0],[0,2,2,3,0],[0,0,3,3,4]]
    print("Pair counts, rows r' and columns d",rank_table)
    for x,y,w,p in [(0,0,36,13),(1,0,9,6),(0,1,12,8),(1,1,3,3)]:
        case=[r for r in now if (not x or r[6][2]=='I') and (not y or r[6][4]=='I')]
        assert (len(case),len(pairs(case)))==(w,p)
    print('PASS 36 rows, 21 quadruples, 16 triples, 13 pairs')
    print('Removed',sorted(pairs(old)-P))
    for j in range(4):
        print('h',j,sorted(pairs(r for r in now if r[2]==j)))
    for x in range(2):
        case=[r for r in now if r[4]==x]
        print('A30',x,len(case),'rows',len(pairs(case)),'pairs',sorted(pairs(case)))
    print('PASS rank and product projections')
if __name__=='__main__':check()

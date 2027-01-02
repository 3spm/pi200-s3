"""Project the incoming image at 18 before eliminating any witness coordinates."""
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0, str(Path.cwd()/'math/75-h'))
from w import possibilities
from xicount import project as xi

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

def incoming(row):
    return row[6][0]=='I'

def project():
    for r,z in xi():
        if incoming(r):
            yield r,z

def pairs(rows):
    return {r[0] for r in rows}

def factored():
    """All candidate signatures from the three late letters alone."""
    at30 = [('I',1), ('C',1), ('S',0), ('S',1)]
    at34 = [('I',0), ('I',1), ('C',0), ('S',0)]
    for (l30,x), l32, (l34,y) in product(at30, 'ICS', at34):
        suffix = l30 + l32 + l34
        b, h, s = suffix.count('C'), suffix.count('S'), int(l30 == 'S')
        a = 30 + h - x - y - b
        t = (1, 1-y+s, h-s)
        yield (a,b), (*t,sum(t)), h, s, x, y, 'IS'+suffix, 0, 0, 0


def check():
    at30=list(possibilities(details=True))
    refined=[r for r,z in xi()]
    rows=[r for r,z in project()]
    assert len(at30)==105 and len(refined)==99
    assert rows==[r for r in at30 if incoming(r)]
    # On this branch the exclusions from b30 and the extra condition
    # on xi are automatic. Start again from the theta checkpoint.
    assert rows==[r for r in possibilities(before_b30=True,details=True) if incoming(r)]
    assert len(rows)==len(set(rows))==48
    assert set(rows) == set(factored())
    assert len({(r[0],r[4],r[5],r[6]) for r in rows})==48
    for (a,b),(t27,t31,t35,tau),h,s,x,y,state,u,v,w in rows:
        assert state[:2]=='IS' and (u,v,w)==(0,0,0)
        assert b==state[2:].count('C')
        assert (t27,t31,t35)==(1,1-y+s,h-s)
        assert a+b==30+h-x-y
        assert a+2*b<=32+s
    quad={(a,b,h,s) for (a,b),_,h,s,*_ in rows}
    formula={(a,b,h,s) for a,b,h,s in product(range(26,34),range(4),range(4),range(2))
             if s<=h<=s+2 and a>=26+2*h and b+h<=3
             and max(28+h,27+2*h-s)<=a+b<=29+h+s}
    assert quad==formula and len(quad)==29
    triples={(a,b,h) for a,b,h,s in quad}
    assert len(triples)==22
    assert triples == {(g-b,b,h) for h in range(4) for b in range(4-h)
                       for g in range(28+h+(b+h==3), 30+h+(h>0))}
    print('PASS 4 x 3 x 4 choices give the same rows and the exact intervals for a+b')
    by_h=[{(a,b) for a,b,k in triples if k==h} for h in range(4)]
    assert [len(p) for p in by_h]==[7,8,5,2]
    base=pairs(refined)
    left=pairs(rows)
    assert base==pairs(at30) and len(base)==20 and len(left)==16
    assert base-left=={(27,3),(28,3),(30,2),(32,1)}
    assert left=={(a,b) for b in range(4)
                  for a in range(max(26,28-b),min(33-2*b,35-3*b)+1)}
    assert len(set.union(*by_h[1:]))==11
    print('PASS i18 = 1, 48 signatures, 29 quadruples, 22 triples, 16 pairs')
    print('Removed',sorted(base-left))
    print('Remaining',sorted(left))
    for h,case in enumerate(by_h):
        print('h',h,len(case),sorted(case))
    for i in (0,1):
        print('c32',i,len(pairs(r for r in rows if (r[6][3]=='C')==i)))
    # Conditional counts in H.md. A bit here is evaluated on a witness
    # before collapsing to pairs. The c bit uses the compatible planes.
    assert len({(r[0],r[6]) for r in rows})==45
    assert len([r for r in rows if sum(r[0])==28])==4
    def counts(f,N=2):
        return [len(pairs(r for r in rows if f(r)==j)) for j in range(N)]
    assert counts(lambda r:r[0][0]%2)==[8,8]
    assert counts(lambda r:r[0][1]>0)==[6,10]
    assert counts(lambda r:r[3])==[12,11]
    assert counts(lambda r:r[4])==[8,13]
    assert counts(lambda r:r[5])==[13,8]
    assert counts(lambda r:r[6][4]=='I')==[12,11]
    assert counts(lambda r:r[6][4]=='S')==[15,8]
    assert counts(lambda r:'S' in r[6][3:])==[13,10]
    assert counts(lambda r:2-r[1][2]<=1)==[13,10]
    assert counts(lambda r:r[6][2]=='I' or r[6][4]=='I')[1]==11
    assert counts(lambda r:r[3] or not r[5])[1]==13
    m=lambda r:31-sum(r[0])+r[2]-r[3]
    assert counts(m,4)==[6,6,9,5] and counts(lambda r:m(r)>=2)==[9,12]
    assert [len({r[0] for r,z in project() if i in {c for c,k in z}}) for i in (0,1)]==[13,8]
    for x,y,w,p in [(0,0,48,16),(1,0,12,8),(0,1,24,11),(1,1,6,5)]:
        case=[r for r in rows if (not x or r[6][2]=='I') and (not y or r[6][4]=='I')]
        assert (len(case),len(pairs(case)))==(w,p)
    print('PASS conditional ranks, parity, and the two product tests')
    for x,y in product(range(2),repeat=2):
        case=[r for r in rows if r[4:6]==(x,y)]
        others=pairs(r for r in rows if r[4:6]!=(x,y))
        print('A30 A32',x,y,'rows',len(case),'pairs',len(pairs(case)),'unique',sorted(left-others))

if __name__=='__main__':
    check()

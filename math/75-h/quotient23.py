"""Numerical consequences of the Moore restriction quotient at 23."""
from pathlib import Path
import sys

sys.path.insert(0,str(Path.cwd() / 'math/75-h'))
from w import possibilities

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

def check():
    rows=list(possibilities(details=True))
    assert len(rows)==105 and len({r[0] for r in rows})==20
    outcomes={}
    for (a,b), (t27,t31,t35,tau), h,s,A30,A32,state,u,v,w in rows:
        j,p,q=(int(i=='I') for i in state[2:])
        c18=int(state[0]=='C')
        i18=int(state[0]=='I')
        S18=int(state[0]=='S')
        eps=A32-w
        # Dimensions in the exact sequence of the two bottom images.
        Xdiff=A30+A32
        Bdiff=(1-i18)-c18
        loss29=Xdiff-Bdiff
        loss31=A32-w
        assert 0<=loss31<=loss29 and loss29-loss31 in (0,1)
        assert 3-h==j+p+q+(b-c18)
        logQ=3-h+loss29
        logQ0=3-h+loss31
        assert logQ==33-a-b and logQ0==3-h+eps
        assert 0<=eps<=q<=3-h
        assert 2-h+s==2-t35==p+q+state[3:].count('C')
        assert (3-h)-(2-h+s)==1-s
        assert 1-s<=loss29-eps
        rank31=2-h+s
        for delta in range(1-s,2):
            if delta>loss29:continue
            doubleQ=loss29-delta
            if not eps<=doubleQ<=q:continue
            d=logQ-doubleQ
            assert (d-rank31==2)==(s==0)
            assert 3-(d+rank31)//2==h
            assert (d==4)==(h==0)
        key=logQ,3-h-eps,eps,2-h+s
        assert outcomes.setdefault(key,(a+b,h,s))==(a+b,h,s)
    print('PASS 105 witnesses, 20 pairs,',len(outcomes),'possible joint signatures')
    for k in range(6):
        sel=[r for r in rows if sum(r[0])==33-k]
        print('log2 |Q|',k,'pairs',len({r[0] for r in sel}),'h',sorted({r[2] for r in sel}))
if __name__=='__main__':
    check()

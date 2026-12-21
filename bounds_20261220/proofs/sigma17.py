"""Test the fifth differential of U(201,12)[2]. Run R17sign.py separately."""
from sigma16 import *
from plane16check import setup, chart, chart_value
import io,contextlib
def check(t):
    M=t.m;P=t.P
    rm=lambda n,s:fixed(R(m).mat(n,s))
    def D(n,s):return fixed(M[0,n,s])
    def h0(n,s):return P.Q(n,s,1)
    def alpha(n,s):return P.Q(n,s,16)
    def sq(n,s):return [apply(P.Q(n+7,s+1,8),y) for y in P.Q(n,s,8)]
    def moore(n,s,x,top=0):
        raw=top|(x<<P.dim[n+1,s]);key=(1,n+1,s)
        z=P.project(*key,raw)
        assert apply(P.raw(*key)[0],z)==raw
        col=[0]*P.dim2(1,n,s+2)
        for j,row in enumerate(M[key]):
            if z>>j&1:col=[a^b for a,b in zip(row,col,strict=True)]
        assert max(col,default=0)<2
        return apply(P.raw(1,n,s+2)[0],sum(a<<j for j,a in enumerate(col)))
    def third(n,s,x,h):
        a=chart[f'{n},{s}']
        assert a['target_B2_is_exact'] and x in a['source_cycles'] and h in a['quotient_tests']
        return t.tx.reduce(chart_value(a,x,h))
    def allzero(n,s,xlist):
        a=chart[f'{n},{s}']
        assert all(not third(n,s,x,h) for x in xlist for h in a['quotient_tests'])
    assert D(187,11)==[0,0] and rm(187,11)==[1,0]
    allzero(187,11,[1])
    assert D(186,15)==[0,0,32,0,0]
    assert [third(186,15,x,6) for x in (1,2,8,16)]==[0,0,1,0]
    assert rm(186,15)==[0,0,1,8,16]
    assert D(186,13)==[0,0,16] and not any(h0(186,13))
    assert moore(186,13,4)>>P.dim[186,15]==16
    assert alpha(186,13)[2]==100
    allzero(201,14,[4,32,64])
    assert alpha(186,11)[0]==2
    print('PASS the source comparison and the correction at 13')
    assert D(185,16)==[32,0,0,0,0]
    assert alpha(185,16)==[40,0,4,0,64]
    assert not any(h0(185,16)) and not any(sq(186,15))
    assert alpha(185,15)==[0,0,12,4,0]
    assert D(186,14)==[8,8]
    allzero(186,12,[1,2,4,8])
    assert not any(h0(186,12))
    assert P.raw(1,187,12)[0]==[1,2,4,8,16,32]
    vec=M[1,187,12]
    assert moore(186,12,0,1)==3 and moore(186,12,8)==3
    assert not moore(186,12,2) and not moore(186,12,4)
    assert vec[2]==[v<<2 for v in vec[0]]
    a=chart['186,13']
    assert a['source_cycles_exact'] and a['source_cycles']==[1,2]
    assert a['target_B2_upper']==[8] and a['quotient_tests']==[1,2,4,16]
    assert third(186,13,1,1)==0 and third(186,13,1,16)==1
    allzero(186,13,[2])
    assert chart['201,14']['target_B2_upper']==[10]
    assert chart['201,14']['quotient_tests']==[1,4,10,16,32,64]
    assert all(third(201,14,8,h)==0 for h in (1,10,16,32))
    assert third(201,14,8,64)==1 and third(201,14,8,4)==third(186,13,1,4)
    print('PASS descent of the H16 test through all earlier boundary spaces')
    assert not any(h0(186,15)) and not any(h0(186,16))
    assert not moore(186,15,1) and not moore(186,15,2) and not moore(186,15,16,4)
    assert alpha(186,15)==[2,2,0,8,0]
    assert rm(201,16)==[1,0,2,4,0] and rm(201,17)==[0,112,0]
    assert not h0(201,16)[1]
    assert all(not (x&4) and ((x&80).bit_count()%2==0) for x in [10,112])
    assert [(x&4!=0,(x&80).bit_count()%2)for x in [4,64]]==[(True,0),(False,1)]
    print('PASS the two tests detect all of the plane spanned by 4 and 64')
if __name__=='__main__':
    with contextlib.redirect_stdout(io.StringIO()):t=setup()
    check(t)

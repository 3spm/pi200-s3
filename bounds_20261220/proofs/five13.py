"""Fourth differentials on the last five filtration-13 units. Run R19sign.py too."""
from sigma17 import *
from jumpcones import combination, bits
def five(t):
    M=t.m;P=t.P
    rm=lambda n,s:fixed(R(m).mat(n,s))
    d=lambda n,s:fixed(M[0,n,s])
    e=lambda n,s:P.Q(n,s,2)
    def hidden(k,n,s,x):
        assert apply(P.Q(n,s,k),x)==0
        assert apply(fixed(M[0,n,s]),x)==0
        key=(k,n+k,s);raw=x<<P.dim[n+k,s]
        z=P.project(*key,raw)
        assert apply(P.raw(*key)[0],z)==raw
        out=k,n+k-1,s+2
        v=combination(M[key],z,P.dim2(*out))
        return {i:apply(P.raw(*out)[0],y) for i,y in next(c.split_cols([v])).items()}
    def et(n,s,xx):return [hidden(2,n,s,x) for x in xx]
    def third(n,s,x,h):
        a=chart[f'{n},{s}']
        assert a['target_B2_is_exact'] and x in a['source_cycles'] and h in a['quotient_tests']
        return t.tx.reduce(chart_value(a,x,h))
    def allzero(n,s,xx):
        a=chart[f'{n},{s}']
        assert all(not third(n,s,x,h) for x in xx for h in a['quotient_tests'])
    def incoming(n,s):
        a=chart[f'{n+1},{s-3}']
        assert a['target_B2_is_exact'] and a['source_cycles_exact']
        allzero(n+1,s-3,a['source_cycles'])
        return a['target_B2_upper']
    assert all(not any(d(n,s)) for n,s in [(188,12),(189,14),(187,13),(188,18),(186,17),(187,16),(185,15)])
    assert not any(e(185,16)[1:3]) and not any(e(186,12)[:3])
    # First eta comparison, at U(186,18).
    assert d(187,14)==[0]*4 and d(186,18)==[8,0,8,0,0]
    allzero(187,14,[4,8])
    assert et(187,14,[4,8])==[{},{}] and not any(e(187,15))
    assert incoming(186,18)==[]
    assert et(186,18,[2,5,8,16])==[{},{},{0:8},{}]
    assert set(e(186,19))=={0,16,32}
    assert [third(187,20,x,4) for x in [8,16,32]]==[0,1,1]
    assert third(187,20,8,8)==1 and third(187,20,16,8)==third(187,20,32,8)
    print('PASS the first hidden eta test on U(186,18)')
    # Second eta comparison, at U(185,16).
    assert et(186,12,[1,2,4])==[{185:4},{0:4},{}] and e(186,13)==[8,0,0]
    assert et(185,16,[2,4,8])==[{},{0:8},{}] and set(e(185,17))=={0,16}
    assert P.Q(186,12,16)==[2,36,0,8]
    print('PASS the second hidden eta test and product columns')
    # R on the last input and the absence of bit 2 at U(184,17).
    assert d(185,13)==[0,0]
    allzero(185,13,[1,2])
    assert d(184,17)==[16,0,0,0]
    assert [third(184,17,x,16) for x in [2,4,8]]==[0,1,1]
    assert et(185,13,[1,2])==[{182:3},{183:3}] and set(e(185,14))=={0,16}
    allzero(186,15,[1,2,16])
    assert e(184,17)==[16,0,0,32]
    assert chart['186,15']['target_B2_upper']==[8,6]
    assert et(184,17,[2])==[{0:4}] and set(e(184,18))=={0,8,16}
    assert [third(185,19,x,5) for x in [4,8,16]]==[0,1,0]
    assert [third(185,19,x,8) for x in [4,16]]==[1,0]
    a=chart['185,14']
    assert a['source_cycles_exact'] and a['target_B2_upper']==[]
    assert all(not third(185,14,x,2) for x in a['source_cycles'])
    assert d(182,11)==[0];allzero(182,11,[1])
    assert chart['181,15']['source_cycles_exact'] and chart['181,15']['source_cycles']==[1,4]
    assert third(181,15,1,1)==1 and d(182,13)==[4,0] and P.Q(182,11,4)==[16]
    assert not any(P.Q(181,16,4))
    assert rm(186,12)==[28,24,0,16] and rm(185,16)==[0,0,0,0,128]
    assert rm(185,17)==[0]*6 and not any(P.Q(185,16,1))
    print('PASS the nu source, earlier boundaries and primary R ambiguity')
    # Two remaining inputs.
    assert d(194,12)==[0] and P.Q(194,12,8)==[4]
    allzero(194,12,[1])
    assert d(193,16)==[348,0,0] and P.Q(193,16,8)==[44,0,0]
    assert d(198,12)==[0] and P.Q(198,12,4)==[16]
    a=chart['198,12']
    assert a['target_B2_upper']==[] and a['quotient_tests']==[1,2,4,8,16,32,64]
    assert all(not third(198,12,1,h) for h in (1,8,16))
    assert third(198,12,1,64)==third(198,12,1,2)^third(198,12,1,4)
    assert [hidden(4,197,15,x)for x in [66,68,32]]==[{0:10},{0:10},{}]
    assert not any(P.Q(197,16,4)) and d(201,15)[0]==10
    print('PASS the sigma and nu images in Z13')
if __name__=='__main__':
    with contextlib.redirect_stdout(io.StringIO()):t=setup()
    check(t);five(t)

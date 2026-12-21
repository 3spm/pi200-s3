"""The fourth differential on the remaining unit. Run R20sign.py separately."""
from sigma17 import *
from jumpcones import compose
from plane16check import data,V
def last(t):
    P=t.P;M=t.m
    rm=lambda n,s:fixed(R(m).mat(n,s))
    # Adapt the first second-cycle to the actual second parameter.
    d=list(c.split_cols(M[0,202,13]))
    assert d==[{18:8},{0:8},{0:8},{}] and rm(202,13)==[3,0,0,16]
    assert fixed(M[0,202,14])==[0,0,0]
    assert fixed(M[0,201,14])==[0,0,0,0,4,0,0]
    assert rm(201,16)==[1,0,2,4,0]
    print('PASS the preimage and the possible third image 2,8,16')
    E=0,1,2,1,((0,1,1),(0,0,3))
    nu=1,1,3,1,((0,0,1),(1,1,1),(1,0,1))
    def act(op,n,s):
        return compose(P.raw(1,n+op[2],s+1)[0],P.map(op,n,s))
    assert act(E,202,13)==[0,2048,2048,0]
    assert act(E,201,16)==[256,8,512,1024,0]
    assert P.dim[203,17]==5 and 1024 in P.raw(1,203,17)[0]
    assert not any(fixed(M[1,204,15]))
    assert not any(fixed(M[1,204,14]))
    assert fixed(M[0,204,14])[5]==0 and 32 in P.raw(1,204,14)[0]
    t.tx.add(1<<1156)  # plane16.md
    a,b=data(t,V(t),1,201,13)
    assert b==[4] and 1024 in a
    assert all(not (y&~(8|4096))for y in a[1024].values())
    def rawnu(n,s,x):
        z=P.project(1,n,s,x)
        assert apply(P.raw(1,n,s)[0],z)==x
        return apply(act(nu,n,s),z)
    assert rawnu(201,13,1024)==2080
    assert not any(rawnu(200,16,x) for x in [4,8,4096])
    print('PASS the Moore extension excludes bit 8 of the third image')
    assert rm(201,17)==[0,112,0] and fixed(M[0,201,15])==[10,0,0,0,0]
    assert not any(fixed(M[0,201,16]))
    assert P.Q(201,16,1)==[4,0,0,0,0]
    tests=[1,4,10,48,80]
    assert rank(tests)==5 and rank([10,112])==2
    assert all((h&y).bit_count()%2==0 for h in tests for y in [10,112])
    assert not any(P.Q(201,13,2)) and apply(P.Q(200,17,2),112)==128
    assert set(fixed(M[0,202,16]))=={0,64}
    a=chart['202,15']
    assert a['source_cycles_exact'] and 128 in a['quotient_tests']
    assert set(t.tx.reduce(chart_value(a,x,128)) for x in a['source_cycles'])=={0,1<<2506}
    print('PASS the final eta test, using p2506 = 0 from c17/proof.md')
if __name__=='__main__':
    with contextlib.redirect_stdout(io.StringIO()):t=setup()
    last(t)

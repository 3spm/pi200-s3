"""Finite coefficients used in rankcuts.md. Run with assertions enabled."""
from four20check import *
A18,D18,B18=data(1,201,18)
assert not D18 and set(x for x in A18 if A18[x])=={512}
assert P.dim[201,18]==8
assert not any(pr(200,20,1))
# On W20 the bottom first coordinate is 16.
assert P.dim[200,20]==4 and P.dim[201,17]==3
assert not any(pr(200,19,1))
assert pr(200,18,1)==[0,0,8,0,0]
# The basic two-place cap at 17 is independent of the extra branch tests.
A14,D14,_=data(1,201,14)
assert inside(D14,[10,1088,1024])
assert set(x for x in A14 if A14[x])<={8,256,640,8320}
assert inside([v for col in A14.values() for v in col.values()],[34,4,64,768])
print('PASS Moore columns at 14,17,18 and the two cell shifts')
import tail33check as h
for s in (16,17,19,20,21,23,24,30,31):
    assert not any(h.u.h[200,s])
for s in (16,19,20,23):
    assert not any(h.fixed(h.u.m[200,s,1]))
assert h.D(200,18)==[0,0,1,0,0]
assert not any(h.D(200,19))
assert all(not any(d) for i,d in enumerate(h.u.m[200,18,1]) if i!=2)
assert h.D(201,18)==[0]*8
assert not any(h.third(201,18))
assert h.U(201,18).reps[:4]==[1,2,4,8]
assert h.fixed(h.A.mat(201,18))==[17,0,24,16,0,0,0,0]
assert h.fixed(h.A.mat(201,22))==[0,0,4,0,0]
assert h.third(201,19)[0]=={0:4} and not h.image(200,22)
assert h.D(200,30)==[0,0,0,12,0,0,0]
assert h.u.m[200,30,1][4][6]==1 and all(not any(d) for i,d in enumerate(h.u.m[200,30,1]) if i not in (3,4))
assert h.third(201,27)[2][0]==16 and all(not x&24 for i,x in h.third(201,27)[2].items() if i)
print('PASS 18-22 comparison and short intervals through 33')
# Stronger two-target estimate at 32 and 33.
assert h.u.h[200,29]==[0,0,64,0,0]
assert h.U(200,29).reps==[2,4,16] and h.third(200,29)==[{0:1},{},{}]
assert h.image(200,29)==[8] and h.D(200,29)==[8,0,0,0,0]
assert h.D(201,28)==[0,0,0,64] and h.image(201,28)==[3]
assert h.U(201,28).reps==[1,4] and not any(h.third(201,28))
assert h.fixed(h.A.mat(201,28))==[2,0,8,0]
assert h.fixed(h.A.mat(201,33))==[68,4,0,64,0,0]
assert h.D(200,33)==[23,0,2,0,4,0,0,0]
assert not any(h.u.h[200,32])
assert h.m.j(200,33)[2]==256
assert not any(x&256 for x in h.t.Q('M',199,33).boundaries)
assert not any(x&256 for v in h.lift(h.t,('M',200,30)) for x in v.values())
print('PASS paid lines through 33 and Moore terminal test 256')

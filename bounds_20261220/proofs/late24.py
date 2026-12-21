"""Uniform obstruction test from M189 at 17, and the two ordinary sigma products."""
from chartcalc import *
a='alpha';C='co2C1'
def col(n,s,k,x):
 assert not d2(n,s,x,k)
 assert x in span(third(n,s,k)[0])
def second(n,s):
 assert not any(sig(n,s)) and not any(m&8 for m in sig(n,s+1))
 for x in raw(n,s):
    assert not any(m&8 for m in hidden(n,s,8,x).values())
def noraw(n,s,k):
 return not any(d2(n,s,x,k)for x in raw(n,s,k))
assert not any(d(203,21)) and not any(y&8 for y in d(203,22))
assert equal3(203,21)=={1:{0:2,373:4}} and B(203,21)==[64]
second(195,22)
for n,s,x in [(196,16,2),(196,17,1),(192,20,1)]:
 col(n,s,0,x)
 assert not D(n,s,x)
assert app(sig(196,16),2)==4 and sig(196,17)[0]==8
assert d2(196,18,1)=={0:1} and raw(195,20)==[1]
assert not B(196,18) and D(196,18,2)=={0:1} and D(196,18,17)=={0:2,2010:4}
assert raw(195,21)==[1,2,4] and nu(192,20)[0]==4
print('PASS all ordinary obstruction lifts into V17[4], V18[8] and the shared sigma target at W24')
# d3^2 removes the one possible mixed component at 20. Work with actual
# raw boundaries in the third target and fourth obstruction on the tail.
col(189,17,1,512)
assert op(189,17,a,512)==4
assert B(189,17,1)==[16] and set(D(189,17,512,1).values())=={4,256}
for m in [4,16,256]:col(188,20,1,m)
assert not D(188,20,4,1) and not D(188,20,16,1)
assert D(188,20,256,1)=={0:64} and 64 not in span(B(188,20,1))
for x in (4,16):
 col(188,20,0,x)
 assert not D(188,20,x) and not app(sig(188,20),x)
assert d2(189,18,256,1)=={0:16} and P.dim[189,18]==8
assert not d2(188,18,1)
assert D(188,18,1)=={0:1,373:2} and span(B(188,18))==span([8,16])
assert equal3(187,21)=={1:{373:1},2:{0:1}} and not B(187,21)
assert span(kernel2(187,21))==span([1,2,8,16])
assert P.dim[189,19]==6 and P.dim[188,21]==5
for x,y in [(1,8),(8,16)]:assert d2(189,19,x<<6,1)[0]>>5==y
assert span(kernel2(188,21))==span([2,4,8,16]) and equal3(188,21)=={}
assert not any(d(188,20)) and d(187,21)==[0,0,3,0,0]
assert span(sig(188,21))=={0,2}
print('PASS removal at 20 and 21 using the complete relative third images')
# The final bottom with bit 4 can be cleared by an earlier connecting
# class even though its mixed second image need not vanish.
assert d2(189,19,2048,1)=={0:12} and not d2(188,19,32)
assert set(D(188,19,32).values())<={2,22,32} and D(188,19,32)[0]==22 and not B(188,19)
assert P.dim[188,22]==3
assert not any(matrix(188,22,a)+matrix(188,23,a))
assert span(kernel2(188,22,1))==span([1,4,16,32,66,128,256])
assert not any(sig(188,22))
checks=[(187,2564,'h2C1',256,16),(185,32,'h4C1',322,0),(181,32,'h8C1',338,0)]
for n,x,opname,y,z in checks:
 assert not d2(n,21,x,1)
 assert op(n,21,opname,x)==y and op(n,21,a,x)==z
assert not app(eta(201,22),16) and hidden(201,22,2,16)=={}
assert not any(y&8 for y in eta(201,23)+nu(199,23)+sig(195,23))
assert not d2(186,21,8) and op(186,21,'ex2C1',8)==128
assert op(186,21,'dual',8)==0 and not app(sig(193,22),app(sig(186,21),8))
assert P.dim[201,23]==6
assert not any(op(201,23,C,x)&8 for x in raw(201,23,1)if x<64)
assert span(kernel2(188,22,1))==span([32,1,4,128]+[q[3]for q in checks])
print('PASS three products, the dual comparison and the full kernel on M188 at 22')

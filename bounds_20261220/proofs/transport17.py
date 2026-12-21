"""Checks for the normalized filtration-13 line, its third obstruction and coextension."""
from chartcalc import *
A='A';a='alpha';h='h2C1';C='co2C1';E='ex2C1'
assert P.dim[201,13]==6 and P.dim[200,13]==6
gens=[16,32,64,128]
leads=[op(186,12,A,x)for x in gens]
assert leads==[1536,2464,1280,256]
assert [x>>6 for x in leads]==[24,38,20,4]
assert op(199,12,E,1)==2048 and rank([1,32,24,38,20,4])==6
assert not any(d(186,12,1)+d(201,13,1)+d(186,13,1))
assert not any(d(201,13)) and equal3(201,13)=={} and B(201,13)==[4]
assert set(d(201,14,1))=={0,4} and B(201,13,1)==[4]
assert B(186,12,1)==[]
for x in gens:assert hit(186,12,x,1)<=span([1,2,4,264])
assert [op(185,15,A,x)for x in [1,2,4,264]]==[0,0,12,4096]
assert {x for x in span([1,2,4,264])if op(185,15,A,x)in (0,4)}==span([1,2])
assert not any(op(185,15,a,x)for x in [1,2])
assert not any(op(186,12,h,x)for x in gens)
assert not any(op(201,13,h,x)for x in leads)
assert not any(matrix(201,13,C))
print('PASS four independent bottom masks, with third obstruction confined to pure top 1,2')
assert not any(eta(185,12))
assert [hidden(185,12,2,x) for x in (1,2,4,8)]==[{}, {0:3,2:3},{},{}]
assert not any(eta(185,13))
assert P.dim[188,12]==1 and d2(187,12,1)=={0:3} and d2(188,12,2,1)=={0:58}
assert P.dim[187,14]==4 and 58>>4==3
assert not any(d(187,14)) and not any(app(sig(194,15),x)for x in sig(187,14))
assert not any(Q(186,13,1)) and not any(Q(187,13,1))
# A fourth obstruction at U(184,16) is an actual lift on its tail.
assert equal3(184,16)=={1:{0:8},6:{0:8}} and B(184,16)==[16]
basis=[7,34,8,16,64,128]
assert len(kernel2(184,16))==7 and rank(basis)==6
for x in basis:assert not d2(184,16,x)and not D(184,16,x)
assert not any(app(eta(184,16),x)for x in basis)
assert [hidden(184,16,2,x)for x in basis]==[{0:8},{0:6},{},{},{},{0:6}]
assert not any(parity(6,x)for x in eta(184,17)+d(186,16))
assert equal3(186,15)=={8:{0:2,854:32,857:32}} and span(B(186,15))==span([8,6])
for x in span(kernel2(186,15)):
 assert {j for j,m in D(186,15,x).items()if parity(m,6)}==({0}if x&8 else set())
assert Q(186,15,16)==[2,2,0,8,0] and nm(187,15,a)=={64:2,128:2,512:8}
print('PASS test 6 at U(185,18) excludes 8 after the eta shift')
# A difference at 14 is a second cycle.
k14=[2,5,8,16,32,65]
assert span(k14)==span(kernel2(200,14))
for x in k14:assert not app(eta(200,14),x) and set(hidden(200,14,2,x).values())<={4}
assert span(eta(200,15))==span([16]) and not any(d(202,14))
assert r(201,16)==[1,0,2,4,0] and span(d(201,14))==span([4])
assert {x for x in span([2,4,16])if app(r(201,16),x)in(0,4)}==span([2,16])
assert r(201,17)==[0,112,0]
assert span(d(201,15))==span([10])
assert {x for x in range(128)if not any(parity(x,y)for y in (1,4,10,48,80))}==span([10,112])
assert app(eta(200,17),10)==0 and app(eta(200,17),112)==128
assert span(d(202,16))==span([64]) and not any(d(202,15))
for x in (2,4,8,16,32):
 assert hit(202,15,x)<=span([16,32,64])
# The first and last W15 entries may have bit 128 in the weaker system.
assert equal3(202,15)=={1:{0:16,2505:32,2506:128},4:{1966:16},64:{2505:32,2506:128}}
print('PASS comparison from Z16, the residual line 112 and its eta detection')
# The pure top at M18714 has no bit 1. Check directly on the mixed chart.
assert all(not op(185,15,h,x)for x in (1,2))
assert [hidden(185,15,2,x)for x in (1,2)]==[{},{0:40}]
assert not any(y&4 for y in matrix(185,16,h)+d(187,15,1))
assert equal3(187,14,1)=={1:{0:76}} and not any(y&4 for y in B(187,14,1))
assert [op(187,14,A,x)for x in [2,4,8,58]]==[8,16,32,1048]
assert span(op(201,14,h,x)for x in kernel2(201,14,1))=={0,32}
assert not any(op(202,15,C,x)for x in [8,16,32,1048])
for x in raw(203,13,1):
 for y in d2(203,13,x,1).values():assert not op(202,15,C,y)
assert not any(Q(201,13,1))
assert d(204,14)==[0,8,0,0,0,0]
for i in [1,2]:
 assert not any(y&2 for y in Q(200,13,5,i)+Q(201,13,4,i))
assert eta(202,15)==[8,0,0,0,0,0,16]
print('PASS the commutation test at V16 and both coefficients of the reduced classifying map')

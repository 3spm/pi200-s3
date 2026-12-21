"""Filtered coextension through W15 and the two-layer tests on V17 and V18."""
from chartcalc import *
C='co2C1';E='ex2C1';h='h2C1';N='ex4C2'
# Remove W15[16] via the order-two direction in X14.
assert P.dim[201,14]==7
M14=span(kernel2(201,14,1))
rows=[x for x in M14 if x>>7==68]
assert rows and {op(201,14,C,x) for x in rows}=={16,48}
assert {op(201,14,h,x) for x in rows}=={0,32}
assert not app(eta(200,14),68) and not hidden(200,14,2,68)
assert not any(d(202,14)) and span(eta(200,15))=={0,16}
assert d2(200,15,128)=={6:8} and d2(200,15,1)=={0:8}
assert [op(200,15,E,x)for x in [128,129]]==[256,260]
assert P.dim[202,16]==4 and [app(nu(200,15),x)for x in [128,129]]==[0,2]
assert not app(Q(203,16,1),2) and not hidden(203,16,1,2)
assert not any(Q(203,17,1))
assert not any(matrix(202,17,C))
assert span(kernel2(202,16))==span([3,5,8])
assert not any(eta(202,16)+eta(202,17))
assert [hidden(202,16,2,x)for x in [3,5,8]]==[{180:8},{180:8},{}]
assert not d2(199,14,32) and not D(199,14,32) and not B(199,14)
assert app(nu(199,14),32)==32
print('PASS removal of 16 in both secondary branches, including the even multiple of nu')
# Remove W15[2] separately and control its eta product through 18.
assert not d2(195,14,2) and not D(195,14,2) and B(195,14)==[]
assert app(sig(195,14),2)==2 and not app(eta(195,14),2)
assert hidden(195,14,2,2)=={206:4} and span(eta(195,15))=={0,32}
for x in [4,32]:assert not app(sig(196,16),x)and not hidden(196,16,8,x)
assert span(sig(196,17))=={0,8}
print('PASS comparison for sigma at W15[2]')
# All three remaining inputs use an extension over eta, with no assumption
# on either of the two coefficients of the second obstruction at Y14.
assert [app(nu(199,14),x)for x in [1,2,32]]==[4,8,32]
assert [op(199,14,N,x)for x in [1,2,32]]==[128,256,1024]
assert P.dim[204,15]==5
assert d2(199,14,1)=={5:32,6:1024} and not d2(199,14,2)
assert [op(198,16,N,x)for x in [32,1024]]==[4,0]
assert [app(r(198,16),x)for x in [32,1024]]==[0,0]
assert app(sig(196,16),2)==4 and app(r(196,16),2)==0
assert not d2(196,16,2) and not D(196,16,2)
# In the eta cofiber, B2 may be calculated before p180 is removed.
assert {y for x in raw(204,16,2)for y in d2(204,16,x,2).values()}=={8,1024}
assert span(d(203,16,2))=={0,16}
assert not any(eta(202,16)+eta(202,17))
assert not any(d(204,15)+d(204,16))
assert span(eta(201,17))=={0,32} and P.dim[202,18]==6
assert r(203,18)==[30,17,0,24]
assert nm(197,17,N)=={1:1041,2:12,4:24,16:4,32:16}
assert span(sig(195,17))==span([24,4,16])
T=span(matrix(197,17,N)+sig(195,17)+d(203,16,2))
assert not any(x&3 for x in T if x<64)
assert {x for x in range(16) if app(r(203,18),x)in T}==span([4,8])
assert all(P.project(2,203,18,x)==x for x in range(16))
print('PASS both eta cofiber comparisons. After the lift of 4 at 17, exactly the tests 1 and 2 at 18 are needed.')

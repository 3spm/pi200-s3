"""Independent primary reconstruction and unspecialized two-cell and sphere checks."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from chartcalc import *
assert P.dim[173,23]==P.dim[172,25]==5
assert raw(173,23,1)==raw(172,25,1)==[1<<i for i in range(9)]
assert all(not x&8 for x in Q(172,24,1))
assert d2(173,23,384,1)=={}
print('PASS Moore restriction at 173,23 and primary ambiguity at 172,25')
assert P.dim[198,20]==2
assert d2(198,20,19,1)=={}
assert all(not d2(198,21,x,1) for x in raw(198,21,1))
assert not B(198,20,1)
assert D(198,20,19,1)=={0:8,2152:8}
assert P.dim[197,23]==4
assert all(not x&8 for x in Q(197,22,1))
assert 8 in raw(197,23,1)
assert app(Q(197,23,2),8)==0
assert app(Q(197,23,6,4),8)==96
assert all(x==0 for x in Q(199,23,4))
assert P.project(4,202,24,96)!=0
print('PASS d3 on the Moore lift is (1+p2152) times 8, connecting image of 8 is nonzero')
assert d2(200,21,1)==d2(200,21,32)=={}
assert D(200,21,1)=={0:8}
assert D(200,21,32)=={2152:16}
assert span(B(200,21))=={0,4}
assert rank([4,8,16])==3
assert set(span(r(200,24)))=={0,8,17,25}
assert 16 not in span(r(200,24)+[8,4])
print('PASS two independent outgoing third images at filtration 21')
print('PASS the new boundary at Y24 misses the full primary test modulo paid boundaries')

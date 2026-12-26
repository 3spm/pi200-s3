"""Chart entries for the jump from grade 17 to 21. Pass the archive root.
This uses the separately supplied two signed Ceta coefficients.
"""
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Assertions required")
sys.path.insert(0,str(Path(sys.argv[1])/'bounds_20261220/proofs'))
from chartcalc import *
assert raw(200,17)==[1,2,4,8,16,32,64]
assert d2(200,17,4)==D(200,17,4)=={}
assert D(200,17,16)=={2225:4,2226:4,2229:4,2332:4}
assert r(200,17)[2]==0 and r(200,18)==[0,0,92,0,0]
assert eta(199,18)==[0,12,4,8,0,0,4]
assert app(eta(199,18),124)==8
assert len(raw(201,18))==8
assert 8192 == 32<<8
assert d2(201,18,8192,2)=={} and B(201,18,2)==[]
assert D(201,18,8192,2)==dict(zip(range(9030,9037),[1,2,4,8,16,32,256],strict=True))
assert eta(199,20)==[0,0,0]
assert eta(199,19)==[12,0,4,0,8]
assert set(x for x in span(raw(199,19)) if not d2(199,19,x))==span([1,2,8,20])
assert set(x for x in span([1,2,8,20]) if not app(eta(199,19),x))==span([2,8,21])
assert all(hidden(199,19,2,x)=={} for x in [2,8,21])
assert {x: d2(201,19,x) for x in raw(201,19) if d2(201,19,x)}=={}
assert not any(d2(201,18,x) for x in raw(201,18))
assert all(D(201,18,x)=={} for x in raw(201,18))
assert B(201,17)==[]
assert D(201,17,2)=={2225:8,2226:8,2229:8}
assert D(201,16,16)=={2424:4}
assert not B(201,16)
assert d2(201,17,32,1)==D(201,17,32,1)=={}
assert len(raw(201,17))==3
assert d2(200,18,4)=={0:1}
assert all(d2(200,18,x)=={} for x in [1,2,8,16])
assert all(not app(Q(200,18,1),x) and not hidden(200,18,1,x) for x in [1,2,8,16])
assert not any(Q(200,19,1))
print("Grade-21 chart tests passed. The two Ceta coefficients and hidden R use their own checks.")

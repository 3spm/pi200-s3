"""Exact two-cell secondary obstruction and square witnesses."""
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from math import comb
from pathlib import Path
import struct
import sys

ROOT = Path("bounds_20261220").resolve()
sys.path.insert(0, str(ROOT / "proofs"))
import chartcalc as C
from relations import nonlinear_compose

def stems(s):
    out = []
    with (ROOT / "source/work/wide" / f"dg{s}.bin").open("rb") as f:
        while h := f.read(16):
            filt, total, idx, words = struct.unpack("<IIII", h)
            assert filt == s and idx == len(out)
            out.append(total-s)
            f.seek(8*words, 1)
    return out

assert not set(stems(9)).intersection({197,199})
assert C.raw(198,11,2)==[1] and C.P.dim[198,11]==0
assert C.raw(197,13,2)==[1,2,4] and C.P.dim[197,13]==3
assert C.P.project(2,198,11,1)==1
assert C.d2(198,11,1,2)=={0:4,188:4,207:2}

rows=[]
for (k,n,s),a in C.t.m.items():
    b=C.t.m.get((k,n-1,s+2))
    if not b or not b[0]:
        continue
    for column in nonlinear_compose(b,a,len(b[0])):
        for eq in column:
            if eq:
                rows.append(eq)
assert len(rows)==4
assert not any(m&((1<<188)|(1<<207)) for eq in rows for m in eq)

# The relation helper writes variables as bits in an integer; monomial
# zero represents the scalar one. Evaluate all surviving square rows.
for a in (0,1):
    for b in (0,1):
        chosen=(a<<188)|(b<<207)
        assert all(sum((m&chosen)==m for m in eq)%2==0 for eq in rows)
        value=4^(4*a)^(2*b)
        assert (value==0)==((a,b)==(1,0))
        print("q188",a,"q207",b,"d2 mask",value)

assert comb(14,2)==91 and comb(15,1)==15
print("PASS: exact chart expression and compatible finite square witnesses.")

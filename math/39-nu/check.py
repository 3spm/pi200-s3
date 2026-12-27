"""Check the ordinary and signed entries for the extension over the nu cone.

Run python3 -B check.py ARCHIVE. See README.md for the geometric inputs.
"""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Use assertions")
if len(sys.argv) != 2:
    raise SystemExit("Run python3 -B check.py ARCHIVE")

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "33-secondary"))
import run as signed

c = signed.chart


def verify():
    # Sources for the kernel of the relative projection. The first unit
    # at grade 12 is handled by the geometric lift, not a chart pin.
    assert all(not c.P.dim.get((201, s), 0) for s in range(12))
    assert c.raw(201, 12) == [1, 2]
    assert not c.d2(201, 12, 2) and c.d(201, 13) == [0]*6
    # Degree 177 and the comparison at 20 give the sum of these bits.
    assert not any(c.d(201, 17)) and not c.B(201, 17)
    assert c.equal3(201, 17) == {2: {2225: 8, 2226: 8, 2229: 8}}

    # Primary action of the extension of eta over C nu. The top
    # functional reads 0,0,1 on the admissible basis in degree six.
    assert [signed.A.sq(w) for w in ((6,), (5, 1), (4, 2))] == [1, 2, 7]
    assert c.r(200, 13) == [13, 4, 0, 0, 0, 16]
    assert c.eta(199, 13) == [0]*5
    assert c.Q(199, 13, 6, 4) == [0, 2, 32, 32, 0]

    # The third differential from X18 uses p2337 = 1 by the
    # compression result. The raw final cycles lie in <1,8,16>.
    assert c.kernel2(200, 18) == [1, 2, 8, 16]
    assert c.equal3(200, 18) == {2: {2336: 4, 2337: 16}}
    assert c.r(200, 19) == [8, 8, 0, 0, 23]
    assert c.nu(200, 18) == [0, 1, 1, 0, 0]
    assert c.nu(200, 19) == [4, 0, 0, 0, 24]
    assert c.P.dim[204, 18] == 1 and c.P.dim[203, 20] == 5
    assert c.raw(204, 18, 4) == [2, 12, 16, 32]
    assert c.hidden(200, 18, 4, 16) == {0: 3}
    print("PASS primary extension, ordinary columns and hidden nu", flush=True)


if __name__ == "__main__":
    verify()
    signed.main(nu=True)

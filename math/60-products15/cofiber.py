"""Verify the Moore comparison on the three-cell source."""
from collections import defaultdict
from functools import reduce
from operator import xor
from pathlib import Path
import gzip
import json
import os
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
moore = here.parent / "57-moore"
ordinary = here.parent / "45-no15"
sys.path.insert(0, str(moore))
import comparison
import replay


def columns():
    primary = json.loads(gzip.decompress((ordinary / "primary.json.gz").read_bytes()))
    sq = defaultdict(int)
    dims = defaultdict(int)
    for n, s, j, terms in primary:
        dims[n, s] += 1
        for d, k, v in terms:
            if v & 1:
                sq[n + 1 - d, s - 1, d, k] |= 1 << j

    def hop(n, s, d):
        return [sq[n, s, d, k] for k in range(dims[n, s])]

    assert hop(184, 15, 2) == [8, 0, 0, 0, 16]
    assert hop(184, 16, 2) == [32, 0, 32, 0, 0, 0, 0, 0]
    assert hop(183, 18, 2) == [24, 8, 0, 0, 0]
    assert hop(184, 18, 1) == [16, 0, 0, 0, 0, 0]
    assert hop(185, 16, 16) == [40, 0, 4, 0, 64]
    assert hop(185, 17, 16) == [8, 1, 16, 0, 0, 0]
    assert hop(193, 17, 8) == [8, 0, 0, 0, 0, 0, 0]
    assert not any(hop(185, 15, 1))

    rows = (ordinary / "ordinary.txt").read_text().splitlines()
    split = rows.index("-1")
    d2, d3 = set(rows[:split]), set(rows[split + 1:])
    for (n, s), values in {
        (184, 14): [0] * 4,
        (184, 15): [281, 0, 0, 0, 281],
        (185, 15): [0] * 5,
        (185, 17): [0, 0, 18, 0, 22, 0],
        (186, 14): [8, 8],
    }.items():
        assert dims[n, s] == len(values)
        for i, x in enumerate(values):
            assert f"{n} {s} {i} " + (f"1 0 {x}" if x else "0") in d2
    assert {"185 14 2 0 0", "185 14 4 0 0", "184 14 1 0 1 281"} <= d3
    print("PASS ordinary columns for the three-cell test")


def matrix(work):
    # The solver of section 57 normally retains only the scalar and
    # degree-one coefficients in its output. Retain degree two as well.
    source = (moore / "compare.cc").read_text()
    for old, new in [
        (" units=variables-1;", """
 for(int i:ordered){
   auto& x=Q[i];
   if(x.n<184||x.s<11||x.s>20)continue;
   block(i,2);
   for(int z:loc[x.s][x.n-2])name.emplace_back(i,z);
 }
 assert(dim[2]==1 && name.size()==variables);
 units=variables-1;"""),
        ("(x.n!=z.n?2000+x.i+1000*((j-x.ptr[1])%dim[1]):x.i)",
         "(2000*(x.n-z.n)+x.i)"),
    ]:
        assert source.count(old) == 1
        source = source.replace(old, new)
    cc, exe, alg, src, out = (work / n for n in ("c.cc", "c", "alg", "input", "rows"))
    cc.write_text(source)
    dims = comparison.resolution(src, None)
    comparison.powers(alg, replay.primary.Algebra(comparison.width))
    subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O2",
                    "-I", comparison.data / "baer", cc, "-o", exe], check=True)
    subprocess.run([exe, alg, src, src, "211", "20", str(comparison.width),
                    "4", "1", "64", out], check=True)
    rows = comparison.read(out)
    assert rows[6, 2, 0, 0] == 1
    t = rows[198, 14, 1002, 2]

    def vector(n, s, mask, k):
        # k = twice the operation degree plus the new Moore cell index.
        m = n - 1 + k // 2 + k % 2
        return [reduce(xor, (rows[n, s, 1000 * k + j, i]
                             for i in range(dims[n, s]) if mask >> i & 1),
                       t if k == 1 and mask >> j & 1 else 0)
                for j in range(dims[m, s])]

    def fixed(n, s, mask, k):
        v = vector(n, s, mask, k)
        assert all(x in (0, 1) for x in v)
        return sum(x << i for i, x in enumerate(v))

    for a, b in [(25, 9), (27, 8), (29, 9), (31, 8)]:
        assert [fixed(184, 14, b, k) for k in (0, 1)] == [0, 0]
        assert [fixed(185, 14, a, k) for k in (0, 1)] == [b, 31]
        v = vector(184, 14, b, 4)
        w = vector(185, 14, a, 2)
        assert len(v) == len(w) == 5
        assert [x ^ y for x, y in zip(v, w)] == [((31 ^ a) >> j) & 1 for j in range(5)]
    for c in (1, 2):
        assert fixed(186, 14, c, 0) == 0
    for s, mask in [(16, 7), (17, 3)]:
        for i in range(dims[185, s]):
            v = vector(185, s, 1 << i, 1)
            assert all(x == 0 for j, x in enumerate(v) if mask >> j & 1)
    print("PASS normalized Moore images and top output tests")


if __name__ == "__main__":
    columns()
    with tempfile.TemporaryDirectory() as tmp:
        matrix(Path(tmp))
    replay.ordinary(here / "check.hpp", widths=(22, 20, 18, 16))

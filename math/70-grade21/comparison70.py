"""Check the primary comparison on the three-cell test at stem 195."""
from functools import reduce
from operator import xor
from pathlib import Path
import os
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "60-targets15"))
import upper
from upper import comparison


def transfer(work, archive=None):
    # Retain the degree-two block as in section 60 on cofibers.
    # Only the order of elimination and the output change.
    code = (upper.moore / "compare.cc").read_text()
    for old, new in [
        ("x.s>20", "x.s>30"),
        (" units=variables-1;", """
 for(int i:ordered){
   auto& x=Q[i];
   if(x.n<184||x.s<11||x.s>30)continue;
   block(i,2);
   for(int z:loc[x.s][x.n-2])name.emplace_back(i,z);
 }
 assert(dim[1]==1 && dim[2]==1 && name.size()==variables);
 units=variables-1;"""),
        ("(x.n!=z.n?2000+x.i+1000*((j-x.ptr[1])%dim[1]):x.i)",
         "(2000*(x.n-z.n)+x.i)"),
    ]:
        assert code.count(old) == 1
        code = code.replace(old, new)
    cc, exe, alg, src, out = (work / n for n in ("c.cc", "c", "alg", "src", "rows"))
    cc.write_text(code)
    dim = upper.resolution(src, archive)
    comparison.powers(alg, upper.Algebra(upper.width))
    subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O2",
                    "-I", comparison.data / "baer", cc, "-o", exe], check=True)
    subprocess.run([exe, alg, src, src, str(upper.right-1), str(upper.last-1),
                    str(upper.width), "4", "1", "64", out], check=True)
    rows = comparison.read(out)
    assert rows[6, 2, 0, 0] == 1
    t = rows[198, 14, 1002, 2]

    def column(n, s, mask, k):
        # k = twice the operation degree plus the Moore cell index.
        m = n - 1 + k // 2 + k % 2
        assert 0 < mask < 1 << dim[n, s]
        return [reduce(xor, (rows[n, s, 1000*k+j, i]
                             for i in range(dim[n, s]) if mask >> i & 1),
                       t if k == 1 and mask >> j & 1 else 0)
                for j in range(dim[m, s])]

    for k, mask in enumerate([8, 50, 42, 4, 4]):
        v = column(195, 26, 24, k)
        assert mask < 1 << len(v)
        assert v == [(mask >> j) & 1 for j in range(len(v))]
    # Project to bits 1 and 2 on each of the cells (1,1) and (2,0).
    def paired(n, mask, k):
        v = column(n, 30, mask, k)
        return v[0] ^ v[1]

    for i in range(dim[194, 30]):
        a = paired(194, 1 << i, 3) ^ paired(194, 1 << i, 4)
        if i != 3:
            assert a == int(i == 0)
    for i in range(dim[195, 30]):
        assert paired(195, 1 << i, 1) == 0
    for i in range(dim[196, 30]):
        assert paired(196, 1 << i, 0) == 0
    print("PASS three-cell image and the complete pullback at grade 30")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        transfer(Path(tmp))

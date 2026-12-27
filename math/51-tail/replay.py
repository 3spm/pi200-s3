"""Check the longer sphere gap and the pinch on the remaining direction at 38.

The corresponding signed checks for the cone and ordinary tower run
in math/49-targets/replay.py. No archive or solver is needed here.
"""
from collections import Counter
from pathlib import Path
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "41-incoming37"))
sys.path.insert(0, str(here.parent / "32-prime2-dec26-cut37-lemmas"))
import stable
from verify_cut37 import RES, load_s0

stable.stems, stable.grades = (179, 198), (22, 38)


def rows(name):
    with (RES / name).open() as f:
        for line in f:
            yield tuple(map(int, line.split()))


def pinch():
    # Match the two Lin slices by generator IDs, also at the two
    # second-page sources and targets used for the bottom quotient.
    def ids(name):
        return {(n,s,j):x for n,s,j,_,x in rows(name)
                if 194 <= n <= 196 and 35 <= s <= 38}

    bases = ids("lin45.ids")
    assert bases == ids("lin38.ids")
    top = {x:i for n,s,i,k,x in rows("q198.ids") if (n,s,k) == (195,37,1)}
    assert [top[bases[194,37,j]] for j in range(4)] == [2,3,4,5]
    # The row for the top generator 5 reads bit 32, plus an unknown
    # multiple of bit 4. Bit 4 is zero on the ordinary second kernel.
    data = {j:terms for v,n,s,i,j,*terms in rows("cmp44w14.txt")
            if (n,s,i) == (199,38,5)}
    assert data == {0:[49364], 1:[49365], 2:[35433,49366],
                    3:[49367], 4:[49368], 5:[0,49369]}
    print("PASS pinch reads bit 32 on the second kernel at Y38")


def chart():
    # Keep the same sphere staircase convention as in the earlier gap.
    source = load_s0()
    groups = {}
    for i, b in enumerate(source["bullets"]):
        groups.setdefault((round(b["x"]), round(b["y"])), {})[i] = b["l"]
    out = {(d["i"],d["r"]) for d in source["diffs"]}
    assert groups[194,37] == {15446:2,15447:2,15448:9996,15449:9998}
    assert (15448,4) in out and (15449,2) in out
    print("PASS only the two second boundaries can be raw cycles in S(194,37)")

    sphere = stable.Resolution(RES / "lin45.res")
    counts = []
    for s in range(39,45):
        line = groups[194,s]
        assert len(line) == len(sphere.rows[194,s])
        assert all((i,10000-level) in out if level >= 9996 else level in (2,3,4)
                   for i,level in line.items())
        levels = Counter(line.values())
        counts.append(sum(levels[r] for r in (2,3,4) if s-r < 39))
    assert counts == [2,4,0,0,0,0]
    print("PASS stable rows in stem 194 from 39 through 44, ceiling 6")


def main():
    pinch()
    chart()
    with tempfile.TemporaryDirectory() as work:
        path = Path(work) / "sphere"
        with path.open("w") as f:
            stable.tables(f, stable.Algebra(22))
            stable.primary(f, stable.Resolution(RES / "lin38.res"))
        stable.run(path, here / "sphere.hpp", stems=stable.stems, grades=stable.grades,
                   widths=(16,15,12,9), max_gap=4)
    print("PASS gap ceiling (5+1)+(6+1)-11 = 2")


if __name__ == "__main__":
    main()

"""Check the pinch and the absence of earlier sphere boundaries at (194,35).

The ordinary columns in ordinary.hpp run in ../49-targets/replay.py.
"""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "32-prime2-dec26-cut37-lemmas"))
from verify_cut37 import RES, load_s0


def rows(name):
    with (RES / name).open() as f:
        for line in f:
            yield tuple(map(int, line.split()))


def pinch():
    moore = {(n,s):{} for n,s in [(196,29), (195,35)]}
    for n,s,i,k,x in rows("q198.ids"):
        if (n,s) in moore:
            moore[n,s][i] = k,x
    assert set(moore[196,29]) == set(range(7))
    assert set(moore[195,35]) == set(range(6))
    for file in ("lin38.ids", "lin45.ids"):
        sphere = {i:x for n,s,i,k,x in rows(file) if (n,s) == (194,35)}
        assert {i:x for i,(k,x) in moore[195,35].items() if k} == {
            4:sphere[0], 5:sphere[1]}
        assert len(sphere) == 2

    # Entries are equations on comparison variables. A singleton
    # variable means zero and a pair 0,v means one.
    equations = {(n,s,i,j):terms for v,n,s,i,j,*terms in rows("cmp44w14.txt")
                 if (n,s) in {(200,30),(199,36)} and terms[-1] == v}
    def row(n,s,i,count):
        result = 0
        for j in range(count):
            terms = equations[n,s,i,j][:-1]
            assert terms in ([], [0])
            if terms:
                result |= 1 << j
        return result
    assert all(row(200,30,i,2) == 0 for i in moore[196,29])
    assert [row(199,36,i,8) for i in (4,5)] == [8,16]
    print("PASS comparison kills X30[1,2], pinch reads 8 and 16 at Y36")


def span(columns):
    values = {0}
    for c in columns:
        values |= {x ^ c for x in values}
    return values


def chart():
    data = load_s0()
    groups = {}
    for i,b in enumerate(data["bullets"]):
        groups.setdefault((round(b["x"]),round(b["y"])), {})[i] = b
    sizes = {}
    for n,s,i,k,x in rows("lin45.ids"):
        sizes[n,s] = sizes.get((n,s), 0) + 1

    def basis(n,s):
        line = groups[n,s]
        assert len(line) == sizes[n,s]
        assert span(sum(1 << j for j in b["b"]) for b in line.values()) == set(range(1 << len(line)))
        return line

    assert len(basis(194,35)) == 2
    for r,expected in [
        (2, [2,2,9000,9979,9997]),
        (3, [2,9996,9996,9998]),
        (4, [2,2,9998,9998]),
        (5, [2,2,3,9000,9954,9998]),
    ]:
        s = 35-r
        line = basis(195,s)
        assert sorted(b["l"] for b in line.values()) == expected
        # Count only explicit d2 losses before the tested page.
        lost = {i for i,b in line.items() if b["l"] == 9998}
        assert not lost or r > 2
        images = {d["i"]:d["j"] for d in data["diffs"] if d["i"] in lost and d["r"] == 2}
        assert set(images) == lost
        assert all(len(v) == 1 and v[0] in groups[194,s+2] for v in images.values())
        assert len({v[0] for v in images.values()}) == len(lost)
        for i,b in line.items():
            if i not in lost:
                level = b["l"]
                assert level in (2,3,9000) or 9000 < level < 10000-r
    print("PASS no second through fifth boundary at S(194,35)")


if __name__ == "__main__":
    pinch()
    chart()

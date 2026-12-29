"""Replay the sigma reductions from Y14, Y15 and Y16. Run from the repository root."""
import argparse
from functools import reduce
from operator import xor
from pathlib import Path
import runpy
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent
math = Path("math").resolve()
driver = runpy.run_path(str(math / "54-grade23/replay.py"))
specialize = runpy.run_path(str(math / "69-incoming/replay.py"))["specialize"]
primary = driver["primary"]


def primary_check():
    compare = runpy.run_path(str(math / "60-targets15/upper.py"))["compare"]
    dim, cells = compare()
    assert dim[200,14] == 7 and dim[199,14] == 8
    for mask, expected in [(8,80), (32,64), (68,0), (115,80), (124,0)]:
        for j in range(dim[199,14]):
            r = reduce(xor, (cells[200,14,j,i] for i in range(dim[200,14]) if (mask >> i) & 1), 0)
            assert r == ((expected >> j) & 1)
    print("PASS primary R on all five masks in X14")

    edges = {}
    for n,s,i,row in driver["read_columns"](math / "45-no15", ""):
        for d,j,v in row:
            if d == 8:
                edges[n-7,s-1,j,i] = v & 1
    for s, values in [(13,[4,8,16,64,0]), (14,[10,2]), (15,[8,4,0,128,0,0])]:
        assert dim[192,s] == len(values)
        for i, expected in enumerate(values):
            assert sum(edges.get((192,s,i,j),0) << j for j in range(dim[199,s+1])) == expected
    assert dim[185,14] == 5
    assert sum(reduce(xor,(edges.get((185,14,i,j),0) for i in (0,3,4))) << j
               for j in range(dim[192,15])) == 11
    print("PASS primary sigma from degree 192 at 13, 14 and 15 and 185 at 14")
    d2, d3, end = (math / "44-doubling/ordinary28.txt").read_text().split("-1\n")
    assert not end
    assert all(f"191 22 {i} 0" in d2.splitlines() for i in range(4))
    for n,s in [(192,19),(199,26)]:
        assert dim[n,s] == 6
        for i in range(6):
            expected = 6 * (i==0) if n==192 else 32 * (i in (0,1,3))
            suffix = f"1 0 {expected}" if expected else "0"
            assert f"{n} {s} {i} {suffix}" in d2.splitlines()
    lines = d3.splitlines()
    assert all(z in lines for z in ["191 22 1 1 373 1 0", "191 22 2 1 0 1 0",
                                  "191 22 4 0 0", "191 22 8 0 0", "192 19 2 2 0 1 373 2 0"])
    print("PASS shared parameter in the third columns at 22 and 25")


def signed(early):
    lo, hi = primary.stems = (175,205) if early else (177,207)
    first, last = primary.grades = (9,21) if early else (20,32)
    widths = (19,18,16,14,12,10) if early else (19,18,16,14,12,10,8,6)
    folder = math / ("71-unit2" if early else "70-grade21")
    columns = [[n,s,i,sorted(r for r in row if s>first and r[0]<=21 and n+1-r[0]>=lo)]
               for n,s,i,row in driver["read_columns"](folder,"")
               if lo<=n<=hi and first<=s<=last]
    blocks = (folder / "ordinary.txt").read_text().split("-1\n")
    assert len(blocks)==3 and not blocks[2]
    charts = ""
    for g, block in enumerate(blocks[:2], 2):
        for line in block.splitlines():
            n,s = map(int,line.split()[:2])
            if lo<n<=hi and first<=s<=last-g:
                charts += line + "\n"
        charts += "-1\n"
    if early:
        counts = tuple(len(x.splitlines()) for x in charts.split("-1\n")[:2])
        charts = specialize(charts, counts=counts)
        assert charts.count("\n185 12 2 1 1158 8 0\n") == 1
        charts = charts.replace("\n185 12 2 1 1158 8 0\n", "\n185 12 2 0 0\n")
    with tempfile.TemporaryDirectory() as td:
        path = Path(td) / "input"
        alg = primary.Algebra(22)
        with path.open("w") as f:
            driver["tables"](f,alg)
            primary.primary(f,columns,alg,limit=21,charts=charts)
        driver["run"](path,here / "a28sigma14.hpp",stems=primary.stems,grades=primary.grades,
                      widths=widths,max_gap=len(widths),limit=21,extended=True,charts=True,
                      stage_equations=math / "67-chi/refine.hpp")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--window", choices=("early", "late", "primary"))
    args = parser.parse_args()
    if args.window in (None,"primary"):
        primary_check()
    for window in ("early","late"):
        if args.window in (None,window):
            signed(window=="early")

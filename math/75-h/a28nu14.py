"""The nu test at Y14. Run from the repository root."""
from pathlib import Path
import runpy
import tempfile

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent
math = Path("math").resolve()
driver = runpy.run_path(str(math / "54-grade23/replay.py"))
specialize = runpy.run_path(str(math / "69-incoming/replay.py"))["specialize"]
primary = driver["primary"]
folder = math / "45-no15"


def test_primary():
    dim, R = runpy.run_path(str(math / "60-targets15/upper.py"))["compare"]()
    assert dim[203,15] == 7
    for i in range(7):
        assert R[203,15,5,i] == (i in (0,3))
    for i, mask in ((0,13), (5,16)):
        for j in range(dim[199,13]):
            assert R[200,13,j,i] == (mask >> j & 1)
    edges = {}
    for n,s,i,row in driver["read_columns"](folder, ""):
        for d,j,v in row:
            if d in (2,4,8):
                edges[n+1-d,s-1,j,n,i] = v & 1

    def product(n,s,t):
        return [sum(edges.get((n,s,i,t,j),0) << j for j in range(dim[t,s+1]))
                for i in range(dim[n,s])]
    assert product(200,11,207) == [0]
    assert product(199,13,206) == [1,0,0,1,0]
    assert product(200,11,203) == [0]
    assert product(200,13,203) == [0,4,0,40,32,0]
    assert product(199,14,202) == [4,8,0,0,0,32,0,0]
    assert product(199,14,200) == [128,0,0,0,0,0,0,256]
    assert '200 11 0 3 0 16 7 1 8 12' in (folder / "ordinary.txt").read_text().splitlines()
    print("PASS all primary products and comparisons")

def signed():
    lo, hi = primary.stems = (186,212)
    first, last = primary.grades = (9,19)
    widths = (17,16,14,12,10)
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
    counts = tuple(len(x.splitlines()) for x in charts.split("-1\n")[:2])
    charts = specialize(charts, counts=counts)
    with tempfile.TemporaryDirectory() as td:
        path = Path(td) / "input"
        alg = primary.Algebra(22)
        with path.open("w") as f:
            driver["tables"](f,alg)
            primary.primary(f,columns,alg,limit=21,charts=charts)
        driver["run"](path,here / "a28nu14.hpp",stems=primary.stems,grades=primary.grades,
                      widths=widths,max_gap=len(widths),limit=21,extended=True,charts=True,
                      stage_equations=math / "67-chi/refine.hpp")

if __name__=="__main__":
    test_primary()
    signed()

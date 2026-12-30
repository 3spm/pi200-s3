"""The reduction of X15[6] via the product on U(193,14)[3]."""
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
    for n,s,values in [(193,14,[2,0,0,0]),(192,18,[0,4,0,4,4,0,4,0,4])]:
        assert dim[n,s]==len(values)
        for i,mask in enumerate(values):
            for j in range(dim[n-1,s]):
                assert R[n,s,j,i] == (mask >> j & 1)
    edges = {}
    for n,s,i,row in driver["read_columns"](folder, ""):
        for d,j,v in row:
            if d==8:
                edges[n-7,s-1,j,i] = v & 1

    def sigma(n,s):
        return [sum(edges.get((n,s,i,j),0) << j for j in range(dim[n+7,s+1]))
                for i in range(dim[n,s])]
    assert sigma(193,14)==[2,4,40,0]
    second,third,_=(folder/'ordinary.txt').read_text().split('-1\n')
    for n,s in [(193,15),(192,16)]:
        assert all(f'{n} {s} {i} 0' in second.splitlines() for i in range(dim[n,s]))
    assert '192 19 0 1 0 6' in second.splitlines()
    assert '192 18 0 1 0 32' in second.splitlines()
    assert '192 18 1 0' in second.splitlines()
    assert '192 18 2 2 1765 2 1766 2 1 6' in third.splitlines()
    print('PASS sigma, R, and correction columns',flush=True)

def signed():
    folder=math / "71-unit2"
    lo, hi = primary.stems = (175,205)
    first, last = primary.grades = (9,21)
    widths = (19,18,16,14,12,10)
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
    assert charts.count("\n185 12 2 1 1158 8 0\n")==1
    charts = charts.replace("\n185 12 2 1 1158 8 0\n","\n185 12 2 0 0\n")
    with tempfile.TemporaryDirectory() as td:
        path = Path(td) / "input"
        alg = primary.Algebra(22)
        with path.open("w") as f:
            driver["tables"](f,alg)
            primary.primary(f,columns,alg,limit=21,charts=charts)
        hdr=Path(td)/'a28six15.hpp'
        hdr.write_text((here/'a28six15.hpp').read_text().replace('../66-hidden19/',str(math/'66-hidden19')+'/'))
        driver["run"](path,hdr,stems=primary.stems,grades=primary.grades,
                      widths=widths,max_gap=len(widths),limit=21,extended=True,charts=True,
                      stage_equations=math / "67-chi/refine.hpp")

if __name__=="__main__":
    test_primary()
    signed()

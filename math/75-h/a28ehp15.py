"""The short EHP lift on X15[8] from a lift on T14[4]."""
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
    columns=[491,2,0,128,0,128,0,256,0]
    assert (dim[200,15],dim[199,15])==(9,9)
    for i,v in enumerate(columns):
        for j in range(9):
            assert R[200,15,j,i]==(v>>j&1)
    second=(folder/'ordinary.txt').read_text().split('-1\n')[0].splitlines()
    for i in range(9):
        row='1 0 8' if i in (0,6) else '1 6 8' if i==7 else '0'
        assert f'200 15 {i} {row}' in second
    print('PASS R and second columns at 15',flush=True)
    import sys,subprocess
    sys.path.insert(0,str(math/'75-h'))
    import v23
    with tempfile.TemporaryDirectory() as td:
        tmp=Path(td)
        src,alg=tmp/'source',tmp/'alg'
        v23.upper.resolution(src)
        v23.table(alg,12)
        code=(math/'73-doubles/left.cc').read_text().split('    expect(198,28,1,4,8);')[0]
        code=code.replace('top=202, grade=34','top=198, grade=20')
        code+="""
    assert(loc[19][198].size()==6);
    for(I b:{1,2,4,8,16,32})expect(198,19,b,(b&(2|4|32))?4:0);
    cout<<"PASS J at T19 has image the line Y20[4]"<<endl;
}
"""
        subprocess.run([v23.build(code,tmp),alg,src],check=True)

def signed():
    folder=math / "71-unit2"
    lo, hi = primary.stems = (185,208)
    first, last = primary.grades = (11,21)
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
        hdr=Path(td)/'a28ehp15.hpp'
        hdr.write_text((here/'a28ehp15.hpp').read_text().replace('../66-hidden19/',str(math/'66-hidden19')+'/'))
        driver["run"](path,hdr,stems=primary.stems,grades=primary.grades,
                      widths=widths,max_gap=len(widths),limit=21,extended=True,charts=True,
                      stage_equations=math / "67-chi/refine.hpp")

if __name__=="__main__":
    signed()
    test_primary()

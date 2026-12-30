"""Endpoint at 27, the shifted cone, and the ordinary lift in stem 189."""
import argparse
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import json,gzip,runpy
if not __debug__:raise RuntimeError('Keep assertions enabled')
here=Path(__file__).resolve().parent
math=Path.cwd()/'math'
driver=runpy.run_path(str(math/'69-incoming/replay.py'))
primary=driver['primary']
def inputs(stems,grades,limit=21):
    lo,hi=stems;first,last=grades
    data={}; charts=[{},{}]
    for sub,suffix in [('71-unit2',''),('70-grade21',''),('44-doubling','28')]:
        p=math/sub
        for n,s,i,terms in json.loads(gzip.decompress((p/f'primary{suffix}.json.gz').read_bytes())):
            if sub=='44-doubling' or sub=='70-grade21' and s==20:continue
            if lo<=n<=hi and first<=s<=last:
                key=s,n,i
                v=sorted([d,j,m]for d,j,m in terms if s>first and n+1-d>=lo and d<=limit)
                assert data.setdefault(key,v)==v
        for k,block in enumerate((p/f'ordinary{suffix}.txt').read_text().split('-1\n')[:2]):
            for row in block.splitlines():
                n,s,j,*_=map(int,row.split())
                if lo<n<=hi and first<=s<=last-2-k:assert charts[k].setdefault((n,s,j),row)==row
    columns=[[n,s,i,v]for(s,n,i),v in sorted(data.items())]
    chart=''.join('\n'.join(c.values())+'\n-1\n'for c in charts)
    return columns,driver['specialize'](chart,counts=tuple(map(len,charts)))
def source(tmp):
    src=math/'33-secondary'
    for name in ['test.cpp','linear.hpp','tower.hpp','secondary.hpp']:
        s=(src/name).read_text()
        if name=='test.cpp':
            s=s.replace('g==3 ? 500 : g==4 ? 70 : g==5 ? 30 : 12','g==3 ? 160 : g==4 ? 20 : g==5 ? 8 : 4')
        if name=='linear.hpp':
            s=s.replace('const Rows& monomials() const { return factors; }','const Rows& monomials() const { return factors; }\n    const auto& labels() const { return variables; }')
            s=s.replace('shorter.size()>16','shorter.size()>2')
        (tmp/name).write_text(s)
    driver['run'].__globals__['source']=tmp


windows = {
    "endpoint": ((185,209), (19,31), (18,16,14,12,10,8)),
    "bottom": ((178,203), (11,25), (19,18,16,14,12,10,8,6)),
    "cone": ((177,207), (20,32), (19,18,16,14,12,10,8,6)),
}
def comparison():
    sys.path.insert(0,str(math/"60-targets15"))
    import upper
    dims,table=upper.compare()
    assert dims[188,26]==dims[187,26]==3
    assert dims[189,16]>4
    assert all(table[189,16,j,4]==int(j==4) for j in range(dims[188,16]))
    assert all(table[188,26,j,i]==0 for i in (1,2) for j in (0,2))
    print("PASS R on the bottom input and its possible obstructions at 26")
def run(label):
    if label=="primary":
        comparison()
        return
    primary.stems,primary.grades,widths = windows[label]
    # Driver globals persist across the three calculations.
    driver["run"].__globals__["source"]=math/"33-secondary"
    if label=="cone":
        import runpy
        d=runpy.run_path(str(math/"54-grade23/replay.py"))
        primary.stems,primary.grades,_ = windows[label]
        lo,hi=primary.stems
        first,last=primary.grades
        folder=math/"70-grade21"
        cols=[[n,s,i,sorted(r for r in row if s>first and r[0]<=21 and n+1-r[0]>=lo)]
              for n,s,i,row in d["read_columns"](folder,"") if lo<=n<=hi and first<=s<=last]
        chart=""
        for g,block in enumerate((folder/"ordinary.txt").read_text().split("-1\n")[:2],2):
            for line in block.splitlines():
                n,s=map(int,line.split()[:2])
                if lo<n<=hi and first<=s<=last-g:chart+=line+"\n"
            chart+="-1\n"
    else:
        cols,chart = inputs(primary.stems,primary.grades)
    chart = chart.replace("\n185 12 2 1 1158 8 0\n","\n185 12 2 0 0\n")
    with TemporaryDirectory() as td:
        tmp = Path(td)
        if label!="cone":source(tmp)
        path = tmp/"input"
        alg = primary.Algebra(22)
        if label=="cone":
            # Dual Steenrod coefficient from the bottom to the top of
            # the three-cell complex with attachments nu and sigma.
            tests = {(d,i,j):alg.mul(x,y) for d in range(1,12)
                     for i,x in enumerate(alg.base[12-d])
                     for j,y in enumerate(alg.base[d])}
            assert [b for b in range(1<<len(alg.base[12]))
                    if all((v&b).bit_count()%2==int(k==(4,0,0))
                           for k,v in tests.items())] == [16]
        with path.open("w") as f:
            driver["tables"](f,alg)
            primary.primary(f,cols,alg,charts=chart,limit=21)
        h = (here/"a28short.hpp").read_text()
        header = tmp/"report.hpp"
        if label=="cone":
            h=h.replace("// INCLUDE_PREVIOUS_TABLE", "#define check earlier_check\n"+(math/"75-h/a28sigma14.hpp").read_text()+"\n#undef check").replace("// CHECK_PREVIOUS_TABLE","earlier_check(c);")
        header.write_text(h.replace("../66-hidden19/",str(math/"66-hidden19")+"/"))
        driver["run"](path,header,stems=primary.stems,grades=primary.grades,
                      widths=widths,max_gap=len(widths),limit=21,extended=True,
                      charts=True,stage_equations=math/"67-chi/refine.hpp")
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    keys=(*windows,"primary")
    p.add_argument("--window",choices=keys)
    label=p.parse_args().window
    for w in ([label] if label else keys):run(w)

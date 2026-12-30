"""Two ordinary signed projections for the direction at 17. Run at the repository root."""
import argparse, sys
from pathlib import Path
from tempfile import TemporaryDirectory
import json,gzip,runpy
if not __debug__:raise RuntimeError('Keep assertions enabled')
here=Path(__file__).resolve().parent
math=Path.cwd()/'math'
driver=runpy.run_path(str(math/'69-incoming/replay.py'))
primary=driver['primary']
change=runpy.run_path(str(math/'63-lift185/change.py'))['change']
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
            scan='''P.each(d,g+1,2,min(g/2,2),[&](int x,int y) {
                        if(P.cells[x].n<left_stem+g/2)return;
                        if(P.cells[y].n>right_stem-g/2){
                            for(int s=P.cells[x].s+3;s<P.cells[y].s;++s)
                                for(int z:P.group[right_stem][s])if(order.height[z][y])return;
                        }'''
            s=s.replace('P.each(d,g+1,2,g/2,[&](int x,int y) {',scan)
            s=s.replace('if (order.height[x][y]>=4)', 'if (P.cells[x].s<first_grade+p || order.height[x][y]>=4)').replace('if (!keep(x,y)) return;', 'if (P.cells[x].s<first_grade+p || !keep(x,y)) return;')
        if name=='linear.hpp':
            s=s.replace('const Rows& monomials() const { return factors; }','const Rows& monomials() const { return factors; }\n    const auto& labels() const { return variables; }')
            s=s.replace('shorter.size()>16','shorter.size()>2')
        (tmp/name).write_text(s)
    driver['run'].__globals__['source']=tmp

def late_chart(stems,grades,limit=21):
    d=runpy.run_path(str(math/'54-grade23/replay.py'))
    lo,hi=stems
    first,last=grades
    folder=math/'70-grade21'
    cols=[[n,s,i,sorted(r for r in row if s>first and r[0]<=limit and n+1-r[0]>=lo)]
          for n,s,i,row in d["read_columns"](folder,"") if lo<=n<=hi and first<=s<=last]
    chart=""
    for g,block in enumerate((folder/"ordinary.txt").read_text().split("-1\n")[:2],2):
        for line in block.splitlines():
            n,s=map(int,line.split()[:2])
            if lo<n<=hi and first<=s<=last-g:
                chart+=line+"\n"
        chart+="-1\n"
    return cols,chart

def comparison():
    sys.path.insert(0,str(math/'60-targets15'))
    import upper
    dims,t=upper.compare()
    assert dims[188,23]==4 and dims[192,22]==4
    assert all(t[188,23,j,1]==t[188,23,j,2] for j in range(dims[187,23]))
    assert all(t[192,22,2,i]==0 for i in range(dims[192,22]))
    print("PASS R on the two initial obstructions",flush=True)

def run(kind):
    limit=21
    if kind=="early":
        stems,grades,widths=(178,202),(11,24),(19,18,16,14,12,10,8,6)
        raw,chart=inputs(stems,grades)
        shifts=((189,16,1,91),(189,16,2,386),(192,18,8,72))
        cols,charts=change(raw,chart,*shifts)
        assert change(cols,charts,*reversed(shifts))==(raw,chart)
        name="a28low17.hpp"
    else:
        comparison()
        stems,grades,widths=(177,207),(20,32),(19,18,16,14,12,10,8,6)
        cols,charts=late_chart(stems,grades)
        name="a28bridge17.hpp"
    primary.stems,primary.grades=stems,grades
    alg=primary.Algebra(22)
    if kind=="early":
        tests={(d,i,j):alg.mul(x,y) for d in range(1,12)
               for i,x in enumerate(alg.base[12-d])
               for j,y in enumerate(alg.base[d])}
        assert [b for b in range(1<<len(alg.base[12]))
                if all((v&b).bit_count()%2==int(k==(4,0,0))
                       for k,v in tests.items())]==[16]
    driver["run"].__globals__["source"]=math/"33-secondary"
    with TemporaryDirectory()as temp:
        tmp=Path(temp)
        if kind=="early":
            source(tmp)
        header=tmp/'report.hpp'
        h=(here/name).read_text()
        header.write_text(h.replace('../66-hidden19/',str(math/'66-hidden19')+'/'))
        path=tmp/'input'
        with path.open('w')as f:
            driver["tables"](f,alg)
            primary.primary(f,cols,alg,charts=charts,limit=limit)
        driver["run"](path,header,stems=stems,grades=grades,widths=widths,max_gap=len(widths),
                      limit=limit,extended=True,charts=True,stage_equations=math/'67-chi/refine.hpp')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    windows=("early","bridge")
    parser.add_argument("--window",choices=windows)
    label=parser.parse_args().window
    for kind in ((label,) if label else windows):
        run(kind)

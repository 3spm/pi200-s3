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
            # Compatible shifted tracks. Evaluate every pair at the
            # original placement. All shifted differences are zero.
            for u,v in [
                    ('s.solve(true,l);',''),
                    ('for (int p=0; p<=max_gap-2; ++p) {','for (int p=0; p==0; ++p) {'),
                    ('if (h==1) p=0;','p=0;'),
                    ('for (int p=0; p<=max_gap-g; ++p) stage(g,p);','stage(g,0);')]:
                assert s.count(u)==1
                s=s.replace(u,v)

            s=s.replace('g==3 ? 500 : g==4 ? 70 : g==5 ? 30 : 12','g==3 ? 160 : g==4 ? 20 : g==5 ? 8 : 4')
            scan='''P.each(d,g+1,2,min(g/2,2),[&](int x,int y) {
                        if(P.cells[x].n<left_stem+g/2)return;
                        if(P.cells[y].n>right_stem-g/2){
                            for(int s=P.cells[x].s+3;s<P.cells[y].s;++s)
                                for(int z:P.group[right_stem][s])if(order.height[z][y])return;
                        }'''
            s=s.replace('P.each(d,g+1,2,g/2,[&](int x,int y) {',scan)
        if name=='linear.hpp':
            s=s.replace('shorter.size()>16','shorter.size()>2')
        (tmp/name).write_text(s)
    driver['run'].__globals__['source']=tmp
def run():
    stems, grades = (188,214), (19,33)
    widths = (19,18,17,16,15,14,13,11,9)
    limit,stage = 21,'67-chi/refine.hpp'
    primary.stems,primary.grades=stems,grades
    raw,chart=inputs(stems,grades,limit)
    shifts=((200,21,16,18),(200,23,4,12),(199,28,4,6),(204,29,16,24),(199,19,1,23))
    columns,charts=change(raw,chart,*shifts)
    assert change(columns,charts,*reversed(shifts))==(raw,chart)
    alg=primary.Algebra(max(22,limit))
    with TemporaryDirectory() as td:
        tmp=Path(td)
        source(tmp)
        header=tmp/'report.hpp'
        h=(here/'a28translate19.hpp').read_text()
        header.write_text(h.replace('../66-hidden19/',str(math/'66-hidden19')+'/'))
        path=tmp/'input'
        with path.open('w')as f:
            driver['tables'](f,alg);primary.primary(f,columns,alg,charts=charts,limit=limit)
        driver['run'](path,header,stems=stems,grades=grades,widths=widths,max_gap=len(widths),limit=limit,extended=True,charts=True,stage_equations=math/stage)
if __name__=='__main__':run()

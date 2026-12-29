# Provisional diagnostic. Both signed windows have unresolved mismatches.
"""Signed ordinary windows for the left product at 15."""
from pathlib import Path
import runpy,sys,tempfile,gzip,json
if not __debug__:raise RuntimeError('Keep assertions enabled')
math=Path.cwd()/'math'
here=Path(__file__).resolve().parent
def signed(tag,lo,hi,a,b,w,g):
    dr=runpy.run_path(str(math/'54-grade23/replay.py'))
    p=dr['primary']
    p.stems,p.grades=(lo,hi),(a,b)
    widths=(w,)+tuple(w-1-2*i for i in range(g-1))
    col,charts=dr['combined']()
    specialize=runpy.run_path(str(math/'69-incoming/replay.py'))['specialize']
    charts=specialize(charts,counts=tuple(len(p.splitlines()) for p in charts.split('-1\n')[:2]))
    p.stems,p.grades=(lo,hi),(a,b)
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        path=tmp/'input'
        alg=p.Algebra(22)
        with path.open('w') as fp:
            dr['tables'](fp,alg)
            p.primary(fp,col,alg,charts=charts,limit=21)
        header=tmp/'j.hpp'
        header.write_text((here/'a28j15.hpp').read_text()+(here/('a28j15'+tag+'.hpp')).read_text())
        dr['run'](path,header,stems=p.stems,grades=p.grades,widths=widths,max_gap=g,
                  extended=True,limit=21,charts=True,stage_equations=math/'67-chi/refine.hpp')
if __name__=='__main__':
    if len(sys.argv)==1 or sys.argv[1]=='early':
        signed('early',187,207,12,23,19,8)
    if len(sys.argv)==1 or sys.argv[1]=='late':
        signed('late',184,207,19,30,18,8)

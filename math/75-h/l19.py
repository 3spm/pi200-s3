"""Two lifts of the last possible degree-202 symbols at filtration 19."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import a28translate19 as tr
import jx19

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
math = here.parent

def window(grades):
    stems = (190,208)
    widths = (14,12,10,8,6,4)
    limit = 16
    tr.primary.stems, tr.primary.grades = stems, grades
    columns, charts = tr.inputs(stems,grades,limit)
    if grades[0]==17:
        args = (201,22,2,10)
        L,C = tr.change(columns,charts,args)
        assert tr.change(L,C,args)==(columns,charts)
        columns,charts=L,C
    alg = tr.primary.Algebra(22)
    with TemporaryDirectory() as d:
        tmp = Path(d)
        tr.source(tmp)
        header = tmp/'report.hpp'
        base = (here/'a28value13.hpp').read_text().split('// The scalar and Sq^1')[0]
        assert base.count('max_gap==9')==1
        base = base.replace('max_gap==9','max_gap==6')
        header.write_text(f'#include "{math}/66-hidden19/sigma_common.hpp"\n'+
                          base+'}\n'+(here/'l19.hpp').read_text())
        path = tmp/'input'
        with path.open('w') as f:
            tr.driver['tables'](f,alg)
            tr.primary.primary(f,columns,alg,charts=charts,limit=limit)
        tr.driver['run'](path,header,stems=stems,grades=grades,widths=widths,max_gap=6,
                         limit=limit,extended=True,charts=True,
                         stage_equations=math/'67-chi/refine.hpp')

def primary_R(d):
    src = jx19.prepare(d)
    alg = d/'alg'
    jx19.v23.table(alg,16)
    c = (math/'57-moore/compare.cc').read_text()
    c = jx19.edit(c,'if((x.n>=ceilingN',
                  'if(d+(x.i>=1000)>12 && (n<186 || x.s<12))return;\n if((x.n>=ceilingN')
    c = jx19.edit(c,'x.s>20','x.s>25')
    out = d/'r'
    subprocess.run([jx19.v23.build(c,d),alg,src,src,'213','25','16','4','1','212',out],check=True)
    rows = jx19.v23.upper.comparison.read(out)
    for i in [1,5]:
        assert {j:r for (n,s,j,k),r in rows.items()
                if (n,s,k)==(199,18,i) and j<1000 and j<2}=={0:0,1:0}
    print("PASS R on Y18[2] and Y18[32] has no bits 1 or 2")

if __name__=='__main__':
    window((14,22))
    window((17,25))
    with TemporaryDirectory() as d:
        primary_R(Path(d))

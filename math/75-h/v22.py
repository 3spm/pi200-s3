"""Moore coextension through grade 28 and four primary comparisons."""
from pathlib import Path
from tempfile import TemporaryDirectory
import runpy
import subprocess
import v23

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent


def signed(tmp):
    m = runpy.run_path(str(here.parent/'60-incoming32'/'replay.py'))
    change = runpy.run_path(str(here.parent/'63-lift185'/'change.py'))['change']
    primary = m['primary']
    stems = primary.stems = (183,209)
    grades = primary.grades = (18,28)
    cols,chart = m['inputs']('44-doubling','28',1234)
    basis = [(200,21,16,18),(200,23,4,12)]
    data = change(cols,chart,*basis)
    widths = (17,16,14,12,10,8,6)
    path = tmp/'signed.input'
    with path.open('w') as f:
        alg = primary.Algebra(22)
        m['tables'](f,alg)
        primary.primary(f,data[0],alg,charts=data[1])
    m['run'](path,here/'v22.hpp',stems=stems,grades=grades,widths=widths,
             max_gap=len(widths),extended=True,charts=True)


def primary(tmp):
    src,wide,alg,out = [tmp/t for t in ('res','wide','alg','out')]
    v23.upper.resolution(src)
    v23.widen(src,wide)
    v23.table(alg,16)
    c = v23.j34.comparison()
    def edit(a,b):
        nonlocal c
        assert c.count(a)==1
        c = c.replace(a,b)
    edit('ceilingN=200; ceilingS=34','ceilingN=201; ceilingS=35')
    edit('M==12','M==16')
    edit('if(x.n-d<3)return;',
         'if(x.n-d<3||(d>=12&&(x.n-d<183||x.s<10)))return;')
    edit('d<=M;++d)feed(i,d);',
         'd<=M;++d)if(d<=12||(Q[i].n+1-d>=183&&Q[i].s>=11))feed(i,d);')
    lin = v23.data/'lin38.res'
    subprocess.run([v23.build(c,tmp),alg,wide,lin,out,'1'],check=True)
    a = v23.upper.comparison.read(out)
    _,labels,_ = v23.rows(lin)
    for n,s,j in [(199,21,0),(199,24,1),(200,20,0),(201,23,2)]:
        dest = [i for t,u,i in labels if (t,u)==(n-5,s-1)]
        assert dest and all(a[n,s,i,j]==0 for i in dest)
    print("PASS primary stable H on Y21[1], Y24[2], X20[1], Z23[4]",flush=True)


if __name__=='__main__':
    with TemporaryDirectory() as td:
        primary(Path(td))
        signed(Path(td))

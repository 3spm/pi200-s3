"""Check the right eta comparison for Hopf preimages starting at 23."""
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent
m = runpy.run_path(str(here.parent/'60-incoming32/replay.py'))
sys.path.insert(0,str(here.parent/'63-lift185'))
from change import change
import stable


def eta():
    primary = m['primary']
    stems = primary.stems = (183,209)
    grades = primary.grades = (18,27)
    columns, chart = m['inputs']('44-doubling','28',1115)
    basis = [(200,21,16,18),(200,23,4,12)]
    data = change(columns,chart,*basis)
    assert change(*data,*reversed(basis)) == (columns,chart)
    widths = (17,16,14,12,10)
    with TemporaryDirectory() as tmp:
        path = Path(tmp)/'input'
        alg = primary.Algebra(22)
        with path.open('w') as f:
            m['tables'](f,alg)
            primary.primary(f,data[0],alg,charts=data[1])
        m['run'](path,here/'hopf24.hpp',stems=stems,grades=grades,
                 widths=widths,max_gap=len(widths),extended=True,charts=True)
    sphere = stable.Resolution(stable.res/'lin38.res',195,196)
    assert [sum(1 << j for n,s,j in sphere.rows[196,22]
                if sphere.d[n,s,j].get(x,0) & 1)
            for x in sphere.rows[195,21]] == [0,0,2,0,0]
    print('PASS stable eta out of S(195,21)')


if __name__=='__main__':
    eta()

"""Check a stable incoming obstruction at (194,31) and its possible sources."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent/'74-theory'))
import j34
import moore


def primary():
    with TemporaryDirectory() as td:
        src,alg,cc,exe,out = (Path(td)/n for n in ('res','alg','main.cc','check','out'))
        cc.write_text(j34.comparison())
        up = j34.upper
        up.resolution(src)
        up.comparison.powers(alg,up.Algebra(12))
        root = up.comparison.data
        subprocess.run(['c++','-std=c++17','-O3','-I',root/'baer',cc,'-o',exe],check=True)
        subprocess.run([exe,alg,src,root/'lin38.res',out,'1'],check=True)
        c = up.comparison.read(out)
        assert [c[199,32,j,1]^c[199,32,j,2] for j in [0,2,3]] == [0,1,1]
        print('PASS stabilized H on Y32[6] gives 12 modulo 2',flush=True)
    st = moore.st
    p = st.Product.__new__(st.Product)
    p.S = p.M = st.Resolution(st.res/'lin38.res')
    p.A = st.Algebra(21)
    assert len(p.S.rows[8,3]) == 1 and p.multiply(186,28,1,8,3)==12
    print('PASS c0 times S(186,28)[1] is S(194,31)[12]',flush=True)


def signed():
    widths = moore.widths
    with TemporaryDirectory() as td:
        path = Path(td)/'input'
        moore.write(path)
        moore.st.run(path,here/'a32early.hpp',stems=moore.stems,grades=moore.grades,
                     widths=widths,max_gap=len(widths),extended=True)


if __name__=='__main__':
    primary()
    signed()

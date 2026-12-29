"""Early relative stable Hopf symbols for the obstruction at 29."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import moore
import v23

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent


def primary(tmp):
    src,alg,out = [tmp/n for n in ('res','alg','out')]
    dim = v23.upper.resolution(src)
    v23.table(alg,12)
    c = v23.j34.comparison().replace('ceilingN=200; ceilingS=34','ceilingN=201; ceilingS=22')
    subprocess.run([v23.build(c,tmp),alg,src,v23.data/'lin38.res',out,'1'],check=True)
    a = v23.upper.comparison.read(out)
    for s,n,m in [(13,6,5),(16,4,9),(17,7,8),(18,5,5)]:
        assert dim[200,s]==n
        for i in range(n):
            if s==18 and i==1:
                continue
            assert all(a[200,s,j,i]==0 for j in range(m))
    print("PASS primary stabilized H on X13, X16, X17 and X18 except unit 2",flush=True)


def signed(tmp):
    st = moore.st
    st.stems = (170,198)
    st.grades = (8,24)
    widths = (16,15,13,11,9)
    path = tmp/'stable'
    with path.open('w') as f:
        st.tables(f,st.Algebra(22))
        st.primary(f,st.Resolution(st.res/'lin38.res'))
    st.run(path,here/'a29low.hpp',stems=st.stems,grades=st.grades,widths=widths,
           max_gap=len(widths),extended=True)


if __name__=='__main__':
    with TemporaryDirectory() as td:
        primary(Path(td))
        signed(Path(td))

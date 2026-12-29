"""Verify the stable double test for a partial lift starting in layer 21."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import subprocess
if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
math = here.parent
sys.path[:0] = [str(math/'74-theory'), str(math/'41-incoming37')]
import j34
from j34 import upper
import stable


def primary():
    root = upper.comparison.data
    with TemporaryDirectory() as td:
        src,alg,cc,exe,out = (Path(td)/n for n in ('res','alg','main.cc','check','out'))
        dim = upper.resolution(src)
        upper.comparison.powers(alg,upper.Algebra(12))

        def build(text, *args):
            cc.write_text(text)
            subprocess.run(['c++','-std=c++17','-O2','-I',root/'baer',cc,'-o',exe],check=True)
            subprocess.run([exe,alg,src,*args],check=True)

        J = (math/'73-doubles/left.cc').read_text().split('    expect(198,28,1,4,8);')[0]
        J = J.replace('top=202, grade=34','top=201, grade=25')
        build(J + """
    for(I b:{1,2,4,8,16}) expect(199,21,b,0);
    cout<<"PASS J on Y21"<<endl;
}
""")
        assert dim[199,21]==5 and dim[201,20]==6
        H = j34.comparison().replace('ceilingN=200; ceilingS=34','ceilingN=201; ceilingS=25')
        for method,n,s in [('0',199,21),('1',201,20)]:
            build(H,root/'lin38.res',out,method)
            col = upper.comparison.read(out)
            A=[[col[n,s,i,j]for i in range(5 if n==199 else 7)]for j in range(dim[n,s])]
            if n==199:
                assert all(row==[0]*5 for row in A[1:])
            else:
                assert all(row[:4]==[0]*4 and row[5]==0 for row in A)
        print("PASS stabilization on Y21 without unit 1 and stabilized H on Z20")


def signed():
    stable.stems=(175,198)
    stable.grades=(13,28)
    widths=(13,12,10,8,6,4)
    with TemporaryDirectory() as td:
        path=Path(td)/'input'
        with path.open('w')as f:
            stable.tables(f,stable.Algebra(22))
            stable.primary(f,stable.Resolution(stable.res/'lin38.res'))
        stable.run(path,here/'adjhopf24.hpp',stems=stable.stems,grades=stable.grades,
                   widths=widths,max_gap=len(widths),extended=True)


if __name__=="__main__":
    primary()
    signed()

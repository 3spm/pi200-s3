"""The stabilization of the ordinary layer at 23 misses unit 1."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(Path.cwd()/'math'/'74-theory'))
import j34
from j34 import upper


def main():
    with TemporaryDirectory() as td:
        src,alg,cc,exe,out=(Path(td)/name for name in ('res','alg','main.cc','check','out'))
        cc.write_text(j34.comparison().replace('ceilingN=200; ceilingS=34',
                                               'ceilingN=200; ceilingS=25'))
        d=upper.resolution(src)
        upper.comparison.powers(alg,upper.Algebra(12))
        data=upper.comparison.data
        subprocess.run(['c++','-std=c++17','-O3','-I',data/'baer',cc,'-o',exe],check=True)
        subprocess.run([exe,alg,src,data/'lin38.res',out,'0'],check=True)
        c=upper.comparison.read(out)
        assert d[200,23]==5 and all(c[200,23,0,i]==0 for i in range(5))
        assert d[199,21]==5 and all(c[199,21,j,i]==0 for j in range(5) for i in range(1,5))
        print('PASS stabilization on the specified units of Y21 and on X23 bit 1')


if __name__=='__main__':
    main()

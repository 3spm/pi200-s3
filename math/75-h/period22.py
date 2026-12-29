"""Test the five-sphere comparison on all symbols of grade 22."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent
import v23


def main():
    with TemporaryDirectory() as td:
        tmp = Path(td)
        src, alg, out = (tmp/name for name in ('res','alg','out'))
        dim = v23.upper.resolution(src)
        assert dim[199,23]==1 and dim[201,22]==5 and dim[201,23]==6
        v23.table(alg,12)
        c = (here.parent/'73-doubles'/'left.cc').read_text().split('    expect(198,28')[0]
        c += """
    expect(200,21,2,0,4);
}
"""
        subprocess.run([v23.build(c,tmp),alg,src],check=True)
        print("PASS J(X21[2]) supported on Z22[4]",flush=True)
        c = v23.j34.comparison().replace('ceilingN=200; ceilingS=34','ceilingN=201; ceilingS=36')
        subprocess.run([v23.build(c,tmp),alg,src,v23.data/'lin38.res',out,'1'],check=True)
        a = v23.upper.comparison.read(out)
        assert a[201,22,1,2]==1
        assert all(a[201,23,i,j]==0 for i in (0,2,3) for j in range(6))
        assert [a[201,23,1,j] for j in (0,1,3,4,5)]==[0,0,0,1,1]
        print("PASS stable H(Z22[4]) has bit 2 and stable H(Z23) spans 2",flush=True)

    rows = (here.parent/'44-doubling'/'ordinary28.txt').read_text().split('-1\n')[0]
    assert [200,21,1,1,0,1] in [list(map(int,L.split())) for L in rows.splitlines()]
    print("PASS d2 X21[2] = Y23[1]")


if __name__ == '__main__':
    main()

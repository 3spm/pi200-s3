"""The two Moore comparisons for the rank at 18."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('Keep assertions enabled')
here = Path(__file__).resolve().parent
base = Path.cwd()/'math/75-h'
sys.path.insert(0, str(base))
import eta36
import h30B


def primary(dim, rows):
    t = rows[198,14,1002,2]

    def col(n,s,k,j,mask):
        v = t if k==1 and (mask>>j)&1 else 0
        for i in range(dim[n,s]):
            if (mask>>i)&1:
                v ^= rows[n,s,1000*k+j,i]
        return v

    assert col(200,34,0,5,6)==col(200,34,1,1,6)==1
    assert col(200,35,0,0,21)==col(200,35,0,4,21)==1
    assert col(200,35,1,0,21)==0
    for i in range(dim[200,36]):
        assert col(200,36,0,3,1<<i)==0
    for k in (0,1):
        for j in range(dim[199+k,35]):
            if k!=1 or j!=6:
                assert col(200,35,k,j,32)==0
    print('PASS normalized Moore lift of X34[6], terminal 32 and the R row at Y36[8]')


def signed():
    with TemporaryDirectory() as td:
        eta36.here = Path(td)
        (Path(td)/'eta36.hpp').write_text(f'#include "{here}/rank18cs.hpp"\n')
        eta36.high()


if __name__=='__main__':
    for tag in sys.argv[1:] or ['signed','primary']:
        if tag=='signed':
            signed()
        else:
            assert tag=='primary'
            primary(*h30B.comparison(36))

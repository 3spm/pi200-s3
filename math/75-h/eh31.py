"""Test the five-sphere obstruction from X31 in the ordinary and stable bases."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys, subprocess
if not __debug__:
    raise RuntimeError("Keep assertions enabled")
sys.path.insert(0, str(Path.cwd()/'math/75-h'))
import pdouble
from jx19 import v23
from pdouble import upper, j34

def primary(t):
    src,alg,out=(t/v for v in ('res','alg','data'))
    upper.resolution(src)
    v23.table(alg,12)
    cc=j34.comparison().replace("ceilingN=200; ceilingS=34","ceilingN=201; ceilingS=35")
    exe=v23.build(cc,t)
    def matrix(mode):
        subprocess.run([exe,alg,src,upper.comparison.data/'lin38.res',out,str(mode)],check=True)
        return upper.comparison.read(out)
    h=matrix(1)
    for m in (3,5,6):
        row=[0]*6
        for i in range(3):
            if m & 1<<i:
                for j in range(6):
                    row[j]^=h[200,31,j,i]
        assert row[3]==int(m!=6) and not any(row[k] for k in [0,2,4,5])
    s=matrix(0)
    for j in range(5):
        for i in range(5):
            if j!=3 or i not in (1,2):
                assert not s[199,28,j,i]
    print("PASS stable Hopf image X31[3,5,6] modulo 2 and full stabilization support on Y28",flush=True)
def stable(tmp):
    e=pdouble.e
    e.stems=(172,205)
    e.grades=(23,35)
    e.widths=(17,16,14,12,10,8)
    pdouble.prepare(tmp)
    p=tmp/'eh31.hpp'
    h=Path.cwd()/'math/66-hidden19/sigma_common.hpp'
    a=(Path.cwd()/'math/75-h/pdouble.hpp').read_text().replace('_SIGMA_',str(h))
    pre='    t.column(cell(197,26,2),196,28,8);\n'
    assert a.count('    List O')==1
    p.write_text(a.replace('    List O',pre+'    List O'))
    e.run(p)
    print("PASS stable second boundary U28[8] and obstruction to lifting the double to 33",flush=True)
if __name__=='__main__':
    with TemporaryDirectory()as d:
        primary(Path(d))
    with TemporaryDirectory()as d:
        stable(Path(d))

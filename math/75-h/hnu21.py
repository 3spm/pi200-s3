"""Stable initial ν comparison and its continuation through grade 29."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(Path.cwd()/'math/75-h'))
from ninth_symmetry import estables, prepare

def check_track():
    A=estables.st.Algebra(10)
    b=A.base[1][0]
    c=A.base[3][0]
    q=A.base[4][1]
    id=A.base[0][0]
    assert A.mul(c,b)==2 and A.mul(b,c)==0
    z=A.secprod([(c,b)]+[(q,id)]*3,4)
    assert A.obstruction(b,z)==2
    print("PASS section correction has zero Sq⁴ component",flush=True)

def main():
    check_track()
    with TemporaryDirectory() as td:
        tmp=Path(td)
        prepare(tmp)
        p=tmp/'hnu21.hpp'
        data=(here/p.name).read_text()
        header=estables.here.parent/'66-hidden19'/'sigma_common.hpp'
        assert header.is_file()
        p.write_text(data.replace('../66-hidden19/sigma_common.hpp',str(header)))
        estables.run(p)

if __name__=='__main__':main()

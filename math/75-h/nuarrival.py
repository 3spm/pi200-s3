from pathlib import Path
import sys
sys.path.insert(0,str(Path.cwd()/'math/75-h'))
from ninth_symmetry import estables as e

def nu_track():
    A=e.st.Algebra(9)
    def a(d,j=0):return A.base[d][j]
    id,h,k,l=a(0),a(1),a(2),a(3)
    b=[l,a(3,1)]
    q,r=a(4,1),a(5,1)
    assert A.mul(k,h)==3 and A.mul(l,h)==2
    assert (A.mul(b[0],k)^A.mul(b[1],k))==2
    assert A.mul(h,l)==0 and A.mul(h,h)==0 and A.mul(k,k)==2
    assert (A.mul(k,b[0])^A.mul(k,b[1]))==0
    assert (A.mul(b[0],l)^A.mul(b[1],l))==0
    z=A.secprod([(l,h)]+[(q,id)]*3,4)
    assert A.obstruction(b[0],z)^A.obstruction(b[1],z)==0
    z=A.secprod([(i,k)for i in b]+[(r,id)]*3,5)
    assert A.obstruction(k,z)==0
    z=A.secprod([(k,h)]+[(i,id)for i in b]*3,3)
    assert A.obstruction(k,z)==0
    z=A.secprod([(h,h)],2)
    assert A.obstruction(l,z)==0
    print('PASS section corrections into X22[8]')

def main():
    from tempfile import TemporaryDirectory
    import a32eta20 as old
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    nu_track()
    here=Path(__file__).resolve().parent
    with TemporaryDirectory() as td:
        root=Path(td)
        h=(old.here/'a32eta20.hpp').read_text()
        key='void check(const Computation& c) {'
        assert h.count(key)==1
        h=h.replace(key,'void check_eta_original(const Computation& c) {')
        h+='\n'+(here/'nuarrival.hpp').read_text()
        h+='''
void check(const Computation& c) {
    check_eta_original(c);
    if (ETA_PHASE==2)nuarrival::run(c);
}
'''
        (root/'a32eta20.hpp').write_text(h)
        old.here=root
        old.main()
if __name__=='__main__':main()

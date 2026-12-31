"""Signed reduction of the stable eta projections at 20 and 21."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

def main():
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    sys.path.insert(0,str(Path.cwd()/'math/75-h'))
    import a32eta20 as old
    here=Path(__file__).resolve().parent
    with TemporaryDirectory() as td:
        root=Path(td)
        h=(old.here/'a32eta20.hpp').read_text()
        key='void check(const Computation& c) {'
        assert h.count(key)==1
        h=h.replace(key,'void check_eta_original(const Computation& c) {')
        h+='\n'+(here/'etaoutput.hpp').read_text()
        h+='''
void check(const Computation& c) {
    check_eta_original(c);
    if (ETA_PHASE==2)etaoutput::run(c);
}
'''
        (root/'a32eta20.hpp').write_text(h)
        old.here=root
        old.main()
if __name__=='__main__':main()

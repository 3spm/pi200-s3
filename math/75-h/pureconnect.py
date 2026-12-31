"""Run from the ledger root with Python assertions enabled, or pass that root."""
from pathlib import Path
import os,runpy,sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here=Path(__file__).resolve().parent
if len(sys.argv)>1:
    os.chdir(sys.argv[1])
base=Path('math/75-h').resolve()

def signed():
    d=runpy.run_path(str(base/'compat.py'))
    orig=d['original']
    def stage(path,header,**kwargs):
        assert header==base/'compat.hpp'
        inc=path.parent/'pureconnect_driver.hpp'
        inc.write_text('#define check check_compat\n'
                       f'#include "{header}"\n#undef check\n'
                       f'#include "{here}/pureconnect.hpp"\n'
                       'void check(const Computation& c){check_compat(c);pureconnect(c);}\n')
        orig.__globals__['source']=path.parent
        orig(path,inc,**kwargs)
    d['replay'].__globals__['original']=stage
    d['driver']['run']=d['replay']
    d['base']['main'].__globals__['inputs']=d['inputs']
    d['base']['main']()

if __name__=='__main__':
    signed()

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
        inc=path.parent/'moore18_driver.hpp'
        inc.write_text('#define check check_compat\n'
                       f'#include "{header}"\n#undef check\n'
                       f'#include "{here}/moore18.hpp"\n'
                       'void check(const Computation& c){check_compat(c);moore18(c);}\n')
        orig.__globals__['source']=path.parent
        orig(path,inc,**kwargs)
    d['replay'].__globals__['original']=stage
    d['driver']['run']=d['replay']
    d['base']['main'].__globals__['inputs']=d['inputs']
    d['base']['main']()

if __name__=='__main__':
    dim,R=runpy.run_path(str(base.parent/"60-targets15/upper.py"))["compare"]()
    assert (dim[201,18],dim[200,18])==(8,5)
    for i,v in enumerate((17,0,24,16,0,0,0,0)):
        for j in range(5):
            assert R[201,18,j,i]==(v>>j&1)
    print("PASS primary R at Z18",flush=True)
    signed()

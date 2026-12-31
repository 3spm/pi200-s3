"""Verify the two-coefficient test for the double at filtration 21."""
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError('Keep assertions enabled')
here = Path(__file__).resolve().parent
a = runpy.run_path(str(Path('math/75-h/a28T14.py').resolve()))
driver = a['driver']
original = driver['run']

def replay(path,header,**kwargs):
    # The a28T14 driver installs its modified source on the active runner.
    # Forward that exact path to the wrapped high_driver runner as well.
    assert source==path.parent
    original.__globals__['source']=source
    wrapper=path.parent/'early21.hpp'
    wrapper.write_text('#define check check198\n#include "' + str(header) + '"\n#undef check\n'
                       '#include "' + str(here/'check32.hpp') + '"\n'
                       '#include "' + str(here/'check38.hpp') + '"\n'
                       '#include "' + str(here/'in21.hpp') + '"\n'
                       '#include "' + str(here/'c21test.hpp') + '"\n'
                       'void check(const Computation& c){check198(c);check32(c);check38(c);in21(c);c21test(c);}\n')
    original(path,wrapper,**kwargs)

if __name__=='__main__':
    driver['run']=replay
    a['main']()

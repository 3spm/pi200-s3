"""Compare the two late symbols before and after adjoining 20 through 22."""
from pathlib import Path
from tempfile import TemporaryDirectory
import h30sigma

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
if __name__=='__main__':
    with TemporaryDirectory() as d:
        f = Path(d)/'l20.hpp'
        # Use just the Boolean arithmetic from the earlier calculation.
        base = (here/'a28value13.hpp').read_text().split('// The scalar and Sq^1')[0]
        assert base.count('assert(max_gap==9)')==1
        base = base.replace('assert(max_gap==9)','assert(max_gap==16)')
        f.write_text(f'#include "{here.parent}/66-hidden19/sigma_common.hpp"\n'+
                     base+'}\n'+(here/'l20.hpp').read_text())
        h30sigma.main(f)

"""A right product of the symbol at 21 and the projection at 33."""
from pathlib import Path
from tempfile import TemporaryDirectory
import h30sigma

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
if __name__=='__main__':
    with TemporaryDirectory() as d:
        f = Path(d)/'e21edge.hpp'
        # Use just the Boolean arithmetic from the earlier calculation.
        base = (here/'a28value13.hpp').read_text().split('// The scalar and Sq^1')[0]
        assert base.count('assert(max_gap==9)')==1
        base = base.replace('assert(max_gap==9)','assert(max_gap==16)')
        f.write_text(f'#include "{here.parent}/66-hidden19/sigma_common.hpp"\n'+
                     base+'}\n'+(here/'e21edge.hpp').read_text())
        h30sigma.main(f)

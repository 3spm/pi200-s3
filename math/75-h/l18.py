"""Persistence of the second coordinate after adjoining down to 18."""
from pathlib import Path
from tempfile import TemporaryDirectory
import h30sigma

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
if __name__=='__main__':
    # The two blocks use unit indices and masks, respectively.
    text=(here.parent/'45-no15/ordinary.txt').read_text()
    d2,d3,end=text.split('-1\n')
    assert not end
    def rows(blk,n,s):
        for ln in blk.splitlines():
            a,b,*u=map(int,ln.split())
            if (a,b)==(n,s):
                yield u
    assert [3,0] in rows(d2,203,15)
    assert [8,1,1251,16,0] in rows(d3,203,15)
    assert all(v[1:]==[0] for v in rows(d2,203,16))
    with TemporaryDirectory() as d:
        f = Path(d)/'l18.hpp'
        # Use just the Boolean arithmetic from the earlier calculation.
        base = (here/'a28value13.hpp').read_text().split('// The scalar and Sq^1')[0]
        assert base.count('assert(max_gap==9)')==1
        base = base.replace('assert(max_gap==9)','assert(max_gap==16)')
        f.write_text(f'#include "{here.parent}/66-hidden19/sigma_common.hpp"\n'+
                     base+'}\n'+(here/'l18.hpp').read_text())
        h30sigma.main(f)

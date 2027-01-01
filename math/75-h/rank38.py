"""Check both eta lifts, the earlier reductions and the two-cone relation together."""
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError('Keep assertions enabled')
here = Path(__file__).resolve().parent
base = Path('math/75-h').resolve()


def ordinary():
    d = runpy.run_path(str(base/'compat.py'))
    run = d['original']
    def test(path, header, **kwargs):
        assert header == base/'compat.hpp'
        inc = path.parent/'rank38_check.hpp'
        # Keep all readings in one signed diagram. The changed square-product
        # test (y20sig.py) is used only for statements about actual maps.
        inc.write_text(f'''#include "{base.parent}/66-hidden19/sigma_common.hpp"
#include "{base}/a28value13.hpp"
#include "{base}/erinput.hpp"
#include "{base}/er18.hpp"
#include "{here}/rank38.hpp"
#include "{here}/q38low.hpp"
namespace qd38 {{
#include "{here}/qd38.hpp"
}}
void check(const Computation& c){{
    erinput(c);
    er18(c);
    rank38(c);
    q38::low(c);
    qd38::check(c);
}}
''')
        run.__globals__['source'] = path.parent
        assert 's.solve(true,l);' not in (path.parent/'test.cpp').read_text()
        run(path, inc, **kwargs)
    d['replay'].__globals__['original'] = test
    d['driver']['run'] = d['replay']
    d['base']['main'].__globals__['inputs'] = d['inputs']
    d['base']['main']()


if __name__ == '__main__':
    ordinary()

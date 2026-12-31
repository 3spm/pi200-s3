"""Check the right eta product on the initial symbol 38 at grade 13."""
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
        inc = path.parent/'ercheck.hpp'
        inc.write_text(f'#include "{base.parent}/66-hidden19/sigma_common.hpp"\n'
                       f'#include "{here}/erinput.hpp"\n'
                       'void check(const Computation& c){erinput(c);}\n')
        run.__globals__['source'] = path.parent
        assert 's.solve(true,l);' not in (path.parent/'test.cpp').read_text()
        run(path, inc, **kwargs)
    d['replay'].__globals__['original'] = test
    d['driver']['run'] = d['replay']
    d['base']['main'].__globals__['inputs'] = d['inputs']
    d['base']['main']()


if __name__ == '__main__':
    ordinary()

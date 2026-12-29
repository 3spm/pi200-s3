"""Check the late eta coordinates in the signed system of section 52."""
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
source = runpy.run_path(str(here.parent / '52-middle/replay.py'))


def main():
    columns, chart = source['inputs']()
    primary = source['primary']
    widths = (18, 17, 15, 13, 11, 9)
    with TemporaryDirectory() as td:
        path = Path(td) / 'input'
        alg = primary.Algebra(22)
        with path.open('w') as f:
            source['tables'](f, alg)
            primary.primary(f, columns, alg, charts=chart)
        source['run'](path, here / 'high.hpp', stems=primary.stems, grades=primary.grades,
                      widths=widths, max_gap=len(widths), extended=True, charts=True)


if __name__ == '__main__':
    main()

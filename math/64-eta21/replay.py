"""Check the grade-21 lift and the low coordinates of its eta product."""
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
m = runpy.run_path(str(here.parent / '60-incoming32/replay.py'))
sys.path.insert(0, str(here.parent / '63-lift185'))
from change import change


def main():
    primary = m['primary']
    stems = primary.stems = (183, 209)
    grades = primary.grades = (18, 34)
    columns, chart = m['inputs']('44-doubling', '28', 2165)
    replacement = (200, 21, 16, 18)
    data = change(columns, chart, replacement)
    assert change(*data, replacement) == (columns, chart)
    widths = (17, 16, 14, 12, 10, 8, 6, 4)
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / 'input'
        alg = primary.Algebra(22)
        with path.open('w') as f:
            m['tables'](f, alg)
            primary.primary(f, data[0], alg, charts=data[1])
        m['run'](path, here / 'check.hpp', stems=stems, grades=grades, widths=widths,
                 max_gap=len(widths), extended=True, charts=True)


if __name__ == '__main__':
    main()

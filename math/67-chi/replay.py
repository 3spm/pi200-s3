"""Test the grade-21 Moore obstruction with both grade-14 top units."""
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '63-lift185'))
from change import change

driver = runpy.run_path(str(here.parent / '54-grade23/replay.py'))
changes = [(200, 14, 1, 67), (200, 14, 16, 56), (200, 14, 4, 68),
           (200, 15, 1, 65), (200, 21, 16, 48)]


def main():
    primary = driver['primary']
    stems = primary.stems = (183, 209)
    grades = primary.grades = (11, 25)
    widths = (19, 18, 16, 14, 12, 10, 8, 6, 4, 2)
    columns, charts = driver['combined']()
    assert len(columns) == 1607
    sections = charts.split('-1\n')
    assert len(sections) == 3 and not sections[-1]
    charts = ''.join(''.join(line + '\n' for line in sorted(
        section.splitlines(), key=lambda line: tuple(map(int, line.split()[:3]))))
        + '-1\n' for section in sections[:2])
    rotated, chart = change(columns, charts, *changes)
    assert change(rotated, chart, *reversed(changes)) == (columns, charts)
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / 'input'
        alg = primary.Algebra(22)
        with path.open('w') as f:
            driver['tables'](f, alg)
            primary.primary(f, rotated, alg, charts=chart, limit=21)
        driver['run'](path, here / 'check.hpp', stems=stems, grades=grades,
                      widths=widths, max_gap=len(widths), extended=True, charts=True,
                      stage_equations=here / 'refine.hpp')


if __name__ == '__main__':
    main()

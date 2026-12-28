"""Check the connecting symbol at 32 and the product through 34."""
from pathlib import Path
from tempfile import TemporaryDirectory
import runpy

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
window = runpy.run_path(str(here.parent / '60-targets15/replay.py'))


def main():
    stems, grades, widths = window['windows']['joint']
    primary = window['primary']
    primary.stems, primary.grades = stems, grades
    data, chart = window['inputs']()
    with TemporaryDirectory() as directory:
        path = Path(directory) / 'input'
        alg = primary.Algebra(22)
        with path.open('w') as f:
            window['tables'](f, alg)
            primary.primary(f, data, alg, charts=chart)
        window['run'](path, here / 'check.hpp', stems=stems, grades=grades,
                      widths=widths, max_gap=len(widths), extended=True, charts=True)


if __name__ == '__main__':
    main()

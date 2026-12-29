"""Check the two relative Moore tests with the original §52 inputs."""
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('Keep assertions enabled')


def main():
    here = Path(__file__).resolve().parent
    source = runpy.run_path(str(here.parent / '52-middle/replay.py'))
    columns, chart = source['inputs']()
    primary = source['primary']
    widths = source['widths']
    with TemporaryDirectory() as td:
        path = Path(td) / 'input'
        alg = primary.Algebra(22)
        with path.open('w') as f:
            source['tables'](f, alg)
            primary.primary(f, columns, alg, charts=chart)
        source['run'](path, here / 'relative.hpp', stems=primary.stems,
                      grades=primary.grades, widths=widths,
                      max_gap=len(widths), extended=True, charts=True)


if __name__ == '__main__':
    main()

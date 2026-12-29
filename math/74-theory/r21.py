"""Check simultaneous eta and Moore tests on lifts of Y21."""
import gzip
import json
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('Keep assertions enabled')
here = Path(__file__).resolve().parent
source = runpy.run_path(str(here.parent / '60-incoming32/replay.py'))
sys.path.insert(0, str(here.parent / '63-lift185'))
from change import change


def main():
    primary = source['primary']
    primary.stems = (173, 214)
    primary.grades = (20, 33)
    data = here.parent / '70-grade21'
    columns = json.loads(gzip.decompress((data / 'primary.json.gz').read_bytes()))
    for n, s, i, edges in columns:
        edges.sort()
    chart = (data / 'ordinary.txt').read_text()
    changes = [(200, 21, 16, 18), (200, 23, 4, 12), (199, 28, 4, 6)]
    transformed = change(columns, chart, *changes)
    assert change(*transformed, *reversed(changes)) == (columns, chart)
    widths = (24, 22, 20, 18, 16, 14, 12, 10, 8, 6)
    with TemporaryDirectory() as td:
        path = Path(td) / 'input'
        alg = primary.Algebra(27)
        with path.open('w') as f:
            source['tables'](f, alg)
            primary.primary(f, transformed[0], alg, charts=transformed[1], limit=27)
        source['run'](path, here / 'r21.hpp', stems=primary.stems, grades=primary.grades,
                      widths=widths, max_gap=len(widths), limit=27, extended=True,
                      charts=True, stage_equations=here.parent / '67-chi/refine.hpp')


if __name__ == '__main__':
    main()

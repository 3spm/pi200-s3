"""Test the incoming class at grade 34 against the simultaneous earlier obstructions."""
import argparse
import gzip
import json
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
source = runpy.run_path(str(here.parent / '52-middle/replay.py'))
change = runpy.run_path(str(here.parent / '63-lift185/change.py'))['change']
primary = source['primary']
primary.stems = (173, 214)
primary.grades = (21, 34)
widths = (24, 22, 20, 18, 16, 14, 12, 10, 8, 6, 4)


def inputs():
    src = here.parent / '70-grade21'
    columns = json.loads(gzip.decompress((src / 'primary.json.gz').read_bytes()))
    columns += json.loads(gzip.decompress((here.parent / '73-doubles/extra.json.gz').read_bytes()))
    columns = [[n, s, i, edges if s > 21 else []]
               for n, s, i, edges in columns if 21 <= s <= 34]
    assert len(columns) == 2789
    chart = ''.join(line + '\n' for line in (src / 'ordinary.txt').read_text().splitlines()
                    if line == '-1' or int(line.split()[1]) >= 21)
    return columns, chart


def make_input(path, from_dg=None):
    alg = primary.Algebra(27)
    columns, chart = inputs()
    if from_dg:
        assert primary.extract(from_dg, alg, limit=27) == columns
        print('PASS primary columns agree with the compact resolution', flush=True)
    for n, s, i, edges in columns:
        edges.sort()
    changes = [(200, 21, 16, 18), (200, 23, 4, 12), (199, 28, 4, 6)]
    data = change(columns, chart, *changes)
    assert change(*data, *reversed(changes)) == (columns, chart)
    with path.open('w') as f:
        source['tables'](f, alg)
        primary.primary(f, data[0], alg, charts=data[1], limit=27)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--from-dg', type=Path)
    args = parser.parse_args()
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / 'input'
        make_input(path, args.from_dg)
        source['run'](path, here / 'u.hpp', stems=primary.stems, grades=primary.grades,
                      widths=widths, max_gap=len(widths), limit=27, extended=True,
                      charts=True, stage_equations=here.parent / '70-grade21/stage.hpp')


if __name__ == '__main__':
    main()

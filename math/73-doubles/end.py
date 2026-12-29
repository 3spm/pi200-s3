"""Test the obstruction to a grade-29 R image through grade 36."""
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
primary = source['primary']
primary.stems = (173, 214)
primary.grades = (20, 36)
widths = (24, 22, 20, 18, 16, 14, 12)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--from-dg', type=Path)
    args = parser.parse_args()
    src = here.parent / '70-grade21'
    columns = json.loads(gzip.decompress((src / 'primary.json.gz').read_bytes()))
    chart = (src / 'ordinary.txt').read_text()
    extra = json.loads(gzip.decompress((here / 'extra.json.gz').read_bytes()))
    assert len(columns) == 2703 and len(extra) == 823
    assert all(34 <= s <= 36 for n, s, i, v in extra)
    columns += extra
    alg = primary.Algebra(27)
    if args.from_dg:
        assert primary.extract(args.from_dg, alg, limit=27) == columns
        print('PASS full input matches the compact resolution', flush=True)
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / 'input'
        with path.open('w') as f:
            source['tables'](f, alg)
            primary.primary(f, columns, alg, charts=chart, limit=27)
        source['run'](path, here / 'end.hpp', stems=primary.stems, grades=primary.grades,
                      widths=widths, max_gap=len(widths), limit=27, extended=True,
                      charts=True, stage_equations=here / 'last-stage.hpp')


if __name__ == '__main__':
    main()

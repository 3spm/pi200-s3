"""Determine the third-chart parameter on unit 2 in stem 185."""
import argparse
import gzip
import json
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent
base = runpy.run_path(str(here.parent/'69-incoming/replay.py'))
primary = base['primary']
sys.path.insert(0, str(here.parent/'63-lift185'))
from change import change


def prepare(path, archive=None, dg=None):
    primary.stems, primary.grades = (130, 214), (2, 21)
    alg = primary.Algebra(27)
    cols = json.loads(gzip.decompress((here/'primary.json.gz').read_bytes()))
    assert len(cols) == 3117
    chart = (here/'ordinary.txt').read_text()
    if archive:
        assert base['chart'](archive, left=130, first=2, last=21) == chart
        print('PASS ordinary chart reproduced', flush=True)
    if dg:
        assert primary.recover(dg, alg, first=1, last=21, bottom=130, limit=27) == cols
        print('PASS all primary columns reproduced', flush=True)
    assert '185 12 2 1 1158 8 0' in chart.split('-1\n')[1].splitlines()
    for n, s, i, edges in cols:
        edges.sort()
    basis = (200, 21, 16, 48)
    transformed, ch = change(cols, chart, basis)
    assert change(transformed, ch, basis) == (cols, chart)
    with path.open('w') as f:
        base['tables'](f, alg)
        primary.primary(f, transformed, alg, limit=27,
                        charts=base['specialize'](ch, counts=(1408, 766)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path)
    parser.add_argument('--from-dg', type=Path)
    args = parser.parse_args()
    with TemporaryDirectory() as tmp:
        path = Path(tmp)/'input'
        prepare(path, args.archive, args.from_dg)
        base['run'](path, here/'check.hpp', stems=primary.stems, grades=primary.grades,
                    widths=(24, 22, 20), limit=27, max_gap=3, extended=True, charts=True)


if __name__ == '__main__':
    main()

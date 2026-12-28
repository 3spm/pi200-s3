"""Replay the Moore comparison and the last outgoing test at grade 21."""
import argparse
from pathlib import Path
import runpy
import json
import gzip
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent
from comparison70 import transfer
m = runpy.run_path(str(here.parent / '60-incoming32/replay.py'))
sys.path.insert(0, str(here.parent / '63-lift185'))
from change import change


def overlap(path, columns):
    """Identify the bases in both calculations before changing coordinates."""
    rows = path.read_text().splitlines()
    lo, end, left, right, length = map(int, rows[0].split())
    assert (lo, end, left, right, length) == (0, 37, 3, 209, len(rows)-1)
    keys, common = [], {}
    for line in rows[1:]:
        n, s, i, size, *terms = map(int, line.split())
        assert len(terms) == 2*size
        if n >= 173 and 20 <= s <= 33:
            v = []
            for j, b in zip(terms[::2], terms[1::2]):
                m, t, h = keys[j]
                assert t+1 == s and 1 <= n+1-m <= 12
                if m >= 173 and s > 20:
                    v.append([n+1-m, h, b])
            assert (n, s, i) not in common
            common[n, s, i] = sorted(v)
        keys.append((n, s, i))
    for n, s, i, edges in columns:
        if n <= right:
            assert common.pop((n, s, i)) == sorted(v for v in edges if v[0] <= 12)
    assert not common
    print('PASS comparison and signed bases agree through degree 12')


def signed(work, archive=None, dg=None):
    primary = m['primary']
    stems = primary.stems = (173, 214)
    grades = primary.grades = (20, 33)
    columns = json.loads(gzip.decompress((here / 'primary.json.gz').read_bytes()))
    chart = (here / 'ordinary.txt').read_text()
    assert len(columns) == 2703
    overlap(work / 'src', columns)
    assert [len(t.splitlines()) for t in chart.split('-1\n')] == [1232, 904, 0]
    if archive:
        original = subprocess.check_output(
            [sys.executable, '-B', str(here.parent / '42-two-obstructions/chart.py'),
             str(archive.resolve()), '173', '214', '20', '33', '31', '31'], text=True)
        assert original == chart
        print('PASS ordinary chart reproduced')
    if dg:
        assert primary.extract(dg, primary.Algebra(27), limit=27) == columns
        print('PASS all primary columns from the compact resolution')
    for n, s, i, edges in columns:
        edges.sort()
    changes = [(200, 21, 16, 18), (200, 23, 4, 12), (199, 28, 4, 6)]
    data = change(columns, chart, *changes)
    assert change(*data, *reversed(changes)) == (columns, chart)
    widths = (24, 22, 20, 18, 16, 14, 12, 10, 8, 6)
    path = work / 'input'
    alg = primary.Algebra(27)
    with path.open('w') as f:
        m['tables'](f, alg)
        primary.primary(f, data[0], alg, charts=data[1], limit=27)
    m['run'](path, here / 'check.hpp', stems=stems, grades=grades, widths=widths,
             limit=27, max_gap=len(widths), extended=True, charts=True,
             stage_equations=here / 'stage.hpp')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path)
    parser.add_argument('--from-dg', type=Path)
    args = parser.parse_args()
    with TemporaryDirectory() as tmp:
        work = Path(tmp)
        transfer(work, args.archive)
        signed(work, args.archive, args.from_dg)


if __name__ == '__main__':
    main()

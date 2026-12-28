"""Check the common incoming rank in grades 18 and 19."""
import argparse
import gzip
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '41-incoming37'))
import verify as primary
from high_driver import tables, run

primary.stems, primary.grades = (163, 214), (9, 20)
limit, widths = 27, (24, 22, 20, 18, 16, 14)


def chart(archive, *, left=163, first=9, last=20):
    # The archive has affine third columns only from stem 173.
    assert left <= 172
    def read(lo, last_third):
        path = here.parent / '42-two-obstructions/chart.py'
        text = subprocess.check_output(
            [sys.executable, '-B', str(path), str(archive.resolve()),
             str(lo), '214', str(first), str(last), str(last), str(last_third)], text=True)
        d2, d3, end = text.split('-1\n')
        assert end == ''
        return d2, d3

    d2, empty = read(left, 0)
    assert not empty
    _, d3 = read(172, last)
    return d2 + '-1\n' + d3 + '-1\n'


def specialize(text, *, counts=(1153, 621)):
    """Apply the three known second-chart parameters before elimination."""
    second, third, end = text.split('-1\n')
    assert not end
    assert (len(second.splitlines()), len(third.splitlines())) == counts
    result = []
    for line in second.splitlines():
        n, s, j, count, *entries = map(int, line.split())
        assert len(entries) == 2*count
        column = {}
        for p, mask in zip(entries[::2], entries[1::2]):
            if p in (5, 6):
                continue
            if p == 2:
                p = 0
            column[p] = column.get(p, 0) ^ mask
        pairs = [v for p in sorted(column) if column[p] for v in (p, column[p])]
        result.append(' '.join(map(str, [n, s, j, len(pairs)//2, *pairs])))
    return '\n'.join(result) + '\n-1\n' + third + '-1\n'


def main(check=here/'check.hpp'):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path)
    rebuild = parser.add_mutually_exclusive_group()
    rebuild.add_argument('--from-dg', type=Path)
    rebuild.add_argument('--recompute', type=Path, metavar='ARCHIVE')
    parser.add_argument('--threads', type=int, default=2)
    args = parser.parse_args()
    assert args.threads > 0
    alg = primary.Algebra(limit)
    columns = json.loads(gzip.decompress((here/'primary.json.gz').read_bytes()))
    assert len(columns) == 1771
    charts = (here/'ordinary.txt').read_text()
    if args.archive or args.recompute:
        assert chart(args.archive or args.recompute) == charts
        print('Reconstructed second and third columns', flush=True)
    with TemporaryDirectory() as td:
        work = Path(td)
        if args.recompute:
            primary.regenerate(work, args.recompute.resolve(), args.threads,
                               last=primary.grades[1])
        if args.from_dg or args.recompute:
            assert primary.extract(args.from_dg or work, alg, limit=limit) == columns
            print('Reconstructed all primary columns', flush=True)
        path = work/'input'
        with path.open('w') as f:
            tables(f, alg)
            primary.primary(f, columns, alg, charts=specialize(charts), limit=limit)
        run(path, check, stems=primary.stems, grades=primary.grades,
            limit=limit, widths=widths, max_gap=len(widths), extended=True,
            charts=True, stage_equations=here/'stage.hpp')


if __name__ == '__main__':
    main()

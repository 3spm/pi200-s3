"""Check the tests at grades 13, 15, 17 and 20."""
import argparse
import gzip
import json
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '41-incoming37'))
import verify as primary
from high_driver import tables, run

primary.stems, primary.grades = (182, 212), (9, 22)
widths, limit = (22, 20, 18, 16, 14, 11, 8), 27


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--from-dg', type=Path)
    group.add_argument('--recompute', type=Path, metavar='ARCHIVE')
    parser.add_argument('--threads', type=int, default=2)
    args = parser.parse_args()
    assert args.threads > 0
    algebra = primary.Algebra(limit)
    columns = json.loads(gzip.decompress((here/'primary.json.gz').read_bytes()))
    charts = (here/'ordinary.txt').read_text()
    archive = args.archive or args.recompute
    if archive:
        chart = here.parent / '42-two-obstructions/chart.py'
        out = subprocess.check_output(
            [sys.executable, '-B', str(chart), str(archive.resolve()),
             *map(str, (*primary.stems, *primary.grades))], text=True)
        assert out == charts
        print('Reconstructed all second and third columns', flush=True)
    with tempfile.TemporaryDirectory() as td:
        work = Path(td)
        if args.recompute:
            primary.regenerate(work, args.recompute.resolve(), args.threads,
                               last=primary.grades[1])
        if args.from_dg or args.recompute:
            assert primary.extract(args.from_dg or work, algebra, limit=limit) == columns
            print('Reconstructed all primary columns', flush=True)
        path = work/'input'
        with path.open('w') as f:
            tables(f, algebra)
            primary.primary(f, columns, algebra, charts=charts, limit=limit)
        run(path, here/'check.hpp', stems=primary.stems, grades=primary.grades,
            widths=widths, max_gap=len(widths), limit=limit, extended=True, charts=True)


if __name__ == '__main__':
    main()

"""Verify the sixth differential to Y28, two lifts from Z30 and four images at X30."""
import argparse
import gzip
import json
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / '41-incoming37'))
import verify as primary
from high_driver import run, tables

primary.stems = (183, 211)
primary.grades = (18, 34)
widths = (19, 18, 16, 14, 12, 10, 8)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path, help='Rebuild the ordinary columns')
    inputs = parser.add_mutually_exclusive_group()
    inputs.add_argument('--from-dg', type=Path, help='Compare with compact generator files')
    inputs.add_argument('--recompute', type=Path, metavar='ARCHIVE',
                        help='Regenerate both the resolution and the ordinary columns')
    parser.add_argument('--threads', type=int, default=1)
    args = parser.parse_args()
    assert args.threads > 0
    algebra = primary.Algebra(22)
    columns = json.loads(gzip.decompress((HERE / 'primary28.json.gz').read_bytes()))
    charts = (HERE / 'ordinary28.txt').read_text()
    archive = args.archive or args.recompute
    if archive:
        script = HERE.parent / '42-two-obstructions/chart.py'
        out = subprocess.check_output(
            [sys.executable, '-B', str(script), str(archive.resolve()),
             *map(str, (*primary.stems, *primary.grades, 34, 32))], text=True)
        assert out == charts
        print('Reconstructed the ordinary columns', flush=True)

    with tempfile.TemporaryDirectory() as td:
        work = Path(td)
        if args.recompute:
            primary.regenerate(work, args.recompute.resolve(), args.threads,
                               last=primary.grades[1])
        if args.from_dg or args.recompute:
            assert primary.extract(args.from_dg or work, algebra) == columns
            print('Reconstructed the primary strip', flush=True)
        path = work / 'input'
        with path.open('w') as f:
            tables(f, algebra)
            primary.primary(f, columns, algebra, charts=charts)
        run(path, HERE / 'through28.hpp', stems=primary.stems, grades=primary.grades,
            widths=widths, max_gap=len(widths), extended=True, charts=True)


if __name__ == '__main__':
    main()

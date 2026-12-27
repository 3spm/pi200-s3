"""Check the two obstructions ending by grade 27.

--primary-only runs the weaker test from the resolution alone.
--from-dg DIR compares the input with compact resolution files.
--archive ARCHIVE reconstructs all ordinary chart columns.
--recompute ARCHIVE rebuilds both the resolution and the ordinary columns.
"""
import argparse
import gzip
import json
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "41-incoming37"))
import verify as primary
from high_driver import run, tables

primary.stems = (186, 211)
primary.grades = (15, 29)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primary-only", action="store_true")
    parser.add_argument("--archive", type=Path)
    choices = parser.add_mutually_exclusive_group()
    choices.add_argument("--from-dg", type=Path)
    choices.add_argument("--recompute", type=Path, metavar="ARCHIVE")
    parser.add_argument("--threads", type=int, default=2)
    args = parser.parse_args()
    assert args.threads > 0
    algebra = primary.Algebra(22)
    columns = json.loads(gzip.decompress((here/"primary.json.gz").read_bytes()))
    with tempfile.TemporaryDirectory() as td:
        work = Path(td)
        if args.recompute:
            primary.regenerate(work, args.recompute.resolve(), args.threads,
                               last=primary.grades[1])
        if args.from_dg or args.recompute:
            assert primary.extract(args.from_dg or work, algebra) == columns
            print("Reconstructed all primary columns", flush=True)
        archive = args.archive or args.recompute
        if args.primary_only:
            charts = "-1 -1\n"
            widths = (17, 16, 14, 12, 10, 8, 6)
            primary.stems = (188, 211)
        else:
            charts = (here / "ordinary.txt").read_text()
            if archive:
                out = subprocess.check_output(
                    [sys.executable, "-B", str(here/"chart.py"), str(archive.resolve())],
                    text=True)
                assert out == charts
                print("Reconstructed all second and third columns", flush=True)
            widths = (19, 18, 16, 14, 12, 10, 8)
            # The extra grade 15 in the primary strip is used by the test at 22.
            # The ordinary chart starts at 16.

        lo, first = primary.stems[0], primary.grades[0]
        window = [[n, s, i, [r for r in terms if n+1-r[0] >= lo and s > first]]
                  for n, s, i, terms in columns if n >= lo and s >= first]
        path = work / "input"
        with path.open("w") as f:
            tables(f, algebra)
            primary.primary(f, window, algebra, charts=charts)
        run(path, here/"check.hpp", stems=primary.stems, grades=primary.grades,
            widths=widths, max_gap=len(widths), extended=True, charts=not args.primary_only)


if __name__ == "__main__":
    main()

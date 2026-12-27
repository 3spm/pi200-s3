"""Check a common coefficient in two obstruction tests through grade 27."""
import gzip
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "41-incoming37"))
import verify as primary
from high_driver import run, tables

# Use exactly the input of §44 through grade 28. Rebuild options for
# that input are provided by math/44-doubling/through28.py.
source = here.parent / "44-doubling"
primary.stems, primary.grades = (183, 211), (18, 34)
widths = (19, 18, 16, 14, 12, 10, 8, 6)


def main():
    columns = json.loads(gzip.decompress((source / "primary28.json.gz").read_bytes()))
    charts = (source / "ordinary28.txt").read_text()
    with TemporaryDirectory() as td:
        path = Path(td) / "input"
        algebra = primary.Algebra(22)
        with path.open("w") as stream:
            tables(stream, algebra)
            primary.primary(stream, columns, algebra, charts=charts)
        run(path, here / "check.hpp", stems=primary.stems, grades=primary.grades,
            widths=widths, max_gap=len(widths), extended=True, charts=True)


if __name__ == "__main__":
    main()

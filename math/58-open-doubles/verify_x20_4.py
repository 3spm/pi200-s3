import gzip
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "math/41-incoming37"))
import verify as primary  # noqa: E402
from high_driver import run, tables  # noqa: E402

source = REPO / "math/44-doubling"
lo, hi = 183, 211
first, last = 18, 34
columns = json.loads(gzip.decompress((source / "primary28.json.gz").read_bytes()))
charts = (source / "ordinary28.txt").read_text()
widths = (19, 18, 16, 14, 12, 10, 8, 6)
max_gap = len(widths)

primary.stems, primary.grades = (lo, hi), (first, last)
algebra = primary.Algebra(22)
with tempfile.TemporaryDirectory() as td:
    path = Path(td) / "input"
    with path.open("w") as f:
        tables(f, algebra)
        primary.primary(f, columns, algebra, charts=charts)
    run(
        path,
        HERE / "verify_x20_4.hpp",
        stems=(lo, hi),
        grades=(first, last),
        widths=widths,
        max_gap=max_gap,
        extended=True,
        charts=True,
    )

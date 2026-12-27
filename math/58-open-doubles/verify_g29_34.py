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

primary.stems, primary.grades = (184, 210), (24, 34)
widths = (18, 17, 15, 13, 11, 9, 7)

source = REPO / "math/44-doubling"
raw = json.loads(gzip.decompress((source / "primary28.json.gz").read_bytes()))
lo, hi = primary.stems
first, last = primary.grades
columns = [
    [n, s, i, [[d, j, v] for d, j, v in row if s > first and n + 1 - d >= lo]]
    for n, s, i, row in raw
    if lo <= n <= hi and first <= s <= last
]
columns.sort(key=lambda r: (r[1], r[0], r[2]))
gap = 2
lines = []
for line in (source / "ordinary28.txt").read_text().splitlines():
    if line == "-1":
        gap += 1
        lines.append(line)
    else:
        n, s = map(int, line.split()[:2])
        if lo < n <= hi and first <= s <= last - gap:
            lines.append(line)
chart = "\n".join(lines) + "\n"

with tempfile.TemporaryDirectory() as td:
    path = Path(td) / "input"
    algebra = primary.Algebra(22)
    with path.open("w") as f:
        tables(f, algebra)
        primary.primary(f, columns, algebra, charts=chart)
    run(
        path,
        HERE / "final_check.hpp",
        stems=primary.stems,
        grades=primary.grades,
        widths=widths,
        max_gap=len(widths),
        extended=True,
        charts=True,
    )

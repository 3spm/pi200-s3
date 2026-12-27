import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "math/54-grade23"))
import replay as r54  # noqa: E402

r54.primary.stems, r54.primary.grades = (185, 209), (11, 28)
widths, limit = (19, 18, 16, 14, 12, 10, 8, 6, 4, 2), 21
algebra = r54.primary.Algebra(22)
columns, charts = r54.combined()
with tempfile.TemporaryDirectory() as td:
    path = Path(td) / "input"
    with path.open("w") as f:
        r54.tables(f, algebra)
        r54.primary.primary(f, columns, algebra, charts=charts, limit=limit)
    r54.run(
        path,
        HERE / "check_w17_kill19.hpp",
        stems=r54.primary.stems,
        grades=r54.primary.grades,
        widths=widths,
        max_gap=len(widths),
        limit=limit,
        extended=True,
        charts=True,
    )

"""Test the Moore representatives of X29[4] and X30[3] in the §52 window."""
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def main():
    here = Path(__file__).resolve().parent
    stage = runpy.run_path(str(here.parent / "52-middle/replay.py"))
    columns, chart = stage["inputs"]()
    primary = stage["primary"]
    widths = stage["widths"]
    with TemporaryDirectory() as td:
        inputs = Path(td) / "input"
        algebra = primary.Algebra(22)
        with inputs.open("w") as f:
            stage["tables"](f, algebra)
            primary.primary(f, columns, algebra, charts=chart)
        stage["run"](inputs, here / "wlift.hpp", stems=primary.stems,
                     grades=primary.grades, widths=widths, max_gap=len(widths),
                     extended=True, charts=True)


if __name__ == "__main__":
    main()

"""Check the two independent temporary doubles at the stage through 35."""
from pathlib import Path
import gzip
import json
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "41-incoming37"))
import verify as window


def main():
    algebra = window.Algebra(22)
    columns = json.loads(gzip.decompress(window.file.read_bytes()))
    with tempfile.TemporaryDirectory() as td:
        path = Path(td) / "input"
        with path.open("w") as f:
            window.tables(f, algebra)
            window.primary(f, columns, algebra)
        window.run(path, here / 'cuts.hpp', stems=window.stems, grades=window.grades)


if __name__ == '__main__':
    main()

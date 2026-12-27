"""Check the ordinary and Moore columns on the grade-15 input."""
import gzip
import json
from pathlib import Path
import sys
import tempfile

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '41-incoming37'))
import verify as primary
from high_driver import run, tables


def main():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    source = here.parent / '45-no15'
    primary.stems, primary.grades = (182, 212), (9, 22)
    algebra = primary.Algebra(27)
    columns = json.loads(gzip.decompress((source / 'primary.json.gz').read_bytes()))
    charts = (source / 'ordinary.txt').read_text()
    widths = (22, 20, 18, 16)
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / 'input'
        with path.open('w') as f:
            tables(f, algebra)
            primary.primary(f, columns, algebra, charts=charts, limit=27)
        run(path, here / 'check.hpp', stems=primary.stems, grades=primary.grades,
            widths=widths, max_gap=len(widths), extended=True, charts=True, limit=27)


if __name__ == '__main__':
    main()

"""Check the ordinary, Moore and double Moore obstructions."""
import argparse
import gzip
import json
from pathlib import Path
import sys
import tempfile

here = Path(__file__).resolve().parent
math = here.parent
from comparison import compare
sys.path.insert(0, str(math / '41-incoming37'))
import verify as primary
from high_driver import run, tables

def ordinary(check=here / 'check.hpp', widths=(22, 20, 18, 16, 14, 11, 8)):
    source = math / '45-no15'
    primary.stems, primary.grades = (182, 212), (9, 22)
    algebra = primary.Algebra(27)
    columns = json.loads(gzip.decompress((source / 'primary.json.gz').read_bytes()))
    charts = (source / 'ordinary.txt').read_text()
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / 'input'
        with path.open('w') as f:
            tables(f, algebra)
            primary.primary(f, columns, algebra, charts=charts, limit=27)
        run(path, check, stems=primary.stems, grades=primary.grades,
            widths=widths, max_gap=len(widths), extended=True, charts=True, limit=27)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path)
    args = parser.parse_args()
    compare(primary.Algebra, args.archive)
    ordinary()

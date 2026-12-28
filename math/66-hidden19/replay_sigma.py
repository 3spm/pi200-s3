"""Check the two successive sigma products and their two middle-track values."""
import argparse
import gzip
import json
from pathlib import Path
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
math = here.parent
cut = (175, 204), (13, 23)


def extract(name, archive):
    # Reuse the section 63 extraction with this window and width.
    sys.path.insert(0, str(math / '63-lift185'))
    source = runpy.run_path(str(math / '63-lift185/verify.py'))
    fn = source[name]
    fn.__globals__.update(stems=cut[0], grades=cut[1], limit=21)
    return fn(archive)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path)
    parser.add_argument('--window', choices=('early', 'calibration', 'late'))
    parser.add_argument('--extract-chart', type=Path, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.extract_chart:
        print(extract('archived_chart', args.extract_chart), end='')
        return
    early = json.loads(gzip.decompress((here / 'early.json.gz').read_bytes()))
    rows = (here / 'early.txt').read_text()
    if args.archive:
        root = args.archive.resolve()
        chart = subprocess.check_output([sys.executable, '-B', str(Path(__file__).resolve()),
                                         '--extract-chart', str(root)], text=True)
        assert chart == rows and extract('archived_columns', root) == early
        print('PASS early columns and chart reconstructed from archive')
    driver = runpy.run_path(str(here / 'replay.py'))
    primary, late = driver['primary'], driver['late']
    # Include the extra primary columns with source one stem below the late cut.
    upper = late['read_columns'](math / '44-doubling', '28')
    for n in (191, 192):
        columns = [terms for m, s, _, terms in upper if m == n and s == 24]
        assert len(columns) == (0 if n == 191 else 4)
        for terms in columns:
            assert all(v & 1 == 0 for d, j, v in terms if n+1-d == 184)
    print('PASS zero sigma and Cartan entries from U(184,23)')
    windows = {
        'early': (*cut, (18, 17, 15, 13, 11, 9), 'initial.hpp', 1471),
        'calibration': ((185, 201), (16, 26), (17, 16, 14, 12, 10, 8, 6, 4),
                        'calibrate.hpp', 836),
        'late': ((185, 209), (13, 26), (18, 17, 15, 13, 11, 9, 7),
                 'sigma.hpp', 1514)
    }
    for name in [args.window] if args.window else windows:
        stems, grades, widths, header, size = windows[name]
        primary.stems, primary.grades = stems, grades
        cols, chart = (early, rows) if name == 'early' else late['combined']()
        assert len(cols) == size
        with TemporaryDirectory() as td:
            path = Path(td) / 'input'
            alg = primary.Algebra(22)
            with path.open('w') as f:
                late['tables'](f, alg)
                primary.primary(f, cols, alg, charts=chart, limit=21)
            late['run'](path, here / header, stems=stems, grades=grades,
                        widths=widths, max_gap=len(widths), extended=True, charts=True)


if __name__ == '__main__':
    main()

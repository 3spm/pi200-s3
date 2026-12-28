"""Check the hidden Moore image of every grade-19 incoming representative."""
import argparse
from functools import reduce
from operator import xor
import os
from pathlib import Path
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
math = here.parent
sys.path.insert(0, str(math / '57-moore'))
import comparison
late = runpy.run_path(str(math / '54-grade23/replay.py'))
primary = late['primary']


def matrices(archive):
    # Retain the last available grade on both sides of the comparison.
    # The last feed uses that grade and its predecessor, and generates
    # no equation with a cell in grade 22.
    with TemporaryDirectory() as td:
        exe, out, src, alg, cpp = (Path(td) / p for p in
                                  ('compare', 'rows', 'input', 'alg', 'compare.cc'))
        dim = comparison.resolution(src, archive)
        comparison.powers(alg, primary.Algebra(comparison.width))
        code = (comparison.here / 'compare.cc').read_text()
        assert code.count('b-1>=ceilingS') == code.count('x.s>20') == 1
        cpp.write_text(code.replace('b-1>=ceilingS', 'b>=ceilingS')
                       .replace('x.s>20', 'x.s>21'))
        subprocess.run([os.environ.get('CXX', 'c++'), '-std=c++17', '-O2',
                        '-I', comparison.data / 'baer', cpp, '-o', exe], check=True)
        subprocess.run([exe, alg, src, src, '208', '21', str(comparison.width),
                        '4', '1', '64', out], check=True)
        cells = comparison.read(out)
    assert cells[6, 2, 0, 0] == 1
    t = cells[198, 14, 1002, 2]

    def vector(n, s, x, k):
        return [reduce(xor, (cells[n, s, 1000*k+j, i] for i in range(dim[n, s])
                             if x >> i & 1), 0)
                for j in range(dim[n-1+k, s])]

    def support(n, s, x, k):
        col = vector(n, s, x, k)
        if k == 1:
            for i in range(len(col)):
                if x >> i & 1:
                    col[i] ^= t
        return (sum(1 << i for i, v in enumerate(col) if v == 1),
                sum(1 << i for i, v in enumerate(col) if v > 1))

    for n, s, x, fixed, free in (
            (186, 16, 5, (0, 0), (0, 0)),
            (186, 17, 1, (33, 108), (0, 0)),
            (199, 18, 2, (8, 64), (4, 0)),
            (199, 18, 32, (0, 0), (0, 0)),
            (199, 19, 1, (16, 0), (0, 8)),
            (200, 21, 1, (0, 0), (0, 0)),
            (200, 21, 2, (20, 32), (0, 0)),
            (200, 21, 4, (26, 12), (0, 0)),
            (200, 21, 8, (0, 0), (0, 0)),
            (200, 21, 16, (0, 0), (0, 0)),
            (200, 21, 32, (16, 32), (0, 0))):
        assert 0 < x < 1 << dim[n, s]
        for k in range(2):
            assert support(n, s, x, k) == (fixed[k], free[k])
    assert dim[200, 21] == 6
    print('PASS normalized comparison at 16, 17, 18, 19 and 21')


def signed():
    stems = primary.stems = (185, 209)
    grades = primary.grades = (11, 28)
    widths = (19, 18, 16, 14, 12, 10, 8)
    columns, chart = late['combined']()
    assert len(columns) == 1796
    with TemporaryDirectory() as td:
        path = Path(td) / 'input'
        alg = primary.Algebra(22)
        with path.open('w') as f:
            late['tables'](f, alg)
            primary.primary(f, columns, alg, charts=chart, limit=21)
        late['run'](path, here / 'check.hpp', stems=stems, grades=grades,
                    widths=widths, max_gap=len(widths), extended=True, charts=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path)
    matrices(parser.parse_args().archive)
    signed()

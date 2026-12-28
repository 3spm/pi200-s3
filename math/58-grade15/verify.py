"""Verify the complete grade-15 doubling test using the common Moore chart."""
import argparse
from functools import reduce
from operator import xor
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '57-moore'))
from replay import compare, ordinary, primary


def primary_test(archive):
    dim, t, vector = compare(primary.Algebra, archive)

    def image(n, s, mask, label):
        assert 0 < mask < 1 << dim[n, s]
        col = vector(n, s, mask, label)
        if label == 1:
            # Add t times the pinch on the second Moore factor.
            for i in range(len(col)):
                if mask >> i & 1:
                    col[i] ^= t
        return col

    def check_input(n, s, x, expected):
        for i, pattern in enumerate(expected):
            col = image(n, s, x, i)
            assert pattern < 1 << len(col)
            assert col == [pattern >> j & 1 for j in range(len(col))]

    def dot(n, s, x, label, mask):
        col = image(n, s, x, label)
        assert mask < 1 << len(col)
        return reduce(xor, (z for i, z in enumerate(col) if mask >> i & 1), 0)

    check_input(192, 15, 29, (0, 0, 29, 0))
    for j in range(1, dim[191, 18]):
        x = 1 << j
        assert dot(191, 18, x, 0, 8) == dot(191, 18, x, 3, 24)
    for j in range(dim[192, 18]):
        assert not dot(192, 18, 1 << j, 1, 24)
    print('PASS image of U(192,15)[29] and first test at 18')

    check_input(193, 14, 1, (2, 4, 1, 1))
    for n, label in ((192, 3), (193, 1)):
        for j in range(dim[n, 17]):
            assert not dot(n, 17, 1 << j, label, 1)
    print('PASS image of U(193,14)[1] and second test at 17')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path)
    args = parser.parse_args()
    primary_test(args.archive)
    ordinary(here / 'check.hpp', widths=(22, 20, 18, 16))

"""Replay the grade-18 and grade-19 tests in the signed window of section 45."""
import argparse
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '57-moore'))
from replay import compare, ordinary, primary


def primary_test(archive=None):
    dim, t, vector = compare(primary.Algebra, archive)

    def image(n, s, mask, label):
        assert 0 < mask < 1 << dim[n, s]
        col = vector(n, s, mask, label)
        if label == 1:
            # Pinch on the new Moore factor, normalized as in section 58.
            for i in range(len(col)):
                if mask >> i & 1:
                    col[i] ^= t
        return col

    def support(col):
        # Two disjoint masks for fixed ones and still variable entries.
        return (sum(1 << i for i, v in enumerate(col) if v == 1),
                sum(1 << i for i, v in enumerate(col) if v > 1))

    for n, s, x, bit, fixed, free in (
            (191, 14, 1, 4, (1, 7, 6, 0), (0, 0, 0, 0)),
            (193, 13, 1, 1, (12, 0, 1, 1), (0, 0, 0, 0)),
            (193, 13, 2, 1, (8, 0, 2, 0), (0, 0, 0, 0)),
            (185, 13, 3, 2, (8, 0, 3, 1), (0, 0, 0, 2)),
            (186, 12, 1, 1, (28, 0, 1, 1), (0, 4, 4, 2)),
            (186, 12, 2, 1, (24, 0, 2, 0), (0, 4, 4, 2)),
            (186, 12, 8, 1, (16, 0, 8, 1), (0, 0, 4, 2))):
        a = 17 if n >= 191 else s + 3
        for i in range(4):
            assert support(image(n, s, x, i)) == (fixed[i], free[i])
        for m, i in ((n-1, 3), (n, 1)):
            row = [image(m, a, 1 << j, i)[bit.bit_length()-1]
                   for j in range(dim[m, a])]
            assert support(row) == (64 if m == 184 else 0, 0)
    print('PASS normalized comparison on the seven inputs and four tests')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path)
    args = parser.parse_args()
    primary_test(args.archive)
    ordinary(here / 'check.hpp')

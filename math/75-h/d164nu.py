"""Use the ordinary window and coordinates of the two fourth columns."""
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
low = runpy.run_path(str(here.parent / '73-doubles/low.py'))
run = low['base']['run']


def check(src, original, **kwargs):
    assert original.name == 'low.hpp'
    run(src, here / 'd164nu.hpp', **kwargs)


def counts():
    from w import possibilities
    from c21count import theta
    print('Checkpoint before theta = 0, 192 rows and 26 pairs')
    rows = list(possibilities(before_theta=True,details=True))
    pairs = {r[0] for r in rows}
    assert (len(rows), len(pairs)) == (192, 26)
    check_branches(rows, pairs, theta, {
        (0, 0): (19, {(24, 4)}),
        (0, 1): (12, {(24, 3), (25, 2), (26, 1)}),
        (1, 0): (18, {(25, 4), (28, 3), (30, 2), (32, 1)}),
        (1, 1): (12, set()),
    })
    rows = list(possibilities(details=True))
    pairs = {r[0] for r in rows}
    assert (len(rows), len(pairs)) == (120, 22)
    print('Current theta = 0, 120 rows and 22 pairs')
    check_branches(rows, pairs, theta, {
        (0, 0): (13, set()),
        (0, 1): (8, set()),
        (1, 0): (18, {(25, 4), (27, 3), (28, 3), (30, 2), (32, 1)}),
        (1, 1): (12, {(25, 3)}),
    })


def check_branches(rows, pairs, theta, expected):
    branches = {}
    for d in (0, 1):
        for eps in (0, 1):
            branches[d, eps] = {
                r[0] for r in rows
                if theta(r) <= 1-d <= int(r[6][0] == 'I')
                and r[5]-r[-1] == eps
            }
    assert set.union(*branches.values()) == pairs
    for key, group in branches.items():
        unique = pairs - set.union(*(v for k, v in branches.items() if k != key))
        assert (len(group), unique) == expected[key]
        print('PASS d, epsilon', key, 'pairs', len(group), 'unique', sorted(unique))


if __name__ == '__main__':
    counts()
    low['base']['run'] = check
    low['main']()

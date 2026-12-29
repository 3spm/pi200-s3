"""Check both conditional projections. This script does not fix A28."""
from collections import Counter
import a29
import w

if not __debug__:
    raise RuntimeError('Keep assertions enabled')


def branches():
    # Refine before projecting away A28. Check the full multiset against w.py.
    for a, b, state, r, A28, A29, A30, A32, *_ in a29.signatures():
        assert (r, A29) == (1, 0)
        S30 = int(state[2] == 'S')
        low = state[:2].count('S')
        h = state[2:].count('S')
        for u in range(int(state[0] == 'S'), low + 1):
            for v in range(u + 1):
                t27 = 1 - A28 + u - v
                if t27 > 1:
                    continue
                for k in range(v + 1):
                    t31 = 1 - A32 + S30 + k
                    if not 2 - A30 - A32 <= t31 <= 1 + S30:
                        continue
                    if v - k > A30 * S30:
                        continue
                    t35 = h - S30
                    yield A28, ((a, b), (t27, t31, t35, t27 + t31 + t35), h, S30)


def check():
    rows = list(branches())
    assert Counter(row for _, row in rows) == Counter(w.possibilities())
    pairs = {row[0] for _, row in rows}
    assert len(rows) == 1086 and len(pairs) == 36
    removed = [
        {(22,4), (22,5), (23,3), (24,2), (25,1), (26,0)},
        {(23,5), (26,4), (28,3), (30,2), (32,1)},
    ]
    for rank, count in enumerate([411, 675]):
        branch = [row for value, row in rows if value == rank]
        keep = {row[0] for row in branch}
        assert len(branch) == count and pairs - keep == removed[rank]
        assert keep == {r[:2] for r in a29.signatures() if r[4] == rank}
        print('If A28 =', rank, 'then', len(branch), 'rows and', len(keep), 'pairs')
        print('Excluded in this branch', sorted(pairs - keep))
    assert removed[0].isdisjoint(removed[1])
    print('PASS union of both branches has 36 pairs')


if __name__ == '__main__':
    check()

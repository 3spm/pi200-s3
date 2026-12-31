"""Check the consequences of A28 = 0 and retain the other branch for comparison."""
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


def staircase():
    """One explicit refined witness for each surviving pair."""
    for b in range(6):
        state = 'C' * b + 'I' * (5-b)
        if b < 5:
            yield state, 1, 1
        yield state, 1, 0
        for i in (2, 0, 1, 3, 4):
            if state[i] == 'I':
                state = state[:i] + 'S' + state[i+1:]
                yield state, 1, 0
        if 1 <= b <= 4:
            positions = (0, 1, 3, 4)[:b]
            yield ''.join('C' if i in positions else 'S' for i in range(5)), 0, 0


def check_staircase(current):
    joint = {(state, m, n): (a, b)
             for a, b, state, _, left, _, m, n, *_ in a29.signatures()
             if not left}
    visited = set()
    for state, m, n in staircase():
        pair = joint[state, m, n]
        assert pair not in visited
        visited.add(pair)
        u = int(state[0] == 'S')
        s = int(state[2] == 'S')
        h = state[2:].count('S')
        assert u <= m*s  # u = v, w = 0 in the joint rank formula.
        t = 1 - n + s
        assert 2-m-n <= t <= 1+s
        assert (pair, (1, t, h-s, 1+t+h-s), h, s) in current
    assert visited == {pair for pair, *_ in current} and len(visited) == 30
    print('PASS one explicit refined witness for each of the 30 pairs')


def check():
    rows = list(branches())
    assert Counter(row for _, row in rows) == Counter(w.possibilities(before28=True))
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
    assert Counter(row for rank, row in rows if rank == 0) == Counter(w.possibilities(before21=True))
    assert {p for p, _, _, _ in w.possibilities(before21=True)} == pairs - removed[0]
    check_staircase(set(w.possibilities(before21=True)))
    print('PASS A28 = A29 = 0 leaves 30 pairs')


if __name__ == '__main__':
    check()

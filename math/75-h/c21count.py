"""Project the finite double formula onto the existing integer witnesses."""
from w import possibilities

if not __debug__:
    raise RuntimeError('Keep assertions enabled')


def theta(row):
    state, excess = row[6:8]
    d = int(state[0] == 'I')
    rank = state[:2].count('C') + excess
    bit = rank + d - 1
    assert int(state[1] == 'C') <= bit <= d
    return bit


def main():
    rows = list(possibilities(before_theta=True,details=True))
    pairs = {r[0] for r in rows}
    assert (len(rows), len(pairs)) == (192, 26)
    cases = [(120, [9, 11, 8, 4], {(24,3), (24,4), (25,2), (26,1)}),
             (72, [8, 10, 7, 3], {(25,4), (28,3), (30,2), (32,1), (33,0)})]
    for value, (count, ranks, excluded) in enumerate(cases):
        branch = [r for r in rows if theta(r) == value]
        remaining = {r[0] for r in branch}
        assert len(branch) == count and pairs - remaining == excluded
        assert [len({r[0] for r in branch if r[2] == h}) for h in range(4)] == ranks
        print('PASS historical branch theta', value, 'rows', count, 'pairs', len(remaining),
              'by h', ranks, 'excluded', sorted(excluded))
    actual = [r for r in rows if r[6][1] == 'C']
    assert (len(actual), len({r[0] for r in actual})) == (48, 16)
    current = list(possibilities(before_b30=True,details=True))
    assert current==[r for r in rows if theta(r)==0]
    assert (len(current),len({r[0] for r in current}))==(120,22)
    assert all(r[6][1]!='C' for r in current)
    print('PASS checkpoint theta = 0 and c21 = 0, 120 witnesses and 22 pairs')


if __name__ == '__main__':
    main()

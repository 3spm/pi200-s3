"""Check the integer projection for the three pinch ranks in joint.md."""
import csv
from pathlib import Path

if not __debug__:
    raise RuntimeError("Use assertions")


def possibilities():
    src = Path(__file__).resolve().parents[1] / '74-global' / 'late_signatures.csv'
    with src.open() as f:
        for row in csv.DictReader(f):
            a, b, r, A28, A29, A30, A32 = (
                int(row[k]) for k in ('a', 'b', 'r', 'A28', 'A29', 'A30', 'A32'))
            assert r == 1 and A29 <= (row['state'][4]=='I')
            state = row['state']
            low = state[:2].count('S')
            h = state[2:].count('S')
            S30 = int(state[2] == 'S')
            t35 = h-S30
            for u in range(int(state[0]=='S'),low+1):
                for v in range(u+1):
                    t27 = 1-A28+u-v
                    if t27 > 1:
                        continue
                    for w in range(v+1):
                        if v-w > A29+A30:
                            continue
                        t31 = 1-A32+S30+w
                        if not 2-A30-A32 <= t31 <= 1+S30:
                            continue
                        tau = t27+t31+t35
                        assert a+b-24 == tau+(2-r)+(1-A29)+(1-A30)+(low-u)+(v-w)
                        assert 28+tau-a-b == 1-(low-u)+(r-1)+A29+A30-(v-w)
                        assert 25+tau <= a+b <= 28+tau
                        assert tau-2 <= h <= tau
                        if not t31:
                            assert A32 and h <= 1 and a+b <= 30
                        yield (a, b), (t27, t31, t35, tau), h


def main():
    rows = list(possibilities())
    assert len(rows) == 1650
    exact = [[len({p for p, t, h in rows if t[i] == k}) for k in range(m)]
             for i, m in enumerate((2, 3, 3, 6))]
    assert exact == [[34, 34], [23, 30, 27], [35, 25, 16], [16, 19, 19, 17, 11, 8]]
    lower = [len({p for p, t, h in rows if t[3] >= k}) for k in range(6)]
    upper = [len({p for p, t, h in rows if t[3] <= k}) for k in range(6)]
    assert lower == [40, 35, 29, 22, 13, 8]
    assert upper == [16, 24, 30, 35, 38, 40]
    ranges = [sorted({h for p, t, h in rows if t[3] == k}) for k in range(6)]
    assert ranges == [[0], [0, 1], [0, 1, 2], [1, 2], [2, 3], [3]]
    print("PASS pinch ranks", exact)
    print("PASS projections by lower and upper bounds", lower, upper)
    print("PASS high ranks by total pinch rank", ranges)


if __name__ == '__main__':
    main()

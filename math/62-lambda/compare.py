"""Check the algebraic comparisons against the released Adams-EHP data."""
import argparse
import csv
from pathlib import Path

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def rows(path):
    with path.open() as f:
        reader = csv.reader(f)
        next(reader)
        yield from reader


def check(base):
    data = base/'data'
    ranks = {(int(n), int(w), int(s)): int(d) for n, w, s, d in rows(data/'rank.csv')}
    suspension = dict(rows(data/'E.csv'))
    hopf = dict(rows(data/'H.csv'))
    comp = {(a, b): c for a, b, c in rows(data/'compositions.csv')
            if a in ('11_7_1', '5_3_1') or b in ('55_0_1', '56_0_1')}

    # The small signed windows check the same dimensions and all incident d2.
    expected = [(3, 55, 8, 1, 2), (5, 53, 7, 2, 2), (6, 50, 6, 1, 2),
                (7, 50, 6, 1, 2), (8, 50, 6, 1, 3), (11, 45, 5, 1, 1),
                (18, 38, 4, 1, 3)]
    for n, w, s, a, b in expected:
        assert ranks[n,w,s] == a and ranks[n,w-1,s+3] == b
    assert ranks[6,49,10] == 2

    def E(x, count):
        for _ in range(count):
            x = suspension.get(x)
            assert not x or ' ' not in x
        return x

    stable = base/'python/stable/stable_sphere_diffs.csv'
    def matrix(r, w, s):
        return {(i, j): v for rr, n, ww, ss, i, j, v in
                (map(int, row) for row in rows(stable)) if (rr,n,ww,ss) == (r,40,w,s)}

    assert E('18_38_4', 22) == '40_38_4_0'
    t = [f'18_37_7_{i}' for i in range(3)]
    assert [E(x, 22) for x in t] == [None, '40_37_7_0', '40_37_7_1']
    assert ranks[40,38,4] == ranks[40,37,7] == 2
    assert matrix(2, 38, 4) == {(0,0): 0, (0,1): 0}
    assert matrix(2, 38, 5) == {(0,0): 0, (1,0): 0}
    assert matrix(3, 38, 4) == {(0,0): 1, (0,1): 0, (1,0): 0, (1,1): 0}
    assert comp['11_7_1','18_38_4'] == '11_45_5'
    assert [comp.get(('11_7_1', x)) for x in t] == [None, '11_44_8', '11_44_8']
    print('PASS stabilization and sigma give d3(11_45_5) = 11_44_8')

    u = [f'6_49_9_{i}' for i in range(2)]
    assert hopf['6_50_6'] == '11_45_5'
    assert [hopf.get(x) for x in u] == ['11_44_8', None]
    assert ('6_50_6','56_0_1') not in comp
    assert [comp[x,'55_0_1'] for x in u] == ['6_49_10_1']*2
    assert E('6_50_6', 2) == '8_50_6'
    assert [E(x, 2) for x in u] == ['8_49_9_1', '8_49_9_2']
    assert comp['5_3_1','8_50_6'] == '5_53_7_1'
    assert [comp.get(('5_3_1', E(x, 2))) for x in u] == [None, '5_52_10_0']
    print('PASS Hopf, h0, suspension and nu give d3(5_53_7_1) = 5_52_10_0')

    assert hopf['3_55_8'] == '5_53_7_1'
    assert [hopf[f'3_54_11_{i}'] for i in range(2)] == ['5_52_10_0', '5_52_10_1']
    print('PASS Hopf detects d3(3_55_8) = 3_54_11_0')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('adams_ehp', type=Path)
    check(parser.parse_args().adams_ehp)

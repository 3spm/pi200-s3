"""Check the stable chart input for the square in filtration 22."""
from collections import defaultdict
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '32-prime2-dec26-cut37-lemmas'))
from verify_cut37 import load_s0


def main():
    data = load_s0()
    cells = data['bullets']
    rows = defaultdict(list)
    loc = {}
    for i, c in enumerate(cells):
        loc[i] = tuple(round(c[q]) for q in ('x', 'y'))
        rows[loc[i]].append(i)

    def row(n, s, *labels):
        assert rows[n, s] == list(labels), (n, s)
        pivots = {}
        for i in labels:
            v = sum(1 << j for j in cells[i]['b'])
            assert v < 1 << len(labels)
            while v and v.bit_length() in pivots:
                v ^= pivots[v.bit_length()]
            assert v
            pivots[v.bit_length()] = v

    def mon(i):
        return [data['basis'][rows[loc[i]][j]] for j in cells[i]['b']]

    def prod(i, a, b):
        assert [a, b] in data['degs_factors']
        n, s = loc[i]
        dest = n+a, s+b
        hits = [d['p'] for d in data['prods'].get(str(i), [])
                if d['p'] and loc[d['p'][0]] == dest]
        assert len(hits) <= 1 and all(loc[j] == dest for h in hits for j in h)
        return hits[0] if hits else []

    def g(i):
        return prod(i, 20, 4)

    def arrow(i, r, *out):
        n, s = loc[i]
        assert all(loc[j] == (n-1, s+r) for j in out)
        assert dict(i=i, r=r, j=list(out)) in data['diffs']

    row(196, 22, 12895, 12896, 12897, 12898)
    arrow(12731, 2, 12895)
    arrow(12305, 4, 12896)
    assert loc[1530] == (98, 11)
    assert mon(1530) == [[1, 1, 209, 1]] and mon(12898) == [[1, 2, 209, 2]]
    arrow(1530, 6, 1711)
    row(97, 17, 1711)
    row(98, 12, 1565, 1566)
    row(98, 13, 1596)
    row(98, 14, 1647, 1648, 1649)
    row(98, 15, 1679)
    row(98, 16)
    arrow(1479, 3, 1565)
    arrow(1566, 2, 1597)
    arrow(1596, 2, 1650)
    arrow(1649, 2, 1680)
    for i in (71, 1647, 1648, 1679, 12897):
        assert cells[i]['l'] == 9000
    assert loc[71] == (20, 4) and mon(71) == [[13, 1]]
    assert loc[55] == (17, 4) and mon(55) == [[9, 1]]
    assert loc[484] == (60, 9) and mon(484) == [[80, 1]]
    assert mon(973) == [[9, 1, 80, 1]] and g(973) == [1711]
    print('PASS root, square and double of the root')

    row(154, 26, 7081, 7082)
    arrow(6947, 2, 7081)
    arrow(7082, 2, 7213)
    row(35, 7, 184)
    row(34, 8, 185)
    assert mon(185) == [[8, 1, 13, 1]]
    row(120, 18, 2992, 2993, 2994)
    arrow(2908, 2, 2992)
    arrow(2993, 3, 3170)
    arrow(2994, 2, 3086)
    assert mon(2992)[0][:2] == [0, 1] and mon(2993) == [[22, 1, 188, 1]]
    assert loc[1279] == (91, 11) and mon(1279) == [[188, 1]]
    assert not prod(184, 1, 1)
    row(64, 14, 679, 680)
    assert not prod(679, 1, 1) and prod(680, 1, 1) == [724]
    row(155, 24, 6945, 6946, 6947)
    row(155, 25, 7077, 7078, 7079, 7080)
    assert [prod(i, 0, 1) for i in rows[155, 24]] == [[], [], [7078]]
    assert mon(7077) == [mon(679)[0] + [188, 1], *mon(7078)]
    row(121, 17, 2988, 2989, 2990, 2991)
    assert [g(i) for i in rows[121, 17]] == [[], [5060], [5060], []]
    assert prod(5060, 14, 4) == [7077, 7078]
    assert g(7077) == [10364, 10365] and g(7078) == [10364]
    arrow(10175, 2, 10364)
    arrow(10176, 2, 10364, 10365)
    print('PASS Cartan and the two second images')

    row(154, 27)
    row(153, 28, 7213, 7214)
    row(173, 32, 10570, 10571)
    row(174, 30, 10369, 10370, 10371)
    arrow(10181, 2, 10369)
    arrow(10370, 4, 10900)
    arrow(10371, 2, 10570)
    assert g(7214) == [10571]
    row(175, 29, 10364, 10365, 10366, 10367, 10368)
    row(195, 33, 14821, 14822, 14823, 14824, 14825)
    assert [g(i) for i in rows[175, 29]] == [[], [14822], [14821], [14823], [14825]]
    row(175, 30, 10568)
    row(195, 34, 15042, 15043)
    assert g(10568) == [15043]
    arrow(15043, 2, 15233)
    print('PASS multiplication by g in the relative quotient and at the target')


if __name__ == '__main__':
    main()

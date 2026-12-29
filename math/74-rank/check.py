"""Exhaustive checks of the two cyclic models and the rank thresholds."""
import csv
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Use assertions")


def check(order):
    # Degrees relative to n. Every nonzero group in a block is cyclic.
    four = order == 4
    a = {-1: 2, 0: 4, 1: 2} if four else {0: 2}
    c = {-1: 2, 0: 2, 1: 2, 2: 4, 3: 2} if four else {0: 2, 2: 2}

    def hom(src, dst, shift, entries):
        assert all(i in src and i+shift in dst for i in entries)
        assert all(k*src[i] % dst[i+shift] == 0 for i, k in entries.items())
        return lambda i, u: (i+shift, u*entries.get(i, 0) % dst.get(i+shift, 1))

    def cells(g, i):
        return {(i, u) for u in range(g.get(i, 1))}

    def image(f, domain):
        return {f(*x) for x in domain}

    def kernel(f, domain):
        return {x for x in domain if f(*x)[1] == 0}

    e = hom(a, a, 1, {-1: 2, 0: 1} if four else {})
    j = hom(a, a, 1, {-1: 2} if four else {})
    d = hom(a, a, 1, {0: 1} if four else {})
    r = hom(a, a, -1, {0: 1, 1: 2} if four else {})
    h = hom(a, c, 0, {i: 1 for i in a})
    phi = hom(c, a, -2, {i: 1 for i in c if i >= 2})
    q = hom(c, a, -1, {0: 1, 1: 2} if four else {})
    susp = hom(a, c, 2, {-1: 1, 0: 2} if four else {})
    two = hom(a, a, 0, {i: 2 for i in a})
    ec = hom(c, c, 1, {0: 1, 2: 1} if four else {})
    twice = hom(c, c, 0, {i: 2 for i in c})
    for i in range(-3, 6):
        ai, ci = cells(a, i), cells(c, i)
        assert image(j, cells(a, i-1)) == kernel(h, ai)
        assert image(h, ai) == kernel(phi, ci)
        assert image(phi, ci) == kernel(j, cells(a, i-2))
        for x in ci:
            assert susp(*phi(*x)) == (i, 2*x[1] % c.get(i, 1))
            assert phi(*ec(*x)) == e(*phi(*x))
            assert q(*ec(*x)) == e(*q(*x))
        for x in ai:
            assert phi(*susp(*x)) == two(*x)
            assert q(*susp(*x)) == j(*x)
            assert q(*h(*x)) == r(*x)
            assert ec(*h(*x)) == h(*e(*x))
            assert ec(*susp(*x)) == susp(*e(*x))
            assert (d(*x)[1]+j(*x)[1]) % a.get(i+1, 1) == e(*x)[1]
            for f, g in ((e, r), (r, e), (j, r), (r, d)):
                assert f(*g(*x)) == two(*x)
            # N is zero, so each of the three squares vanishes.
            for f, g in ((r, j), (d, r), (j, d), (d, j), (j, j), (d, d),
                         (e, e), (susp, d), (susp, j), (two, r), (two, e),
                         (two, j)):
                assert f(*g(*x))[1] == 0
        ki = kernel(two, ai)
        assert image(e, ki) <= image(two, cells(a, i+1))
        assert image(j, ki) <= image(r, cells(a, i+2))
        assert image(e, kernel(r, ai)) <= image(r, cells(a, i+2))

        # Check (1) at every degree using the image of the joint matrix.
        cp = cells(c, i+1)
        rows = {((phi(*w)[1]+q(*v)[1]) % a.get(i-1, 1), phi(*v)[1])
                for w, v in product(cp, ci)}
        assert len(rows) == len(image(phi, cp))*len(image(phi, ci))*len(image(two, ai))
        assert len(ai)*len(rows) == len(cells(a, i-1))*len(ci)*len(image(two, ai))

        # Check the two formulas in cuts.md in the cyclic models.
        def quotient(values):
            return {v % min(2, c.get(i+1, 1)) for _, v in values}

        u = quotient(image(susp, cells(a, i-1)))
        w = quotient(image(ec, kernel(twice, ci)))
        assert len(u & w) == len(image(two, ai))
        assert len(ai)*len(kernel(j, cells(a, i-2))) == len(ci)*len(u)

    # In the Moore group the first coordinate is reduced modulo doubles.
    def top(x):
        i, u = x
        return i, u % min(2, a.get(i, 1))

    def moore(i):
        return set(product({top(x) for x in cells(a, i+1)}, kernel(two, cells(a, i))))

    def diagonal(f, x):
        return top(f(*x[0])), f(*x[1])

    for i in range(-2, 2):
        for x in moore(i):
            assert top(e(*x[1]))[1] == 0
            for f, shift in ((r, -1), (e, 1), (j, 1), (d, 1)):
                assert diagonal(f, x) in moore(i+shift)
        for x in cells(a, i):
            assert ((i, 0), r(*x)) in moore(i-1)
    assert len({diagonal(e, x) for x in moore(-1)}) == (4 if four else 1)


def counts():
    src = Path(__file__).resolve().parents[1] / '74-global'
    with (src / 'pairs.csv').open() as f:
        pairs = {(int(t['a']), int(t['b'])) for t in csv.DictReader(f)}
    assert len(pairs) == 49
    exact = [set() for _ in range(4)]
    n = 0
    with (src / 'signatures.csv').open() as f:
        for row in csv.DictReader(f):
            if int(row['r']) != 1:
                continue
            n += 1
            w = row['state']
            h = w[2:].count('S')
            a, b, U = (int(row[t]) for t in ('a', 'b', 'U'))
            assert a+b == 29-U+w.count('S')
            assert U <= 2+w[3:].count('I')
            assert U >= max(w[0]=='S', w[2]!='S')
            exact[h].add((a,b))
    assert n == 1125
    assert set.union(*exact) == {(a,b) for a,b in pairs if a+b >= 25 and a >= 22}
    for h, actual in enumerate(exact):
        assert actual == {(a, b) for b in range(6-h) for a in range(22+2*h, 35)
                          if 25+h+max(0,h-1) <= a+b <= min(30+h,34-b-(h==0))}
    print('PASS exact slices by h', [len(q) for q in exact])
    table = [[sum(b >= k for a, b in set.union(*exact[h:]))
              for k in range(6)] for h in range(4)]
    assert table == [[40, 31, 22, 14, 7, 2], [31, 23, 15, 8, 3, 0],
                     [20, 14, 8, 3, 0, 0], [11, 7, 3, 0, 0, 0]]
    return table


def cut_arithmetic():
    def last(m, k):
        return (k+3)//2 + int(m == 3)

    table = [(3, 198, 100, 99), (3, 199, 100, 100),
             (5, 200, 99, 98), (5, 201, 99, 99)]
    for m, i, s, t in table:
        assert last(m, i-m) == s and last(m, i-1-m) == t
        n = 101 if m == 3 else 100
        assert s < n and t <= n
    for k in range(1, 197):
        for m in range(3, k+2, 2):
            s = last(m, k)+1
            for a, b in ((2*m+1, k+1-m), (2*m+3, k-m)):
                if b > 0:
                    assert s-2 > last(a, b)
                elif b == 0:
                    assert s >= 3


if __name__ == '__main__':
    check(2)
    check(4)
    cut_arithmetic()
    print('PASS two EHP and Moore models')
    print('PASS four finite image cutoffs')
    print('PASS conditional counts', counts())

"""Degree checks for the squaring-map calculation in squaring.md.

The tabulated comparison uses no degree-200 assumptions. It is a check
of the indexing, not a proof of any entry in the reference tables.
"""
from collections import Counter
from itertools import product


# Derived 2-ranks starting at pi_(d+1) of S^d, one digit per degree.
# Sources and status of the reference data are listed in squaring.md.
RANK = {
    5: "1111111132332222332323345654645",
    9: "1110011342201244422134675735",
    17: "111001123110022353313",
    33: "111001",
}
# Reference 2-adic length in S^3 starting with pi_4.
LENGTH = "11211001234211124432112355543344"


def moore_length(d, n):
    """log2 |[P^(n+1)(2), S^d]|. The free bottom class has no 2-torsion."""
    def tor(j):
        if j <= d:
            return 0
        return int(RANK[d][j - d - 1])
    return tor(n) + tor(n + 1) + int(n + 1 == d)


def check_small():
    for n, expected in enumerate(LENGTH, 4):
        terms = tuple(moore_length(d, n + i) for i, d in enumerate(RANK))
        result = sum(terms[::2]) - sum(terms[1::2])
        assert result == int(expected), (n, terms, result, expected)
    print('PASS lengths in degrees 4 through 35, including all four bottom cases')


def rank(xs):
    basis = {}
    for x in xs:
        while x:
            i = x.bit_length() - 1
            if i not in basis:
                basis[i] = x
                break
            x ^= basis[i]
    return len(basis)


def higher_spheres(k5, q5, k9, k7, e_tor, e_mod, eta5, eta9):
    """Binary columns for E^2 on torsion and mod 2, then eta on S^5 and S^9.

    k5 = dim pi_200(S^5)[2], q5 = dim pi_201(S^5)/2
    k9 = dim pi_201(S^9)[2], k7 = dim pi_199(S^7)[2].
    E_mod and eta9 land in the SAME coordinates of pi_202(S^9)/2.
    """
    assert len(e_tor) == k7 and len(eta5) == k5 and len(eta9) == k9
    assert all(0 <= x < 1 << k9 for x in e_tor)
    assert all(0 <= x < 1 << q5 for x in eta5)
    assert all(x >= 0 for x in (*e_mod, *eta9))
    t = k7 - rank(e_tor)
    v = rank(e_mod)
    j = v + rank(eta9) - rank([*e_mod, *eta9])
    length = k5 + q5 - k9 + t - v
    b = rank(eta5) - j
    assert b >= 0 and 2*b <= length
    return length - 2*b, b


def unitary_rank(eta5, nu5_E):
    """All columns must use a common basis of pi_201 S^5 / 2."""
    assert all(x >= 0 for x in (*eta5, *nu5_E))
    return rank([*eta5, *nu5_E]) - rank(nu5_E)


def check_intersections():
    # Independent test using actual sets of vectors in a common target.
    def span(cols):
        out = {0}
        for col in cols:
            out |= {x ^ col for x in out}
        return out
    for a, b, c, d in product(range(8), repeat=4):
        s, t = (a, b), (c, d)
        j = rank(s) + rank(t) - rank(s + t)
        assert 1 << j == len(span(s) & span(t))
        assert unitary_rank(s, t) == rank(s) - j
        assert (unitary_rank(s, t) == 0) == (span(s) <= span(t))
        # Synthetic dimensions with t=1, v=rank(s) and rank(eta5)=2.
        pair = higher_spheres(4, 4, 2, 2, [1, 1], s, [1, 2, 3, 0], t)
        assert pair == (7 - rank(s) - 2*(2-j), 2-j)
    print('PASS 4096 intersection tests on binary matrices')


def check_pairs():
    # The published interval in the project README. This is an arithmetic
    # projection only. No topological values in degree 200 are assigned here.
    pairs = {(a, b) for b in range(4)
             for a in range(max(28-b, 26), min(33-b, 34-2*b, 37-3*b) + 1)}
    assert len(pairs) == 20
    by_length = Counter(a+2*b for a, b in pairs)
    parity = Counter(a % 2 for a, b in pairs)
    assert [by_length[i] for i in range(28, 35)] == [1, 2, 3, 3, 4, 4, 3]
    assert parity == {0: 11, 1: 9}
    print('20 pairs. Lengths 28..34:', [by_length[i] for i in range(28, 35)])
    print('Even and odd length:', parity[0], parity[1])
    bins = Counter(b for a, b in pairs)
    assert [bins[b] for b in range(4)] == [6, 6, 5, 3]
    assert sum(n for b, n in bins.items() if b > 0) == 14
    print('If b=0:', bins[0], ' If b>0:', len(pairs) - bins[0])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check_small()
    check_intersections()
    check_pairs()

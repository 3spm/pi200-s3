"""Compare an eta null and a Moore extension in filtration 30."""
from collections import defaultdict
from functools import cache
import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Keep assertions enabled')
here = Path(__file__).resolve().parent
sys.path.insert(0, str(Path.cwd()/'data/resolutions/secondary'))
from milnor import Algebra, add

A = Algebra(16)
G = defaultdict(list)
D = defaultdict(dict)


def primary():
    path = Path.cwd()/'math/49-targets/primary.json.gz'
    for n, s, i, col in json.loads(gzip.decompress(path.read_bytes())):
        assert i == len(G[n, s])
        G[n, s].append((n, s, i))
        for d, j, b in col:
            if d > 16:
                continue
            x = n+1-d, s-1, j
            assert (n, s, i) not in D[x]
            D[x][n, s, i] = b
    assert len(G[201, 30]) == len(G[199, 30]) == 5
    assert len(G[200, 30]) == 7


def cut(v, degree, k):
    # Contraction by xi_1^k, dual to multiplication in A_*.
    return add(A.code(a-k) for a in A.vec(v, degree) if a % 64 >= k)


@cache
def equation(n, s, i, m, j, t, index):
    # Use degree d of the R (t=0) or the T (t=1) equation.
    assert t in (0, 1)
    d = m+2-2*t-n
    assert 186 <= n <= 203 and 187 <= m <= 205 and 28 <= s <= 33
    assert 0 <= d <= 16-2*t and 0 <= index < len(A.base[d])
    x = G[n, s][i]
    y = G[m, s+1][j]
    row = set()

    def term(key, v):
        if (v >> index) & 1:
            row.symmetric_difference_update([key])

    if t:
        term('constant', cut(D[x].get(y, 0), d+1, 1))
    for e in range(d+1):
        # D R or D T
        for p in G[n-1+2*t+e, s]:
            if y not in D[p]:
                continue
            for a in range(len(A.base[e])):
                term((t, x, p, a), A.mulvec(D[p][y], 1 << a, d-e, e))
        # R D or T D
        for p in G[m+1-2*t-e, s+1]:
            if p not in D[x]:
                continue
            for a in range(len(A.base[e])):
                term((t, p, y, a), A.mulvec(1 << a, D[x][p], e, d-e))
        if t:
            # R applied to the cross term on the eta cone
            for p in G[m+1-e, s+1]:
                if p not in D[x]:
                    continue
                b = cut(D[x][p], d-e+2, 2)
                for a in range(len(A.base[e])):
                    term((0, p, y, a), A.mulvec(1 << a, b, e, d-e))
    return frozenset(row)


def main():
    primary()
    assert all((200, 30, 0) not in D[x] for x in G[200, 29])
    print('PASS bit 1 has no Moore first boundary from X29')
    # Each triple gives the input stem, index, and Milnor coordinate.
    short = [(193, 3, 3), (194, 0, 2), (197, 1, 1), (197, 2, 1), (197, 0, 1)]
    for i, (n, j, a) in enumerate(short):
        assert equation(n, 29, j, 200, 0, 1, a) == {(1, (199, 30, i), (200, 30, 0), 0)}
    print('PASS all five entries of [1] T on Y30 vanish by single equations')
    cert = [tuple(map(int, line.split())) for line in
            (here/'b30cone.txt').read_text().splitlines()]
    assert len(set(cert)) == len(cert) == 316
    cases = [cert, [(196, 29, 0, 200, 0, 0, 2)], [(196, 29, 1, 200, 0, 0, 2)],
             [(199, 29, 1, 200, 0, 0, 1)], [(200, 29, 2, 200, 0, 1, 0)]]
    for i, equations in enumerate(cases):
        total = set()
        for key in equations:
            total.symmetric_difference_update(equation(*key))
        assert total == {(0, (201, 30, i), (200, 30, 0), 0)}
    print('PASS all five entries of [1] R on Z30 vanish by 316,1,1,1,1 equations')


if __name__ == '__main__':
    main()

"""Check the Moore lift calculation and the bar test for the Hopf cone."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "41-incoming37"))
import stable
from milnor import Algebra, add, bits


def op(R, n, s, x, m, y):
    return add(R.d[m, s+1, j].get((n, s, i), 0)
               for i in bits(x) for j in bits(y))


def column(R, n, s, x, m, k=1):
    return sum(1 << j for _, _, j in R.rows[m, s+1]
               if (k & op(R, n, s, x, m, 1 << j)).bit_count() % 2)


def columns(R, n, s, m, k=1):
    return [column(R, n, s, 1 << i, m, k) for _, _, i in R.rows[n, s]]


def tags():
    def rows(file):
        with (stable.res / file).open() as f:
            for line in f:
                yield tuple(map(int, line.split()))
    ids = {(n, s, k): 1 << i for n, s, i, _, k in rows("lin38.ids")}
    T = {(n, s, 1 << i): (c, ids[n-c, s, k])
         for n, s, i, c, k in rows("q198.ids") if s <= 20}
    assert T[181, 14, 4] == (1, 1)
    assert T[180, 14, 1] == (0, 1)
    assert T[179, 15, 2] == (0, 2)
    assert T[180, 18, 256] == (1, 16)
    assert [T[195, 20, 1 << i] for i in range(5)] == [
        (0, 1), (0, 8), (0, 16), (1, 1), (1, 8)]


def primary(S, M):
    tags()
    assert columns(S, 180, 14, 180) == [0, 0, 2, 0, 4]
    assert columns(S, 180, 13, 180) == [0, 16]
    assert columns(S, 179, 14, 179) == [16, 4, 0]
    assert columns(S, 179, 18, 179) == [0]*5
    assert columns(S, 195, 19, 195) == [2, 4, 32]
    assert columns(S, 194, 20, 194) == [0, 4, 2, 0]
    assert column(M, 181, 14, 4, 196) == 6
    assert column(M, 180, 14, 1, 181) == 16
    assert column(M, 179, 15, 2, 180) == 16
    assert column(M, 180, 18, 2, 180) == 0
    assert column(M, 180, 18, 2, 195) == 2
    assert columns(M, 180, 19, 195) == [0, 0, 0, 4, 0, 4]
    assert column(S, 179, 15, 2, 194) == 0
    assert columns(S, 186, 18, 193) == [12, 96, 0, 0, 0, 64, 0]
    # The coextension reads Sq²Sq¹, hence the coordinate dual to ξ₂.
    for x in (12, 96, 64):
        assert not column(S, 193, 19, x, 195, 2) & 1
    assert columns(M, 181, 17, 188) == [38, 40, 0, 0, 224, 168, 0, 0, 0]
    assert columns(M, 188, 18, 195) == [0]*9
    assert columns(M, 188, 19, 195) == [4, 0, 17, 0, 0, 0]
    print("PASS primary products, inclusion and pinch coordinates", flush=True)


def bar(M):
    """Only positive middle operations, with outer degrees at least two."""
    A = Algebra(9)
    pivots = {}

    def rem(z):
        while z and max(z) in pivots:
            z ^= pivots[max(z)]
        return z

    for u in A.deg:
        for v in A.deg:
            for w in A.deg:
                a, b, d = A.deg[u], A.deg[v], A.deg[w]
                if min(a, d) < 2 or not b or a+b+d != 9:
                    continue
                # vw minus the binary lift of its reduction, in the kernel.
                coords = [(-1, A.two.get((v, w), 0)), *A.ycomponent(v, w)]
                kernel = [(j, m) for j, mask in coords
                          for m in A.vec(mask, b+d-A.corr_deg(j))]
                assert A.obstruction(u, kernel) & 1 == 0
                z = rem({(x, w) for x in A.vec(A.mul(u, v), a+b)}
                        ^ {(u, y) for y in A.vec(A.mul(v, w), b+d)})
                if z:
                    pivots[max(z)] = z

    for x in (38, 40, 168, 224):
        for y in (1, 8, 16):
            z = set()
            for n in range(188, 196):
                d = n-188+1
                for _, _, i in M.rows[n, 19]:
                    l = op(M, n, 19, 1 << i, 195, y)
                    r = op(M, 188, 18, x, n, 1 << i)
                    if l and r:
                        assert 2 <= d <= 7
                        z ^= {(u, v) for u in A.vec(l, 9-d) for v in A.vec(r, d)}
            assert not rem(z)
    print("PASS secondary Hopf cone correction on all twelve tests", flush=True)


def signed(i, R, stems, grades, widths):
    stable.stems, stable.grades = stems, grades
    with TemporaryDirectory() as td:
        data, check = Path(td) / "input", Path(td) / "check.hpp"
        check.write_text(f'#define H4_TARGET {i}\n#include "{here}/h4.hpp"\n')
        with data.open("w") as f:
            stable.tables(f, Algebra(22))
            stable.primary(f, R)
        stable.run(data, check, stems=stems, grades=grades, widths=widths,
                   max_gap=len(widths), extended=True)


if __name__ == "__main__":
    S = stable.Resolution(stable.res / "lin38.res")
    M = stable.Resolution(stable.res / "q198.res")
    primary(S, M)
    bar(M)
    signed(1, S, (159, 198), (9, 22), (15, 14, 12, 10, 8, 6, 4))
    signed(2, M, (164, 189), (10, 21), (15, 14, 12, 10, 8, 6))
    signed(3, M, (168, 198), (13, 23), (17, 16, 14, 12))

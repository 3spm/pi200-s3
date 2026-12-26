"""Replayable verification for the reconstructed cut-37 lemmas (hidden34, missing37).

Run from the repository root:
    python3 -B math/32-prime2-dec26-cut37-lemmas/verify_cut37.py
"""
from collections import defaultdict
import io
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / "data" / "resolutions"
sys.path.insert(0, str(RES / "thirdpage"))
from kappa import Algebra, Product, Resolution  # noqa: E402


class Affine:
    def __init__(self):
        self.pivots = {}

    def add(self, row):
        r = self.reduce(row)
        if r == 0:
            return
        assert r != 1, "inconsistent affine system"
        self.pivots[r.bit_length() - 1] = r

    def reduce(self, r):
        while r:
            p = r.bit_length() - 1
            if p in self.pivots:
                r ^= self.pivots[p]
            else:
                return r
        return 0


def load_m24():
    raw = subprocess.check_output(
        ["git", "show", "archive/pre-simplify:bockstein_20261214/tail_inputs/baer/M24.json"],
        cwd=ROOT,
    )
    sy = Affine()
    terms = {}

    def bit(u):
        k = tuple(tuple(i) for i in u)
        return 1 << terms.setdefault(k, len(terms) + 1)

    for row in json.loads(raw):
        val = 0
        for term in row:
            val ^= 1 if term is None else bit(term)
        sy.add(val)

    def coeff(n, f, i, j):
        k = ((n - 1, f + 2, j), (n, f, i))
        return 0 if k not in terms else sy.reduce(1 << terms[k])

    return sy, coeff


def load_s0():
    za = RES / "PI200_section217_certificate.zip"
    with ZipFile(za) as z, ZipFile(io.BytesIO(z.read("section202_input.zip"))) as zz:
        txt = zz.read("central/S0.js").decode()
    return json.loads(txt.split("=", 1)[1].strip().rstrip(";"))


def main():
    S = Resolution(RES / "lin45.res")
    P = Product.__new__(Product)
    P.A = Algebra(21)
    P.S = S
    P.M = S

    def H(n, f):
        return [
            sum(S.d[g].get(v, 0) << i for i, g in enumerate(S.rows[n, f + 1]))
            for v in S.rows[n, f]
        ]

    # Basis alignment from lin45.ids and q198.ids
    sid = {
        (f, x): (n, i, c)
        for n, f, i, c, x in (
            map(int, line.split()) for line in (RES / "lin45.ids").read_text().splitlines()
        )
    }
    mid = defaultdict(list)
    for line in (RES / "q198.ids").read_text().splitlines():
        n, f, i, c, x = map(int, line.split())
        sn, si, sc = sid.get((f, x), (None, None, None))
        mid[(n, f)].append((i, c, x, sn, si, sc))

    sy, coeff = load_m24()
    assert len(sy.pivots) == 17139

    chart = load_s0()
    diffs_out = defaultdict(list)
    diffs_in = defaultdict(list)
    for r in chart["diffs"]:
        diffs_out[r["i"]].append((r["r"], r["j"]))
        for j in r["j"]:
            diffs_in[j].append((r["r"], r["i"]))

    def rows_at(stem, fl):
        return [
            (
                i,
                b["b"],
                b["l"],
                [(r, si, round(chart["bullets"][si]["y"])) for r, si in diffs_in[i]],
                [(r, jj, [round(chart["bullets"][j]["y"]) for j in jj]) for r, jj in diffs_out[i]],
            )
            for i, b in enumerate(chart["bullets"])
            if round(b["x"]) == stem and round(b["y"]) == fl
        ]

    # 1. Exact quotient g pi_196(S_34 / S_36) = 8
    assert len(S.rows[196, 34]) == 5 and len(S.rows[196, 35]) == 3
    assert H(196, 34) == [0] * 5

    # 2. Identify S(196, 34)[4] = h_0^2 MP^2 M^2 (#15226) and check d_2^{M_34}(T(196, 4))
    assert H(196, 32) == [0, 0, 0, 8, 0]
    assert H(196, 33) == [0, 0, 0, 16]
    assert H(196, 35) == [0, 0, 0]
    assert H(196, 36) == [0, 0, 16]
    assert mid[(197, 34)][6][1] == 1 and mid[(197, 34)][6][4] == 4
    d2_t4 = [j for j in range(len(mid[(196, 36)])) if coeff(197, 34, 6, j) == 1]
    assert d2_t4 == [1, 2]
    assert all(coeff(197, 34, 6, j) in (0, 1) for j in range(len(mid[(196, 36)])))
    # B_2(S_34)^{196, 36} = 0 (no d_2 from S(197,34) into B(196,36))
    for i, c, _x, _sn, _si, _sc in mid[(197, 34)]:
        if c == 0:
            assert all(
                coeff(197, 34, i, j) == 0
                for j in range(len(mid[(196, 36)]))
                if mid[(196, 36)][j][1] == 0
            )
    assert [j for j in range(len(mid[(196, 36)])) if coeff(197, 34, 2, j) == 1] == [5]
    for i in (0, 1, 3, 4, 5):
        assert all(coeff(197, 34, i, j) == 0 for j in range(len(mid[(196, 36)])))
    assert all(not out for _, _, _, _, out in rows_at(197, 34))

    # 3. Identify S(196, 36)[0] = g^3 x_{136, 24} (#15683) and ker(d_2) = span{0, 1+2}
    v = 1
    n, f = 136, 24
    for _ in range(3):
        v = P.multiply(n, f, v, 20, 4)
        n += 20
        f += 4
    assert v == 1
    assert [j for j in range(len(mid[(195, 38)])) if coeff(196, 36, 0, j) == 1] == []
    assert [j for j in range(len(mid[(195, 38)])) if coeff(196, 36, 1, j) == 1] == [3]
    assert [j for j in range(len(mid[(195, 38)])) if coeff(196, 36, 2, j) == 1] == [3]
    # Check g^8 m = 1 in S(195,39) is nonzero in E_3(S_34)^{195,39}
    w = 1
    n, f = 35, 7
    for _ in range(8):
        w = P.multiply(n, f, w, 20, 4)
        n += 20
        f += 4
    assert w == 1
    assert H(195, 38) == [0, 0, 32, 0, 0]
    assert all(
        coeff(196, 37, i, 0) == 0 for i in range(len(mid[(196, 37)]))
    )
    assert any(i == 15683 and r == 3 and jj == [16118] for i, _, _, _, out in rows_at(196, 36) for r, jj, _ in out)

    # 4. Truncated sphere survivors in S_34(196, 34..44) and S_36(195, 36..44)
    def surviving(stem, trunc, f_lo, f_hi):
        res = {}
        for fl in range(f_lo, f_hi + 1):
            s = [
                (i, l)
                for i, _, l, din, dout in rows_at(stem, fl)
                if not dout and not any(yf >= trunc for _, _, yf in din)
            ]
            if s:
                res[fl] = s
        return res

    s196_34 = surviving(196, 34, 34, 44)
    assert s196_34 == {
        34: [(15224, 2), (15225, 2), (15226, 2)],
        35: [(15438, 2), (15439, 3)],
        36: [(15682, 9000)],
        43: [(17265, 9997), (17266, 9997)],
    }, s196_34
    # Confirm first.md §4 bullet 2 data at (196,43) -> (195,46) and (197,40..41)
    assert [(i, l) for i, _, l, _, _ in rows_at(196, 43)] == [
        (17264, 3), (17265, 9997), (17266, 9997), (17267, 9998), (17268, 9998), (17269, 9998)
    ]
    assert [(i, l) for i, _, l, _, _ in rows_at(195, 46)] == [(17818, 2), (17819, 3), (17820, 9998)]
    assert any(i == 16775 for i, _, _, _, _ in rows_at(197, 40))
    assert any(i == 16776 and l == 9997 for i, _, l, _, _ in rows_at(197, 40))
    assert any(i == 17043 and l == 9997 for i, _, l, _, _ in rows_at(197, 41))

    s195_34 = surviving(195, 34, 37, 44)
    assert s195_34 == {39: [(16120, 9996)]}, s195_34
    s195_36 = surviving(195, 36, 36, 44)
    assert s195_36 == {
        36: [(15441, 2), (15442, 4), (15443, 9000)],
        37: [(15685, 2)],
        38: [(15880, 4)],
        39: [(16120, 9996)],
    }, s195_36
    # Confirm first.md §4 bullet 1 data at (195,39) -> (194,43)
    assert [(i, l) for i, _, l, _, _ in rows_at(194, 43)] == [
        (16790, 2), (16791, 2), (16792, 2), (16793, 4), (16794, 4), (16795, 9997), (16796, 9998)
    ]
    assert [(i, l) for i, _, l, _, _ in rows_at(195, 40)] == [
        (16359, 2), (16360, 9998), (16361, 9998)
    ]

    # 5. Identify S(195,36)[0] = g^5 * S(95,16)[0] (#15442) and B_2(S_34)^{195,36} = span{2}
    assert H(195, 35) == [0] * 4 and H(195, 36) == [0] * 5
    assert len(S.rows[95, 16]) == 3
    g5 = []
    for i in range(3):
        u = 1 << i
        n, f = 95, 16
        for _ in range(5):
            u = P.multiply(n, f, u, 20, 4)
            n += 20
            f += 4
        g5.append(u)
    assert g5 == [1, 0, 0], g5
    assert [j for j in range(len(mid[(195, 36)])) if coeff(196, 34, 0, j) == 1] == [2]
    assert [j for j in range(len(mid[(196, 36)])) if coeff(197, 34, 2, j) == 1] == [5]
    assert mid[(196, 36)][5][1] == 1 and mid[(196, 36)][5][4] == 2
    assert mid[(196, 36)][3][1] == 1 and mid[(196, 36)][3][4] == 0
    assert all(coeff(196, 36, 3, j) == 0 for j in range(len(mid[(195, 38)])))

    # 6. Check cmp44w14.txt singletons 50640..50645 at (200, 37, M_bit=3 [mask 8])
    rows_37_3 = []
    for line in (RES / "cmp44w14.txt").read_text().splitlines():
        a, nn, ff, ii, jj, *rest = map(int, line.split())
        if nn == 200 and ff == 37 and ii == 3:
            assert rest == [a]
            rows_37_3.append((jj, a))
    assert rows_37_3 == [
        (0, 50640), (1, 50641), (2, 50642), (3, 50643), (4, 50644), (5, 50645)
    ]

    print("PASS: hidden34 (I_{34,36} <= 3) and missing37 (projected image length <= 2) checks verified.")


if __name__ == "__main__":
    main()

"""Test primary right products for the grade-15 double and its incoming sources."""
from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
root = here.parents[1]
sys.path.insert(0, str(here.parent / "33-secondary"))
sys.path.insert(0, str(here.parent / "32-prime2-dec26-cut37-lemmas"))
from primary214 import bits, count, read, words
from verify_cut37 import load_s0

# Degree 84 is the largest stable internal degree after removing Hopf factors.
limit = 84
basis = [tuple(reversed(words(d))) for d in range(limit + 1)]
index = {w: i for block in basis for i, w in enumerate(block)}


def load_ordinary(directory):
    digest = sha256()
    for s in range(1, 16):
        digest.update((directory / f"dg{s}.bin").read_bytes())
        for n, j, row in read(directory, s):
            assert j == len(groups[n, s])
            groups[n, s].append((n, s, j))
            raw[n, s, j] = row
    assert digest.hexdigest() == "6e312340aa2eb2cd509a7e4d8c5fc098b5eba10bf3dc6cb1d24f21ae5cd4d082"


groups = defaultdict(list)
raw = {}


@cache
def blocks(n, s):
    # Offsets in the compact unstable resolution, including lower stems.
    pos = 0
    entries = []
    for m in range(3, n + 1):
        d = n + 1 - m
        width = count(d, (n + s) // 2)
        for key in groups[m, s - 1]:
            if m >= 101 and d <= limit:
                assert width == len(basis[d])
                entries.append((key, d, pos, (1 << width) - 1))
            pos += width
    return entries


@cache
def column(key):
    return [(pred, d, v) for pred, d, pos, mask in blocks(*key[:2])
            if (v := (raw[key] >> pos) & mask)]


def hop(n, s, d):
    result = []
    for x in groups[n, s]:
        out = 0
        for y in groups[n + d - 1, s + 1]:
            for pred, degree, v in column(y):
                if pred == x and v & 1:
                    assert degree == d
                    out |= 1 << y[2]
        result.append(out)
    return result


def screen():
    chart = load_s0()
    assert hop(185, 14, 16) == [0, 16, 0, 108, 305]
    assert hop(185, 14, 1) == [0, 0, 0, 0, 16]
    assert hop(184, 14, 2) == [0, 4, 8, 16]
    for s, eta, nu in [(12, 32, 16), (13, 64, 32)]:
        assert hop(194, s, 8)[0] == 4
        assert hop(198, s, 4)[0] == nu
        assert hop(200, s, 2)[s - 12] == eta
    easy = {"h_0", "h_1", "h_2", "h_3", "h_5", "h_6"}
    tests = [
        (200, 15, 1, 99, [21, 33, 42, 58, 100, 130, 139, 182, 200, 241, 539, 565, 808]),
        (201, 12, -1, 11, []),
        (201, 13, ~(4 | 16 | 32), 29, [100, 565]),
        (201, 14, ~(4 | 32 | 64), 56, [21, 58, 100, 200, 241, 565]),
    ]
    for N, S, mask, expected, ids in tests:
        for d in (1, 2, 4, 8, 32, 64):
            assert not any(v & mask for v in hop(N + 1 - d, S - 1, d))
        remaining = {}
        total = 0
        for i, b in enumerate(chart["bullets"]):
            n, s = N - round(b["x"]), S - round(b["y"])
            if b["l"] != 9000 or not (N <= 2*n - 2 and n < N and 1 <= s < S and groups[n, s]):
                continue
            assert N + S < 2 * (n + s)
            total += 1
            for j in b["b"]:
                mon = chart["basis"][b["i0"] + j]
                factors = {chart["gen_names"][k] for k in mon[::2]}
                if not factors & easy:
                    remaining[i] = n, s
        assert total == expected and sorted(remaining) == ids
        print(f"PASS U({N},{S}) has {total} sphere entries, "
              f"{len(ids)} remaining after the Hopf test", flush=True)
        yield N, S, mask, set(remaining.values())


def cofiber():
    # The columns before and after the separator encode d2 and d3.
    rows = (here.parent / "45-no15/ordinary.txt").read_text().splitlines()
    split = rows.index("-1")
    d2, d3 = set(rows[:split]), set(rows[split + 1:])
    for j, x in enumerate((50, 0, 0, 178, 128)):
        assert f"185 14 {j} " + (f"1 0 {x}" if x else "0") in d2
    assert 50 ^ 178 ^ 128 == 0
    assert {"184 14 3 0", "184 17 2 0"} <= d2
    assert {"185 14 25 1 1117 4 0", "184 17 4 1 0 16 1 8",
            "184 14 8 1 1117 128 1 281"} <= d3
    assert 108 ^ 305 == 349
    print("PASS cofiber input 8, 25 and primary image 349")


@cache
def square(a, d, i):
    """Left multiplication by Sq^a on admissible word i of degree d."""
    w = basis[d][i]
    if not w or a >= 2 * w[0]:
        return 1 << index[(a,) + w]
    b, tail = w[0], index[w[1:]]
    z = 0
    for j in range(a // 2 + 1):
        if (a - 2 * j) & ~(b - j - 1):
            continue
        u = square(j, d - b, tail) if j else 1 << tail
        for k in bits(u):
            z ^= square(a + b - j, d - b + j, k)
    return z


def act(r, t, a, vector):
    """Multiply a homogeneous vector of F_r(t) by Sq^a."""
    result = 0
    dst = offsets[r, t + a]
    for j, (degree, shift, mask) in enumerate(offsets[r, t]):
        part = (vector >> shift) & mask
        if part:
            value = 0
            for i in bits(part):
                value ^= square(a, t - degree, i)
            result ^= value << dst[j][1]
    return result


def multiply(r, t, degree, op, vector):
    result = 0
    for i in bits(op):
        x, u = vector, t
        for a in reversed(basis[degree][i]):
            x = act(r, u, a, x)
            u += a
        result ^= x
    return result


offsets, matrices = {}, {}


def extend(t, r, births, cycles):
    """Make F_r(t) exact at F_{r-1}(t). Return a section and kernel."""
    blocks = offsets[r, t] = []
    cols = matrices[r, t] = []
    pivots, kernel = {}, []

    def reduce(v):
        x = 0
        while v and (pivot := pivots.get(v.bit_length() - 1)):
            v ^= pivot[0]
            x ^= pivot[1]
        return v, x

    def insert(v, new):
        residual, x = reduce(v)
        i = len(cols)
        if residual:
            pivots[residual.bit_length() - 1] = residual, x ^ (1 << i)
        elif new:
            return
        else:
            kernel.append(x ^ (1 << i))
        cols.append(v)
        if new:
            blocks.append((t, i, 1))
            births.append(t)

    # All positive-degree multiples of the older generators.
    for j, degree in enumerate(births):
        size = len(basis[t - degree])
        blocks.append((degree, len(cols), (1 << size) - 1))
        for w in basis[t - degree]:
            u = t - w[0]
            k = offsets[r, u][j][1] + index[w[1:]]
            insert(act(r - 1, u, w[0], matrices[r, u][k]), False)

    first_new = len(cols)
    for v in cycles:
        insert(v, True)
    assert len(pivots) == len(cycles)
    return reduce, kernel, first_new


def test_products(tests):
    cases = defaultdict(set)
    entries = {}
    checked = set()
    for N, S, mask, pairs in tests:
        if not pairs:
            continue
        out = {key for key in groups[N, S] if mask >> key[2] & 1}
        if N == 200:
            pairs.add((185, 14))  # Nonzero h4 control.
        # Keep only generators needed recursively from a tested output.
        support = {S: out}
        for s in range(S, 8, -1):
            support[s - 1] = {p for y in support[s] for p, _, _ in column(y)
                              if p[0] >= 123}
        for n, s in pairs:
            assert 123 <= n and 8 <= s and N + S - n - s <= limit
            for x in groups[n, s]:
                if x not in support[s]:
                    continue
                entries[x, x] = 1
                checked.update((x, y) for y in out)
                for g in range(s + 1, S + 1):
                    for y in support[g]:
                        if y[0] >= n:
                            cases[g - s, y[0] + g - n - s].add((x, y))

    dims = Counter()
    for row in (root / "data/resolutions/lin45.ids").read_text().splitlines():
        w, r, *_ = map(int, row.split())
        dims[w + r, r] += 1
    nonzero = []
    births = defaultdict(list)
    for t in range(limit + 1):
        size = len(basis[t])
        offsets[0, t] = [(0, 0, (1 << size) - 1)]
        kernel = [1 << i for i in range(size)] if t else []
        for r in range(1, min(7, t) + 1):
            solve, kernel, first = extend(t, r, births[r], kernel)
            assert len(matrices[r, t]) - first == dims[t, r]
            for x, y in cases[r, t]:
                rhs = 0
                for pred, d, v in column(y):
                    if a := entries.get((x, pred)):
                        rhs ^= multiply(r - 1, t - d, d, v, a)
                residue, value = solve(rhs)
                assert residue == 0
                if value:
                    entries[x, y] = value
                if (x, y) in checked and value >> first:
                    nonzero.append((x, y, value >> first))
    assert nonzero == [((185, 14, 4), (200, 15, 0), 1)]
    print("PASS all remaining products and the nonzero h4 control")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        load_ordinary(Path(sys.argv[1]) / "work/wide")
    elif len(sys.argv) == 1:
        with tempfile.TemporaryDirectory() as work:
            for s in range(1, 16):
                name = f"dg{s}.bin"
                data = subprocess.check_output(
                    ["git", "show", f"archive/pre-simplify:work/wide/{name}"], cwd=root)
                (Path(work) / name).write_bytes(data)
            load_ordinary(Path(work))
    else:
        raise SystemExit("Usage: python3 -B verify.py [ARCHIVE]")
    cofiber()
    test_products(screen())

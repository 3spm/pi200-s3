"""Replay the two filtered comparisons at X25 from the archived inputs.

Use Python 3.11 or later and a C++20 compiler. The only argument is the
extracted archive/pre-simplify directory. Build products are temporary.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json
import os
import sqlite3
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

HERE = Path(__file__).resolve().parent
A = Path(sys.argv[1]).resolve()
W = A / "work"
B = A / "bockstein_20261214"
U = B / "left/full21.res"
L = W / "lower/lin38.res"


def scalar_columns(path, edges):
    # The affine value of variable zero is one. Use a fresh bit for each
    # free variable. Keep all triangular substitutions, including those
    # outside the selected matrices.
    values = [1]
    free = 0
    rows = {key: {} for key in edges}
    with path.open() as f:
        for line in f:
            i, n, s, r, c, *terms = map(int, line.split())
            assert len(values) == i
            if terms:
                assert terms.pop() == i
                v = 0
                for j in terms:
                    assert 0 <= j < i
                    v ^= values[j]
            else:
                free += 1
                v = 1 << free
            values.append(v)
            if (n, s) in rows:
                assert v in (0, 1) and (r, c) not in rows[n, s]
                rows[n, s][r, c] = v
    for key, (height, expected) in edges.items():
        m = rows[key]
        assert len(m) == height * len(expected)
        cols = [sum(m[r, c] << r for r in range(height)) for c in range(len(expected))]
        assert cols == expected
        print(key, cols)


def low():
    cells = []
    with U.open() as f:
        first, last, n0, n1, count = map(int, next(f).split())
        assert (first, n0) == (0, 3) and last >= 5 and n1 >= 13
        for row in f:
            n, s, i, k, *entries = map(int, row.split())
            assert len(entries) == 2 * k
            if (n, s, i) == (12, 4, 0):
                d = {cells[j]: a for j, a in zip(entries[::2], entries[1::2])}
                assert d[11, 3, 0] == 1  # Sq^2
            cells.append((n, s, i))
    assert len(cells) == count
    assert [(n, s, i) for n, s, i in cells if n in (11, 12, 13)
            and s <= {11: 3, 12: 5, 13: 2}[n]] == [(11, 3, 0), (12, 4, 0), (12, 5, 0)]


def lin():
    db = sqlite3.connect(":memory:")
    with ZipFile(A / "lower_20261215/inputs/kervaire_database.zip") as f:
        db.deserialize(f.read("kervaire/S0_AdamsSS_t261.db"))
    ids = {(n, s, x): i for n, s, i, _, x in
           (map(int, line.split()) for line in L.with_suffix(".ids").read_text().splitlines())}

    def basis(n, s):
        b = db.execute("SELECT mon,repr FROM S0_AdamsE2_basis "
                       "WHERE t-s=? AND s=? ORDER BY id", (n, s))
        return [(mon, sum(1 << ids[n, s, int(x) - (s << 19)] for x in r.split(",")))
                for mon, r in b]

    assert basis(6, 2) == [("2,2", 1)]
    assert basis(3, 3) == [("0,2,2,1", 1)]
    assert basis(192, 18)[2] == ("2,1,1307,1", 5)
    assert basis(191, 23)[3] == ("1,1,3,1,1257,1", 12)
    rows = list(db.execute("SELECT base,diff,level FROM S0_AdamsE2_ss "
                           "WHERE t-s=191 AND s=23 ORDER BY id"))
    assert ("3", None, 9000) in rows
    db.close()
    js = B / "inputs/work/continuation/products/chart/S0.js"
    chart = json.loads(js.read_text().split("=", 1)[1].strip().rstrip(";"))
    q = chart["bullets"][12184]
    assert (round(q["x"]), round(q["y"]), q["l"], q["b"]) == (191, 23, 9000, [3])
    assert chart["basis"][q["i0"] + 3] == [1, 1, 3, 1, 1257, 1]
    assert chart["gen_names"][1257] == "x_{183,21}"
    print("Stable mask 12 is chart entry 12184 at (191,23), level 9000")


def run():
    low()
    lin()
    print("R")
    scalar_columns(B / "left/rawloop.txt", {
        (201, 20): (4, [3, 1, 2, 0, 12, 0]),
        (200, 25): (4, [2, 0, 0]),
    })
    print("Stabilized iterated James-Hopf comparison")
    with TemporaryDirectory() as name:
        exe, output = Path(name) / "iterated", Path(name) / "result.txt"
        subprocess.run([os.getenv("CXX", "c++"), "-O3", "-std=c++20",
                        "-I", W / "baer", HERE / "iterated.cc", "-o", exe], check=True)
        subprocess.run([exe, W / "secondary/power21.alg", U, L, output], check=True)
        scalar_columns(output, {
            (12, 5): (1, [1]),
            (201, 20): (5, [5, 13, 0, 0, 0, 0]),
            (200, 25): (5, [12, 0, 0]),
        })


if __name__ == "__main__":
    run()

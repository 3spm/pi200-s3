#!/usr/bin/env python3
"""Check the finite table argument in nu65.md. Python 3.9+, no dependencies.

Default uses extracted facts. --tables DIR re-extracts and compares the facts
from the four CSV files in Guozhen Wang's morestablestems repository.
--fetch does that in memory over HTTPS, without installing anything.
"""
from pathlib import Path
import argparse
import csv
import io
import json
import re

COMMIT = "280a6c0d9b9d20dabbbf5b32ab807943cb64b123"
BASE = f"https://raw.githubusercontent.com/pouiyter/morestablestems/{COMMIT}/"
FILES = dict(mot="Adams-motivic-Einfty.csv", alg="algNovikov-Einfty.csv",
             mac="algNovikov-machine.csv", cl="Adams-classical-Einfty.csv")
FACTS = Path(__file__).with_name("nu65_facts.json")


def extract(key, slots):
    """Rows use CSV file line numbers starting at 1 for the header."""
    out = []
    for i, row in slots:
        if len(row) < 3 or not row[1].isdigit() or not row[2].isdigit():
            continue
        name, n, f = row[0], int(row[1]), int(row[2])
        if key == "cl":
            if n == 68 or (n, f) in ((62, 2), (65, 3), (65, 12), (67, 5)):
                out.append([i, n, f, name, row[9] if n == 62 or f == 12 else ""])
        elif key == "mot":
            if (n == 62 and f <= 2) or (n == 65 and f <= 3) or (
                    n == 67 and f <= 5) or (n == 68 and f <= 7):
                out.append([i, n, f, int(row[3]), int(row[4]), name])
        elif key == "alg":
            w = int(row[3])
            top = {(62, 32): 2, (65, 34): 8, (67, 35): 10, (68, 36): 7}
            if f <= top.get((n, w), -1):
                out.append([i, n, f, w, row[4], name])
        elif key == "mac":
            w = int(row[3])
            if (n, f, w) in ((62, 2, 32), (65, 3, 34), (67, 5, 35),
                             (67, 11, 35), (68, 13, 36)):
                out.append([i, n, f, w, name, row[5] if n == 67 else "",
                            row[6] if n in (62, 65) else ""])
    return out


def reload_tables(path=None):
    def get(name):
        if path:
            return (path / name).read_bytes()
        from urllib.request import urlopen
        with urlopen(BASE + name, timeout=40) as response:
            return response.read()
    return {key: extract(key, enumerate(csv.reader(io.StringIO(
        get(name).decode("utf-8-sig"))), 1)) for key, name in FILES.items()}


def check(facts):
    mot, alg, mac, cl = (facts[k] for k in ("mot", "alg", "mac", "cl"))

    def sphere(n, w):
        # Multiply a displayed generator of weight W by tau^(W-w).
        return [(f, name) for _, stem, f, W, length, name in mot
                if stem == n and W >= w and (not length or W-w < length)]

    def ctau(n, w):
        return [(f, cell, name) for _, stem, f, W, cell, name in alg
                if stem == n and W == w]

    assert sphere(62, 32) == [(2, "h5^2")]
    assert sphere(65, 34) == [(3, "h2 h5^2"), (3, "h1^2 h6")]
    assert sphere(67, 35) == [(5, "t Q3")]
    assert sphere(68, 36) == [(6, "t h1 Q3"), (7, "h3 A'")]
    assert ctau(62, 32) == [(2, "B", "h5^2")]
    assert ctau(65, 34) == [(3, "B", "h2 h5^2"), (3, "B", "h1^2 h6"),
                            (8, "T!", "h0 h3 D2")]
    assert ctau(67, 35) == [(5, "B", "t Q3"), (10, "T", "_P h1 D4")]
    assert ctau(68, 36) == [(5, "T!", "h0 d2"), (6, "B", "t h1 Q3"),
                            (7, "B", "h3(A+A')")]
    for n, w in [(62, 32), (67, 35), (68, 36)]:
        # Each low sphere layer is one-dimensional, and each corresponding
        # layer in Ctau has a *visible* bottom class, so gr(R) is injective.
        source = [f for f, name in sphere(n, w)]
        bottom = [f for f, cell, name in ctau(n, w) if cell == "B"]
        assert source == bottom and len(set(source)) == len(source)
    print("Visible bottom maps at (62,32) f=2, (67,35) f=5, (68,36) f=6,7.")

    def symbols(n, f, w):
        return [name for _, s, a, b, name, eta, nu in mac
                if (s, a, b) == (n, f, w)]

    def product(source, hopf):
        [value] = [eta if hopf == 1 else nu for _, _, _, _, name, eta, nu in mac
                   if name == source]
        assert value
        return value.split("+")

    [theta] = symbols(62, 2, 32)
    [gamma] = symbols(67, 5, 35)
    [y0] = product(theta, 2)
    assert y0 in symbols(65, 3, 34)
    left, right = product(y0, 2), product(gamma, 1)
    # Subtract a common summand in the actual group. Do not use XOR on
    # all of pi(Ctau), which may have elements of order greater than two.
    assert len(right) == 1 and left.count(right[0]) == 1
    left.remove(right[0])
    [high] = [v for v in symbols(68, 13, 36) if v in left]
    [aux] = symbols(67, 11, 35)
    [higher] = product(aux, 1)
    assert sorted(left) == sorted([high, higher])
    # The second term is an eta product of a filtration-11 class, so
    # filtration >=12 suffices, even if a periodic tail is not plotted.
    assert [int(re.search(r"\[(\d+)-", v)[1]) +
            sum(map(int, re.findall(r"v\d+\^(\d+)", v)))
            for v in (high, higher)] == [13, 36]
    err_left = min(f for f, cell, name in ctau(65, 34) if f > 3) + 1
    err_right = min(f for f, cell, name in ctau(67, 35) if f > 5) + 1
    assert min(err_left, err_right, 13, 12) >= 8
    print("Common machine term", right[0])
    print("Residual terms", high, higher, "with filtration >=13, >=12.")
    print("Representative errors after multiplication have filtration >=",
          err_left, "and", err_right)
    print("Bottom comparison implies realized difference in F^8 pi_68.")

    def classical(n):
        return [(f, name, nu) for _, stem, f, name, nu in cl if stem == n]
    assert classical(62) == [(2, "h5^2", "h2 h5^2")]
    assert classical(65) == [(3, "h2 h5^2", ""), (3, "h1^2 h6", ""),
                             (12, "P h5 j", "h0^5 G21")]
    assert classical(67) == [(5, "Q3", "")]
    assert classical(68) == [(6, "h1 Q3", ""), (7, "h3 A'", ""),
                             (13, "h0^5 G21", "")]
    tail = [(f, name) for f, name, nu in classical(68) if f >= 8]
    [(f, residual)] = tail
    [(a, adjust)] = [(a, name) for a, name, nu in classical(65)
                     if nu == residual and a + 1 == f]
    assert a > 3
    for difference in [0, 1]:
        good = [epsilon for epsilon in [0, 1] if (difference + epsilon) % 2 == 0]
        assert good == [difference]
    print("F^8 pi_68 = F^13 = C2, generated by nu * {" + adjust + "}.")
    print("PASS: some y detected by h2 h5^2 and gamma in F^5 satisfy nu y = eta gamma.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required. Do not run with -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--tables", type=Path)
    group.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    facts = json.loads(FACTS.read_text(encoding="utf-8"))
    if args.tables or args.fetch:
        actual = reload_tables(args.tables)
        for key in FILES:
            assert actual[key] == facts[key], (FILES[key], actual[key], facts[key])
        print("Matched all selected input rows against", args.tables or BASE)
    check(facts)


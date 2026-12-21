"""Verification script for 2-primary lower bounds, obstructions, integer witnesses,
and conditional stem-201 outgoing-rank couplings in lower_20261217/.
Run with: python3 -B lower_20261217/verify_lower.py
"""
from __future__ import annotations

import csv
import json
import os
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

if not __debug__:
    raise SystemExit("Run without -O so assertions are enabled.")

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

sys.path.insert(0, str(ROOT / "batch_20261215" / "transfer"))
sys.path.insert(0, str(ROOT / "bockstein_20261214"))
sys.path.insert(0, str(ROOT / "lower_20261215" / "bockstein"))

from plane16 import plus, extra, acc, grades, cap  # noqa: E402
from family import constrained  # noqa: E402
from inputs import CERT  # noqa: E402
from r_join import R as RMap  # noqa: E402
from moore import evaluate, symbols  # noqa: E402
from binary import rank  # noqa: E402
from primary import Chart  # noqa: E402


def build_extended_model():
    """Return plane16 plus() augmented with wide_rank.md (R_{201,12}=(3,0)) constraints."""
    model = plus()
    extra(model, "d12_le_I12", 0, ["d12"], (-1, ["I12"]))
    extra(model, "d12_r12", 1, ["d12", "r12"])
    extra(model, "I12_r12", -1, (-1, ["I12", "r12"]))
    extra(model, "wide_V12", 1, acc("v", 15, 17) + ["d12", "r12"], (-1, ["I12"]))
    return model


def check_dual_certificates(model):
    """Verify exact integer dual proofs for a + I >= 11 and G + I >= 12."""
    # Certificate 1: a + I >= 11 (from plane16.md)
    # Sum of: split 12 (a12 >= 1), split at 13 with third (a13 + I13 - delta >= 3),
    # split 14 (a14 + I14 >= 2), four tests (a15+a16+a17+I15+I16+I17+I12+delta >= 4).
    cert_a = {
        "split 12": 1,
        "split at 13 with third": 1,
        "split 14": 1,
        "four tests": 1,
    }
    lhs_a = defaultdict(int)
    rhs_a = 0
    for name, mult in cert_a.items():
        b, coeffs = model[name]
        rhs_a += mult * b
        for k, c in coeffs.items():
            lhs_a[k] += mult * c
    assert rhs_a == -10
    expected_a = {f"a{s}": -1 for s in range(12, 18)}
    expected_a.update({f"I{s}": -1 for s in range(12, 18)})
    assert {k: v for k, v in lhs_a.items() if v} == expected_a

    # Certificate 2: G + I >= 12 (tightening plane16.md by +1 in G = a + b)
    cert_G = {
        "grade 15 reverse": 1,
        "grade 16 reverse": 1,
        "split 12": 1,
        "split 14": 1,
        "split 17": 1,
        "order two 15": 1,
        "order two 16": 1,
        "protect with v": 1,
    }
    lhs_G = defaultdict(int)
    rhs_G = 0
    for name, mult in cert_G.items():
        b, coeffs = model[name]
        rhs_G += mult * b
        for k, c in coeffs.items():
            lhs_G[k] += mult * c
    assert rhs_G == -11
    nonzero_G = {k: v for k, v in lhs_G.items() if v}
    expected_G = {
        **{f"a{s}": -1 for s in range(12, 18)},
        **{f"I{s}": -1 for s in range(12, 18)},
        "m13.15": -1,
        "m13.16": -1,
        "m13.17": -1,
        "m14.17": -1,
        "m15.17": -1,
    }
    assert nonzero_G == expected_G
    return {"a_plus_I_ge_11": cert_a, "G_plus_I_ge_12": cert_G}


def make_witness(cols, a_target, b_target):
    """Construct an explicit nonnegative integer witness for (a_target, b_target)."""
    val = {k: 0 for k in cols}
    val["a12"] = 1
    val["a13"] = 1
    if a_target >= 4:
        rem = a_target - 3
        for t in [14, 15, 16, 17, 19, 20, 21]:
            take = min(rem, cap[t] - 1)
            val[f"a{t}"] = take
            rem -= take
        assert rem == 0
    assert b_target <= 3
    for k in ["m13.18", "m14.18", "m15.18"][:b_target]:
        val[k] = 1
        val["e3.18"] += 1
        val["e4.18"] += 1
        val["e5.18"] += 1
    val["z12"] = 1
    val["I12"] = 2
    val["d12"] = 1
    val["r12"] = 0
    val["I13"] = 4
    val["I14"] = 2
    val["I15"] = 2
    val["I16"] = 2
    val["I17"] = 2
    val["n13"] = 2
    val["n14"] = 0
    used = {t: val[f"a{t}"] + (1 if t == 12 else 0) for t in grades}
    for k, v in val.items():
        if k.startswith("m") and v:
            s, t = map(int, k[1:].split("."))
            used[s] += v
            used[t] += v
    need_i = 14
    for t in [19, 20, 21, 24, 25, 26, 29]:
        free = cap[t] - used[t]
        take = min(need_i, free)
        val[f"i{t}"] = take
        used[t] += take
        need_i -= take
    assert need_i == 0
    for t in grades:
        if t >= 13:
            val[f"z{t}"] = cap[t] - used[t]
            assert val[f"z{t}"] >= 0
    for t, c in [(16, 0), (17, 3), (19, 2), (20, 1), (21, 3), (22, 1), (24, 1), (25, 1), (26, 1), (29, 1), (30, 1), (33, 1)]:
        val[f"y{t}"] = c
    return val


def check_witnesses(model):
    """Verify exact integer witnesses for small (a, b) pairs against all 340 inequalities."""
    cols = sorted(set(k for _, a in model.values() for k in a))
    witnesses = {}
    for a_t, b_t in [(3, 0), (3, 1), (3, 2), (3, 3), (4, 0), (4, 1), (5, 0)]:
        w = make_witness(cols, a_t, b_t)
        assert all(v >= 0 and isinstance(v, int) for v in w.values())
        assert 1 + sum(w[f"a{s}"] for s in grades) == a_t
        assert sum(v for k, v in w.items() if k.startswith("m")) == b_t
        for name, (rhs, coeffs) in model.items():
            lhs = sum(c * w[k] for k, c in coeffs.items())
            assert lhs <= rhs, (a_t, b_t, name, lhs, rhs)
        witnesses[f"{a_t},{b_t}"] = {k: v for k, v in w.items() if v}
    return witnesses


def check_chart_and_ehp():
    """Verify U(61,9..17) sigma=0, 2X subset F^14 X, and R(B'L) nonzero in pi_199 S^3."""
    u = Chart(3, 20, ROOT / "work" / "run")
    for s in [9, 10, 12, 13, 14, 16, 17]:
        r = u.row(61, s)
        if r:
            assert u.op(61, s, 8) == [0] * len(r), (s, u.op(61, s, 8))
    assert u.op(199, 12, 2) == [32, 0]
    assert u.op(200, 12, 1) == [0, 0]
    assert u.op(200, 13, 1) == [0] * 6

    m, _ = constrained(CERT / "wide_affine.json.gz")
    r_op = RMap(m)
    for s in range(0, 11):
        assert not u.row(200, s), (s, u.row(200, s))
        assert m.data.dim.get((200, s), 0) == 0
    assert len(u.row(200, 11)) == 1 and m.data.dim[200, 11] == 1
    d11 = m.data.m[200, 11, 0]
    assert len(d11) == 1 and d11[0][4] == 1  # constant 1 on bit 16
    r13 = r_op.mat(200, 13)
    assert not symbols(r13)
    r13_val = evaluate(r13, 1)
    assert r13_val == [13, 4, 0, 0, 0, 16]
    # B'L has symbol 1 at U(200, 13), so R(B'L) has symbol 13 at U(199, 13).
    # Incoming d2 from U(200, 11) always has bit 16 equal to 1 (d11[0][4] == 1),
    # whereas 13 has bit 16 equal to 0, and U(200, <=10) = 0.
    assert (r13_val[0] & 16) == 0


def check_products():
    """Verify prod_W on U(131,10..12) and prod_low on U(131,9..18) * S(69, j<=11)."""
    src_inc = str(ROOT / "work" / "src")
    wide = str(ROOT / "work" / "wide")
    with tempfile.TemporaryDirectory() as td:
        td_path = Path(td)
        exe_w = td_path / "prod_W"
        subprocess.run(
            ["c++", "-O3", "-std=c++17", f"-I{src_inc}",
             str(ROOT / "lower_20261215" / "bockstein" / "prod_W.cpp"), "-o", str(exe_w)],
            check=True,
        )
        env = dict(os.environ, CONE="4", ADD_ETA="1")
        for s, dim in [(10, 2), (11, 1), (12, 3)]:
            out = td_path / f"w_{s}"
            inp = "\n".join(f"131 {s} {1 << i}" for i in range(dim)) + "\n"
            subprocess.run(
                [str(exe_w), wide, str(out), "69", "3", str(s + 3), str(s + 3), "131", "200"],
                input=inp, text=True, env=env, check=True,
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
            hits = [
                list(map(int, line.split()))
                for line in Path(f"{out}.prod").read_text().splitlines()
                if int(line.split()[0]) + int(line.split()[3]) == 200
            ]
            if s == 10:
                assert hits == [[131, 10, 1, 69, 3, 0, 0]], hits
            else:
                assert hits == [], (s, hits)

        exe_l = td_path / "prod_low"
        subprocess.run(
            ["c++", "-O3", "-std=c++17", f"-I{src_inc}",
             str(ROOT / "lower_20261215" / "bockstein" / "prod_low.cpp"), "-o", str(exe_l)],
            check=True,
        )
        out_l = td_path / "low"
        subprocess.run(
            [str(exe_l), wide, str(out_l), "70", "11", "18", "12", "131", "200"],
            input="131\n", text=True, check=True,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        hits_l = [
            line for line in Path(f"{out_l}.prod").read_text().splitlines()
            if int(line.split()[0]) + int(line.split()[3]) == 200
        ]
        assert hits_l == [], hits_l


def emit_conditional_table():
    """Verify and write conditional_I_bounds.csv against outputs/Pi200-plane16-allowed.csv."""
    with (ROOT / "outputs" / "Pi200-plane16-allowed.csv").open() as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 948
    allowed = [(int(r["a"]), int(r["b"])) for r in rows]

    out_rows = ["I_cap,min_a,min_G,min_L,pairs_excluded_from_948,pairs_remaining"]
    for i_cap in range(11):
        rem = [
            (a, b) for a, b in allowed
            if a >= max(3, 11 - i_cap) and (a + b) >= max(3, 12 - i_cap)
        ]
        min_a = min(a for a, _ in rem)
        min_g = min(a + b for a, b in rem)
        min_l = min(a + 2 * b for a, b in rem)
        assert min_a == max(3, 11 - i_cap)
        assert min_g == max(3, 12 - i_cap)
        assert min_l == max(3, 12 - i_cap)
        out_rows.append(f"{i_cap},{min_a},{min_g},{min_l},{948 - len(rem)},{len(rem)}")

    csv_text = "\n".join(out_rows) + "\n"
    csv_path = HERE / "conditional_I_bounds.csv"
    csv_path.write_text(csv_text)
    assert csv_path.read_text() == csv_text


def main():
    model = build_extended_model()
    certs = check_dual_certificates(model)
    witnesses = check_witnesses(model)
    check_chart_and_ehp()
    check_products()
    emit_conditional_table()

    cert_path = HERE / "witnesses.json"
    cert_path.write_text(json.dumps({
        "scope": "Audit of 2-primary lower bounds and conditional I_12..17 couplings.",
        "dual_certificates": certs,
        "integer_witnesses": witnesses,
        "R_200_13_on_BL_prime": [13, 4, 0, 0, 0, 16],
    }, indent=2) + "\n")
    print("PASS lower_20261217: dual certificates, 7 small-(a,b) witnesses, EHP/R checks, prod_W/prod_low, conditional table")


if __name__ == "__main__":
    main()

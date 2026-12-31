# Reducing the 22 candidates for π₂₀₀(S³)

This plan uses [commit b2c61dc](https://github.com/3spm/pi200-s3/tree/b2c61dcc28d97ffba56cc5770a38c1502d3af753) and the project's standing hypotheses. The arithmetic below is verified on the 120 refined witnesses for the [22 listed pairs](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/data/allowed.csv). All proposed reductions depend on open homotopy calculations.

## First objective — decide whether there is any extra late boundary

Write \(j=i_{30}-1,\ p=i_{32},\ q=i_{34}\) and \(K=j+p+q\). These three bits count extra incoming boundaries in degree 200. In the [common low stage calculation](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/sat.md), the quotient \(B_{22}(29)/B_{22}(34)\) has dimension \(K\) because [the contribution from 23 is zero](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/chi_zero.md). Here \(B_s(t)\) is the image in degree 201 through grade \(s\) from the inclusive stage through \(t\).

**Start by trying to contradict \(K=0\).** Under that assumption every degree-201 prefix through 22 that extends through 29 also extends through 34 after allowed changes above 22. A single certified failure rules out six pairs, even if the proof leaves the first failing grade unspecified.

| Proven condition | Distinct pairs left |
|---|---:|
| \(K=0\) | 12 |
| \(K>0\) | 16 |
| \(j=1\) | 12 |
| \(p=1\) | 15 |
| \(q=1\) | 16 |
| \(K\) known exactly as 0, 1, 2, 3 | 12, 13, 9, 4 respectively |

The six pairs excluded by \(K>0\) are \((25,4),(27,3),(28,3),(30,2),(32,1),(33,0)\). Different conditions may remove the same pair.

### Order of calculation

1. **Start at \(Z_{22}[2]\).** Its first test is \(\alpha=z_{23}\). Try the [short fifth obstruction](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/z23short.md) from \(U(195,23)[6]\) to bit 2 of \(U(194,28)\). This is the same bit on every lift through 27. If it is one, then \(j=1\). On the branch \(\alpha=0\), use the [17 successive corrections and three carries](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/z22joint.md) to test \(\beta\) at \(X_{34}[2]\). A one gives \(q=1\). Try excluding \(\alpha=\beta=0\) directly before trying to assign both bits.
2. **If that source could lift, add the [tests at 19 and 18](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/z19lift.md).** Test \(Z_{19}[8]\) and \(Z_{19}[16]\) against mask 5 at \(X_{32}\). Either nonzero value gives \(p=1\). Under \(\alpha=0\), test the single parity coefficient \(\rho\) on \(Z_{18}[1]\) at \(X_{30}\). A one gives \(j=1\). For grade 34 also test the right η product of a lift of \(X_{19}[16]\) using the [second coordinate ξ](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/xi.md).
3. **If all these tests vanish, keep earlier sources.** In that branch any extra arrival at 30 must start by 17, and any at 32 by 18. For 34 use the [restriction to 19](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/sat.md#restricting-farther-to-grade-19) to subtract the known later generators. Work downward through the remaining prefixes. To prove \(K=0\), show an entire generating set of \(B_{22}(29)\) extends through 34. Vanishing on the selected inputs alone does not prove this.

For each test use the same signed coordinates for simultaneous equations, carry all admissible corrections, and compare separate calculations through invariant obstructions. To certify a forced nonzero, exhibit a linear functional or Boolean identity excluding the zero branch. A surviving assignment of free coefficients only says the equations are inconclusive. A geometric lift or a proof valid for every admissible lift is needed to decide the bit.

## Second objective — determine the order before classifying doubles

Measure \(U=A_{30}+A_{32}\) as the [rank of the two coordinates](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/xi.md) \((\ell,\xi)\) on **the same degree-200 lifts through 29**. Retain \(\xi\) even when \(\ell=1\). Rank 0, 1 or 2 leaves 9, 15 or 10 pairs respectively. A single nonzero \(\xi\) forces both \(U\ge1\) and \(q=1\), leaving at most 14. If exact rank is hard, proving the two rows dependent already removes all four pairs with \(a+b=28\).

The [length formula](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/74-global/README.md#what-the-integer-witnesses-require) now reads

\[
a+2b=34-(U+K)-i_{18}.
\]

Knowing just \(U+K\) leaves at most **nine** possibilities. Then use the [eight grade-18 columns](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/B.md#1-decide-whether-the-line-at-18-is-hit), starting with the [degree-138 equivalent test](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/d138.md). A zero fourth obstruction there gives \(A_3=1\) and \(i_{18}=1\). The other outcome leaves the remaining independent columns to check. Once \(i_{18}\) is fixed as well, at most **five** pairs remain. Use the [finite doubling calculation](https://github.com/3spm/pi200-s3/tree/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/77-decision) on the image from 36 through 34 to distinguish them. A half seen only through 27 is insufficient.

## Replay the counts

Run from the repository root at the indicated commit. The script checks arithmetic implications only. It reads the witness list without modifying project files.

```sh
python3 -B data/bounds_current.py
python3 -B math/75-h/count.py
python3 -B - <<'PY'
import csv, sys
sys.path.insert(0, "math/75-h")
from w import possibilities

rows = []
for pair, _, _, _, A30, A32, state, *_ in possibilities(details=True):
    d, j, p, q = (int(state[i] == "I") for i in (0, 2, 3, 4))
    K, U = j+p+q, A30+A32
    a, b = pair
    assert state[1] == "S" and a+2*b == 34-K-U-d
    rows.append(dict(pair=pair, K=K, U=U, total=K+U, d=d,
                     length=a+2*b, j=j, p=p, q=q))
def pairs(test):
    return {r["pair"] for r in rows if test(r)}
base = pairs(lambda r: True)
with open("data/allowed.csv") as f:
    assert base == {(int(r["a"]), int(r["b"])) for r in csv.DictReader(f)}
assert (len(rows), len(base)) == (120, 22)
tests = [
    ("K positive", lambda r: r["K"] > 0, 16),
    ("j = 1", lambda r: r["j"], 12),
    ("p = 1", lambda r: r["p"], 15),
    ("q = 1", lambda r: r["q"], 16),
    ("q = 1 and U positive", lambda r: r["q"] and r["U"], 14),
    ("U at most 1", lambda r: r["U"] <= 1, 18),
]
for label, test, expected in tests:
    kept = pairs(test)
    assert len(kept) == expected
    print(label, len(kept), "excluded", sorted(base-kept))
for key, expected in [
    ("K", [12, 13, 9, 4]), ("U", [9, 15, 10]),
    ("total", [6, 9, 7, 7, 5, 3]), ("length", [1, 2, 3, 4, 4, 5, 3])
]:
    values = sorted({r[key] for r in rows})
    counts = {v: len(pairs(lambda r: r[key] == v)) for v in values}
    assert list(counts.values()) == expected
    print(key, counts)
PY
```

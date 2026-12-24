# $\pi_{200}(S^3)$ — Project Status

**Updated 24 December 2026.** Under the project's chart, comparison, and convergence hypotheses, the working decomposition is

$$
\pi_{200}(S^3) \cong (\mathbb{Z}/2)^a \oplus (\mathbb{Z}/4)^b \oplus (\mathbb{Z}/3)^5 \oplus (\mathbb{Z}/5)^2.
$$

The odd-primary parts are settled conditionally ($c=5$ at $p=3$, $d=2$ at $p=5$). The exact two-primary pair $(a,b)$ remains **open**, with **754 candidate pairs** left out of the original 948.

---

## Where to go

| Want to… | Open |
|---|---|
| See the **754** surviving $(a,b)$ pairs | [`data/allowed.csv`](data/allowed.csv) · [`data/excluded.csv`](data/excluded.csv) · [`data/duals.json`](data/duals.json) |
| Browse all computed data & replay scripts | [`data/README.md`](data/README.md) |
| Read the active proofs in order | [`math/README.md`](math/README.md) |
| Jump to the latest cut ($787 \to 754$, Dec 23) | [`math/01-prime2-dec23-f37.md`](math/01-prime2-dec23-f37.md) |
| See what was removed Dec 20 ($948 \to 787$) | [`math/02-prime2-dec20-summary.md`](math/02-prime2-dec20-summary.md) |
| See the structural reduction ($B$, $Q_{41}$, $c_{41}$) | [`math/03-structural-adams/03-application.md`](math/03-structural-adams/03-application.md) |
| See the prime-3 ($c=5$) and prime-5 ($d=2$) proofs | [`math/05-prime3-c5-proof.md`](math/05-prime3-c5-proof.md) · [`math/06-prime5-and-odd-primary.md`](math/06-prime5-and-odd-primary.md) |

---

## Current bounds at $p = 2$

Write $X = \pi_{200}(S^3)_{(2)} \cong (\mathbb{Z}/2)^a \oplus (\mathbb{Z}/4)^b$, $G = a+b$, and $L = a+2b$. (James's exponent theorem gives $4X=0$ unconditionally; see [`math/04-general-lemmas.md`](math/04-general-lemmas.md).)

| Quantity | Dec 15 | Dec 20 | **Current (Dec 23)** |
|---|---:|---:|---:|
| $a$ | 3–61 | 3–57 | **4–57** |
| $b$ | 0–25 | 0–22 | **0–21** |
| $G = a+b$ | 3–61 | 3–57 | **4–57** |
| $L = a+2b$ | 3–64 | 3–59 | **4–59** |
| $a+3b$ | ≤ 87 | ≤ 78 | **≤ 77** |
| $3b-a$ | ≤ 68 | ≤ 57 | **≤ 54** |
| Candidate pairs | 948 | 787 | **754** |

- At $b = 21$, only $a \in \{9,10,11,12,13,14\}$ remain.
- **No positive lower bound on $b$ has been proved** ($b=0$ is still feasible in the inequalities).

---

## What remains open & next targets

1. **Determine $B = \mathrm{im}(\pi_{200}(S^3)_{(2)} \to P_{<38})$.** Under the filtration-38 splitting, $b = \dim_{\mathbb{F}_2}(2B)$ and $a = 1 + \log_2|B| - 2b$.
2. **Compute $Q_{41} = \mathrm{im}(\pi_{200} P_{<41} \to \pi_{200} P_{<38})$** and bound the outgoing tail loss $c_{41}$ (differentials out of stem 200, source ≤ 37, target ≥ 41 in stem 199) via Theorem 3 ([`math/03-structural-adams/03-application.md`](math/03-structural-adams/03-application.md)).
3. **Top single-step levers** (see [`data/sensitivity.csv`](data/sensitivity.csv), 787 baseline):
   - Proving **$b \ge 1$** cuts ~54 pairs.
   - Bounding **short doubling** (hidden 2-extensions, jump ≤ 3) cuts up to ~99 pairs.
   - At **`s = 34`**, `pν(U(200,34)[mask 6])` lands on `#14824 (195,33)` (`l = 9979`, not `9000`); proving incoming `d_2..d_21` into `#14824` vanish immediately cuts **`754 → 745`** (−9), or **`723`** (−31) with outgoing differentials decided.
   - Deciding `p2330`, `p2378`, or `p2099` requires extending the resolution past stem 204 or a geometric argument ([`math/04-general-lemmas.md`](math/04-general-lemmas.md)).

---

## Verify locally

```bash
python3 -B data/replay_dec23/replay.py    # Exact check: chart, eta product, 7 duals, 787 -> 754
python3 -B data/baseline_787/bounds.py   # Exact check: 161 Dec 20 integer certificates
```

> Everything removed in the cleanup (older snapshots, logs, notebooks, job scripts) is preserved in tag [`archive/pre-simplify`](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify).

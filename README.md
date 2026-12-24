# $\pi_{200}(S^3)$ — Project Status (One Page)

**Updated 23 December 2026.** Under the project's chart, comparison, and convergence hypotheses, the working decomposition is

$$
\pi_{200}(S^3) \cong (\mathbb{Z}/2)^a \oplus (\mathbb{Z}/4)^b \oplus (\mathbb{Z}/3)^5 \oplus (\mathbb{Z}/5)^2.
$$

The odd-primary parts are settled conditionally ($c=5$ at $p=3$, $d=2$ at $p=5$). The exact two-primary pair $(a,b)$ remains **open**, with **754 candidate pairs** left out of the original 948.

---

## 1. Current Bounds at $p = 2$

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
- Surviving pairs: [`data/allowed.csv`](data/allowed.csv) · Last 33 exclusions: [`data/excluded.csv`](data/excluded.csv) · Exact dual certificates: [`data/duals.json`](data/duals.json).

---

## 2. How We Got Here

- **Prime 5 (`d = 2`):** Unstable Adams calculation with realized comparison $\Omega j_5 : \Omega^3 S^3 \to Q\Sigma^7 M(5)$ leaves two permanent classes in filtrations 6 and 11 ([`math/06-prime5-and-odd-primary.md`](math/06-prime5-and-odd-primary.md)).
- **Prime 3 (`c = 5`, conditional):** Dec 19 finite Adams lift resolves the earlier $c \in \{5,6\}$ ambiguity by proving the attaching map has rank 1 ([`math/05-prime3-c5-proof.md`](math/05-prime3-c5-proof.md)).
- **Prime 2 (`948 → 787`, Dec 20):** Sequence of Moore transfers, finite-source detectors, and rank cuts at filtrations 15–33 ([`math/02-prime2-dec20-summary.md`](math/02-prime2-dec20-summary.md)).
- **Prime 2 (`787 → 754`, Dec 23):** The filtration-37 class survives and yields an extra split order-2 factor ($a_{37} \ge 1$, giving $a \ge 4$). Dual certificates drop 33 pairs ([`math/01-prime2-dec23-f37.md`](math/01-prime2-dec23-f37.md)).
- **Structural audits (Dec 21):** Proved why the known rank-3 differential into filtration 26 does *not* imply $b \ge 3$ ([`math/03-structural-adams/`](math/03-structural-adams/)). Audited the certified $d_3$ chart and showed primary tests inside stem ≤ 204 cannot detect $p_{2330}$ or $p_{2378}$ ([`math/04-general-lemmas.md`](math/04-general-lemmas.md)).

---

## 3. What Remains Open & Next Target

1. **Determine $B = \operatorname{im}(\pi_{200}(S^3)_{(2)} \to P_{<38})$.** Under the filtration-38 splitting, $b = \dim_{\mathbb{F}_2}(2B)$ and $a = 1 + \log_2|B| - 2b$.
2. **Compute $Q_{41} = \operatorname{im}(\pi_{200} P_{<41} \to \pi_{200} P_{<38})$** and bound the outgoing tail correction $c_{41}$ (differentials out of stem 200, source ≤ 37, target ≥ 41 in stem 199) via Theorem 3 ([`math/03-structural-adams/03-application.md`](math/03-structural-adams/03-application.md)).
3. **Key open parameters / levers:** Proving $b \ge 1$ would remove ~55 pairs; bounding hidden 2-extensions ("short doubling", jump ≤ 3) or deciding `p2099`/`p2330`/`p2378` (requires extending past stem 204 or a geometric proof) are the highest-leverage cuts. See [`data/sensitivity.csv`](data/sensitivity.csv) (baseline 787).

---

## 4. Layout & Verification

- [`data/`](data/) — All live computed data: current 754-pair CSV, duals, Dec 20 baseline (787), deduplicated resolution/chart inputs, structural logs, and compressed audit bundles (22 MB total).
- [`math/`](math/) — All active proofs and structural theorems in reading order (~1 MB total).
- Older snapshots, superseded logs, notebooks, and job scripts are preserved in git tag `archive/pre-simplify`.

```bash
python3 -B data/replay_dec23/replay.py    # Verifies Dec 23 proof & 787 -> 754 duals
python3 -B data/baseline_787/bounds.py   # Verifies Dec 20 baseline (161 certificates)
```

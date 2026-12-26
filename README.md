# $\pi_{200}(S^3)$ — Project Status

**Updated 26 December 2026 (UTC).** Under the project's chart, comparison, and convergence hypotheses, the working decomposition is

$$
\pi_{200}(S^3) \cong (\mathbb{Z}/2)^a \oplus (\mathbb{Z}/4)^b \oplus (\mathbb{Z}/3)^5 \oplus (\mathbb{Z}/5)^2.
$$

Under these hypotheses the odd-primary exponents are $c=5$ and $d=2$. The exact two-primary pair $(a,b)$ remains **open**. There are **501 candidate pairs**, down from 754 on December 23 and 948 at the start. Separating [four incoming images](math/30-prime2-four-images.md) removes eight pairs from the previous 509 and gives $b\le18$. The [proof index](math/README.md) records each step behind [all 253 exclusions](data/excluded.csv).

---

## Where to go

| Want to… | Open |
|---|---|
| See the **501** surviving $(a,b)$ pairs | [`data/allowed.csv`](data/allowed.csv) · [`data/excluded.csv`](data/excluded.csv) · [`data/duals.json`](data/duals.json) |
| Browse all computed data & replay scripts | [`data/README.md`](data/README.md) |
| Read the active proofs in order | [`math/README.md`](math/README.md) |
| See the latest eight exclusions ($509 \to 501$) | [Four incoming images](math/30-prime2-four-images.md) · [Current certificates](data/duals.json) |
| See the 21 exclusions ($530 \to 509$) | [A fifth differential into filtration 25](math/29-prime2-filtration25/) · [Intermediate certificates](data/duals_into25.json) |
| See the 21 exclusions ($551 \to 530$) | [Two independent losses at 20](math/28-prime2-mask9/) · [Intermediate certificates](data/duals_mask9.json) |
| See the 32 exclusions ($583 \to 551$) | [Obstructions through five grades](math/27-prime2-fifth/) · [Intermediate certificates](data/duals_fifth.json) |
| See the three exclusions ($586 \to 583$) | [Jump to 21](math/26-prime2-jump21/) · [Intermediate certificates](data/duals_jump21.json) |
| See the 23 exclusions ($609 \to 586$) | [Fourth differential into 24](math/25-prime2-filtration24/) · [Intermediate certificates](data/duals_filtration24.json) |
| See the two exclusions ($611 \to 609$) | [Jump or loss at 13](math/24-prime2-jump15/) · [Intermediate certificates](data/duals_jump15.json) |
| See the 17 exclusions ($628 \to 611$) | [Compression theorem](math/23-prime2-compression/compression.md) · [Rank argument](math/23-prime2-compression/) · [Intermediate certificates](data/duals_compression.json) |
| See the four exclusions ($632 \to 628$) | [Incoming line at 20](math/21-prime2-line20.md) · [Intermediate certificates](data/duals_line20.json) |
| See the two new losses ($670 \to 632$) | [Five cells](math/18-prime2-five-cells/) · [Degree 116](math/19-prime2-degree116/) · [Degree 177](math/20-prime2-degree177/) |
| See the earlier grade-20 exclusions ($674 \to 670$) | [Filtration 20](math/17-prime2-filtration20.md) · [Intermediate certificates](data/duals_filtration20.json) |
| See how three losses reduce the list ($748 \to 674$) | [Comparison and bounds](math/15-prime2-comparison/) · [Stable detector](math/16-prime2-eleven-cells/detector.md) · [Integer checker](data/bounds_current.py) |
| Read the filtration-17 argument ($754 \to 748$) | [Filtration 17](math/13-prime2-filtration17.md) · [Intermediate certificates](data/duals_filtration17.json) |
| See the filtration-37 split ($787 \to 754$, Dec 23) | [`math/01-prime2-dec23-f37.md`](math/01-prime2-dec23-f37.md) · [December 23 tables](data/baseline_754/) |
| See what was removed Dec 20 ($948 \to 787$) | [`math/02-prime2-dec20-summary.md`](math/02-prime2-dec20-summary.md) |
| See the structural reduction ($B$, $Q_{41}$, $c_{41}$) | [`math/03-structural-adams/03-application.md`](math/03-structural-adams/03-application.md) |
| See the prime-3 ($c=5$) and prime-5 ($d=2$) proofs | [`math/05-prime3-c5-proof.md`](math/05-prime3-c5-proof.md) · [`math/06-prime5-and-odd-primary.md`](math/06-prime5-and-odd-primary.md) |

---

## Current bounds at $p = 2$

Write $X = \pi_{200}(S^3)_{(2)} \cong (\mathbb{Z}/2)^a \oplus (\mathbb{Z}/4)^b$, $G = a+b$, and $L = a+2b$. (James's exponent theorem gives $4X=0$ unconditionally; see [`math/04-general-lemmas.md`](math/04-general-lemmas.md).)

| Quantity | Dec 15 | Dec 20 | Dec 23 | **Current (Dec 26)** |
|---|---:|---:|---:|---:|
| $a$ | 3–61 | 3–57 | 4–57 | **4–46** |
| $b$ | 0–25 | 0–22 | 0–21 | **0–18** |
| $G = a+b$ | 3–61 | 3–57 | 4–57 | **4–46** |
| $L = a+2b$ | 3–64 | 3–59 | 4–59 | **4–48** |
| $a+3b$ | ≤ 87 | ≤ 78 | ≤ 77 | **≤ 66** |
| $3b-a$ | ≤ 68 | ≤ 57 | ≤ 54 | **≤ 44** |
| Candidate pairs | 948 | 787 | 754 | **501** |

- At $b = 18$, the remaining $a$ values are $10,11,12$.
- **No positive lower bound on $b$ has been proved** ($b=0$ is still feasible in the inequalities).

---

## What remains open & next targets

1. **Determine $B = \mathrm{im}(\pi_{200}(S^3)_{(2)} \to P_{<38})$.** Under the filtration-38 splitting, $b = \dim_{\mathbb{F}_2}(2B)$ and $a = 1 + \log_2|B| - 2b$.
2. **Compute $Q_{41} = \mathrm{im}(\pi_{200} P_{<41} \to \pi_{200} P_{<38})$** and bound the outgoing tail loss $c_{41}$ (differentials out of stem 200, source ≤ 37, target ≥ 41 in stem 199) via Theorem 3 ([`math/03-structural-adams/03-application.md`](math/03-structural-adams/03-application.md)).
3. **Investigate further reductions.**
   - Proving **$b \ge 1$** would exclude all 43 pairs with $b=0$, leaving **458**.
   - Bound short doubling (hidden 2-extensions of jump ≤ 3). The [sensitivity estimates](data/sensitivity.csv) use the December 20 baseline of 787 pairs.
   - At $s=34$, the [stable comparison](math/09-prime2-dec24-d3sq-and-f34.md) sends mask 6 to `#14824 (195,33)` with $l=9979$. The incoming differentials and the outgoing differential on mask 6 remain open. The conditional counts of 745 and 723 there use the December 23 baseline of 754 pairs.
   - [Filtration 30](math/22-prime2-filtration30/) gives $p_{2378}=0$. Deciding $p_{2330}$ may require extending the resolution past stem 204 or a geometric argument ([`math/04-general-lemmas.md`](math/04-general-lemmas.md)).

---

## Verify locally

The [current checker](data/bounds_current.py) uses integer arithmetic to verify the 46 intermediate certificates, four current certificates and both CSV files against the [754-pair snapshot](data/baseline_754/).

```bash
python3 -B data/bounds_current.py         # 754 -> 748 -> 674 -> 670 -> 632 -> 628 -> 611 -> 609 -> 586 -> 583 -> 551 -> 530 -> 509 -> 501

# Historical checks
python3 -B data/replay_dec23/replay.py    # Exact check: chart, eta product, 7 duals, 787 -> 754
python3 -B data/baseline_787/bounds.py   # Exact check: 161 Dec 20 integer certificates
```

> Everything removed in the cleanup (older snapshots, logs, notebooks, job scripts) is preserved in tag [`archive/pre-simplify`](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify).

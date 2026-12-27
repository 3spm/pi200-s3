# $\pi_{200}(S^3)$ — Project Status

**Updated 27 December 2026 (UTC).** Under the project's chart, comparison, and convergence hypotheses, the working decomposition is

$$
\pi_{200}(S^3) \cong (\mathbb{Z}/2)^a \oplus (\mathbb{Z}/4)^b \oplus (\mathbb{Z}/3)^5 \oplus (\mathbb{Z}/5)^2.
$$

Under these hypotheses the odd-primary exponents are $c=5$ and $d=2$. The exact two-primary pair $(a,b)$ remains **open**. There are **406 candidate pairs**.

[Filtration 37 is resolved](math/41-incoming37/). The last class there is hit by $d_4 Z_{33}[7]$, so $E_5(200,37)=0$. A [separate stable calculation](math/41-incoming37/stable.md) identifies the incoming boundary at the pinch. The known high split involution accounts for all of $F^{37}X$.

The proof removes 24 pairs from the [430-pair checkpoint](math/40-checkpoint.md). The superseded split calculation also counted 406 pairs. [Sixteen entries differ in each direction](math/41-incoming37/#numerical-result).

---

## Where to go

| Want to… | Open |
|---|---|
| See the **406** surviving $(a,b)$ pairs | [`data/allowed.csv`](data/allowed.csv) · [`data/excluded.csv`](data/excluded.csv) · [`data/duals.json`](data/duals.json) |
| Browse all computed data & replay scripts | [`data/README.md`](data/README.md) |
| Read the active proofs in order | [`math/README.md`](math/README.md) |
| Check filtration 37 | [Unstable calculation and count](math/41-incoming37/) · [Stable explanation](math/41-incoming37/stable.md) |

### Historical counts under the superseded filtration-37 assumption

| Step | Evidence |
|---|---|
| See the six exclusions ($412 \to 406$) | [Testing doubles with the $\nu$ cone](math/39-nu/) · [Conditional certificates](data/duals_nu.json) |
| See the 23 exclusions ($435 \to 412$) | [The second image at 25](math/35-comparisons/) · [Five late incoming dimensions](math/38-prime2-counts.md#five-late-incoming-dimensions) · [Intermediate certificates](data/duals_five_late.json) |
| See the 18 exclusions ($453 \to 435$) | [The grade-13 obstruction](math/33-secondary/) · [Combining the tests](math/38-prime2-counts.md) · [Intermediate certificates](data/duals_grade13.json) |
| See the four exclusions ($457 \to 453$) | [The test at 21](math/34-doubling/#adding-the-primary-test-in-filtration-21) · [Intermediate certificates](math/34-doubling/duals21.json) |
| See the six exclusions ($463 \to 457$) | [Six tests for doubles](math/34-doubling/) · [Intermediate certificates](math/34-doubling/duals.json) |
| See the 38 exclusions ($501 \to 463$) | [Two losses at filtration 16](math/31-prime2-degree73/) · [Intermediate certificates](data/duals_degree73.json) |
| See the eight exclusions ($509 \to 501$) | [Four incoming images](math/30-prime2-four-images.md) · [Intermediate certificates](data/duals_late.json) |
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

| Quantity | Dec 15 | Dec 20 | Dec 23 (superseded) | **Current (Dec 27)** |
|---|---:|---:|---:|---:|
| $a$ | 3–61 | 3–57 | 4–57 | **3–42** |
| $b$ | 0–25 | 0–22 | 0–21 | **0–15** |
| $G = a+b$ | 3–61 | 3–57 | 4–57 | **3–42** |
| $L = a+2b$ | 3–64 | 3–59 | 4–59 | **3–43** |
| $a+3b$ | ≤ 87 | ≤ 78 | ≤ 77 | **≤ 55** |
| $3b-a$ | ≤ 68 | ≤ 57 | ≤ 54 | **≤ 39** |
| Candidate pairs | 948 | 787 | 754 | **406** |

- At $b = 15$, the remaining values of $a$ are 6 through 10.
- **No positive lower bound on $b$ has been proved** ($b=0$ is still feasible in the inequalities).

---

## What remains open & next targets

1. **Determine $B = \mathrm{im}(\pi_{200}(S^3)_{(2)} \to P_{<38})$.** Under the filtration-38 splitting, $b = \dim_{\mathbb{F}_2}(2B)$ and $a = 1 + \log_2|B| - 2b$.
2. **Compute $Q_{41} = \mathrm{im}(\pi_{200} P_{<41} \to \pi_{200} P_{<38})$** and bound the outgoing tail loss $c_{41}$ (differentials out of stem 200, source ≤ 37, target ≥ 41 in stem 199) via Theorem 3 ([`math/03-structural-adams/03-application.md`](math/03-structural-adams/03-application.md)).
3. **Investigate further reductions.**
   - Proving **$b \ge 1$** would exclude all 40 pairs with $b=0$, leaving **366**.
   - Proving **$a \ge 5$** would remove the 15 pairs with $a=3$ and the 15 with $a=4$, leaving **376**.
   - Bound short doubling (hidden 2-extensions of jump ≤ 3). The [sensitivity estimates](data/sensitivity.csv) use the December 20 baseline of 787 pairs.
   - At $s=34$, the [stable comparison](math/09-prime2-dec24-d3sq-and-f34.md) sends mask 6 to `#14824 (195,33)` with $l=9979$. The incoming differentials and the outgoing differential on mask 6 remain open. The conditional counts of 745 and 723 there use the December 23 baseline of 754 pairs.

---

## Verify locally

The [current checker](data/bounds_current.py) uses integer arithmetic to verify the current bounds and pair lists against the [787-pair snapshot](data/baseline_787/). It also checks the conditional calculation against the [754-pair snapshot](data/baseline_754/).

```bash
python3 -B data/bounds_current.py         # 787 -> 486 -> 481 -> 477 -> 459 -> 435 -> 430 -> 406
python3 -B math/41-incoming37/verify.py
python3 -B math/41-incoming37/stable.py
python3 -B math/32-prime2-dec26-cut37-lemmas/verify_cut37.py

# Historical checks
python3 -B data/replay_dec23/replay.py    # Exact check: chart, eta product, 7 duals, 787 -> 754
python3 -B data/baseline_787/bounds.py   # Exact check: 161 Dec 20 integer certificates
```

> Everything removed in the cleanup (older snapshots, logs, notebooks, job scripts) is preserved in tag [`archive/pre-simplify`](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify).

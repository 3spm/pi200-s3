# $\pi_{200}(S^3)$ — Project Status

**Updated 2 January 2027 (UTC).** Under the project's chart, comparison, and convergence hypotheses, the working decomposition is

$$
\pi_{200}(S^3) \cong (\mathbb{Z}/2)^a \oplus (\mathbb{Z}/4)^b \oplus (\mathbb{Z}/3)^5 \oplus (\mathbb{Z}/5)^2.
$$

Under these hypotheses the odd-primary exponents are $c=5$ and $d=2$. The two-primary pair $(a,b)$ remains open. There are **16 candidate pairs**.
The [rank at 21](math/74-global/rank-one.md) is one. The extra
ranks at [29](math/75-h/a29.md) and [28](A_28.md) both vanish.
The [early doubling restriction](math/75-h/early21.md) gives
$c_{21}\le i_{18}$ and the [incoming test](math/75-h/in21.md) gives $i_{21}=0$.
The [marked fibre calculation](math/75-h/erjoint.md) proves
$\theta=c_{21}=0$. The [comparison at 30](math/75-h/b30.md)
gives $c_{30}\le i_{18}$. The [incoming calculation at 18](math/75-h/i18.md)
proves $i_{18}=1$ via a lift of $Z_{14}[6]$ with connecting symbol $X_{18}[8]$.
This leaves $a+b\ge28$, $a\ge26$ and $b\le3$.

**[Roadmap for deciding $b$](B.md)** · [Grade-18 sphere calculation](math/76-grade18/lift.md) · [Lifting tables and checker](math/77-decision/).
The rank at 18 is known. Individual columns still matter when lifting
the kernel. The final calculation tests doubles at 30, 32 and 34 on the image of the
stage through 36 in the stage through 34. Both $b=0$ and $b>0$ remain possible. Six pairs have $b=0$, with $28\le a\le33$.

**[High-rank handoff and proof index](H.md)** · [Individual checks](math/75-h/).

[The degree-198 obstruction](math/78-degree198/) has $\tau_6=0$ and factors through grade 19. Each of the three remaining pairs with $a+b=28$ requires a five-sphere source at grade 18 or earlier.

The high rank $h$ is open. Applying the simultaneous pinch constraints
with the restrictions at 18, 21 and 30 leaves 7 pairs for $h=0$ and 11 for $h>0$.
The two lists overlap in 2 pairs.

For each integer $0\le b\le3$, the surviving integers $a$ form the interval
$$
     \max(28-b,26)\le a\le\min(33-2b,35-3b).
$$

The [proof index](math/README.md) tracks the reductions from [406 pairs](data/incoming37_406.csv).
The earlier upper bounds use [losses in grades 20 and 21](math/42-two-obstructions/), [two split tests and a loss at 26](math/44-doubling/), a [sixth differential at 22](math/44-doubling/through28.md) and a [fourth incoming image at 30](math/44-doubling/through28.md).
The lower bound on $a$ uses [two vanishing jump counts](math/45-no15/) and the [comparison on the Moore space](math/44-doubling/sigma12.md) in grades 12 through 20. A [joint test at 13 and 21](math/47-nu22/) and a [projection at 18](math/48-grade18/) give $a\ge b+4$. Counting [targets in degree 199](math/49-targets/) gives $a+b\ge18$. The [absolute test at 21](math/50-grade21/) raises this to 19 and the [longer gap calculation](math/51-tail/) raises it to **20**.

The calculations through §59 remove **58 of the 142 pairs**. The [grade-15 double](math/52-first/), [grade-29 products](math/52-middle/) and [high-grade tests](math/52-high/) give 128. A [joint loss at 19 or 21](math/53-joint/) lowers that count to 119.

The [coextension at 23](math/54-grade23/) rules out both an extra incoming boundary and a double starting there, leaving 101. A [rank shared by two tests at 21](math/55-joint21/) gives $a\ge16$, removing $(15,6)$ and $(15,7)$. The [fifteen outgoing ranks](math/56-reserve/) have targets at or below grade 28. Reserving them before the tests at 29 and 30 gives $a+3b\le43$, removing $(23,7)$.

The [Moore comparisons](math/57-moore/) determine a [fifth differential from grade 12](math/57-moore/first.md). This adds a sixteenth loss before the two primary tests, taking the count from 98 to 86. [Retaining mask 68 at grade 14](math/59-mask68/) tightens the shared rank bound at 21, giving $a\ge17$ and **84 pairs**.

The [seventh differential from grade 29](math/60-stable29/) uses the last available rank at grade 36 and leaves 69 pairs. [Restrictions on the remaining targets](math/60-targets15/), [common tests in grades 18 and 19](math/60-grade18/) and [a double or loss from grade 13](math/61-unit32/) reduce this to 62. The [nonzero third differential from grade 33](math/62-lambda/) rules out any extra rank at grade 31 and leaves 59 pairs. A [rank bound for two late doubles](math/68-rank21/) raises the minimum of $a$ to 21, leaving 56 pairs. A [forced incoming boundary at 18 or 19](math/69-incoming/) rules out $b=6$ and leaves **49 pairs**.

The [grade-15 calculation](math/58-grade15/) gives 64 choices for a half with the same double through grade 18. Each [lifts through grade 27](math/57-moore/survival.md). The [incoming boundary](math/75-h/i18.md) makes their absolute doubles zero through 18. Survival to the limit and nonvanishing of a later double remain open. At $b=0$ the six cases $28\le a\le33$ remain.

[Two vanishing ninth differentials](math/70-grade21/) give $z_{21}=3$ and force any extra incoming boundary at grade 32 to start at grade 22 or earlier. The [last coefficient of the fifth differential at 13](math/71-unit2/) is $p_{1158}=0$, so the lost direction is detected by bit 8. The [product from grade 13](math/72-incoming19/) gives $i_{19}=3$ and $c_{19}=0$. No nonzero double first appears at grade 19.

The [original five targets of doubling](math/73-doubles/) were at 18, 21, 30, 32 and 34. The [global rank argument](math/74-global/) excludes all three pairs with $a+b=23$. The two product images required for equality have a [common vanishing coordinate](math/74-global/products.md), giving $a+b\ge24$ and 46 pairs. The [simultaneous comparison](math/74-global/lift.md) and [five signed equations](math/74-global/bridge.md) eliminate the last possible extra incoming direction at 21. This [removes six more pairs](math/74-global/count40.md), one for each value of $b$. The [obstruction at 29](math/75-h/a29.md) then excludes $(22,3),(23,2),(24,1),(25,0)$. The [five source calculations at 28](A_28.md) exclude $(22,4),(22,5),(23,3),(24,2),(25,1),(26,0)$.

The [two normalizations at grade 13](math/75-h/early21.md) show that
when $i_{18}=0$ no double through 27 can first appear at 21. This
excludes $(23,4),(23,5),(26,4)$. The [incoming calculation](math/75-h/in21.md)
excludes $(27,0)$. The [test of the double at 21](math/75-h/erjoint.md)
excludes $(24,3),(24,4),(25,2),(26,1)$. The [comparison of the two cones](math/75-h/b30.md)
excludes $(25,3),(25,4)$. The [sum of two incoming columns](math/75-h/i18.md)
excludes $(27,3),(28,3),(30,2),(32,1)$. The new projection gives
$a\ge26+2h$, $a+b\ge28+h$ and $b+h\le3$. See the [complete table](H.md#pairs-by-rank).

**The high-filtration correction is zero.** Under the stated hypotheses, [the tail proof](math/51-tail/) gives $c_{41}=0$, so $Q_{41}=B$. The same group can be recovered as the image on $\pi_{200}$ from $P_{<37}$ to $P_{<35}$. Its invariant factors remain unknown.

[Filtration 37 is resolved](math/41-incoming37/). The last class there is hit by $d_4 Z_{33}[7]$, so $E_5(200,37)=0$. A [separate stable calculation](math/41-incoming37/stable.md) identifies the incoming boundary at the pinch. The known high split involution accounts for all of $F^{37}X$.

The grade-37 proof removes 24 pairs from the [430-pair checkpoint](math/40-checkpoint.md). The superseded split calculation also counted 406 pairs. [Sixteen entries differ in each direction](math/41-incoming37/#numerical-result).

---

## Where to go

| Want to… | Open |
|---|---|
| See the **16** surviving $(a,b)$ pairs | [`data/allowed.csv`](data/allowed.csv) · [`data/excluded.csv`](data/excluded.csv) · [`data/duals.json`](data/duals.json) |
| Browse all computed data & replay scripts | [`data/README.md`](data/README.md) |
| Read the active proofs in order | [`math/README.md`](math/README.md) |
| Check the reduction from 20 to 16 | [Incoming line at 18](math/75-h/i18.md) · [Certificate replay](math/75-h/i18.py) · [Enumeration](math/75-h/i18count.py) |
| Check the reduction from 22 to 20 | [Double at 30](math/75-h/b30.md) · [Comparison](math/75-h/b30cone.md) · [Enumeration](math/75-h/count.py) |
| Check the reduction from 26 to 22 | [Double at 21](math/75-h/erjoint.md) · [Marked fibre](math/75-h/erbridge.md) · [Combined check](math/75-h/erjoint.py) |
| Check the reduction from 27 to 26 | [Incoming images at 21](math/75-h/in21.md) · [Signed identity](math/75-h/in21.hpp) |
| Check the reduction from 30 to 27 | [Finite doubles through 21](math/75-h/early21.md) · [Moore lift on 38](math/75-h/x38.md) · [Count](math/75-h/count.py) |
| Check the reduction from 36 to 30 | [No extra rank at 28](A_28.md) · [Refined enumeration](math/75-h/a28.py) |
| Check the reduction from 40 to 36 | [No extra rank at 29](math/75-h/a29.md) · [Source bases and pair enumeration](math/75-h/a29.py) |
| Check the reduction from 46 to 40 | [Rank one at 21](math/74-global/rank-one.md) · [Six exclusions and witnesses](math/74-global/count40.md) · [Joint conditions](math/74-global/late.csv) |
| Check the reduction from 49 to 46 | [All integer witnesses](math/74-global/) · [Two product images](math/74-outgoing/product-rank.md) · [Common coordinate](math/74-global/products.md) |
| Test the high rank $h$ | [Current cutoffs](math/74-global/high.csv) · [Three Moore classes](math/74-theory/cuts.md) · [Necessary ranks at equality](math/74-global/#testing-the-four-equality-cases) |
| Check the reduction from 56 to 49 | [Three incoming entries](math/69-incoming/) · [Moore comparisons](math/69-incoming/stage.hpp) |
| Check the reduction from 59 to 56 | [Incoming arrows at 34](math/65-incoming34/) · [Moore lifts at 19](math/66-hidden19/) · [Obstruction at 21](math/67-chi/) · [Joint bound](math/68-rank21/) |
| Check the reduction from 62 to 59 | [Third differential in grade 33](math/62-lambda/) · [Comparison in stem 73](math/31-prime2-degree73/ehp.md) |
| Check the reduction from 69 to 62 | [Remaining targets](math/60-targets15/) · [Tests at 18 and 19](math/60-grade18/) · [Unit 32](math/61-unit32/) |
| Check the reduction from 84 to 69 | [Seventh differential in grade 29](math/60-stable29/) |
| Investigate the grade-15 double | [Products and lifts](math/60-products15/) · [Incoming tests at 32](math/60-incoming32/) |
| Check the reduction from 86 to 84 | [Mask 68 and the rank at 21](math/59-mask68/) · [Signed tests](math/59-mask68/check.hpp) |
| Check the reduction from 98 to 86 | [Moore comparisons](math/57-moore/) · [Fifth differential](math/57-moore/first.md) · [Rank count](data/bounds_current.py) |
| Check the reduction from 119 to 98 | [Grade 23](math/54-grade23/) · [Shared rank at 21](math/55-joint21/) · [Tests at 29 and 30](math/56-reserve/) |
| Check the first 23 exclusions from 142 | [Grade 15](math/52-first/) · [Grades 29 and 30](math/52-middle/) · [Grades 32 and 34](math/52-high/) · [Joint loss at 19 and 21](math/53-joint/) |
| Check the earlier losses | [Grades 20 and 21](math/42-two-obstructions/) · [Grade 26 and split tests](math/44-doubling/) · [Grades 22 and 30](math/44-doubling/through28.md) · [Doubles](math/45-no15/) · [ν cone](math/44-doubling/nu20.md) · [Moore lifts at 14](math/46-nu/) and [12](math/44-doubling/sigma12.md) · [Joint test](math/47-nu22/) · [Projection](math/48-grade18/) · [Targets in degree 199](math/49-targets/) · [Grade 21](math/50-grade21/) · [Tail](math/51-tail/) |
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

| Quantity | Dec 15 | Dec 20 | Dec 23 (superseded) | **Current (Jan 2)** |
|---|---:|---:|---:|---:|
| $a$ | 3–61 | 3–57 | 4–57 | **26–33** |
| $b$ | 0–25 | 0–22 | 0–21 | **0–3** |
| $G = a+b$ | 3–61 | 3–57 | 4–57 | **28–33** |
| $L = a+2b$ | 3–64 | 3–59 | 4–59 | **28–33** |
| $a+3b$ | ≤ 87 | ≤ 78 | ≤ 77 | **≤ 35** |
| $3b-a$ | ≤ 68 | ≤ 57 | ≤ 54 | **≤ -17** |
| $b-a$ | — | — | — | **≤ -23** |
| Candidate pairs | 948 | 787 | 754 | **16** |

- At $b=3$, only $a=26$ remains.
- **No positive lower bound on $b$ has been proved** ($b=0$ is still feasible in the inequalities).

---

## What remains open & next targets

1. **Determine $B = \mathrm{im}(\pi_{200}(S^3)_{(2)} \to P_{<38})$.** Under the filtration-38 splitting, $b = \dim_{\mathbb{F}_2}(2B)$ and $a = 1 + \log_2|B| - 2b$.
2. **Compute the invariant factors of the finite image** $\mathrm{im}(\pi_{200}P_{<37}\to\pi_{200}P_{<35})$. By the [tail proof](math/51-tail/#consequences) this image is isomorphic to $B$, so it suffices to measure its length and the rank of doubling.
3. **Investigate further reductions.**
   - Proving **$b \ge 1$** would exclude all six pairs with $b=0$, leaving **10**. The [grade-15 family](math/57-moore/survival.md) has zero absolute double through 18. Any later double must start at 30, 32 or 34.
   - At $s=34$, the [stable comparison](math/09-prime2-dec24-d3sq-and-f34.md) sends mask 6 to `#14824 (195,33)` with $l=9979$. The [high-grade tests](math/52-high/) rule out any further outgoing loss there. The incoming rank remains open. The conditional counts of 745 and 723 there use the December 23 baseline of 754 pairs.

---

## Verify locally

The [current checker](data/bounds_current.py) uses integer arithmetic to verify the current bounds and pair lists against the [787-pair snapshot](data/baseline_787/). It also checks the conditional calculation against the [754-pair snapshot](data/baseline_754/). For the [rank proof](math/74-global/rank-one.md#reproduction), set the shell variable `ARCHIVE` to the root of a checkout of the tag [archive/pre-simplify](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify). Among the new rank checks, only the mixed comparison needs that checkout.

```bash
python3 -B data/bounds_current.py         # 787 -> 486 -> 481 -> 477 -> 459 -> 435 -> 430 -> 406 -> 369 -> 365 -> 361 -> 338 -> 321 -> 311 -> 306 -> 284 -> 277 -> 275 -> 260 -> 251 -> 238 -> 212 -> 158 -> 150 -> 142 -> 128 -> 119 -> 101 -> 99 -> 98 -> 86 -> 84 -> 69 -> 65 -> 64 -> 62 -> 59 -> 56 -> 49 -> 46 -> 40 -> 36 -> 30 -> 27 -> 26 -> 22 -> 20 -> 16
python3 -B math/74-global/inverse.py
python3 -B math/75-h/a29.py
python3 -B math/75-h/a28.py
python3 -B math/75-h/primary21.py
python3 -B math/75-h/c21test.py
python3 -B math/75-h/erjoint.py
python3 -B math/75-h/c21count.py
python3 -B math/75-h/w.py
python3 -B math/75-h/count.py
python3 -B math/75-h/i18.py
python3 -B math/75-h/i18count.py
python3 -B math/74-global/high.py
python3 -B math/74-outgoing/product-rank.py
python3 -B math/74-outgoing/elementary.py
python3 -B math/74-outgoing/finite20.py
python3 -B math/74-theory/a29.py
python3 -B math/74-global/bridge.py "$ARCHIVE"
python3 -B math/74-theory/b14.py
python3 -B math/74-global/delta67.py
python3 -B math/74-global/lift.py
python3 -B math/74-global/parity.py
python3 -B math/74-global/square.py
python3 -B math/74-outgoing/eta.py
python3 -B math/74-global/bottom.py
python3 -B math/74-global/product.py
python3 -B math/69-incoming/replay.py
python3 -B math/67-chi/replay.py
python3 -B math/66-hidden19/replay_sigma.py
python3 -B math/66-hidden19/replay.py
python3 -B math/65-incoming34/replay.py
python3 -B math/62-lambda/signed.py
python3 -B math/61-unit32/replay.py
python3 -B math/60-grade18/verify.py
python3 -B math/60-targets15/replay.py
python3 -B math/60-targets15/upper.py
python3 -B math/60-stable29/verify.py
python3 -B math/57-moore/replay.py
python3 -B math/58-grade15/verify.py
python3 -B math/42-two-obstructions/replay.py
python3 -B math/42-two-obstructions/replay.py --primary-only
python3 -B math/44-doubling/verify.py "$ARCHIVE"  # extracted archive/pre-simplify tree
python3 -B math/44-doubling/through28.py
python3 -B math/45-no15/replay.py
python3 -B math/47-nu22/verify.py "$ARCHIVE"
python3 -B math/49-targets/replay.py
python3 -B math/50-grade21/replay.py
python3 -B math/51-tail/replay.py
python3 -B math/52-first/replay.py
python3 -B math/52-middle/replay.py
python3 -B math/52-high/replay.py
python3 -B math/53-joint/replay.py
python3 -B math/54-grade23/replay.py      # also checks the shared rank at 21 and mask 68
python3 -B math/41-incoming37/verify.py
python3 -B math/41-incoming37/stable.py
python3 -B math/32-prime2-dec26-cut37-lemmas/verify_cut37.py

# Historical checks
python3 -B data/replay_dec23/replay.py    # Exact check: chart, eta product, 7 duals, 787 -> 754
python3 -B data/baseline_787/bounds.py   # Exact check: 161 Dec 20 integer certificates
```

> Everything removed in the cleanup (older snapshots, logs, notebooks, job scripts) is preserved in tag [`archive/pre-simplify`](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify).

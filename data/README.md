# `data/` — Computed Data & Verification

All live numerical outputs, certificates, minimal resolution slices, and offline replay scripts needed to reproduce the current state of $\pi_{200}(S^3)$.

## Current results (2 January 2027 UTC)

| File | Description |
|---|---|
| `allowed.csv` | Current **16** candidate $(a,b)$ pairs |
| `excluded.csv` | **771** pairs removed from the December 20 list of 787 |
| [Incoming line at 18](../math/75-h/i18.md) | $i_{18}=1$ removes $(27,3),(28,3),(30,2),(32,1)$ and leaves [48 witnesses](../math/75-h/i18count.py). |
| [Comparison at 30](../math/75-h/b30.md) | $c_{30}\le i_{18}$ removes $(25,3),(25,4)$ and leaves 20 pairs. |
| [Double at 21](../H.md) | $\theta=0$ removes $(24,3),(24,4),(25,2),(26,1)$, leaving 22 pairs and [120 refined witnesses](../math/75-h/w.py). |
| [Incoming test at 21](../math/75-h/in21.md) | $i_{21}=0$ removes $(27,0)$, leaving 26 pairs and 192 refined witnesses. |
| [Early doubling test](../math/75-h/early21.md) | The restriction $c_{21}\le i_{18}$ leaves 27 pairs. The [refined count](../math/75-h/count.py) checks 312 witnesses at this step. |
| `duals.json` | Exact certificates after excluding the extra ranks at 28 and 29, leaving 30 pairs |
| `duals_a29.json` | Exact certificates after excluding the extra rank at 29, leaving 36 pairs |
| `duals_rank_one.json` | Exact certificates after the rank-one calculation, leaving 40 pairs |
| `duals_products.json` | Common product constraint, leaving 46 pairs |
| `duals_incoming19.json` | Third incoming direction at 19, leaving 49 pairs |
| `duals_rank21.json` | Joint rank at 21, leaving 56 pairs |
| `duals_lambda.json` | Third differential at grade 33, leaving 59 pairs |
| `duals_unit32.json` | Double or loss from grade 13, leaving 62 pairs |
| `duals_grade18_19.json` | Common Moore tests in grades 18 and 19, leaving 64 pairs |
| `duals_targets15.json` | Restrictions on targets after grade 27, leaving 65 pairs |
| `duals_stable29.json` | Seventh differential from grade 29, leaving 69 pairs |
| `duals_mask68.json` | Retaining mask 68 at grade 14, leaving 84 pairs |
| `duals_moore.json` | Fifth differential from grade 12, leaving 86 pairs |
| `duals_reserve.json` | Fifteen outgoing ranks before the two primary tests, leaving 98 pairs |
| `duals_shared21.json` | Shared rank at 21, leaving 99 pairs |
| `duals_grade23.json` | No double or extra incoming rank at 23, leaving 101 pairs |
| `duals_joint.json` | Joint loss at 19 or 21, leaving 119 pairs |
| `duals_three_tests.json` | Jumps or losses at 15 and 29 and the high-grade tests, leaving 128 pairs |
| `duals_tail.json` | Tail calculation, leaving 142 pairs |
| `duals_grade21.json` | Absolute test at 21, leaving 150 pairs |
| `duals_targets.json` | Degree-199 target count, leaving 158 pairs |
| `duals_grade18.json` | Projection in grade 18, leaving 212 pairs |
| `duals_nu22.json` | Joint test in grades 13 and 21, leaving 238 pairs |
| `duals_sigma12.json` | Previous Moore comparison at grade 12, leaving 251 pairs |
| `duals_nu14.json` | All three top symbols at grade 14 lift, leaving 260 pairs |
| `duals_sigma20.json` | First Moore lift removes the two remaining pairs at $b=12$, leaving 275 pairs |
| `duals_nu20.json` | Third test on the ν cone, leaving 277 pairs |
| `duals_into30.json` | Fourth image at grade 30, leaving 284 pairs |
| `duals_no17.json` | No doubles starting at grade 17, leaving 306 pairs |
| `duals_no15.json` | No doubles starting at grade 15, leaving 311 pairs |
| `duals_through28.json` | Sixth differential to grade 28, leaving 321 pairs |
| `duals_into26.json` | Seventh differential to grade 26, leaving 338 pairs |
| `duals_split201.json` | Split tests from stem 201 at 361 pairs |
| `duals_third_at20.json` | Third additional loss at grade 20, leaving 365 pairs |
| `duals_grade27.json` | New primary-only obstruction calculation at 369 pairs |
| `duals_incoming37.json`, `incoming37_406.csv` | Grade-37 certificates and the corresponding 406 pairs |
| `duals_without_split.json` | Intermediate certificates at 486, 481, 477, 459, 435 and 430 pairs |
| `bounds_current.py` | Replays the intermediate and final counts and verifies the pair lists |

The model counts $a-1$ because the high order-two summand has already split off. Restoring that summand, the current candidates are exactly the integer pairs satisfying
$$
a\ge26,\qquad b\ge0,\qquad 28\le a+b,\qquad a+2b\le33,\qquad a+3b\le35.
$$
For $b=0,1,2,3$ the respective ranges of $a$ are $28$–$33$, $27$–$31$,
$26$–$29$ and $26$ alone. All 48 signatures have initial letters IS.

The [finite double formula](../math/75-h/c21test.md) with $i_{21}=\theta=0$ gives $c_{21}=0$ and $u=S_{18}$. Of the 183 signatures at the 26-pair checkpoint, 135 have $S_{21}=1$. The [pinch tests](../math/75-h/w.md) with this value of $u$ retain 117 signatures with 120 choices of refined data. Both the 135 and the 117 project to the same 22 pairs.

At the earlier 59-pair checkpoint the bounds were $23\le a+b\le33$, $a+2b\le35$, $a+3b\le40$, $3b-a\le-3$, $b-a\le-15$, $b\le6$ and $a\ge20$. At $b=6$ the range is $21\le a\le22$.

The [three tests](../math/README.md) and [joint rank loss](../math/53-joint/) bring the count from 142 to 119. The [grade-23 proof](../math/54-grade23/), [rank shared at 21](../math/55-joint21/) and [fifteen outgoing ranks](../math/56-reserve/) bring it to 98. The [Moore comparison and fifth differential](../math/57-moore/first.md) remove 12 more pairs. [Retaining mask 68](../math/59-mask68/) excludes $(16,5)$ and $(16,6)$, leaving 84.

The [seventh differential](../math/60-stable29/) removes 15 more pairs. [Target restrictions](../math/60-targets15/) and [common tests at 18 and 19](../math/60-grade18/) leave 64. The [unit 32 calculation](../math/61-unit32/) and the [third differential at 33](../math/62-lambda/) leave 59. The [rank at 21 and two doubles](../math/68-rank21/) give $a\ge21$, leaving 56. The [incoming rank at 18 or 19](../math/69-incoming/) removes seven more and leaves 49. The [vanishing ninth differentials](../math/70-grade21/) give $z_{21}=3$. The [third incoming direction at 19](../math/72-incoming19/) gives $i_{19}=3$ and $c_{19}=0$. These further constraints preserve all 49 pairs. The [two product images](../math/74-global/) then exclude the three cases with $a+b=23$, leaving 46. The [single incoming line at 21](../math/74-global/rank-one.md) gives $a+b\ge25$ and $a\ge22$. The [projection](../math/74-global/count40.md) excludes six pairs and provides witnesses for the remaining 40. The [extra rank at 29 vanishes](../math/75-h/a29.md), giving $a+b\ge26$. The [integer witness check](../math/74-global/inverse.py) verifies 837 rows for that 36-pair checkpoint. The [exclusion at 28](../A_28.md) leaves 405 rows over 30 pairs, with $a+b\ge27$ and $a\ge23$.

See [the two obstructions](../math/42-two-obstructions/), [the seventh differential](../math/44-doubling/), [the calculations through 30](../math/44-doubling/through28.md), [the tests on doubles](../math/45-no15/), [the third test on the ν cone](../math/44-doubling/nu20.md), [the lifts at grade 14](../math/46-nu/), [the comparison at 12](../math/44-doubling/sigma12.md), [the joint test at 13 and 21](../math/47-nu22/), [the projection at 18](../math/48-grade18/), [the degree-199 targets](../math/49-targets/), [the absolute test at 21](../math/50-grade21/) and [the tail proof](../math/51-tail/).

Run `python3 -B data/bounds_current.py` for the integer verification in standard Python. The `--generate` option also uses SciPy to find weights and regenerate the lists.

## Historical calculation assuming a split in grade 37

The grade-37 assumption has been superseded. The two lists of 406 candidates differ by 16 pairs in each direction.

| File | Description |
|---|---|
| `conditional_406.csv` | The 406 pairs assuming the extra split |
| `duals_nu.json` | Certificates at 406 pairs |
| `duals_five_late.json` | Four intermediate certificates at 412 pairs |
| `duals_grade13.json` | Four intermediate certificates at 435 pairs |
| [Six](../math/34-doubling/duals.json) and [seven](../math/34-doubling/duals21.json) tests | Two intermediate certificates at each of 457 and 453 pairs |
| `duals_degree73.json` | Four intermediate certificates at 463 pairs |
| `duals_late.json` | Four intermediate certificates at 501 pairs |
| `duals_into25.json` | Four intermediate certificates at 509 pairs |
| `duals_mask9.json` | Four intermediate certificates at 530 pairs |
| `duals_fifth.json` | Four intermediate certificates at 551 pairs |
| `duals_jump21.json` | Four intermediate certificates at 583 pairs |
| `duals_filtration24.json` | Four intermediate certificates at 586 pairs |
| `duals_jump15.json` | Four intermediate certificates at 609 pairs |
| `duals_comparison.json` | Four intermediate certificates at 674 pairs |
| `duals_filtration20.json` | Four intermediate certificates at 670 pairs |
| `duals_degree177.json` | Four intermediate certificates at 632 pairs |
| `duals_compression.json` | Four intermediate certificates at 611 pairs |
| `duals_line20.json` | Four intermediate certificates at 628 pairs |
| `duals_filtration17.json` | Two intermediate certificates for $3b-a\le53$ and $a+3b\le76$ at 748 pairs |
| `sensitivity.csv` | One-at-a-time threshold payoff matrix (computed against the 787 baseline) |

## Subdirectories

- **`baseline_754/`** — The December 23 list, 33 exclusions and seven duals. Both historical December 23 and 24 scripts use this snapshot.
- **`replay_dec23/`** — December 23 script (`replay.py`) and `SHA256SUMS-20261223`.
- **`replay_dec24.py`** — Exact replay for the Dec 24 conditional bounds (`07-prime2-dec24-checkpoint.md`, `08-prime2-z15-gates.md`).
- **`baseline_787/`** — Dec 20 baseline: `allowed.csv` (787 pairs), `excluded.csv` (161 pairs), `newly-excluded.csv` (25 pairs), `previous812.csv`, `previous846.csv`, `plane16-allowed.csv` (948 pairs), `jumps.csv`, `certificates.json`, `bounds.py`, `sensitivity.py`, and the minimal `transfer/` Python LP/dual checker chain.
- **`resolutions/`** — Minimal deduplicated resolution and chart inputs required by `replay_dec23/replay.py`: `lin45.{ids,res}`, `lin38.{ids,res}`, `q198.ids`, `cmp44w14.txt`, `PI200_section217_certificate.zip`, `thirdpage/kappa.py`, and `secondary/milnor.py`.
- **`structural/`** — Dec 21 finite check logs, JSONs, CSVs (`audit.log`, `crossings.log`, `image-checks.log`, `moore.log`, `targeted-replay.log`, `finite-checks.json`, `formal-examples.csv`, `sensitivity.csv`), and check scripts in `scripts/`.
- **`certificates/`** — Compressed verification archives:
  - `Pi200-c5-verification.zip` — Prime 3 conditional $c=5$ premise extracts and matrices
  - `Pi200-return-checks.zip` — Dec 20–21 returned comparison checks
  - `Pi200-overnight-checks.zip` & `Pi200-overnight-scenarios.csv` — Dec 21 overnight audit
  - `Pi200-Targets-partial-checks.zip` — Partial Hugging Face target audit
  - `Pi200-primitive-ranks.zip` — Connected-cover rank pilot

## Historical replay commands (run from repository root)

```bash
python3 -B data/replay_dec23/replay.py    # Exact check of chart, eta product, 7 duals, and 787 -> 754 CSVs
python3 -B data/baseline_787/bounds.py   # Exact check of all 161 Dec 20 integer certificates
```

> Historical archives, raw intermediate runs, and older snapshots (Dec 1–17) are preserved in git tag `archive/pre-simplify`.

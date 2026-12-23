# $\pi_{200}(S^3)$ research archive

**23 December 2026 · 754 candidate pairs remain.** Under the project's hypotheses the working decomposition is

$$
\pi_{200}(S^3)\cong
(\mathbb Z/2)^a\oplus(\mathbb Z/4)^b\oplus
(\mathbb Z/3)^5\oplus(\mathbb Z/5)^2.
$$

The exact values of $a$ and $b$ remain open. The [two-primary proof](bounds_20261223/README.md) assumes the order-four exponent bound, convergence, filtration support and the stated chart and tower comparisons. The [proof at three](outputs/Pi200-c5-proof.md) and the [other odd-primary arguments](docs/pi200_S3_odd_primary_complete_research.md) have their own hypotheses. Finite checks verify the supplied algebra. They do not establish the geometric comparisons.

## Current bounds at two

Let $X$ be the two-primary group, $G=\dim_{\mathbb F_2}(X/2X)=a+b$ and $L=\log_2 |X|=a+2b$.

| Quantity | Dec 15 | Current |
|---|---:|---:|
| $a$ | 3–61 | 4–57 |
| $b$ | 0–25 | 0–21 |
| $G=a+b$ | 3–61 | 4–57 |
| $L=a+2b$ | 3–64 | 4–59 |
| $a+3b$ | ≤ 87 | ≤ 77 |
| $3b-a$ | ≤ 68 | ≤ 54 |
| Integer pairs | 948 | **754** |

[Current pairs](bounds_20261223/allowed.csv) · [33 new exclusions](bounds_20261223/excluded.csv) · [Proof and verification](bounds_20261223/README.md) · [December 20 baseline](bounds_20261220/)

When $b=21$, only $a=9,10,11,12,13,14$ remain. No positive lower bound for $b$ has been established. The [December 17 audit](lower_20261217/LOWER_AUDIT.md) describes the earlier system. Its witnesses and the [newer integer witnesses](outputs/Pi200-overnight-audit.md) establish feasibility in their respective systems of inequalities. They do not prove realization by homotopy groups.

## What changed

* **December 23, prime two.** The [filtration-37 class](bounds_20261223/README.md) survives and gives an additional split order-two factor. The exact checks reduce 787 candidates to 754, under the inherited assumptions.

* **December 19, prime three.** The [conditional proof of $c=5$](outputs/Pi200-c5-proof.md) identifies a nonzero attaching map using a finite Adams lift. This resolves the older alternatives $c=5,6$ under the stated inputs. The [odd-primary checks](outputs/Pi200-c5-verification.zip) include the premise extracts and finite matrices.
* **December 20, prime two.** The [sequence of reductions](bounds_20261220/README.md#how-the-bounds-changed) includes the [transfer at 29](bounds_20261220/proofs/transfer29.md), [two ranks at 33](bounds_20261220/proofs/grade33.md), [nine-cell test at 26](bounds_20261220/proofs/grade26.md), and [two late sources](bounds_20261220/proofs/latecharges.md). The [four-cell calculation at 21](bounds_20261220/proofs/twentyone.md) removed the last [25 pairs](outputs/Pi200-newly-excluded.csv) from the [812-pair list](outputs/Pi200-previous812.csv).
* **December 20–21, returned computations.** The [joint comparison](outputs/Pi200-return-analysis.md), [overnight audit](outputs/Pi200-overnight-audit.md) and [partial target audit](outputs/Pi200-Targets-partial.md) leave all 787 pairs. The Moore first-Bockstein homology on page three has dimension 26 in the measured range. The eight retained marked modules failed their stated necessary lift tests.
* **December 21, structural comparison.** The [stable Adams theorem](structural_20261221/proofs/01-theorem.md) relates differential lengths to cyclic factors. Its [unstable application](structural_20261221/proofs/03-application.md) explains why the rank-three differential into filtration 26 does not imply $b\ge3$. On the six specified chart rows the image projected to stage 37 shrinks by an index of 32 between the two cutoffs. Those losses were already charged in the bounds. The fourth-page assumptions are explicit in the note.

## What would determine the group

Under the filtration-38 splitting, let $B$ be the image of actual degree-200 classes in the stage through filtration 37. Then $b=\dim_{\mathbb F_2}(2B)$ and $a=1+\log_2|B|-2b$. The next target is the image from the stage through 40 into the stage through 37, together with the loss from later obstructions. [Theorem 3](structural_20261221/proofs/03-application.md#4-the-part-that-transfers-exactly) specifies exactly which differential ranks enter that loss.

[Research handoff](handoff/START-HERE.md) · [Structural checkpoint](structural_20261221/) · [Two-page summary](structural_20261221/Adams-comparison.pdf) · [Connected-cover rank pilot](outputs/Pi200-primitive-ranks.md)

## Repository Layout

* [December 23 verification](bounds_20261223/) contains the filtration-37 proof, exact certificates, and the 754-pair list.
* [December 20 verification](bounds_20261220/) contains the two-primary arguments, chart inputs and integer certificates for the 787-pair region.
* [December 21 structural audit](structural_20261221/) contains the stable theorems, the unstable application and finite checks.
* [Outputs](outputs/) include the [December 20 pair list](outputs/Pi200-allowed.csv), the conditional three-primary proof, the December 21 audit reports, the research log ([`Pi200-work-log.md`](outputs/Pi200-work-log.md)), allowed/excluded `(a, b)` pair CSVs, rank tables, replay logs, SHA-256 checksums, and compact Dec 15 replay archives (`Pi200-plane16.zip`, `Pi200-rankcuts.zip`, `Pi200-b-replay.zip`, `Pi200-seven-replay.zip`).
* [`handoff/`](handoff/) — Compact handoff guides ([`START-HERE.md`](handoff/START-HERE.md), [`THEORY-LEADS.md`](handoff/THEORY-LEADS.md), [`Handoff-index/FILE-MAP.md`](handoff/Handoff-index/FILE-MAP.md), [`Handoff-index/REPLAY.md`](handoff/Handoff-index/REPLAY.md)).
* [`lower_20261217/`](lower_20261217/) — Dec 17 2-primary lower-bound and Bockstein audit ([`LOWER_AUDIT.md`](lower_20261217/LOWER_AUDIT.md), [`verify_lower.py`](lower_20261217/verify_lower.py), [`witnesses.json`](lower_20261217/witnesses.json), [`conditional_I_bounds.csv`](lower_20261217/conditional_I_bounds.csv)).
* [`lower_20261215/`](lower_20261215/) — Dec 15 lower-bound constructions (`a >= 3`, split factors; [`LIFTS.md`](lower_20261215/LIFTS.md), [`LOWER.md`](lower_20261215/LOWER.md), [`verify.py`](lower_20261215/verify.py)), plus `bockstein/` (`prod_W.cpp`, `prod_moore.cpp`, detection logs) and `geometry/` (`allres.cpp`, `order61.cpp`, `cert3/`, replay logs and JSON outputs).
* [`batch_20261215/`](batch_20261215/) — Dec 15 upper-bound proofs, matrix checks, and replay scripts (including [`transfer/plane16.md`](batch_20261215/transfer/plane16.md), [`transfer/rankcuts.md`](batch_20261215/transfer/rankcuts.md), [`transfer/longer.md`](batch_20261215/transfer/longer.md), [`transfer/jumps.md`](batch_20261215/transfer/jumps.md), [`transfer/seven.md`](batch_20261215/transfer/seven.md), [`PROOF.md`](batch_20261215/PROOF.md)).
* [`bockstein_20261214/`](bockstein_20261214/) — Dec 14 Bockstein spectral sequence calculations and joint bounds ([`joint_bound.md`](bockstein_20261214/joint_bound.md), [`bounds.py`](bockstein_20261214/bounds.py)).
* [`jobs/`](jobs/) — Remote compute packages for the joint $J, N$ comparison on Hugging Face Jobs:
  * [`pi200-hf/`](jobs/pi200-hf/) — CPU (`cpu-upgrade`, layers `10..20`) launcher scripts, `job.json`, `payload.sha256`, and extracted source (`src/joint.cpp`, `src/driver.py`, `src/run.py`, `src/manifest.json`).
  * [`pi200-gpu/`](jobs/pi200-gpu/) — L4 GPU (layers `10..34`) launcher scripts, `README.md`, and `payload.sha256`.
* [`work/`](work/) — Core resolution/chart/Adams inputs and intermediate data referenced by the replay scripts.
* [`docs/`](docs/) — Historical handoffs, master audit through §226 ([`PI200_Master_Audit_through_sec226.md`](docs/PI200_Master_Audit_through_sec226.md)), odd-primary research ([`pi200_S3_odd_primary_complete_research.md`](docs/pi200_S3_odd_primary_complete_research.md), [`pi200_c6.md`](docs/pi200_c6.md)), Adams windows PDF, research notebook ([`pi200_S3_research.ipynb`](docs/pi200_S3_research.ipynb)), and multi-agent research architecture ([`RESEARCH_SYSTEM_NEON_DEEPSEEK.md`](docs/RESEARCH_SYSTEM_NEON_DEEPSEEK.md)).
* [`certificates/`](certificates/) — Section 207, 223, 225 certificates and `pi200_bruteforce.zip`.

## Verification and replay

From the repository root, use Python 3.11 or newer with assertions enabled. These checks run offline with the standard library.

~~~bash
python3 -B bounds_20261223/replay.py
python3 -B bounds_20261220/bounds.py
python3 -B structural_20261221/certificates/verify.py
python3 -B structural_20261221/certificates/verify_images.py
python3 -B structural_20261221/certificates/crossings.py
python3 -B structural_20261221/evidence/verify_moore.py
~~~

The first command checks the filtration-37 data, seven integer certificates and the updated tables. The second checks the 161 baseline certificates. The structural checks verify the group calculations, examples and the two conditional crossing counts. For the [full two-primary replay](bounds_20261220/README.md#reproduction-and-assumptions) use a C++20 compiler. The [odd-primary package](outputs/Pi200-c5-verification.zip) runs separately with C++17.

~~~bash
(cd bounds_20261220 && python3 -B verify_all.py --full)
scratch="$(mktemp -d)"
unzip -q outputs/Pi200-c5-verification.zip -d "$scratch"
(cd "$scratch/Pi200-c5" && python3 -B check_odd.py)
~~~

The [December 21 checksums](SHA256SUMS-20261221) cover the new research files. Verify them against commit `ac0c429`. The [December 23 checksums](SHA256SUMS-20261223) cover this update; run `shasum -a 256 -c SHA256SUMS-20261223` from the root. The older [plane16](batch_20261215/transfer/plane16.md) and [lower-audit](lower_20261217/LOWER_AUDIT.md) replays remain available.

~~~bash
python3 -B batch_20261215/transfer/plane16.py
python3 -B batch_20261215/transfer/plane16check.py
python3 -B lower_20261217/verify_lower.py
~~~

Some historical notes reference the full research workspace. The dated replays here use their included input snapshots.

# $\pi_{200}(S^3)$ Research Archive

Consolidated newest computations, proofs, replay bundles, odd-primary audits, and certificates for the unstable integral homotopy group $\pi_{200}(S^3)$.

## Latest State (updated 21 December 2026)

* **2-primary ($X = \pi_{200}(S^3)_{(2)} \cong C_2^a \oplus C_4^b$, $L = a+2b$, $G = a+b$):**
  Under the project's stated comparison, convergence, exponent, and chart hypotheses (see [`outputs/Pi200-work-log.md`](outputs/Pi200-work-log.md), [`handoff/START-HERE.md`](handoff/START-HERE.md), and [`lower_20261217/LOWER_AUDIT.md`](lower_20261217/LOWER_AUDIT.md)):
  * **Outer bounds (Dec 15 `plane16`):** `3 <= a <= 61`, `0 <= b <= 25`, `3 <= G <= 61`, `3 <= L <= 64`, `3 <= a + 3b <= 87`, `3b - a <= 68` (`948` allowed integer pairs in [`outputs/Pi200-plane16-allowed.csv`](outputs/Pi200-plane16-allowed.csv)).
  * **Lower-bound & Bockstein audit (Dec 17 [`lower_20261217/LOWER_AUDIT.md`](lower_20261217/LOWER_AUDIT.md)):**
    * Unconditional lower bounds remain sharp (`a >= 3`, `b >= 0`, `G >= 3`, `L >= 3`); explicit nonnegative integer witnesses for `(3, 0), (3, 1), (3, 2), (3, 3), (4, 0), (4, 1), (5, 0)` satisfy all `340` augmented inequalities ([`witnesses.json`](lower_20261217/witnesses.json)).
    * **Conditional coupling:** Exact integer dual proof of $G + \sum_{s=12}^{17} I_s \ge 12$, sharpening `plane16.md`'s $a + I \ge 11$ by one unit in $G = a + b$ ([`conditional_I_bounds.csv`](lower_20261217/conditional_I_bounds.csv)).
    * **Structural EHP refinement:** $H_2(B'L) \ne 0$ in $K = H_2(X)$ and $K_0 = \ker(j_* s|_K) \ne 0$.
  * **Joint comparison jobs (Dec 20):** Scripts and source code for the layer `10..20` CPU job ([`jobs/pi200-hf/`](jobs/pi200-hf/)) and layer `10..34` L4 GPU job ([`jobs/pi200-gpu/`](jobs/pi200-gpu/)) testing left maps $J$ and $N$ on the $S^3$ resolution (referencing an `846`-pair sensitivity checkpoint). Large binary `payload.zip` archives (32 MB HF / 622 MB GPU) and compiled Mach-O binaries are excluded from Git; checksums are stored in each job's `payload.sha256`.
* **Odd primes** (see [`docs/Homotopy_Work_START_HERE.md`](docs/Homotopy_Work_START_HERE.md) and [`docs/PI200_Codex_Handoff.md`](docs/PI200_Codex_Handoff.md)):
  * **Prime 3:** conditional $c \in \{5, 6\}$.
  * **Prime 5:** conditional $(\mathbb{Z}/5)^2$ ($d = 2$).
  * **Primes $\ge 7$:** historical vanishing arguments under stated hypotheses.

## Repository Layout

* [`outputs/`](outputs/) — Latest consolidated work log ([`Pi200-work-log.md`](outputs/Pi200-work-log.md)), allowed/excluded `(a, b)` pair CSVs, rank tables, replay logs, SHA-256 checksums, and compact Dec 15 replay archives (`Pi200-plane16.zip`, `Pi200-rankcuts.zip`, `Pi200-b-replay.zip`, `Pi200-seven-replay.zip`).
* [`handoff/`](handoff/) — Compact handoff guides ([`START-HERE.md`](handoff/START-HERE.md), [`THEORY-LEADS.md`](handoff/THEORY-LEADS.md), [`Handoff-index/FILE-MAP.md`](handoff/Handoff-index/FILE-MAP.md), [`Handoff-index/REPLAY.md`](handoff/Handoff-index/REPLAY.md)).
* [`lower_20261217/`](lower_20261217/) — Dec 17 2-primary lower-bound and Bockstein audit ([`LOWER_AUDIT.md`](lower_20261217/LOWER_AUDIT.md), [`verify_lower.py`](lower_20261217/verify_lower.py), [`witnesses.json`](lower_20261217/witnesses.json), [`conditional_I_bounds.csv`](lower_20261217/conditional_I_bounds.csv)).
* [`lower_20261215/`](lower_20261215/) — Dec 15 lower-bound constructions (`a >= 3`, split factors; [`LIFTS.md`](lower_20261215/LIFTS.md), [`LOWER.md`](lower_20261215/LOWER.md), [`verify.py`](lower_20261215/verify.py)), plus `bockstein/` (`prod_W.cpp`, `prod_moore.cpp`, detection logs) and `geometry/` (`allres.cpp`, `order61.cpp`, `cert3/`, replay logs and JSON outputs).
* [`batch_20261215/`](batch_20261215/) — Dec 15 upper-bound proofs, matrix checks, and replay scripts (including [`transfer/plane16.md`](batch_20261215/transfer/plane16.md), [`transfer/rankcuts.md`](batch_20261215/transfer/rankcuts.md), [`transfer/longer.md`](batch_20261215/transfer/longer.md), [`transfer/jumps.md`](batch_20261215/transfer/jumps.md), [`transfer/seven.md`](batch_20261215/transfer/seven.md), [`PROOF.md`](batch_20261215/PROOF.md)).
* [`bockstein_20261214/`](bockstein_20261214/) — Dec 14 Bockstein spectral sequence calculations and joint bounds ([`joint_bound.md`](bockstein_20261214/joint_bound.md), [`bounds.py`](bockstein_20261214/bounds.py)).
* [`jobs/`](jobs/) — Remote compute packages for the joint $J, N$ comparison on Hugging Face Jobs:
  * [`pi200-hf/`](jobs/pi200-hf/) — CPU (`cpu-upgrade`, layers `10..20`) launcher scripts, `job.json`, `payload.sha256`, and extracted source (`src/joint.cpp`, `src/driver.py`, `src/run.py`, `src/manifest.json`).
  * [`pi200-gpu/`](jobs/pi200-gpu/) — L4 GPU (layers `10..34`) launcher scripts, `README.md`, and `payload.sha256`.
* [`work/`](work/) — Core resolution/chart/Adams inputs and intermediate data referenced by the replay scripts.
* [`docs/`](docs/) — Latest overall handoffs, master audit through §226 ([`PI200_Master_Audit_through_sec226.md`](docs/PI200_Master_Audit_through_sec226.md)), odd-primary research ([`pi200_S3_odd_primary_complete_research.md`](docs/pi200_S3_odd_primary_complete_research.md), [`pi200_c6.md`](docs/pi200_c6.md)), Adams windows PDF, research notebook ([`pi200_S3_research.ipynb`](docs/pi200_S3_research.ipynb)), and multi-agent research architecture ([`RESEARCH_SYSTEM_NEON_DEEPSEEK.md`](docs/RESEARCH_SYSTEM_NEON_DEEPSEEK.md)).
* [`certificates/`](certificates/) — Section 207, 223, 225 certificates and `pi200_bruteforce.zip`.

---

## Verification & Replay

Start with [`handoff/START-HERE.md`](handoff/START-HERE.md), [`batch_20261215/transfer/plane16.md`](batch_20261215/transfer/plane16.md), [`lower_20261217/LOWER_AUDIT.md`](lower_20261217/LOWER_AUDIT.md), and [`outputs/Pi200-work-log.md`](outputs/Pi200-work-log.md).

From the repository root, use Python 3.11 or newer with assertions enabled:

    python3 -B batch_20261215/transfer/plane16.py
    python3 -B batch_20261215/transfer/plane16check.py
    python3 -B lower_20261217/verify_lower.py

The first checks exact integer combinations of the `plane16` rank inequalities. The second recomputes the common third matrices from the included chart and comparison inputs. The third checks the Dec 17 lower-bound audit, `G + I >= 12` dual certificate, and integer witnesses. None of these commands require a network connection or an external solver.
The proofs use the project's assumptions on the tower and the earlier
certified input rows. This archive does not regenerate those older inputs
from the original resolution. Some historical links in the notes point
to additional material in the full workspace.

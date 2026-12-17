# $\pi_{200}(S^3)$ Research Archive

Consolidated newest computations, proofs, replay bundles, odd-primary audits, and certificates for the unstable integral homotopy group $\pi_{200}(S^3)$.

## Latest State (as of 15 December 2026)

* **2-primary ($X = \pi_{200}(S^3)_{(2)} \cong C_2^a \oplus C_4^b$, $L = a+2b$, $G = a+b$):**
  Under the project's stated comparison, convergence, exponent, and chart hypotheses (see [`outputs/Pi200-work-log.md`](outputs/Pi200-work-log.md)):
  * `3 <= a <= 61`, `0 <= b <= 25`, `3 <= G <= 61`, `3 <= L <= 64`, `3 <= a + 3b <= 87`, `3b - a <= 68` (`948` allowed integer pairs in [`outputs/Pi200-plane16-allowed.csv`](outputs/Pi200-plane16-allowed.csv)).
* **Odd primes** (see [`docs/Homotopy_Work_START_HERE.md`](docs/Homotopy_Work_START_HERE.md) and [`docs/PI200_Codex_Handoff.md`](docs/PI200_Codex_Handoff.md)):
  * **Prime 3:** conditional $c \in \{5, 6\}$.
  * **Prime 5:** conditional $(\mathbb{Z}/5)^2$ ($d = 2$).
  * **Primes $\ge 7$:** historical vanishing arguments under stated hypotheses.

## Repository Layout

* [`outputs/`](outputs/) — Latest consolidated work log ([`Pi200-work-log.md`](outputs/Pi200-work-log.md)), allowed/excluded `(a, b)` pair CSVs, rank tables, replay logs, SHA-256 checksums, and compact Dec 15 replay archives (`Pi200-plane16.zip`, `Pi200-rankcuts.zip`, `Pi200-b-replay.zip`, `Pi200-seven-replay.zip`).
* [`batch_20261215/`](batch_20261215/) — Dec 15 upper-bound proofs, matrix checks, and replay scripts (including [`transfer/plane16.md`](batch_20261215/transfer/plane16.md), [`transfer/rankcuts.md`](batch_20261215/transfer/rankcuts.md), [`transfer/longer.md`](batch_20261215/transfer/longer.md), [`transfer/jumps.md`](batch_20261215/transfer/jumps.md), [`transfer/seven.md`](batch_20261215/transfer/seven.md), [`PROOF.md`](batch_20261215/PROOF.md)).
* [`lower_20261215/`](lower_20261215/) — Dec 15 lower-bound constructions (`a >= 3`, split factors; [`LIFTS.md`](lower_20261215/LIFTS.md), [`LOWER.md`](lower_20261215/LOWER.md), [`verify.py`](lower_20261215/verify.py)).
* [`bockstein_20261214/`](bockstein_20261214/) — Dec 14 Bockstein spectral sequence calculations and joint bounds ([`joint_bound.md`](bockstein_20261214/joint_bound.md), [`bounds.py`](bockstein_20261214/bounds.py)).
* [`work/`](work/) — Core resolution/chart/Adams inputs and intermediate data referenced by the replay scripts.
* [`docs/`](docs/) — Latest overall handoffs, master audit through §226 ([`PI200_Master_Audit_through_sec226.md`](docs/PI200_Master_Audit_through_sec226.md)), odd-primary research ([`pi200_S3_odd_primary_complete_research.md`](docs/pi200_S3_odd_primary_complete_research.md), [`pi200_c6.md`](docs/pi200_c6.md)), Adams windows PDF, and research notebook ([`pi200_S3_research.ipynb`](docs/pi200_S3_research.ipynb)).
* [`certificates/`](certificates/) — Section 207, 223, 225 certificates and `pi200_bruteforce.zip`.

---

## Filtration 16 and the rank of doubles

Start with `batch_20261215/transfer/plane16.md` and `outputs/Pi200-work-log.md`.
The four plane16 CSVs separate the global conclusions from the conditional
projection on a hypothetical budget for later Moore boundaries.

From this extracted directory use Python 3.11 or newer with assertions enabled.

    python3 -B batch_20261215/transfer/plane16.py
    python3 -B batch_20261215/transfer/plane16check.py

The first checks exact integer combinations of the rank inequalities. The
second recomputes the common third matrices from the included chart and
comparison inputs. Neither command needs a network connection or a solver.
The proofs use the project's assumptions on the tower and the earlier
certified input rows. This archive does not regenerate those older inputs
from the original resolution. Some historical links in the notes point
to additional material in the full workspace.

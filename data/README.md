# `data/` — Computed Data & Verification

All live numerical outputs, certificates, minimal resolution slices, and offline replay scripts needed to reproduce the current state of $\pi_{200}(S^3)$.

## Current results (26 December 2026 UTC)

| File | Description |
|---|---|
| `allowed.csv` | Current **463** candidate $(a,b)$ pairs (`a,b,a+b,a+2b,a+3b`) |
| `excluded.csv` | **291** pairs removed from the December 23 list, six by [filtration 17](../math/13-prime2-filtration17.md), 74 by [the comparison](../math/15-prime2-comparison/), four by [filtration 20](../math/17-prime2-filtration20.md), 38 by [degree 177](../math/20-prime2-degree177/), four by [the incoming line](../math/21-prime2-line20.md), 17 by [compression](../math/23-prime2-compression/), two by the [jump to 15](../math/24-prime2-jump15/), 23 by the [fourth differential into 24](../math/25-prime2-filtration24/), three by the [jump to 21](../math/26-prime2-jump21/), 32 by the [obstructions through five grades](../math/27-prime2-fifth/), 21 by the [second loss at 20](../math/28-prime2-mask9/), 21 by the [fifth differential into 25](../math/29-prime2-filtration25/), eight by separating [four incoming images](../math/30-prime2-four-images.md) and 38 by the [degree-73 comparison](../math/31-prime2-degree73/) |
| `duals.json` | Four exact dual certificates for $a+b\le44$, $a+2b\le46$, $a+3b\le64$ and $3b-a\le44$ |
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
| `bounds_current.py` | Checks the new row combinations and the two current CSV files against the December 23 list |
| `sensitivity.csv` | One-at-a-time threshold payoff matrix (computed against the 787 baseline) |

The model counts $a-1$ because one high order-two summand has already split off. The four nonnegative row combinations bound $(a-1)+b$, $(a-1)+2b$, $(a-1)+3b$ and $3b-(a-1)$ by $43,45,63,45$ respectively. Restoring the summand gives the four bounds above. The last two imply $6b\le108$, so $b\le18$. At $b=18$ only $a=10$ remains.

Run `python3 -B data/bounds_current.py` to check the new arithmetic in standard Python. Use `--generate` with SciPy to find weights and write the two CSV files and `duals.json` after the integer check passes.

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

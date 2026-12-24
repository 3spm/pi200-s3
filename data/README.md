# `data/` — Computed Data & Verification

All live numerical outputs, certificates, minimal resolution slices, and offline replay scripts needed to reproduce the current state of $\pi_{200}(S^3)$.

## Current results (23 December 2026)

| File | Description |
|---|---|
| `allowed.csv` | Current **754** candidate $(a,b)$ pairs (`a,b,a+b,a+2b,a+3b`) |
| `excluded.csv` | **33** pairs removed by the Dec 23 filtration-37 proof ($787 \to 754$) |
| `duals.json` | 7 exact nonnegative integer dual certificates proving the 754-pair bounds |
| `sensitivity.csv` | One-at-a-time threshold payoff matrix (computed against the 787 baseline) |

## Subdirectories

- **`replay_dec23/`** — Self-contained replay script (`replay.py`) and `SHA256SUMS-20261223`.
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

## Replay commands (run from repository root)

```bash
python3 -B data/replay_dec23/replay.py    # Exact check of chart, eta product, 7 duals, and 787 -> 754 CSVs
python3 -B data/baseline_787/bounds.py   # Exact check of all 161 Dec 20 integer certificates
```

> Historical archives, raw intermediate runs, and older snapshots (Dec 1–17) are preserved in git tag `archive/pre-simplify`.

# `math/` — Active Proofs & Structural Notes

Reading order for the mathematics behind the one-page summary in [`../README.md`](../README.md):

1. **[`01-prime2-dec23-f37.md`](01-prime2-dec23-f37.md)** — Latest cutting proof (Dec 23): filtration-37 class survives and gives a split order-2 factor ($a_{37} \ge 1$, $a \ge 4$), reducing **787 → 754** candidate pairs. Includes the scope correction on the optional sphere $d_3$.
2. **[`02-prime2-dec20-summary.md`](02-prime2-dec20-summary.md)** — Overview of how the Dec 20 reductions took the two-primary region from **948 → 787** pairs, plus the adjacent-degree inequality $a \ge 3 + b_{199} + b_{201}$ and explicit hypotheses.
   - Supporting individual proof notes (pure markdown) live in [`prime2-dec20/`](prime2-dec20/).
3. **[`03-structural-adams/`](03-structural-adams/)** — Dec 21 structural Adams comparison:
   - `01-theorem.md` — Stable Adams differential lengths vs. elementary divisors
   - `02-audit.md` — Audit of hypotheses
   - `03-application.md` — Why the unstable rank-3 $d_3$ into filtration 26 does *not* imply $b \ge 3$, and **Theorem 3** (exact finite-stage correction reducing the problem to $Q_{41}$ and outgoing tail loss $c_{41}$)
   - `Adams-comparison.pdf` — Two-page visual summary
   - `evidence/` — Supporting evidence notes (`cut37.md`, `filtration.md`, `independence.md`, `seed.md`, `tail-d4.md`)
4. **[`04-general-lemmas.md`](04-general-lemmas.md)** — General lemmas and audits (Dec 21): James's exponent-4 theorem (unconditional), filtration-raising lemmas, **Theorem W** (filtered adjacent matching), exact shadow/integrality audit of the 787 region, Leibniz closure, primary no-go results for $p_{2330}$ and $p_{2378}$ inside stem ≤ 204, and the short-doubling audit.
5. **[`05-prime3-c5-proof.md`](05-prime3-c5-proof.md)** — Conditional proof (Dec 19) that $\pi_{200}(S^3)_{(3)} \cong (\mathbb{Z}/3)^5$ via a finite Adams lift of a stem-186 sphere class.
6. **[`06-prime5-and-odd-primary.md`](06-prime5-and-odd-primary.md)** — Concise summary of the prime-5 proof $\pi_{200}(S^3)_{(5)} \cong (\mathbb{Z}/5)^2$ and reference to the archived full odd-primary dossier.

> Superseded drafts, older snapshots, and the full 3,129-line historical odd-primary dossier (`docs/pi200_S3_odd_primary_complete_research.md`) remain available in git tag `archive/pre-simplify`.

# Audit of 2-Primary Lower Bounds and Bockstein Couplings

17 December 2026. Under the project's stated tower, convergence, exponent-four, comparison, and chart hypotheses (`README.md`, `lower_20261215/LOWER.md`, `lower_20261215/LIFTS.md`, `batch_20261215/transfer/plane16.md`, `bockstein_20261214/joint_bound.md`), we investigate whether additional permanent cycles, EHP/Adams differentials, exponent/order-4 lifts, or Bockstein couplings tighten the 2-primary lower bounds

\[
a \ge 3,\qquad b \ge 0,\qquad G = a + b \ge 3,\qquad L = a + 2b \ge 3,\qquad a + 3b \ge 3
\]

or eliminate any small `(a, b)` pairs from the `948` pairs in `outputs/Pi200-plane16-allowed.csv` without hidden or unproven hypotheses.

## Conclusion

1. **Unconditional lower bounds remain sharp (`a >= 3`, `b >= 0`, `G >= 3`, `L >= 3`).** No pair in `outputs/Pi200-plane16-allowed.csv` is eliminated unconditionally without unproven survival or vanishing assumptions.
2. **Exact integer witnesses for small `(a, b)` pairs.** Augmenting the `plane16.py` linear system (`336` inequalities) with the width-32 `R_{201,12} = (3, 0)` constraints of `bockstein_20261214/theory_agent/wide_rank.md` (`d12 <= I12`, `d12 + r12 <= 1`, `I12 + r12 >= 1`, `v15 + v16 + v17 <= 1 + I12 - d12 - r12`) leaves the convex-hull minima at `(a, b, G, L) = (3, 0, 3, 3)` and admits explicit nonnegative integer witnesses for `(3, 0), (3, 1), (3, 2), (3, 3), (4, 0), (4, 1), (5, 0)` satisfying all `340` inequalities (`witnesses.json`).
3. **New conditional Bockstein/rank coupling `G + I >= 12` (`a + b + \sum_{s=12}^{17} I_s \ge 12`).** Summing 8 certified inequalities from `batch_20261215/transfer/plane16.py` yields an exact integer dual proof of `a + b + I >= 12`, sharpening `plane16.md`'s `a + I >= 11` by one unit in `G = a + b`. In particular, bounding uncertified outgoing differentials from `U(201, 12..17)` by `I <= 8` forces `G >= 4` (excluding `(3, 0)`), and `I <= 7` forces `a >= 4, G >= 5` (`conditional_I_bounds.csv`).
4. **Structural EHP refinement on `B'L`.** In `bockstein_20261214/certificates/wide_affine.json.gz`, `R_{200,13}(1) = 13` is constant across the affine family, while `U(200, s) = 0` for `s <= 10` and the single outgoing `d_2(U(200, 11))` entry in `wide_affine.json.gz` has constant bit `16` equal to `1` (`d11[0][4] == 1`, whereas `13 & 16 == 0`). Since `B'L` (`LIFTS.md`) has exact symbol `1` in `U(200, 13)`, `R(B'L) \in F^{13}\pi_{199}(S^3)_{(2)}[2] \setminus F^{14}` is nonzero of symbol `13`, so `H_2(B'L) \ne 0` in `K = H_2(X)` (with `m(H_2(B'L)) = 0` since `2(B'L) = 0`). Moreover, `z \in F^{93} X` implies `R(z) \in F^{93}\pi_{199}(S^3)_{(2)}` (or `E^2 z = 0`, `R(z) \ne R(B'L)`), so `H_2(B'L) \ne H_2(z)` in `K`, proving `K_0 = \ker(j_* s|_K) \ne 0` (at least one of `H_2(B'L)` or `H_2(B'L) + H_2(z)` is a nonzero element of `K_0` in `\ker m`).

## Summary of Investigated Routes

### 1. Additional permanent cycles (`U(61, *)`, `U(131, *)`, `R_{201,12}`)
* **Higher filtrations in `U(61, *)`**: In `work/run`, `U(61, s)` vanishes under `Sq^8` (`\sigma`) for `s = 9, 10, 12, 13, 14, 16, 17`, blocking any direct analogue of `LOWER.md`/`LIFTS.md` via `x\sigma \in U(68, *)`.
* **Additional inputs in `U(131, *)`**: Testing all basis elements of `U(131, 10..12)` against `(y, -\gamma)` in `W = S^{131} \cup_\nu e^{135} \cup_\eta e^{133}` via `prod_W.cpp` gives only `[131, 10, 1, 69, 3, 0, 0]` (`B'L`); `U(131, 10)[2]`, `U(131, 11)`, and `U(131, 12)` all yield `0` in `U(200, *)`. Testing all `U(131, 9..18)` against `S^0` in stem `69` (`j <= 11`, covering `p'` at `(69, 4)`) via `prod_low.cpp` yields zero products in `U(200, *)`.
* **Width-32 `R_{201,12} = (3, 0)` (`wide_rank.md`)**: Even if `I_{12} = 0`, `R_{201,12}(1) = 3` in `U(200, 12)` coincides with the symbol `3` of `BL` (`LOWER.md`), giving no fourth independent `C_2` summand.

### 2. Order-4 lifts (`b >= 1`) and EHP
* **Early double vanishing (`2X \subset F^{14} X`)**: Since `U(200, s) = 0` for `s <= 10`, `d_2 U(200, 11) = \langle 16 \rangle \ne 0`, `h_0 = 0` on `U(200, 12)` and `U(200, 13)`, and `2F^s X \subseteq F^{s+2} X` (`bshort.md`), we have `2X \subset F^{14} X`. Consequently `U(199, 12)[1] \cdot \eta = U(200, 13)[32]` cannot represent a double `2x`.
* **K-theory / James–Hopf detector (`seed.md`)**: Since `2H_2 = 0` on `X`, the image of `j_* s H_2: X \to \pi_{195} J = \mathbb{Z}/8` has rank at most `1`, already exhausted by the high-filtration split class `z`.
* **Bockstein / order-4 criterion (`work/lower_orderfour/criterion.md`)**: Establishing `b >= 1` via `b = \dim(m(T) \cap U)` requires constructing an actual map in `T = \pi_{200}(S^5)[2]` whose `\eta`-product is a double suspension nonzero mod `2`; no such map is proved permanent by the Adams chart alone.

### 3. Exact Dual Certificate for `G + I >= 12`
In `batch_20261215/transfer/plane16.py` (`jumps.py` + `longer.py`), summing the eight certified inequalities with unit multipliers
* `grade 15 reverse`: `-(starts(15) + ends(15) + a15 + z15 + i15) <= -8`
* `grade 16 reverse`: `-(starts(16) + ends(16) + a16 + z16 + i16) <= -3`
* `split 12`: `-a12 <= -1`
* `split 14`: `-(a14 + I14) <= -2`
* `split 17`: `-(a17 + I17 + v17) <= -1`
* `order two 15`: `starts(15) + z15 - I15 <= 6`
* `order two 16`: `starts(16) + z16 - I16 <= 1`
* `protect with v`: `i15 + i16 + v17 - a13 - I12 - I13 - sum(ends(17)) <= -3`

cancels `starts(15), starts(16), z15, z16, i15, i16, v17` identically and gives

\[
\sum_{s=12}^{17} a_s + (m_{13,15} + m_{13,16} + m_{13,17} + m_{14,17} + m_{15,17}) + \sum_{s=12}^{17} I_s \;\ge\; 11.
\]

Adding the separate high-filtration split summand (`+1` to `a`, hence `+1` to `G = a + b`) yields `G + I >= 12` alongside `a + I >= 11`.

## Verification

Run from the repository root:

```sh
python3 -B lower_20261217/verify_lower.py
```

This checks both integer dual certificates, all seven small-`(a, b)` integer witnesses against the `340` `plane16 + wide_rank` inequalities, the `U(61)` / `U(199)` / `U(200)` operations, the `R(B'L)` calculation in `wide_affine.json.gz`, the `prod_W` and `prod_low` product exclusions, and writes `conditional_I_bounds.csv` and `witnesses.json`.

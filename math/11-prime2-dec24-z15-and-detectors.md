# Stem-199 `pν` hits, `Z15` $d_5$-gate naturality, and aligned detector sweep

**Verified candidate count remains 754.** No unconditional exclusion below 754 was established in this pass, so `data/allowed.csv` is unchanged. Every positive check below was verified directly against `data/resolutions/` (`cmp44w14.txt`, `q198.ids`, `lin45.ids`, `PI200_section217_certificate.zip`) and `data/certificates/Pi200-overnight-checks.zip` (`chart.json`) together with the local `analysis_20261221/` resolution slices (`c210_op12.res`, `full21.res`).

---

## 1. Exact stem-199 `pν` permanent hits (`S0.js`, `l = 9000`)

Running the exact `cmp44w14.txt` + `q198.ids` + `lin45.ids` pinch $p\nu : U(n, s) \to S(n-5, s-1)$ across $n \in \{198, 199, 200, 201\}$ finds two zero-uncertainty hits on `l = 9000` permanent bullets in stem 199 (identical across `central/S0.js` and `central/oldS0.js`):

| Source | Target in `S0.js` | `cmp44w14` uncertainty | $U$ differentials | Incoming $d_2, d_3, d_4$ from $U(200, \cdot)$ |
|---|---|---:|---|---|
| $U(199,27)[1]$ | `#13315` $(194,26)$ mask `1` | `0` | $d_2 = d_3 = 0$, $d_4(1) = p_{84567}\cdot 48 \equiv 0 \pmod{B_3(198,31)}$ | None (only `[16]` hit by $d_3, d_4$) |
| $U(199,28)[2,4]$ | `#13458` $(194,27)$ mask `4` | `0` | $d_2 = d_3 = 0$, $d_4(2/4) \subseteq \langle 1,4,8 \rangle \subseteq B_4(198,32)$ | None (only `[1,8]` hit by $d_3, d_4$) |

Why this does **not** yet cut `data/allowed.csv`:
- Neither bullet has outgoing $h_0$ / $h_1$ / $h_2$ hitting an `l = 9000` bullet (`#13315` has only $g$-product to `#18495` at $l=2$; `#13458` has only products to `#17193` at $l=3$ and `#18695` at $l=2$).
- Since $p\nu$ kills $2\pi_{199}(S^3)$, these detect involutions (if $d_r = 0$ for $r \ge 5$) rather than $b_{199} \ge 1$, and do not constrain $d_2..d_4$ out of $U(200, 22..26)$.

---

## 2. `Z15` $d_5$-gate forced by $h_3$-naturality

In [`08-prime2-z15-gates.md`](08-prime2-z15-gates.md), ruling out $d_5(Z_{15}) \to X_{20}[4]$ via $J$ requires $U(201,21)[2]$ to survive $d_4$ from $U(202,17)$.

In `Pi200-overnight-checks/chart.json` and `full21.res`:
- $h_3\cdot U(195,16)[2] = U(202,17)[3]$ (`1 + 2`, with $d_4(2) = 0$ on $U(202,17)$).
- $d_4(U(195,16)[2]) = U(194,20)[5]$ (`1 + 4`, exact constant `{'0': 5}`).
- $h_3\cdot U(194,20)[5] = U(201,21)[2]$ (`h3(1) = 2`, `h3(4) = 0`).

Since $h_3$ ($\sigma$) is a permanent cycle, $h_3$-naturality confirms $d_4(U(202,17)[1]) = U(201,21)[2]$ unconditionally. By $d_4 \circ d_4 = 0$, $U(203,13)$ cannot kill $U(202,17)[1]$. Consequently $U(201,21)[2]$ is a $d_4$-boundary, and $J$ cannot block $d_5(Z_{15}) \to X_{20}[4]$.

*(Separate audit note on $p_{2409}$:)* In both `prior.json` and `chart.json` inside `Pi200-overnight-checks.zip`, the `Z15` coefficient at $U(201,15)[2] \to U(200,18)[8]$ is labeled `'6'`, which also labels $U(157,11)[4] \to U(156,14)[6]$ and $U(164,12)[2] \to U(163,15)[2]$ (with exact `h0/h1/h2/h3` alignment in `c210_op12.res`). However, in the unreduced `d3_joint_solution.json` / `plane16check.py` / `d3sq_cache.json` system (which omits $(157,11)$), `p6 = ['U', 157, 11, 2, 2]` and `p2409 = ['U', 201, 15, 0, 4]` remain distinct, and `h4` carries `d2(h4) = h0 h3^2` (though $h_0$ vanishes on the $h_3^2$-targets $(171,13)$ and $(186,14)$, $h_4$ maps $U(156,14)[6] \mapsto 0$). We do **not** treat $p_{2409} = p_6$ as proved from `d3_joint_solution.json` alone.

---

## 3. Exact aligned finite-detector sweep (bug fixes & negative results)

Two bugs were caught and fixed while testing `z4_res210/scan210.py` against `chart.json`:
1. **Basis mismatch on $U(200,14)$:** `c210_op12.res` matches `chart.json` bit-for-bit on `h0, h1, h2` across all target bidegrees (`(200,12)`, `(200,14)`, `(200,16)`, `(200,17)`, `(201,12)`, `(201,15)`, `(201,16)`, `(199,15)`, `(198,14)`, `(157,11)`, `(156,14)`, `(164,12)`, `(163,15)`). In these coordinates, the `d3 = p2099·6` cosets of `U(200,14)` are `{2, 5, 65, 70} + span{8, 16, 32}`, not `[1, 2, 32]`. That removes the earlier spurious `RP_3^8` / `DRP_3^8` hits on `p2315`.
2. **Milnor coproduct vs product in `smash()`:** `scan210.py` used `alg.mulvec` (Milnor product) instead of the Milnor Cartan coproduct (digitwise exponent sum $R_1 + R_2$). Fixing this gave `Sq^4` (not `Sq(1,1)`) on $C_\eta \wedge C_\eta$, passing left $\mathcal{A}$-module axioms and removing all 15 spurious `p6@164,12` smash hits (`delta zero`).

With exact alignment and verified module axioms across all 15 target columns (`p6@157,11`, `p6@164,12`, `p1123@184,15`, `p455@169,18`, `p2099@200,14`, `p2099@201,16`, `p2330@200,16`, `p2330@201,16`, `p2487@202,12`, `p2332@200,17`, `p2226+2229@200,17`, `p2294/2295/2184/2301@200,12`):
- **1,478 verified single complexes** ($\mathbb{RP}_a^b$, $\mathbb{CP}_a^b$, duals, 2-cell atoms, verified smash products): **0 hits**.
- **138 interior split-cell pairs** $(\mathbb{RP}_a^b, c)$ with zero incoming Steenrod ops: **0 hits**.
- **`joint24`-style wedges** $E \vee \mathbb{RP}_1^b$ ($E \in \{M_2, C_\eta, C_\nu, C_\sigma\}$, $b \le 12$, $c \in \{2, 6\}$): **10 hits**, all reproducing $C_\eta \vee \mathbb{RP}_1^{8..12}$ at $c=2, n_0=198$ from [`joint24.md`](prime2-dec20/joint24.md) ($p_{2099} + p_{2315}$).
- **$S^0$-glued wedges** $E \vee P$ ($4 \times 462 \times 9$ pairs): **0 hits**.

*(Also recorded for `HP^{23}/HP^{11}` `w = 22` in [`10-prime2-dec24-b1-campaign.md`](10-prime2-dec24-b1-campaign.md): the two remaining free variables in `d2(197,11,4)` map to `u: (153,2,153) -> (192,2,193)` on rows `2,3,19` and `v: (152,8,153) -> (191,8,193)` on row `4`. The `w=22` solve itself took ~61 minutes to write `hp12.json` (753 MB).)*

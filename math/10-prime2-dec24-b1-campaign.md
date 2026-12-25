# Progress on $b \ge 1$ (`HP^{23}/HP^{11}`, `CP^{47}/CP^{23}`, `RP^{31}`, `shift170`, `U(200,12)`)

**Verified candidate count remains 754.** No unconditional proof of $b \ge 1$ (754 → 700, −54 pairs) was completed in this campaign, so `data/allowed.csv` is unchanged. Every result below was verified directly against the repo and `analysis_20261221/res210` (`dg1..dg18.bin` matches `work/wide/dg1..dg18.bin` with 0 generator diffs).

---

## 1. Exact `Ext` tower and `HP^{23}/HP^{11}` `w = 22` reduction (`CP47/CP23` route)

In cohomotopy $[X, S^3]_*$, the exact chain map runs

$$
\mathrm{HP}^{23}/\mathrm{HP}^{11} \longrightarrow \mathrm{CP}^{47}/\mathrm{CP}^{23} \longrightarrow \mathrm{RP}^{95}/\mathrm{RP}^{47},
$$

with $\mathrm{CP}^{47}/\mathrm{CP}^{32} \to \mathrm{CP}^{47}/\mathrm{CP}^{23}$ collapsing cells $153..169$. All maps verify with `bad_im = 0, bad_cyc = 0` and preserve the order-four apex detector (`apex = 2`).

| Complex (shifted top $S$) | Cells | $\dim \mathrm{Ext}(S, 11)$ | $\dim \mathrm{Ext}(S-1, 13)$ | $\dim \mathrm{Ext}(S-1, 14)$ | Incoming $d_2, d_3$ |
|---|---:|---:|---:|---:|---|
| $\mathrm{HP}^{23}/\mathrm{HP}^{11}$ ($197$) | 12 | **5** | **22** | **24** | $s=7,8,9$ all $0$ |
| $\mathrm{CP}^{47}/\mathrm{CP}^{32}$ ($199$) | 15 | 4 | 34 | 28 | $(200,8)=(200,9)=0$ |
| $\mathrm{CP}^{47}/\mathrm{CP}^{23}$ ($199$) | 24 | 12 | 34 | 42 | $(200,8)=(200,9)=0$ |
| $\mathrm{RP}^{95}/\mathrm{RP}^{47}$ ($200$) | 48 | 27 | — | — | — |

Key verified facts on $\mathrm{HP}^{23}/\mathrm{HP}^{11}$ (the tightest actual complex):

- **Exact map into $\mathrm{CP}^{47}/\mathrm{CP}^{23}$:** `s=11` sends the detector $H[0] = (153,2+4)$ (`apex = 2`) straight to $C[0] = (199,11,11)$, the exact `CP24` $d_2$-cycle. Map ranks are `17/22` at `s=13` and `19/24` at `s=14`.
- **Secondary $d_2$ at $w = 18$ (`44,612` pivots, `12` affine) and $w = 22, s_{\max}=16$ (`941,410` pivots, `369` affine):**
  - $d_2(197,11,4)$ has `0/22` forced rows and only **4/22** potentially nonzero rows, controlled by **2** variables:
    - $u = ((196,13,2),(197,11,4))$ on rows `2, 3, 19` = $(192,2,193), (192,8,193), (160,16,161)$,
    - $v = ((195,13,2),(196,11,7))$ on row `4` = $(192,16,193)$.
  - **Naturality check:** under $f^* : \mathrm{Ext}(\mathrm{HP}_{12}^{23})(196,13) \to \mathrm{Ext}(\mathrm{CP}_{24}^{47})(198,13)$, $u \mapsto C[7,13] \oplus C[13] \oplus C[7] = 0$ and $v \mapsto 0$ — so $d_2(\mathrm{HP}_{12}^{23})$ lands entirely in $\ker f^*$, matching $d_2(\mathrm{CP}_{24}^{47}) = 0$.
  - $d_2(u) = d_2(v) = d_2(u+v) = 0$ in $(195,15)$.
- **Airtight parameter-independent $E_3$ bound:**
  - $d_2^{\mathrm{in}}: (197,12)[20] \to (196,14)[24]$ has unconditional $\mathrm{rank} \ge 1$ (`3` forced-1 entries on col `15 = (157,1,157)`).
  - $d_2^{\mathrm{out}}: (196,14)[24] \to (195,16)[33]$ has unconditional $\mathrm{rank} \ge 1$ (`2` forced-1 entries hitting `(151,4,153)`; $d_2^2 = 0$ cancels $1+1=0$ on `(157,1,157)`).
  - Hence **$\dim E_3(\mathrm{HP}^{23}/\mathrm{HP}^{11})(196,14) \le 22$ unconditionally** (`20` at `params = 0`), with zero incoming $d_3$.
- Also at $w = 18, s_{\max}=15$, $\mathrm{CP}^{47}/\mathrm{CP}^{32}$ (`85,700` pivots, `11` affine) has `0/34` forced rows in $d_2(199,11,3) = (171,1,171)$ (`20/34` potentially nonzero).

---

## 2. `RP31` last bit `c = (192,16,24)` (verified no-go under $d_2^2 = 0$)

- Adding `data/cp12-over-cp9-width32.json` via `data/cp12-over-cp9-comparison.json` to `data/replay-rp31-middle-screen.py` increases linear rows `1671 → 1811` and rank `820 → 825` (`+5`), leaving `c = ('r31', ((199,13,19),(200,11,8)))` isolated.
- Sphere $d_2(192,13) \to (191,15)$ is identically `0`.
- Global $d_2^2 = 0$ on $f_{11} \to f_{13} \to f_{15}$ yields **0 forced constants** in $d_2(192,16,24)$ across:
  - $\mathrm{CP}_{12}^{15}$ (`low=183, smin=5, eq=22827`): all 14 target coordinates vanish.
  - $\mathrm{RP}_{17}^{25}$ (`low=183, smin=5, eq=20343`): all 36 target coordinates vanish.
  - $\mathrm{RP}_{24}^{31}$ (`low=175, smin=5, eq=83595`): only 3 unpinned single-var entries remain (`(197,64,30), (195,1,28), (195,2,28)`), all 0 in $\mathrm{CP}_{12}^{15}$.

---

## 3. `shift170` (`q188, q207`) and `U(200,12)` / `m12.14`

- **`shift170` cannot prove $b \ge 1$:** `data/projective-Z12-conditional-duals.json` excludes 19 pairs (`I12 ≥ 1`, `754 → 735`) with $\min(b) = 2$ — it does **not** touch the $b = 0$ column. It maps to $Z_{12}[2] = U(201,12)[2]$, not $X_{12}[2] = U(200,12)[2]$.
- All 41 operators in `C.ops`, $h_4$, boundary $h_3$, James–Hopf $R$, and $d_3$ coupling leave `q188` and `q207` unconstrained (`d_2(1) = q_{207}[2] + (1+q_{188})[4]`).
- **Direct $U(200,12)$ status:** $d_2(X_{12}[2]) = 0$ and $d_2(M(201,12)[\mathrm{top}\ X_{12}[2]]) = 1\cdot 68$ in $X_{14}$ are exact (0 free parameters). Proving $b \ge 1$ directly reduces to proving $z_{12} = 0$, starting with $d_3(X_{12}[2]) = p_{2182}\cdot 4 + p_{2184}\cdot 8 + p_{2294}\cdot 361 + p_{2295}\cdot 2 + p_{2301}\cdot 128$ (plus $d_4..d_9$).
- **Side note (`Z15`):** in `plane16check` + `d3square2`, $h_4 C_0(U(199,16)[2]) = U(202,17)[8]$ and $h_4 C_0(U(198,20)) = 0$, proving $d_4(U(202,17)[8]) = 0$ by $\nu$-naturality (leaving only `[1], [2], [4]` for the `Z15` $d_5$ gate in [`08-prime2-z15-gates.md`](08-prime2-z15-gates.md)).

## Next best shots at $b \ge 1$

1. Push $\mathrm{HP}^{23}/\mathrm{HP}^{11}$ past $w = 22$ ($w = 24..28$) or anchor $(u, v)$ directly via $d_2(\mathrm{CP}_{24}^{47}) = 0$ / $d_3$ naturality against $U(153,11)[6] \to U(152,14)$.
2. Rule out $d_3(X_{12}[2])$ directly (`p2182, p2184, p2294, p2295, p2301`).

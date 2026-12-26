# All-$k$ $d_3 \circ d_3 = 0$ closure and filtration-34 reduction

> **Correction, December 26.** The [degree-73 proof](31-prime2-degree73/) gives $p_{1011}+p_{1012}=1$ under the project hypotheses. The [square at degree 183](31-prime2-degree73/square.md) permits this value. The counts below refer to the December 24 snapshot.

**Historical candidate count of 754.** Neither result below proves an unconditional exclusion below 754. Both record exact, contradiction-free deductions and pin down the exact minimal blockers for the next cuts.

---

## 1. Exact $d_3 \circ d_3 = 0$ closure across $k \in \{0, 1, 2, 4, 8\}$

Composing the `jumpcones` $d_3$ matrices across all five models (ordinary, Moore, $\eta$, $\nu$, $\sigma$) on top of `d3square2_relations.json` (2,878 relations), with full linear-combination cycle checks modulo `hi + bhi` and fixed-$d_2$ middle targets, yields:

- **0 constant contradictions** ($0 = 1$).
- **432 new exact linear relations** (`419` directly from linear $d_3 \circ d_3 = 0$, plus `13` from fixed-point quadratic propagation).
- **751 remaining quadratic equations** (`SAT` under fixed-point propagation; all high-VOI parameters still admit both `0` and `1` locally).

### New relations on chart parameters ($p \le 6382$)

| Relation | Location in `d3_joint_solution.json` |
|---|---|
| $p_{860} = 0$ | `(178, 18)` |
| Superseded by [$p_{1011}+p_{1012}=1$](31-prime2-degree73/) | `(183, 13)` |
| $p_{1055} = 1$ | `(183, 18)` |
| $p_{1130} = 0$ | `(184, 18)` |
| $p_{1323} = p_{1324}$ | `(187, 17)` |
| $p_{1614} = p_{1616}$ | `(190, 14)` |

*(Note: $p_{2225} = 0$ is already in `d3square2_relations.json`, leaving $p_{2226} + p_{2229}$ on `M(200,20)`.)*

### New zero parameters in `jumpcones.json` ($q_{7500..7660}$)

$$
q_{7543} = q_{7595} = q_{7597} = q_{7599} = q_{7639} = q_{7640} = q_{7641} = q_{7646} = 0.
$$

In particular:
- **`t = 29` (`M(201,26) -> M(200,29)`):** $d_3(4) = q_{7639}\cdot[16] = 0$ (from `M(202,23)[16] -> M(201,26)[4]`).
- **`t = 30` (`M(201,27) -> M(200,30)`):** $d_3(16) = q_{7640}\cdot[16] + q_{7641}\cdot[32] = 0$ (from `M(202,24)[1024] -> M(201,27)[16]`).

### Small quadratic relations touching the `Z15` gate parameters ([`08-prime2-z15-gates.md`](08-prime2-z15-gates.md))

$$
\begin{aligned}
p_{393}\,q_{7204} &= 0,\\
p_{2001} + q_{10262} + p_{1444}(p_{2001} + p_{2002}) &= 0,\\
p_{1834}\,p_{2419} + p_{2206}\,q_{7401} + p_{2238}\,q_{7464} &= 0.
\end{aligned}
$$

Also note: fixed-point propagation does **not** force any of $p_{2409}$, $p_{2099}$, $p_{2315}$, $p_{2330}$, $p_{2378}$, $p_{2294}$, $p_{2226}$, $p_{2229}$, $p_{2332}$, $p_{2487}$, $p_{2490}$, $p_{2001}$, $p_{2002}$, $q_{7204}$, $q_{7582}$, $p_{2419}$, or $q_{7581..7592}$.

---

## 2. Filtration-34 `pν` reduction (exact conditional cut: `754 → 745` or `723`)

Replicating the Dec 23 filtration-37 proof ([`01-prime2-dec23-f37.md`](01-prime2-dec23-f37.md)) across all grades $s = 12..36$ shows **zero** other `l = 9000` hits in `S(195, s-1)` in `central/S0.js` (`2025-01-13`).

The closest near-miss is **$s = 34$** (`cap[34] = 1`):

- **Unconditional algebra** (verified in `lin45.res`, `lin38.res`, `cmp44w14.txt`, independent of `?39059`):
  $$
  p\nu(U(200,34)[\text{mask } 6]) \equiv \#14824\ (195,33)\ [\text{Ph}_1\,x_{186,28},\ l=9979] \pmod{B_2(195,33)}.
  $$
- **Automatic $2x = 0$ at $s = 34$:** If $x \in F^{34} X$ lifts to $E_\infty$ with $p\nu(x) \ne 0$, then $2x \in F^{35} X = F^{37} X = \langle x_{37}, w \rangle$. Since $p\nu(2X) = 0$, $p\nu_{37}(w) = 0$, $p\nu_{37}(x_{37}) \ne 0$, and $w \notin 2X$, necessarily $2x = 0$.
- **Conditional dual payoffs** (against `bounds.py` + $a_{37} \ge 1$ + $a \ge 4$):
  - If `#14824` is proved non-boundary in $S_\infty(195,33)$: $a_{34} + z_{34} + m_{34.37} \ge 1$ ⇒ **`754 → 745` (−9 pairs)**, removing `(23,18), (4,19), (20,19), (6,20), (7,20), (17,20), (9,21), (10,21), (14,21)`.
  - If in addition outgoing $d_r(U(200,34)[6])$ is decided (either branch: $z_{34} \ge 1$, or $a_{34} \ge 1$ with $a \ge 5$): **`754 → 723` (−31 pairs)**.
- **Exact blockers:**
  - `#14824` has $l = 9979$, $d = \mathrm{None}$ in `central/S0.js` (`2025-01-13`) and does **not** block incoming $d_r$ for $r \le 21$ (52 open bullets in `(196, 12..31)`, including 7 at $r = 21$ in `(196,12)` where `cmp44w14.txt` has no $n = 201$ data; $r = 22$ is empty and $r \ge 23$ are killed in $U$ by $U(201,6..11) = 0$).
  - Neither $h_1$ (`#15224`, $l=2$), $\mathrm{Ph}_1$ (`#18007`, $l=2$), $g$ (`#20629`, $l=3$), nor $d_0$ (`#19030`, $l=9979$, itself with 45 open incoming bullets) closes those incoming differentials.
  - Note on live chart provenance: `https://waynelin92.github.io/ss/kervaire/S0.js` (`2024-12-03`) is byte-identical to the archived `central/oldS0.js` (41 days older than `central/S0.js`).

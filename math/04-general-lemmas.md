# General lemmas for π₂₀₀(S³) at 2 — 21 December 2026

This note records general statements that hold in every high degree. It also gives an exact audit of where the 787-pair region can and cannot move. All finite checks run offline in this folder (`README.md`). No numerical bound in the repository is changed by this note. The 787 pairs stand.

Notation follows [`bounds_20261220/proofs/identities`](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify/bounds_20261220/proofs/identities/). Write $A_n=\pi_n(S^3)_{(2)}$ for $n\ge 12$ and $K_n=A_n[2]$, $B_n=2A_n$. Let $e x=x\eta_n$, $Jx=\eta_3Ex$, $D=e-J$ and $R=qH$. The repo proves
$$
eR=Re=JR=RD=2,\qquad RJ=DR=JD=DJ=0,\qquad 2e=2J=2R=0 .
$$

## Lemma 0. Exponent four is a theorem, not an assumption

$4A_n=0$ for every $n$. The source is I. M. James, *On the suspension sequence*, Ann. of Math. 65 (1957) 74–107, Corollary 1.22 (p. 80): $\pi_*(S^{n+1})$ has no elements of order $2^{n+1}$ when $n$ is even (so for $n=2$, i.e. $S^3$, the 2-exponent divides $4$; more generally $\pi_*(S^{2m+1})_{(2)}$ has exponent dividing $4^m$). The bound is sharp for $S^3$, because $\nu'\in\pi_6S^3$ has order four and Davis's table gives $\mathbb Z/4$ summands of $v_1^{-1}\pi_m(S^3)$ for every $m\equiv5,6\pmod 8$ (Davis, *Computing $v_1$-periodic homotopy groups of spheres and some compact Lie groups*, Handbook of Algebraic Topology, 1995, Thm 4.2).

The repository lists "the order-four exponent bound" among its hypotheses. That entry can be removed. Everything that used it, including the form $C_2^a\oplus C_4^b$, is unconditional on this point.

At degree 200 that table gives $v_1^{-1}\pi_{200}(S^3)=\mathbb Z/2$, $v_1^{-1}\pi_{199}(S^3)=(\mathbb Z/2)^2$ and $v_1^{-1}\pi_{201}(S^3)=0$. Mahowald (Ann. Math. 116, 1982, Prop. 7.19) makes $\pi_{200}(S^3)\to\mathbb Z/2$ onto. This fits the repository's split class at filtration ≥ 93 but is weaker than its $a\ge3$.

## Lemma 1. Right composition with η and doubling raise filtration (no hypothesis)

Let $Y\to\cdots\to T_{<s+1}\to T_{<s}\to\cdots$ be any principal tower whose layers $T_{<s+1}\to T_{<s}$ have fibres $L_s$ that are products of mod-2 Eilenberg–MacLane spaces. Put $F^s\pi_nY=\ker(\pi_nY\to\pi_nT_{<s})$. Then for every map $g:S^{n+k}\to S^n$ that is zero on mod-2 cohomology,
$$
F^s\pi_nY\circ g\subseteq F^{s+1}\pi_{n+k}Y .
$$

*Proof.* If $x\in F^s$, its image in $\pi_nT_{<s+1}$ dies in $T_{<s}$. So it comes from some $c\in\pi_nL_s$. Each component of $c$ is a cohomology class $\iota\in H^m(S^n;\mathbb F_2)$, and $c\circ g$ has components $g^*\iota=0$. Hence $x\circ g$ maps to zero in $\pi_{n+k}T_{<s+1}$. ∎

In particular $e(F^s)\subseteq F^{s+1}$ (take $g=\eta$) and $2F^s\subseteq F^{s+1}$ (take $g$ of degree two). Only the hypotheses below are inherited from the project.

**(F2)** $R(F^sA_n)\subseteq F^sA_{n-1}$. This is the project's filtered James–Hopf comparison.

**(F3)** $J(F^sA_n)\subseteq F^{s+1}A_{n+1}$, and hence $D(F^s)\subseteq F^{s+1}$. In the unstable Adams (Bousfield–Kan) spectral sequence this is a theorem rather than a hypothesis. Suspension is induced by a chain map of lambda algebras $\Lambda(n)\to\Lambda(n+1)$ that preserves filtration. The composition pairing gives $\mathrm{AF}(\alpha\circ\beta)\ge\mathrm{AF}(\alpha)+\mathrm{AF}(\beta)$, and $\eta_3$ has filtration 1. References: Baer, *Automated proofs of unstable Adams differentials*, Props 2.1–2.2 ([arXiv:2609.23984](https://arxiv.org/abs/2609.23984)), citing Bousfield–Kan (TAMS 177, 1973), Curtis (Adv. Math. 6, 1971) and Ivanov–Mikhailov–Wu (Proc. Edinb. Math. Soc. 61, 2018). It applies to the project's tower to the extent that tower is the unstable Adams tower of $S^3$.

The literature search found no single published statement of (F2); algebraically $H$ can lower filtration by one, and the connecting map can raise it by one. However, [`bockstein_20261214/R_comparison.md`](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bockstein_20261214/R_comparison.md) in `archive/pre-simplify` proves (F2) via the Bousfield–Curtis total-filtration zigzag, Pavutnitskiy–Wu (AGT 19, 2019, Cor. 3.9 and Thm. 3.10), and $T(S^3) \to \Omega T(BS^3)$.

## Theorem W. Filtered adjacent matching

Fix a filtered splitting of each $A_n$ as in [structure.md §1](prime2-dec20/identities/structure.md). It has cyclic generators $x_j$ of order four, with exact filtration $s_j$ and double of exact filtration $t_j$, and split involutions $w_k$ of exact filtration $f_k$. The multiplicities $m_{s,t}=\#\{j:(s_j,t_j)=(s,t)\}$ and $a_f=\#\{k:f_k=f\}$ are invariants. For $\alpha<\beta$ put
$$
N_n(\alpha,\beta)=\#\{j:\ \alpha\le s_j,\ t_j<\beta\},\qquad
a_n[\alpha,\gamma)=\#\{k:\ \alpha\le f_k<\gamma\}.
$$
Assume (F2) and (F3). Then for all $\alpha<\beta$:
$$
\boxed{\begin{aligned}
N_n(\alpha,\beta)+N_{n-2}(\alpha-1,\beta-1)&\le a_{n-1}[\alpha,\beta-1),\\
N_n(\alpha,\beta)+N_{n+2}(\alpha+1,\beta+1)&\le a_{n+1}[\alpha+1,\beta).
\end{aligned}}
$$

Equivalently, by Hall's theorem for intervals against points, there are injections
$$
\{\text{$C_4$ summands of }A_n\}\hookrightarrow\{\text{split $C_2$ summands of }A_{n\pm1}\}
$$
sending a summand with filtration interval $(s,t)$ to a split summand of filtration in $[s,t-1]$ (for $A_{n-1}$) or in $[s+1,t-1]$ (for $A_{n+1}$). Each injection can be taken jointly with the corresponding summands of $A_{n\mp2}$. Ignoring filtrations recovers $a_{n\pm1}\ge b_n+b_{n\pm2}$. This is the repository's [adjacent count](prime2-dec20/identities/adjacent-identity.md) read at $n\pm1$.

*Two facts about a filtered direct sum.*

(P) If $\sum_{t_j<\beta}\varepsilon_j\,2x_j\in F^\beta$, then all $\varepsilon_j=0$. This holds because the filtration of a sum of components in distinct summands is the minimum of their filtrations.

(Q) The image of $K\cap F^\alpha$ in $A/(F^\gamma+2A)$ has dimension $a[\alpha,\gamma)$. Indeed $K\cap F^\alpha$ is spanned by the $w_k$ with $f_k\ge\alpha$ and the doubles $2x_j$ with $t_j\ge\alpha$. Comparing $w$-coordinates shows that the $w_k$ with $\alpha\le f_k<\gamma$ stay independent modulo $F^\gamma+2A$.

*Proof of the first inequality.* Take $Rx_j$ for $j$ counted by $N_n(\alpha,\beta)$. By (F2) these lie in $F^{s_j}\subseteq F^\alpha$. Take also $Dy_i$ for the generators $y_i$ of $A_{n-2}$ counted by $N_{n-2}(\alpha-1,\beta-1)$. By (F3) these lie in $F^{s_i'+1}\subseteq F^\alpha$. All of them are involutions in $A_{n-1}$. Suppose
$$
\sum\varepsilon_jRx_j+\sum\delta_iDy_i=f+2w,\qquad f\in F^{\beta-1}.
$$
Apply $J$. Since $JR=2$, $JD=0$ and $J(2w)=0$, we get $\sum\varepsilon_j2x_j=Jf\in F^\beta$. Then (P) gives $\varepsilon=0$. Next apply $R$. Since $RD=2$ and $R(2w)=0$, we get $\sum\delta_i2y_i=Rf\in F^{\beta-1}$. Because $t'_i<\beta-1$, (P) gives $\delta=0$. So the family is independent modulo $F^{\beta-1}+2A_{n-1}$, and (Q) bounds its size by $a_{n-1}[\alpha,\beta-1)$.

*Proof of the second inequality.* Use $Dx_j\in F^{s_j+1}$ and $Rz_k\in F^{s''_k}$, where $z_k$ are the generators of $A_{n+2}$ counted by $N_{n+2}(\alpha+1,\beta+1)$. Suppose a combination equals $f+2w$ with $f\in F^\beta$. Applying $J$ kills the $D$-terms and leaves $\sum\delta_k2z_k=Jf\in F^{\beta+1}$, so $\delta=0$. Applying $R$ then gives $\sum\varepsilon_j2x_j=Rf\in F^\beta$, so $\varepsilon=0$. ∎

**Version without (F2).** Suppose only $\mathrm{AF}(Rx)\ge\mathrm{AF}(x)-1$ is available. The same proof then gives
$$
N_n(\alpha,\beta)+N_{n-2}(\alpha-1,\beta-2)\le a_{n-1}[\alpha-1,\beta-1),\qquad
N_n(\alpha,\beta)+N_{n+2}(\alpha+2,\beta+2)\le a_{n+1}[\alpha+1,\beta+1).
$$
For the first, test modulo $F^{\beta-1}+2A$ as before; the $R$-step then only certifies doubles below $\beta-2$. For the second, test modulo $F^{\beta+1}+2A$: applying $J$ kills the $D$-terms and certifies $t''_k<\beta+2$, then applying $R$ certifies $t_j<\beta$. Without filtrations both versions reduce to the repository's adjacent count, which needs no filtration hypothesis.

For the Hall step: a union of windows is a disjoint union of windows, and each $C_4$ summand's admissible set is an interval. Hall's condition for such convex bipartite graphs therefore reduces to the windows themselves. `check_hall.py` *(local `analysis_20261221/`)* tests this equivalence exhaustively on small random interval systems.

### What Theorem W does in degree 200

Feeding Theorem W into the certified system needs upper bounds on split-$C_2$ counts of $\pi_{199}$ and $\pi_{201}$ by filtration window. ``window_probe.py`` *(local `analysis_20261221/`)* uses the crude bound "split classes ≤ page-4 dimension" from the saved partial chart, which is not certified. With that bound, **no window cuts the current system**. The same holds with the certified neighbour bounds in ``neighbors.csv`` *(local `analysis_20261221/`)*, built from E₃ minus proved d₃ and d₄ ranks (`method` *(local `analysis_20261221/`)*). Over 12–37 those bounds total 74 for stem 199 and 64 for stem 201, against 63 for stem 200. The stem-200 capacities are already tighter than the neighbouring page-4 dimensions in every window $12\le\alpha<\beta\le38$. To cut, Theorem W needs genuine split-class counts in a neighbouring stem, for example from a filtered splitting of part of $\pi_{199}$. Its value is that a single structural fact about $\pi_{199}$ or $\pi_{201}$ in a window now transfers mechanically to $\pi_{200}$.

## Exact audit of the current region (no new hypotheses)

1. **The six published bounds are the exact shadow.** ``shadow.py`` *(local `analysis_20261221/`)* solves the full certified system (371 rows, 320 variables) with $b$ fixed row by row and minimises and maximises $a$. The resulting $(a,b)$ shadow equals the 787 pairs exactly. No pair is hidden in a corner that the seven fixed directions missed.
2. **Integrality adds nothing.** Every variable is a rank and hence an integer. ``integer.py`` *(local `analysis_20261221/`)* runs branch and bound on all 75 boundary pairs, and each has an integer witness. Gomory-type rounding cannot remove pairs.
3. **Forced losses are exactly the five certified ones.** The minimum of each loss variable is zero except $z_{21},z_{24},z_{33},i_{26},i_{29}\ge1$ (``minloss.py`` *(local `analysis_20261221/`)*). Since $L=a+2b=64-\sum(z+i)$, the whole lower side of the region, from $L=3$ upwards, is held open by the possibility that up to 61 further classes die.

4. **Leibniz closure of the saved chart is already complete.** ``leibniz.py`` *(local `analysis_20261221/`)* imposes $d_r(xh)=d_r(x)h$ for $h=h_0,h_1,h_2$ and $r=2,3,4$ on every instance in the saved partial chart whose boundaries are unambiguous. The chart's product columns were checked against the minimal resolution in ``prim.py`` *(local `analysis_20261221/`)*, and all 498 rows agree. There are no inconsistencies. The only parameters determined are $p_{54299}=p_{54306}=0$, both in stem 160. This chart is exploratory and uncertified, but the result shows that systematic h₀/h₁/h₂ propagation inside this window will not force new differentials into or out of stem 200.

## References

- I. M. James, *On the suspension sequence*, Ann. of Math. 65 (1957), Cor. 1.22.
- D. M. Davis, *Computing $v_1$-periodic homotopy groups of spheres and some compact Lie groups*, Handbook of Algebraic Topology (1995), Thm 4.2.
- M. Mahowald, *The image of J in the EHP sequence*, Ann. of Math. 116 (1982), Props 3.2, 7.19 and Lemma 4.5.
- J. Baer, *Automated proofs of unstable Adams differentials*, [arXiv:2609.23984](https://arxiv.org/abs/2609.23984), Props 2.1–2.2, Thm 2.5. Its code computes unstable E₂ through total degree 76 and is the natural independent check for low-degree inputs.
- S. Theriault, *2-primary exponent bounds for Lie groups of low rank*, Canad. Math. Bull. 47 (2004), Lemmas 3.1–3.3, Prop. 3.4.

The literature check also found no growth theorem for $\pi_*(S^3)$ and no machine computation beyond roughly stem 52 (Curtis–Mahowald 1989; Baer 2026).

## Audit of the certified d3 chart (2026-12-21, later session)

All runs use the repository relation system: the 431 promoted relations, the ten swarm files and the fixed ones p923, 2257, 2381, 2152, 2251, 2470, 2354, 2364, 2458, 2343, 2407, 2472, 950, 2433, 1938. With these, the minimum d3 ranks into and out of stem 200 equal the ledger credits.

* `leibniz_cert.py`: closure under d3(xh) = d3(x)h for h0, h1, h2 and h3. It checked 34751 + 9974 instances and found 3 new relations, all in stems 157–160.
* `leibniz_d2.py`: the certified d2 family is already closed under h0–h3.
* `yoneda.py`: Yoneda products U(n,s) × Ext_A → U(n+w,s+j), computed by lifting `full21.res` into the stable resolution of `right29`.
  * `full21.res` stores words in the Milnor basis. They are converted to the admissible basis here.
  * d∘d = 0 holds through operation degree 22. The file is truncated at degree 21.
  * The products agree with the h-products (192 cells) and with iterated h-products (400 cells).
* `leibniz_beta.py`: Leibniz with c0, Ph1, Ph2, d0, h1h4, h2h4, c1, g, Pc0, P²h1, h3², h1h3 and h2². No nonzero equation: these products are almost all zero in E2 for stems at least 185.
* `d3square2.py`: two conditions on both the ordinary and the Moore joint charts, using exact rows only. (C) d3 lands in d2-cycles. (S) d3∘d3 = 0. The closure adds 82 new linear relations, which only lower maximum ranks.
* `joint.py`: rows that share parameters give no joint lower bound.

Conclusion: no new forced d3 loss in stem 200. The values that remain open and their effect if equal to 1 (`voi.region`):

| parameter | losses | pairs removed |
|---|---|---:|
| p2330 (U(200,16)[1]; also d3 U(201,16)[1]) | z16, i19 | 41 |
| p2225+p2226+p2229 | z17, i20 | 41 |
| p2378 (d3 U(200,30)[1]) | z30 | 26 |
| p2315 = p2099 (joint24.md) | z14 | 20 |
| p2332 | z17 | 18 |

## Attack on p2330: a no-go result inside the stem-204 resolution

Facts, computed exactly from `full21.res`:
* p2330 is the coefficient in d3 U(200,16)[1] = p2330·U(199,19)[8]. B2 = 0 there, so this is exact.
  * The repository relation p2411 = p2330 makes it also the coefficient in d3 U(201,16)[1] = p2330·U(200,19)[2].
  * So p2330 = 1 would mean one outgoing loss at grade 16 and one incoming loss at grade 19, which removes 41 pairs.
* Within stems ≤ 204, the target U(200,19)[2] has zero product with every Milnor basis operation of degree ≤ 5. So the second occurrence is invisible to every primary connecting test.
* Within reach, U(199,19)[8] has exactly one nonzero product: Sq(1,1)·[8] = U(202,20)[2].
* x = U(200,16)[1] has products Sq(2)x = U(201,17)[4], Sq(4)x = U(203,17)[4] and Sq(1,1)x = U(203,17)[8].
* Sq2Sq2 = Sq3Sq1 = Sq(1,1). So any complex where Sq(1,1) acts on the bottom also has Sq2 on the bottom, which brings the Sq(2)x obstruction.

Three-page connecting formula of `grade26.md` (1) and `joint24.md`: exhaustive searches (`detect2.py`, `search_modules.py`, `search_mid.py`, `search_wedge.py`, `search_joker.py`). The cases covered:
* the sphere on the bottom cell, or on a middle spherical cell, or a wedge of two spheres;
* every Adem-consistent module with at most 6 cells in degrees 0–5 relative to the x cell, built from Sq1, Sq2 and Sq4;
* Joker cores with up to 3 extra cells;
* smash products of M, Cη, Cν and the two question-mark complexes.

In every case, either x has no primary lift, or δ[8] is zero, or δ[8] is a primary boundary of V. **No such test can detect p2330.** Deciding p2330 by this method needs operations of degree ≥ 6 above the x cell. That means extending the unstable resolution past stem 204: `lower_20261215/geometry/allres.cpp` asserts offset < 205. Otherwise it needs a genuinely geometric argument.

## Two η-lemmas (proved, but they remove no pairs)

Notation: X_n = π_n(S³)_(2) and e(x) = x∘η. The identities eR = Re = 2 are from `identities/power.md`. The composition pairing gives AF(x∘η) ≥ AF(x) + 1.

**Lemma η1 (η-annihilation of doubles).** For n ≥ 4, every element of 2X_n is annihilated by right composition with η.
*Proof.* 2x = x∘(2ι_n), because S^n is a co-H-space. In the stable range (2ι_n)∘η_n = 2η_n + [ι_n,ι_n]∘H(η_n) = 2η_n = 0.
*Consequence.* A class d̄ ∈ E∞(n,t) that detects a double has d̄·h1 = 0 in E∞(n+1,t+1).

**Lemma η2 (filtered injections).** Let x_1,…,x_b generate the Z/4 summands of X_n. Write s_i for the generator filtration and t_i for the double filtration.
1. Re = 2 makes e inject X/2X into X_{n+1}[2]. Hence #{i : s_i ≥ T} ≤ Σ_{u≥T+1} dim E∞(n+1,u).
2. eR = 2 makes the classes R x_i, for t_i ≤ T, independent in X_{n−1}/F^T. Hence #{i : t_i ≤ T} ≤ Σ_{u≤T−1} dim E∞(n−1,u).

*Effect.*
* Adding η2 for every T, with the `neighbors.csv` upper bounds, removes 0 of the 787 pairs.
* η1 at grades 12–15 bounds doubles by 0, 5, 6 and 7. These are not binding, because h1 is nearly zero on E3(200,t) there.
* At grades ≥ 15, d_{≥4} hits from stem 202 into stem 201 are possible, so η1 needs survival information about stem 201.

## p2378 (grade 30, worth 26 pairs): also invisible

* d3 U(200,30)[1] = p2378·[7] + p2282·[2], modulo B2(199,33) = ⟨[8]⟩.
* x = U(200,30)[1] has no primary products at all, so it lifts to every complex.
* Within reach, [7] is seen by Q1, Sq(2,1), Sq(3,1) and Sq(0,2); the p2282 direction [2] only by Sq(0,2).
  So a degree-5 cell carrying Sq(2,1) would isolate p2378.
* But Sq(2,1) acting on a bottom class forces, by the Adem relations, a degree-2 cell c = Sq²(bottom) with Q1 c equal to that cell. In E2, Q1·U(201,33) already contains δ[7] = U(203,34)[192].
* `search2378.py` checked all 35,597 Adem-consistent modules with at most 6 cells in degrees 0–5, plus stunted projective spaces. In every case δ[7] is zero or lies in the span of boundaries, δ[8] and δ[2]. No three-page test inside the stem-204 resolution isolates p2378.

## Short doubling (jump ≤ 3): what it is worth and why it is still open

**Value.** Measured with `jumpcap.py` on the 787-pair LP:

| Assumption | Pairs removed | b_max |
|---|---|---|
| every jump ≤ 3 | 99 | 16 |
| every jump ≤ 4 | 10 | 22 |
| every jump ≤ 5 or ≤ 6 | 4 | 22 |
| every jump ≤ 7 | 0 | 22 |
| all e4.t = 0 (no Moore d≥4 hits the pinch of a double) | **180** | |

So the conjecture is essentially about jumps of exactly 4.
- Allowing just one jump-4 cell, with all others forbidden, keeps back 39 pairs for (15,19), 32 for (17,21), 23 for (16,20), 19 for (21,25), 22 for (26,30) and 3 for (13,17). The other cells cost nothing.
- A jump of length j is a Moore differential d_j from the bottom-cell lift of the generator in M(201,s) to the pinch of the double in M(200,s+j). The LP's `e4.t` variables are exactly the d≥4 part.
- Setting each e4.t to 0 alone removes ≤ 11 pairs. All of them together remove 180.

**Attempts (none proves anything new):**
1. *Re-solving `jumpcones.py` with all 2,878 current chart relations* (`cones_new.py`).
   - The chart parameters in the Moore d3 columns get substituted. For example, the M(201,26) column becomes the constant 16, and p2225 drops out at t = 20.
   - The deciding Moore unknowns q7565–q7645 stay free: no ordinary relation reaches them.
   - Jump ≥ 4 from grades 15–17 would be blocked exactly when the bottom-lift columns q7581/q7582 (t = 19) or q7583–q7586 (t = 20) are forced nonzero.
2. *η-annihilation (Lemma η1) at grades 16–32.* Modulo the B2 and B3 upper bounds of stem 201, h1 has rank 0 on the d2-cycles of (200,t), except rank 1 at t = 22 and 29. Doubles at those grades get no useful bound.
3. *d3∘d3 = 0 in the Moore spectral sequence* (`moore_sq.py`). This composes the jumpcones columns with the certified Moore chart out of M(200,t).
   - **Invalid as written.** The certified Moore chart uses a different basis for M(200,t): its source dimensions are 8, 6, 4, 4, 4, 4, 6 at t = 17…30, against U(200,t) ⊕ U(199,t) in the jump solver. A forced constant column then appears not to be a cycle.
   - The apparent relation p2749 = p2750 must not be used until a basis comparison exists.

**Status.** No general theorem bounds the length of a hidden 2-extension; here that means the vanishing of particular Moore d4 differentials. The cheapest remaining route is a basis comparison between the two Moore resolutions. With it, item 3 becomes a valid test that can force some q's.

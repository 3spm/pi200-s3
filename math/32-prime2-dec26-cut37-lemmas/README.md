# Reconstructing the cut-37 gap lemmas (`hidden34`, `missing37`) and `stable-target` status

The archived note `bockstein_20261214/cut37.md` (in `archive/pre-simplify`) cites three earlier markdown files that are not present in `archive/pre-simplify`:

- `work/higher/weak/hidden34.md` — the gap bound $\ell(\mathrm{gap}_{34,36}) \le 3$,
- `work/higher/weak/missing37.md` — the projected-image bound $\ell(\mathrm{im}(\pi_{197} U_{36} \to \pi_{197} N_{34})) \le 2$, and
- `work/crosscheck/stable-target.md` — the comparison of positive-gap images in Baer's target tower $N_i$ with those in $M_i = S_i \wedge M$.

This note gives complete, replayable proofs reconstructing `hidden34` and `missing37` directly from the archived `M24.json` Moore $d_2$ equations and the repository files in [`data/resolutions/`](../../data/resolutions/), and records precisely which part of `stable-target` is proved algebraically versus inherited from Baer (2026).

Run the gap checks and the signed sphere calculation from the repository root.

```sh
python3 -B math/32-prime2-dec26-cut37-lemmas/verify_cut37.py
python3 -B math/41-incoming37/stable.py
```

The gap inputs are read directly from `data/resolutions/` (`lin45.res`, `lin45.ids`, `q198.ids`, `cmp44w14.txt`, `baer/M24.json`, and `central/S0.js` inside `PI200_section217_certificate.zip`).

## Conventions and inherited inputs

Write $S_f$ for the minimal 2-complete sphere Adams tower truncated to start at filtration $f$ (so $S_0 = S_2^\wedge$), $M = S/2$, and $M_f = S_f \wedge M$. Write $\ell A = \log_2 |A|$ and $g A = \dim_{\mathbb{F}_2}(A/2A) = \dim_{\mathbb{F}_2} A[2]$. Denote by $S(n,f)$ and $M(n,f)$ the ordinary mod-2 Adams $E_2$ groups in stable stem $n$ and filtration $f$.

We use the following inputs from `archive/pre-simplify:work/package/first.md` and `work/highvanish/comparison.md`:

1. **Exact gap identity (`first.md` §1):** For $m \le h$ and $Q = S_m/S_h$,
   $$
   I_{m,h} := \ell\,\mathrm{im}\big(\pi_{196} M_h \to \pi_{196} M_m\big) = g\pi_{196} S_m + g\pi_{195} S_h - g\pi_{196} Q.
   $$
2. **High-filtration generator bound.** For $j\le41$, the image of $F^{45}\pi_n S_j$ in $\pi_n S_j/2$ has dimension at most one if $n=195$ and zero if $n=196$. Here the collapse theorem is needed only for the Moore spectrum. See the argument below and [the original calculation, §2](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/work/package/first.md).
3. **Two local sphere-chart deductions (`first.md` §4):**
   - At $(195, 39)$, $\dim S(195, 39) = 6$, three vectors are boundaries by $d_3$, one supports $d_2$, and five independent $d_4$-boundaries at $(194, 43)$ with only three $d_2$-sources and $E_3(195, 40) = 0$ force the remaining two vectors (labels `16119`, `16120`) to support independent outgoing $d_4$'s. Thus $E_\infty(S_j)^{195, 39} = 0$ for all $j \le 36$.
   - At $(196, 43)$, $\dim S(196, 43) = 6$, three vectors support $d_2$, the two boundaries by $d_3$ at $(195, 46)$ (with one $d_2$-source at $(196, 44)$) force one outgoing $d_3$, and the §220 check at $(197, 40)$–$(197, 41)$ (labels `16775`, `16776`, `17043`) supplies two incoming $d_3$'s for $j \le 40$. Thus $E_\infty(S_j)^{196, 43} = 0$ for all $j \le 40$.

The script `verify_cut37.py` checks all `S0.js` rows cited in (3).

### The high generators

Bottom inclusion injects $\pi_n S_j/2$ into $\pi_n M_j$. Classes from filtration at least 45 land in the corresponding high subgroup for the tower $M_f=S_f\wedge S/2$. Its quotients are mod-two Eilenberg–Mac Lane spectra and its transitions are mod-two homology null. In those filtrations truncation at $j$ retains the entire range needed to compute through the fourth differential, since $45-4\ge j$. The fifth pages there agree. On the ordinary Moore tower the fifth page is final by [Chang, Theorems 1 and 4](https://arxiv.org/pdf/2009.02834), since $n/5+5\le44.2$. Raw outgoing tests are unchanged by truncation, and incoming boundaries in the truncated tower form a subspace of the full boundaries. Thus the high groups map injectively to the ordinary groups by separatedness.

The band theorem identifies the ordinary high subgroup inside $\pi_n L_{K(1)}M$. Its bottom elements factor through $(\pi_n L_{K(1)}S)/2$. The $K(1)$-local sphere calculation in [Chang, §3.1](https://arxiv.org/pdf/2009.02834#page=10) gives $\mathbb Z/8$ at 195 and zero at 196. This proves the stated bounds on generators. In particular at 196 we use $F^{45}\pi_{196} S_j\subseteq 2\pi_{196}S_j$. A vanishing theorem for the whole high sphere group is unnecessary.

## 1. Reconstruction of `hidden34`: $I_{34,36} \le 3$

By the exact gap identity with $(m, h) = (34, 36)$,
$$
I_{34,36} = g\pi_{196} S_{34} + g\pi_{195} S_{36} - g\pi_{196}(S_{34}/S_{36}).
$$

- **Quotient term:** $\dim S(196, 34) = 5$, $\dim S(196, 35) = 3$, and $h_0 : S(196, 34) \to S(196, 35)$ is zero (`lin45.res`). Since no differential fits inside two layers of a minimal tower, $g\pi_{196}(S_{34}/S_{36}) = 5 + 3 - 0 = 8$.
- **Stem-195 term:** Counting surviving rows of $S_{36}$ in `S0.js` for $36 \le f \le 44$ leaves only:
  - $f = 36$: `15441`, `15442`, `15443` (3 classes),
  - $f = 37$: `15685` (1 class),
  - $f = 38$: `15880` (1 class, hit in $S_0$ by $d_4$ from `15227` at $f = 34 < 36$),
  - $f = 39$: $0$ (by `first.md` §4 bullet 1),
  - $40 \le f \le 44$: $0$.
  Adding at most $1$ from $f \ge 45$ gives $g\pi_{195} S_{36} \le 6$.
- **Stem-196 term:** Counting surviving rows of $S_{34}$ in `S0.js` for $34 \le f \le 44$ leaves:
  - $f = 34$: `15224`, `15225`, `15226` (3 classes),
  - $f = 35$: `15438`, `15439` (2 classes),
  - $f = 36$: `15682` (1 class),
  - $37 \le f \le 42$: $0$,
  - $f = 43$: $0$ (by `first.md` §4 bullet 2),
  - $f = 44$: $0$.
  By `first.md` §2, $f \ge 45$ contributes $0$. This gives $g\pi_{196} S_{34} \le 6$ (and already $I_{34,36} \le 4$, matching `cone.md` §5).

**Eliminating the filtration-36 contribution to $g\pi_{196} S_{34}$.** In `lin45.res`, $h_0 : S(196, 32) \to S(196, 33)$ is $[0,0,0,8,0]$ and $h_0 : S(196, 33) \to S(196, 34)$ is $[0,0,0,16]$, so basis vector $4$ of $S(196, 34)$ is $x = h_0^2 MP^2 M^2$ (chart label `15226`). Also $h_0 : S(196, 34) \to S(196, 35)$ is $0$, so $x$ lifts to the top-cell class $T(196, 4) \in M(197, 34)$ (index $6$ in `q198.ids`).

In `M24.json`, the Moore second differential on $M(197, 34)$ satisfies:
- $d_2^M(T(196, 4)) = B(196, 1) + B(196, 2)$ in $M(196, 36)$, with **zero** top-cell component (so $d_2^S(x) = 0$),
- $d_2^M(B(197, 34)) = 0$ in $B(196, 36)$ (so $B_2(S_{34})^{196, 36} = 0$), and
- $d_2^M(T(196, 0)) = T(195, 2)$ only, and all remaining entries vanish.

The [stable calculation](../41-incoming37/stable.md) gives $d_2 S(197,32)[16]=S(196,34)[16]=x$ directly in the Lin basis. Its [replay](../41-incoming37/stable.hpp) checks all five columns. Lift the connecting class of the source through the first intervening layer. This gives an actual representative $\tilde{x}\in\pi_{196}S_{34}$ with symbol $x$. This is a boundary in the full tower and a nonzero leading symbol in the tower starting at 34.

Since $h_0(x) = 0$, the double $2\tilde{x}$ lifts to a class $y \in \pi_{196} S_{36}$. By the cofiber sequence $S \xrightarrow{2} S \xrightarrow{i} M \xrightarrow{q} \Sigma S$ applied to $S_{36} \to S_{34} \to S_{34}/S_{36}$, the image $\bar{x} \in \pi_{196}(S_{34}/S_{36})$ satisfies $2\bar{x} \simeq 0$ via the nullhomotopy of $i_{34}(2\tilde{x}) = i_{34}(y)$, extending to a map $\hat{x} : S^{197} \to M_{34}/M_{36}$ representing $T(196, 4) \in E_2(M_{34})^{197, 34}$ with connecting image $i_{36}(y) \in \pi_{196} M_{36}$. Therefore, in $E_2(M_{34})^{196, 36} = M(196, 36)$ (equality holds because $h_0 : S(196, 35) \to S(196, 36)$ and $h_0 : S(195, 35) \to S(195, 36)$ both vanish),
$$
i_2([y]) = d_2^{M_{34}}(T(196, 4)) = B(196, 1) + B(196, 2),
$$
with zero indeterminacy from $B_2(S_{34})^{196, 36} = 0$ and $\ker i_2 = \mathrm{im}\,h_0(196, 35) = 0$. Hence $[y] = e_1 + e_2 \in S(196, 36)$.

Finally, in `lin45.res` we have $g^3 x_{136,24} = e_0 \in S(196, 36)$ (label `15683`), and in `M24.json` we have $d_2(e_0) = 0$ and $d_2(e_1) = d_2(e_2) = B(195, 3)$, so $\ker d_2(S(196, 36)) = \langle e_0, e_1 + e_2 \rangle$. Moreover, `15683` supports $d_3$ to `16118` ($g^8 m = e_0 \in S(195, 39)$), which is nonzero in $E_3(S_{34})^{195, 39}$ because $h_0(195, 38 \to 39) = [0,0,32,0,0]$ and $d_2(M(196, 37))$ misses bit $0$ of $M(195, 39)$. Hence $E_4(S_{34})^{196, 36}$ has dimension at most $1$ and is spanned by $e_1 + e_2 = [y]$. (Since $y \in \pi_{196} S_{36}$ is a permanent cycle, $d_3([y]) = 0$, so $[y]$ itself is the surviving class in $E_4(S_{34})^{196, 36}$.)

In grades 37 through 44 the truncated limiting rows at 196 are zero. The sole possible grade-36 line has the representative $2\tilde{x}$ by the calculation above. Since the filtration-45 group maps to zero modulo doubles, $F^{36}\pi_{196} S_{34}\subseteq 2\pi_{196} S_{34}$. Therefore
$$
g\pi_{196} S_{34} \le 3 + 2 + 0 = 5,
$$
and consequently
$$
I_{34,36} \le 5 + 6 - 8 = 3.
$$

## 2. Reconstruction of `missing37`: projected image in $N_{34}$ has length $\le 2$

Write $A = \mathrm{im}(\pi_{196} M_{36} \to \pi_{196} M_{34})$ and let $P \subseteq A$ be the image of $\pi_{197} U_{36} \to \pi_{197} N_{34}$ (identified with a subgroup of $A$ under the positive-gap comparison). By Section 1, $\ell(A) \le 3$. If $\ell(A) \le 2$ we are done, so assume $\ell(A) = 3$. Then every inequality in Section 1 is an equality, and in particular $g\pi_{195} S_{36} = 6$.

The subgroup $K=F^{38}\pi_{195}S_{36}$ has $gK\le2$. Its quotient by the filtration-45 subgroup has length at most one by the rows of $S_{36}$ above. For the image of that subgroup in $K/2K$, apply the high-generator argument at $j=38$ and use the surjection $\pi_{195}S_{38}\to K$. This supplies at most one more generator.

Let $z \in F^{36}\pi_{195} S_{36}$ be a class detected by label `15442` ($g^5 \Delta h_2^2 Mg$). In `lin45.res`, $g^5 \cdot S(95, 16) = [1, 0, 0]$, so `15442` is uniquely identified with basis vector $e_0 \in S(195, 36)$ (which maps to $T(195, 0)$, index $3$, mask $8$ in $M(196, 36)$). Since $h_0(195, 36 \to 37) = 0$, we have $2z \in K := F^{38}\pi_{195} S_{36}$.

- **Case 1 ($2z \notin 2K$):** Then $2z$ represents a nonzero class in $K/2K$ lying in $2\pi_{195} S_{36}$, so the image of $K$ in $\pi_{195} S_{36} / 2$ has dimension strictly less than $gK \le 2$ (the two possible generators of $K$ are `15880` at $f = 38$ and the $f \ge 45$ class). This lowers $g\pi_{195} S_{36}$ to at most $5$, contradicting $\ell(A) = 3$ (and giving $\ell(A) \le 2$).
- **Case 2 ($2z \in 2K$):** Write $2z = 2w$ with $w \in K = F^{38}\pi_{195} S_{36}$ and replace $z$ by $z' = z - w$. Then $z'$ still lies in $F^{36}\pi_{195} S_{36}$, still has filtration-36 symbol $e_0 \in S(195, 36)$, and satisfies $2z' = 0$ in $\pi_{195} S_{36}$.

In Case 2, exactness of $S_{36} \xrightarrow{2} S_{36} \to M_{36} \xrightarrow{q_{36}} \Sigma S_{36}$ gives a lift $\tilde{z} \in \pi_{196} M_{36}$ with $q_{36}(\tilde{z}) = z'$.

Now define a homomorphism $\lambda : A \to \mathbb{F}_2$ as the composite
$$
A \xrightarrow{q_{34}} F^{36}\pi_{195} S_{34} \twoheadrightarrow E_\infty(S_{34})^{195, 36} \hookrightarrow E_3(S_{34})^{195, 36} \xrightarrow{c_0} \mathbb{F}_2,
$$
where $c_0$ extracts the coordinate on $e_0 \in S(195, 36)$. This is well-defined because:
1. Every $a \in A$ lifts to some $m \in \pi_{196} M_{36}$, so $q_{34}(a) \in \mathrm{im}(\pi_{195} S_{36} \to \pi_{195} S_{34}) \subseteq F^{36}\pi_{195} S_{34}$.
2. In `M24.json`, the only incoming $d_2$ into $S(195, 36)$ from $f \ge 34$ sends $S(196, 34)[0] \mapsto e_2$ (`M(196, 34)[0] -> [2]` and `M(197, 34)[2] -> [5]`), so $B_2(S_{34})^{195, 36} = \langle e_2 \rangle$ has zero $e_0$-coordinate.
3. Also $d_2(T(195, 0)) = 0$ in `M24.json`, so $e_0$ survives to $E_3(S_{34})^{195, 36}$ and $c_0$ descends cleanly to $E_3(S_{34})^{195, 36}$.

Evaluating $\lambda$ on the image of $\tilde{z}$ in $A$ gives $\lambda(\mathrm{im}(\tilde{z})) = c_0([z']) = 1$, so $\lambda : A \to \mathbb{F}_2$ is surjective and hence $\ell(\ker\lambda) = \ell(A) - 1 \le 2$.

Finally, take any $u \in \pi_{197} U_{36}$ and let $a \in P \subseteq A$ be its image in $\pi_{196} M_{34}$, lifted via $m \in \pi_{196} M_{36}$. The symbol of $m$ in $E_2(M_{36})^{196, 36} = M(196, 36)$ is $\nu_2([u])$, where $[u] \in U_2(200, 37)$ (if $m \in F^{37}\pi_{196} M_{36}$, then $q_{34}(a) \in F^{37}\pi_{195} S_{34}$ and $\lambda(a) = 0$ immediately). By the six singleton equations `50640`–`50645` in `cmp44w14.txt`, the row of $\nu_2 : U_2(200, 37) \to M_2(196, 36)$ at bit $3$ (mask $8$, $T(195, 0)$) is identically zero. Thus the $e_0$-coordinate of $q_{34}(a)$ in $E_3(S_{34})^{195, 36}$ vanishes, giving $\lambda(a) = 0$. Therefore $P \subseteq \ker\lambda$ and
$$
\ell(P) \le \ell(\ker\lambda) \le 2.
$$

## 3. Status of `stable-target`

Unlike `hidden34` and `missing37`, the missing note `work/crosscheck/stable-target.md` combines two distinct ingredients (summarized in `archive/pre-simplify:work/highvanish/cone.md` §§1–2 and `comparison.md` lines 16–26):

1. **Algebraic stabilization (self-contained):** In Baer's filtration $W_1 \hookrightarrow W_2 \hookrightarrow \cdots \to T$ of the mod-2 Moore lambda complex, the $j$-th quotient is $W_j^{f,t} = (\Lambda(2j+1)/\Lambda(2j-1))^{f, t+2j-2}$, and the Mahowald correction term (Definition 5.2.2) acts only on words starting with $\lambda_2 \lambda_4 \lambda_{I'}$ shifted to $W_j$, whose internal degrees grow without bound with $j$. Hence in any bounded internal degree $t$, choosing $j$ sufficiently large makes the finite-stage target complex have unrestricted tails and makes subsequent stage inclusions the identity in that block.
2. **Topological tower identification (inherited external input):** Identifying positive-gap homotopy images of the finite-stage target tower $N_i$ covering $\Omega^\infty \Sigma(S/2)$ with those of the sphere tower smashed with the Moore spectrum $M_i = S_i \wedge M$ relies on the construction-level comparison of resolutions in [Baer, Theorem 2.5, Step 2](https://arxiv.org/pdf/2609.23984#page=4). This step is not re-proved here.

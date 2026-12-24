# The 3-primary factor of π₂₀₀(S³)

**19 December 2026 · Conditional proof.** Under the hypotheses below the attaching map has rank one, so

$$
\boxed{c=5,\qquad \pi_{200}(S^3)_{(3)}\cong (\mathbb Z/3)^5.}
$$

A finite Adams lift of the stem-186 sphere class suffices. No value is assigned to its unresolved stable Adams–Novikov differential. This argument neither changes the two-primary region nor uses its bounds.

## Precise inputs

The historical reference is the project's 24 November master audit as extended through §221, §§1–4.2 and 181.2–181.5. The [verification package](../data/certificates/Pi200-c5-verification.zip) contains extracts, finite input matrices and code. The argument is a deduction from the following inputs, which are not all proved in this note.

1. Use [Nervo's layer comparison](https://arxiv.org/abs/2609.31269) with the archived third-layer vanishings, convergence and [Selick's odd-primary exponent theorem](https://doi.org/10.1016/0040-9383(78)90007-1). Put $M=S/3$ and $F=W^1(2)$. The exact sequence controlling the length in relative degree 197 is

$$
\pi_{195}M\xrightarrow{U}\pi_{197}F
   \to\pi_{197}W^1_2\to\pi_{194}M
   \xrightarrow{\partial_G}\pi_{196}F.
$$

   Use the audited log-orders $m=\ell_3(\pi_{194}M)=3$, $r=\ell_3(\pi_{197}F)=4$ and $u=\ell_3(\mathrm{im}U)=1$, including their underlying stable differential, integral product and comparison hypotheses.
2. Use the audited two-dimensional subgroup $K\subseteq\ker\partial_G$ and the one-step Moore lift $x\in\pi_{190}M$ of exact ordinary Adams filtration eight with $w=v_1x$ representing a generator of $\pi_{194}M/K$. All lengths here are base-three log-orders. Here $v_1$ is the degree-four self-map of $M$.
3. Use the audited factorization of the boundary on this input through the cubic James–Hopf projection and the realized comparison into $F$. In particular, with $k=\Sigma^6(v_1 i)$ and $i$ the Moore bottom cell, use the filtration-one actions of $D_3k$ and the comparison $h$, and the permanence with no incoming boundaries of the resulting filtration-nine target. The relevant action in the chosen coordinates sends $(r_1,r_2,r_3)$ to $(0,2r_2)$, up to units.
4. Use the standard ordinary and motivic Adams comparisons, the indicated finite primary and special-fiber calculations, and the sphere $d_2$ test of §181.5. In that test both source $(186,7)$ and target $(185,9)$ have a single top-weight-96 generator, unpaired in the sphere algebraic Novikov chart. The zero special-fiber differential gives the zero ordinary differential because the target at that weight injects under reduction. The assembly and product restrictions of §4.2 are used below. The replay checks finite matrices. The identifications of actual geometric maps and stable classes remain mathematical inputs.

Exactness gives $c=m+r-u-v=6-v$ with $v=\ell_3(\mathrm{im}\partial_G)\le1$. The task is therefore to prove $\partial_G(w)\ne0$. The decisive steps are to identify the symbol of the **actual** Moore class, control one more filtration of its representative, and transport that representative through a cubic operation defined on the truncated tower.

The indices in this note are stem and ordinary mod-three Adams filtration. Put $H=H\mathbb F_3$, $I=\mathrm{fib}(S\to H)$, $F_iY=I^{\wedge i}\wedge Y$ and $T_iY=\mathrm{cofib}(F_iY\to Y)$. Thus $T_i$ retains precisely the layers of filtration less than $i$. The map $F_{i+1}\to F_i$ always removes the leftmost $I$ via the augmentation $e:I\to S$. Work in the stable category of 3-local spectra with coherent diagrams, followed by completion if needed. All the towers used below are finite.

## A comparison for partial lifts

Write $G$ for the odd summand of the cubic Goodwillie approximation of $\Sigma^\infty\Omega^\infty$. The involution is induced by $-1$ on the spectrum argument. The second layer is even and the first and third are odd. Consequently

$$
D_3Y\longrightarrow G(Y)\longrightarrow Y
$$

is a natural fiber sequence. For a suspension spectrum $Y=\Sigma^\infty V$ it splits using the unit $V\to\Omega^\infty Y$ and odd projection. Write $J(f)$ for the component from the linear source to the cubic target of $G(f)$ in these splittings. It vanishes for suspension spectra of space maps. On the connected suspensions used here this recovers the cubic James–Hopf projection by the Snaith splitting and its compatibility with the Goodwillie tower, as in [Kuhn §6.2 and Example 6.6](https://arxiv.org/pdf/math/0410342). Indeed on a suspension, the negative identity is induced by reflection in the suspension coordinate, so the Snaith splitting is diagonal for this involution. On each extended power its parity can be checked after extension of scalars to $H$-modules, where the tensor-power action of the scalar is its ordinary power. The other idempotent summand then vanishes after completion. We will also use the unit section on disconnected inputs, with the cubic operation there characterized by suspension assembly. No convergence at disconnected inputs is required.

**Lemma.** For every $i\ge 1$ there is a compatible natural comparison

$$
G(T_iY)\longrightarrow T_{i-1}G(Y)
$$

under $G(Y)$ and over $T_{i-1}Y$. In particular for a suspension spectrum $Y$ we have homomorphisms for $n>0$

$$
j_i:\pi_n T_iY\longrightarrow\pi_n T_{i-1}D_3Y .
$$

They commute with lowering $i$, recover ordinary James–Hopf on actual elements, and decrease the filtration by at most one. They satisfy the following composition rule for stable maps $f:Y\to Z$ of suspension spectra, where the first term uses the reduction of $a$ to $T_{i-1}Y$:

$$
j_i(fa)=J(f)_*a+(D_3f)_*j_i(a).
$$

For suspension of a class they commute with the assembly $\Sigma D_3Y\to D_3(\Sigma Y)$.

**Proof.** Put

$$
B_i=\mathrm{fib}(D_3Y\to D_3T_iY),\qquad
 A_i=\mathrm{fib}(G(Y)\to G(T_iY)).
$$

The resulting triangles have the form $B_i\to A_i\to F_iY$, with $A_0=G(Y)$. The transitions of $F_iY$ are naturally null after smashing with $H$. A specific nullhomotopy is provided by the unit and multiplication of $H$ and the nullhomotopy of $I\to S\to H$. The transitions of $B_i$ are also naturally null after smashing with $H$. Indeed extension of scalars to $H$-modules is symmetric monoidal and preserves homotopy orbits. For $i\ge1$, $H\wedge T_iY$ splits naturally as $(H\wedge Y)\oplus\Sigma(H\wedge F_iY)$ under $H\wedge Y$. The transition restricted to the first summand is the identity when $i>1$ and the map on quotients is null. It therefore factors through the first summand under $H\wedge Y$, allowing any off-diagonal map to that summand. Applying the third extended power in $H$-modules and taking the relative fiber proves the assertion. At $i=1$ the split injection on the first summand already suffices.

For the middle term use the pullback

$$
A'_i=A_i\times_{F_iY}(I\wedge F_iY).
$$

Use the transitions of the two lower towers and $I\wedge(F_iY\to F_{i-1}Y)$ on the last object. After smashing with $H$, these pullbacks split as $(H\wedge B_i)\oplus(H\wedge I\wedge F_iY)$, naturally also for the transitions. Here the nullhomotopy used in the pullback is the fixed nullhomotopy of $H\wedge e$ tensored with $F_iY$. Thus every $A'_i\to A'_{i-1}$ is naturally $H$-null, including as a map of diagrams equipped with their projections onto $I\wedge F_iY$.

We spell out a coherence point. The two maps $e\wedge1,1\wedge e:I\wedge I\to I$ are canonically homotopic over their common augmentation to $S$. Indeed the fiber of $I\to S$ is $\Omega H$ and maps from the connective spectrum $I\wedge I$ to $\Omega H$ form a contractible space. Tensor this homotopy with the trailing factors. Now the maps $A_i\to A'_{i-1}$ furnished by the transition and the tautological lift $F_iY=I\wedge F_{i-1}Y$ commute with the transitions, since the two possible maps on the last object differ precisely by this homotopy over the base of the pullback. Likewise the transition $I\wedge F_iY\to I\wedge F_{i-1}Y$ may use the homotopic left augmentation as its chosen $H$-null map. Its factorization through $I\wedge I\wedge F_{i-1}Y$ is then the identity.

Choose the $H$-nullhomotopies of the middle transitions using the preceding splitting with this chosen nullhomotopy on the last summand. The fiber of $X\to H\wedge X$ is $I\wedge X$. Thus these choices give maps $A'_j\to I\wedge A'_{j-1}$ lifting the transitions, projecting to the specified identity on the last summand. Composing these lifts gives

$$
A_i\to A'_{i-1}\to I^{\wedge(i-1)}\wedge A'_0\to F_{i-1}G(Y).
$$

They form a map of towers under the projections to $G(Y)$, since removing the first $I$ recovers the corresponding transition. Their projections to $F_{i-1}Y$ are the ordinary transitions from $F_iY$. These constructions can be made throughout in the stable functor category. The individual chosen homotopies for adjacent arrows suffice because the indexing tower is freely generated by those arrows. Taking cofibers gives the claimed comparison.

For a partial class use the map of spaces $\Omega^\infty T_i Y\to\Omega^\infty G(T_i Y)$ adjoint to the canonical transformation into $G$, apply the comparison, and project to the cubic summand of $T_{i-1}G(Y)$. The linear component is reduction because the comparison lies over $T_{i-1}Y$. Naturality for $f$ and the triangular matrix of $G(f)$ prove the composition rule. All the spectra functors in the comparison are reduced, so naturality also gives their assembly square. Applied to the section on suspension spectra this is the usual suspension assembly of the cubic summand. The filtration estimate follows by reducing to $T_s$ for a class that vanishes in $T_s$. This proves the lemma.

## The first suspension by polarization

Only within this subsection, $F$ denotes the functor below and $h$ denotes a reduced transfer. Use the comparison for partial Adams lifts above, writing $T_iY=\mathrm{cofib}(I^{\wedge i}\wedge Y\to Y)$. Thus $T_i$ retains filtrations strictly below $i$. At two the same proof applies to $G=P_2(\Sigma^\infty\Omega^\infty)$ without taking an eigensummand. At three use the odd summand of $P_3$ as there. Put $F=\Sigma^\infty\Omega^\infty$, $D_pY=(Y^{\wedge p})_{h\Sigma_p}$, $B^+=D_p S$ and $B=\Sigma^\infty B\Sigma_p$ reduced. Write $\epsilon$ for collapse and $t:B^+\to S$ for the transfer to $\Sigma_{p-1}$ followed by collapse. Let $h=t|_B$. Assembly identifies $\sigma:D_pS\to\Sigma^{-1}D_pS^1$ with the projection $B^+\to B$. At two the unit sphere of the sign representation is free and transitive, and at three use the unit-circle argument below. Thus

$$
h\sigma=t-p\epsilon.
$$

### The identity

For $n>0$, $a\in\pi_n T_iS$, there is a fixed scalar $u\in\mathbb Z_{(p)}^\times$, or its completed version, such that

$$
u(p-1)!\,t_*j_i(a)=-a|_{T_{i-1}}.                         \tag{1}
$$

The argument below for the filtration-seven class at three only needs that $u$ is a scalar. No normalization or independent nonvanishing test for $u$ is needed there.

Take $W=\bigvee_{r=1}^p S$ and the stable diagonal $\Delta:S\to W$ with each projection the identity. For a spectrum $Y$ the composite

$$
F(Y)\xrightarrow{\text{reduced diagonal}} F(Y)^{\wedge p}
       \xrightarrow{\text{counits}}Y^{\wedge p}
$$

factors through $P_pF(Y)$ by the universal property of the polynomial approximation. At three it factors through the odd summand since $-1$ on $Y$ acts as $-1$ on the target. Evaluate at $W$ and apply projection $r$ on factor $r$, giving $m:G(W)\to S$.

Consider the splitting $G(S)\simeq S\vee D_pS$ defined by the space-unit section on $S^0$. The map $mG(\Delta)$ on the first summand is the identity. Indeed the iterated reduced diagonal of $S^0$ is the identity, and each counit on the unit section followed by the corresponding projection is the identity. On the second summand the composite is $mD_p(\Delta)$, using the natural inclusion of the top layer. The map $m$ kills all terms with a missing label, by naturality under inclusion of subwedges. The sole full-support term of $D_p(W)$ consists of the orbit of bijections of the $p$ labels. It identifies with $S$. On this term $m$ is multiplication by a scalar $u$. The projection of $D_p(\Delta)$ to the term is the total transfer $B^+\to S$. In fact before homotopy orbits it is the diagonal from the trivial sphere to the sum indexed by the regular $\Sigma_p$-set. Passing to homotopy orbits is precisely the transfer to the trivial subgroup. By transitivity through $\Sigma_{p-1}$, whose order is prime to $p$, that transfer is $(p-1)!\,t$.

For completeness $u$ is a unit by the cross-effect description of the top Goodwillie derivative. The full-support term of $F(\bigvee Y_r)$ is $\bigwedge_r F(Y_r)$ by the natural stable splitting of a product of based spaces. Its map to $\bigwedge_rY_r$ is the smash of the counits. Multilinearizing gives an equivalence because the counit induces the linearization $P_1 F\simeq\mathrm{Id}$. This is precisely the full-support term of $P_pF$ on the wedge. Equivalently the full-support term of the lower approximation vanishes, and the top homogeneous layer is the functor classified by this multilinearization.

Now apply the partial comparison before projecting from $T_{i-1}G(W)$. The map on positive homotopy groups into that object is additive, and its value on each inclusion of $a$ is killed by $m$, by the missing-label observation. Its value on $\Delta a$ after applying $m$ is thus zero. Naturality for the stable map $\Delta$ and the two component calculations give (1).

### The degree-186 class at three

Take $a=z\in\pi_{186}T_{10}S$ of exact filtration seven. Its image in $T_9$ still has exact filtration seven. The class $\epsilon_* j_{10}(z)\in\pi_{186}T_9S$ has filtration at least six, hence at least seven since the ordinary second page at $(186,6;S)$ is zero and this truncation includes the next layer. Thus $3\epsilon_*j_{10}(z)$ has filtration at least eight. By (1) and $h\sigma=t-3\epsilon$, the class $h_*\sigma_* j_{10}(z)$ cannot have filtration at least eight. The map $h$ has filtration at least one as it is zero on mod-three homology. Hence $\sigma_*j_{10}(z)$ has exact filtration six. This is the required class at the first suspension by assembly. The proof needs no information about the transfer action on individual second-page groups.

The assembly $\sigma:D_3S\to\Sigma^{-1}D_3 S^1$ identifies with the quotient $B^+\to B$. Indeed the Thom description identifies its cofiber calculation with the inclusion of the unit sphere of the two-dimensional reduced permutation representation. Its homotopy orbits have the 3-local homology of a point. The cyclic subgroup acts freely on the circle and the remaining involution acts by reflection on the quotient circle. The assembly therefore has fiber the basepoint summand and $h\sigma=t-3\epsilon$.

## Identifying the Moore class by a local ordinary differential

The following argument uses the Moore algebraic Novikov chart in the archive, at the indicated finite rows only. The filtration shown is ordinary Adams filtration, which is the sum of BP cobar degree and ideal degree in the regraded algebraic Novikov sequence. At internal degree $n+s$, ideal degree $k$ gives top motivic weight $(n+s-k)/2$. Over $\mathbb C$ at the odd prime the motivic Steenrod-algebra calculation is the classical one extended by the polynomial generator $\tau$, of weight $-1$. This applies to the Moore module as well, since its two generators are related by the Bockstein in weight zero. Reduction to the special fiber retains the top-weight generators and kills $\tau$-multiples. At each fixed weight realization is injective on the primary page. See [Wang–Zhang §3](https://arxiv.org/pdf/2305.12630) for the grading on the sphere. We give the extra comparison for Moore spectra below.

**Moore version of the special-fiber comparison.** [Gheorghe–Wang–Xu §9](https://arxiv.org/pdf/1809.09290) proves the comparison for the unit by a tower in the derived category of even BP comodules. The cofiber of multiplication by three on the unit corresponds, by exactness, to $P=BP_*/3=\mathbb F_3[v_1,v_2,\ldots]$. Apply their construction to a relative injective resolution of $P$, with filtration $I^{a-s}$ in cochain degree $s$, using $I=(3,v_1,v_2,\ldots)$. The first criterion of their Proposition 9.2 holds verbatim by their Lemma 9.5 and Proposition 9.6. For the second, their Proposition 9.8 splits the resolution after forgetting comodule structure into the original degree-zero module and contractible pairs. The filtered contractible pairs give zero transition on derived Hom for precisely the same reason as there. The degree-zero module now requires the assertion that

$$
\mathrm{Ext}_{BP_*}(J^a,\mathbb F_3)\longrightarrow
 \mathrm{Ext}_{BP_*}(J^{a+1},\mathbb F_3)
 \quad\text{is zero},\qquad J=(v_1,v_2,\ldots)\subset P.
$$

Use the Koszul resolution on $3,v_1,v_2,\ldots$. After tensoring with $J^a$, the generator for three has zero differential and splits off as an exterior factor. For the other generators use the usual polynomial Koszul complex over $P$. Grade every variable by one for this argument. A cycle with homogeneous coefficient degree $r\ge a+1$ bounds in the full polynomial Koszul complex by exactness, including in homological degree zero because its coefficient degree is positive. A bounding chain of coefficient degree $r-1$ exists by the grading, so it already lies in the complex for $J^a$. This proves zero on Tor, and duality over the field proves the assertion on Ext. Each graded check uses only finitely many variables. The two criteria therefore identify the regraded algebraic Novikov sequence of $P$ with the motivic Adams sequence of the Moore special fiber. In particular the rank and weight arguments that follow use the actual special-fiber spectral sequence. They do not require compatibility of a particular chart basis with products.

Let $z_0$ be the ordinary sphere generator at $(186,7)$. In the audit it has top weight 96 and is unpaired in the sphere special-fiber chart. Its ordinary $d_2$ vanishes by §181.5 of the audit. Let $k_0=v_1 i:S^4\to M$ for the bottom inclusion $i$ and the degree-four Moore self-map. This map has filtration one with $qk_0$ a unit multiple of $\alpha_1$ for $q:M\to S^1$. Its unique symbol at $(4,1;M)$ has weight two and is unpaired on the special fiber. We use $k_0z_0$ for the product of the two primary symbols. It is nonzero because its pinch is $\alpha_1 z_0$, checked below from the cofiber of $\alpha_1$.

The relevant Moore rows of the special-fiber chart are the following. A blank row denotes zero. Only the ranks, weights and displayed arrows are used.

| Stem | Filtration | Top weights | Special-fiber information |
|---|---:|---|---|
| 191 | 0–5 | | |
| 191 | 6 | 98 | unpaired |
| 190 | 8 | 98, 98 | one outgoing $d_5$, one unpaired |
| 190 | 9 | | |
| 190 | 10 | 100 | nonzero $d_2$ to $(189,12)$ |
| 190 | 11 | | |
| 189 | 10–11 | | |
| 189 | 12 | 100, 98, 96 | weight 100 hit by the indicated $d_2$, others unpaired |
| 189 | 13 | 100, 98, 96 | weight 98 hit by the indicated $d_5$ |

Here is the differential argument in detail.

1. At $(190,8)$ the sole possible incoming arrow is $d_2$ from $(191,6)$. Its special-fiber value is zero. Both target generators have weight 98, so the motivic arrow from the top source of weight 98 vanishes, and so does its realization. There are no outgoing $d_2,d_3$ targets.
2. The weight-100 generator at $(189,12)$ is hit by the motivic $d_2$ from $(190,10)$, since the special-fiber arrow is nonzero and only that generator occurs at weight 100. This also eliminates all its $\tau$-multiples on the next page and gives the same nonzero ordinary differential. At weight 98 the only remaining possible target at $(189,12)$ is the weight-98 top generator. If present it maps injectively to the special fiber on page four, since its image is unpaired there. Thus the special-fiber zero $d_4$ from $(190,8)$ implies the motivic and ordinary zero $d_4$.
3. The $(189,13)$ target has no earlier incoming differential. The filtration-eleven and filtration-nine sources vanish, while the filtration-ten source dies by step 2. At weight 98 realization is injective on this target at page five. Indeed it is injective on the primary page and no earlier incoming can kill the image of a surviving representative. By naturality, the nonzero special-fiber $d_5$ therefore gives an ordinary $d_5$ of rank at least one. Moreover every ordinary kernel vector at $(190,8)$ belongs, under the top-weight identification, to the special-fiber kernel.
4. The latter kernel has dimension one. It contains $k_0 z_0$ by multiplicativity of the reduction of the Moore module over the sphere. Both factors on the special fiber are unpaired, and the product is nonzero there because its ordinary value is nonzero and both Moore target symbols have the common top weight 98. No special-fiber incoming occurs through page five. Thus the symbol of any actual Moore class of exact filtration eight in stem 190 is a nonzero scalar multiple of $k_0z_0$.

In particular take the actual $x$ provided by the one-step lift of the audit, so $w=v_1x$ generates the one-dimensional quotient $A/K$. After rescaling, its symbol is $k_0z_0$. This also excludes any incoming ordinary differential to $z_0$ because its product is permanent and nonzero, and the product has no incoming differential. Alternatively, the only potential incoming sphere arrow is $d_2$ from $(187,5)$, whose target has the nonzero product just exhibited. The Leibniz rule would make that product a $d_2$ boundary, impossible.

## Applying the partial invariant to the attaching map

Choose a lift $z\in\pi_{186}T_{10}S$ of the filtration-seven symbol. This exists because the only required outgoing differential beyond the cocycle condition is $d_2$, which vanishes. Here $T_{10}$ contains the layers through filtration nine. The nonzero product just checked rules out earlier incoming boundaries, so $z$ has exact filtration seven.

**The possible filtration-ten correction on $w$.** A filtration-one lift of $k_0$ takes $z$ to a class in $\pi_{190}T_{11}M$. Its symbol agrees with that of the actual $x$ in filtration eight. Their difference has filtration at least nine, and that difference is represented through filtration ten. Hence the zero ordinary group $E_2(190,9;M)$ forces the difference to have filtration at least ten. Consequently

$$
x=k_0 z\quad\text{in }\pi_{190}T_{10}M.
$$

Applying a lift of the filtration-one self-map $v_1$ also gives $w=v_1k_0 z$ in $\pi_{194}T_{11}M$. This precludes any correction from $Q$ in filtration ten, irrespective of when $Q$ dies. The test below uses the first equality, before this last self-map.

Let $X_d=\Sigma^{10-d}D_3 S^d$ and let $j^{(d)}\in\pi_{196}T_9X_d$ be the assembled partial invariant of $z$. The transfer calculation gives exact filtration six at $d=1$. Apply the following finite checks from §4.2 of the audit to the truncated class.

* The assembly $X_1\to X_3$ is onto on homology and removes the two bottom cells, in degrees 13 and 14. This follows from the Thom description, or from the stunted-power identification of §4.2. In the Thom description the two-step assembly multiplies by the Euler class of two copies of the reduced permutation representation. Its restriction to $BC_3$ is a unit multiple of the square of the degree-two polynomial generator, so precisely those two cells are removed. The fiber therefore has the Steenrod module of $\Sigma^{13} M$, with nonzero Bockstein. Its $E_2$ groups in stem 196 through filtration six are the Moore groups in stem 183 and are all zero by the computation below. If the assembled image had filtration at least seven, pass to $T_8$, subtract from the source a lift of the filtration-seven correction using surjectivity on the top layer, and lift the remaining class to the fiber by exactness of $T_8$. It still has filtration six in the source. The fiber's empty slots rule this out. Thus the image still has exact filtration six. The next assembly $X_3\to X_4$ kills its primary symbol.
* The image in $T_9X_4$ has exact filtration seven. If it lay in filtration eight, the last layer $H\wedge F_8X_3\to H\wedge F_8X_4$ would supply a lift of that correction because the homology map is onto. Subtract in the source. Exactness of $T_9$ applied to $S^{17}\to X_3\to X_4$ would lift the adjusted class from $T_9 S^{17}$. In sphere stem 179 there is only one generator in filtrations at most six. Its nonzero ordinary $d_2$ to filtration eight precludes this lift. All these filtrations occur in $T_9$.
* Since $3$ has filtration one, the multiple $3z$ in $T_{10}$ comes from a class in $T_{11}$ of filtration at least eight. The empty ordinary sphere groups in stem 186, filtrations eight and nine, put it in filtration at least ten. Thus $3z=0$ in $T_{10}$ and $3j^{(4)}=0$ in $T_9X_4$. As in §4.2 the primary multiplication by three from filtration seven to eight is the identity in the specified bases. It follows that the nonzero symbol at seven must multiply into an incoming boundary at eight. This inference only needs the truncated tower. The class at seven is represented through eight, so the product has a primary symbol at eight represented through nine by a filtration-one lift of multiplication by three. A zero image through eight means that symbol is an earlier incoming boundary. The possible incoming differentials are determined by the tower through filtration eight, irrespective of later outgoing differentials.
* The audit's bounds on those boundaries apply unchanged. Its $d_2$ image has zero first and third components, its potential $d_3,d_4$ sources have zero such differentials, and the longer sources are empty. Thus in its bases the symbol of $j^{(4)}$ can be taken to be $(0,u,0)$ with $u\ne0$. The matrix to $X_{10}$ sends this representative to $(0,2u,0)$.

Finally $k=\Sigma^6 k_0:S^{10}\to\Sigma^6M$ is realized by a space map in the audit. The equality in $T_{10}$ and the composition rule give

$$
j_{10}(\Sigma^6 x)=(D_3 k)_* j^{(10)}\quad\text{in }\pi_{196}T_9C_6,
 \qquad C_6=D_3(\Sigma^6 M).
$$

The stable maps $D_3k$ and $h:C_6\to F$ of §4.1 each have filtration one. This $h$ is the geometric comparison, unrelated to the reduced transfer used earlier. On the indicated primary symbol their composite is a nonzero vector in filtration nine of $F$, by the row and column of §4.1. To check this on the truncations, first reduce $j^{(10)}$ to $T_8$, where only its filtration-seven leading value matters. A filtration-one lift of $D_3 k$ takes this to $T_9C_6$, agreeing there with the ordinary unshifted map from $T_9X_{10}$. Apply the lift of the geometric $h$ to $T_{10}F$. A change in the filtration-seven representative by a boundary cannot affect the conclusion because the target has no incoming boundaries in filtration nine. In particular this argument does not require that the chosen spherical symbol be extended to a permanent cycle in the full sphere spectrum.

Under the inherited geometric, chart, and stable-group identifications the actual attaching image on $w=v_1x$ is therefore nonzero. It follows that $v=1$ and $c=3+4-1-1=5$. The conclusion uses neither a value for the unresolved spherical BP $d_5$ nor an assertion that the spherical class survives to homotopy.

## Primary cofiber checks

The accompanying program `odd_resolution.cc` computes minimal free resolutions directly from the odd-primary Adem relations through internal degree 206. Its dimensions agree with the required local slots in the audit. It checks the Steenrod basis by the dual Hilbert series, all minimality and differential-square tests on new generators, and the kernel-image dimensions in every included bidegree. The outputs are in `odd.out` and `alpha.out`. To repeat, build with `clang++ -std=c++17 -O3 odd_resolution.cc -o odd_resolution`, then run `./odd_resolution` and `./odd_resolution alpha`.

For the cofiber of $\alpha_1$, the bottom is in degree zero and $P^1$ takes it to the top in degree four. The calculation gives $E_2(189,8;C\alpha_1)=0$, $E_2(189,8;S)=\mathbb F_3$ and $E_2(186,7;S)=\mathbb F_3$. Thus the Ext connecting homomorphism between the last two groups, in the direction of increasing filtration, is onto and hence nonzero. This homomorphism is the filtration-one action of $\alpha_1$.

## The two assembly restrictions used in the last step

In the chosen bases, the assembly from $X_3$ to $X_4$ is onto at $(197,6)$ and has zero third row at $(196,8)$. Naturality forces the third coordinate of every incoming $d_2$ to vanish. The assembly from $X_4$ to $X_{13}$ at $(196,8)$ has row $(2,0,0)$. Its bottom Moore pair $\Sigma^{37} M$ maps onto the source at $(197,6)$. The Moore $d_2$ from $(160,6)$ vanishes because the next Moore $d_2$ from $(159,8)$ is injective. This forces the first coordinate to vanish as well. The same local calculation gives the nonzero Moore $d_2$ from $(179,6)$. In the long exact Ext sequence for the Moore spectrum, the kernel of the bottom-cell map $E_2^{6,185}(S)\to E_2^{6,185}(M)$ is $h_0 E_2^{5,184}(S)$. The latter group is zero since the sphere entry at (stem, filtration) $(179,5)$ vanishes. The source and target at $(179,6)$ both have dimension one. Thus the map is an isomorphism, and naturality gives the required nonzero sphere differential. The sphere entry at $(178,6)$ has dimension one and is not needed for this argument.

The remaining candidate sources in filtrations four and five are $b_0u$ and $h_0b_0u$, where $u$ here denotes the primary class of $X_4$ in $(187,2)$. The chain lifts give nonzero products. As in §4.2, the product factors have zero outgoing targets through page four, and the Leibniz rule excludes a differential from either product on those pages. If a factor or product has already become a boundary, its product class is zero on that page and supplies no differential. The lower source slots are empty. Finally the matrix from $X_4$ to $X_{10}$ in filtration seven is

$$
\begin{pmatrix}0&0&0\\2&2&0\\2&0&0\end{pmatrix}.
$$

The middle coordinate is therefore nonzero on the line forced by the preceding restrictions. Together with the geometric comparison and the permanent target this gives $v=1$, hence $c=5$ under the stated inputs.

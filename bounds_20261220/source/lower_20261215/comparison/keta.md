# The bottom η obstruction vanishes

Work at two with the [degree-61 class](../geometry/x61.md) chosen by the [mixed-cell construction](../literature/kD.md). With the Adams and looped tower comparisons used there, one has
\[
                         x_{61}\eta_{61}\sigma_{62}=0\in\pi_{69}S^3 .
\]
Thus \(x_{61}\sigma_{61}\eta_{68}=0\) by the stable commutation rule on the source spheres. This calculation leaves the obstruction on the **top** Moore cell separate.

Use \(P_n=S^n\cup_2 e^{n+1}\), bottom map \(i_n\), pinch \(p_n\), \(w_n=[\iota_n,\iota_n]\) and \(w:S^{63}\to P_{32}\) the Moore lift of \(\theta_4\). The Moore operation \(\eta_M\) is the suspension realization of \(\eta\wedge M\). Write \(x^+:S^{28}\to BS^3\) for the adjoint of \(x:S^{27}\to S^3\). We use the [factorization for the order argument](../geometry/order_full.md)
\[
 P_{31}\xrightarrow{v'} A=\Sigma B\xrightarrow{k_0} W,\qquad
 B=S^{27}\cup_{2\nu}e^{31},\quad k_0v'=\Sigma v ,
\]
with \(v'\) given by \(\nu_{28}\) on the bottom, identity on top. Put \(j:S^{28}\to A\), \(q:A\to S^{32}\) and \(k=Yk_0\), so \(kj=x^+\).

### Computing η before σ

Use the intermediate complex \(R'=A\cup_{[j,j]\nu}e^{59}\). There are maps
\[
 D=P_{31}\cup_{[i_{31},i_{31}]}e^{62}\xrightarrow{r}R'\longrightarrow R
\]
under \(v'\) and \(k_0\), with quotient maps \(\nu\) and identity. Use the ordered attaching maps and homotopies of [the mixed-cell construction](../literature/kD.md), replacing the bottom map \(i\) there by \(j\) at the intermediate step. The two ordered maps of the smash factors compose to \(\nu_{27}\wedge\nu_{27}\) before suspension. This gives the same map to \(R\) and makes \(D\to R'\to J(A)\) the restriction of \(J(v')\). The map \(R'\to J(A)\) uses the ordinary bottom James square on \(S^{28}\).

Take \(u:S^{62}\to D\) lifting the adjoint of \(w\) as in that construction, and write \(\ell:P_{31}\to D\) for the inclusion. Set
\[
 d=u\eta-\ell\eta_M w\in\pi_{63}D,\qquad
 \Delta=w\eta-\eta_M Ew\in\pi_{64}P_{32}.
\]
Under \(D\to J(P_{31})\) the image of \(d\) is adjoint to \(\Delta\). The quotient of \(rd\) in \(S^{59}\) vanishes by \(\nu\eta=0\). Thus \(rd\) lifts to \(b:S^{63}\to A\) with
\[
                               Eb=(Ev')\Delta .
\]
Here and below the map of a pair to its quotient is an isomorphism on relative homotopy in the degrees used by Blakers–Massey. The first relative cells for this step are in degree 59 and \(A\) is 27-connected. Also \(qb\) is torsion since \(q\) extends to \(R'\) and \(d\) is torsion.

The second term of \(d\) contributes \(Y(\Sigma v)\eta_M w\) to the adjoint of \(x_{61}\eta\). In the stable range \(v\eta_M:P_{31}\to L\) kills the bottom by \(\nu\eta=0\), so factors through \(S^{32}\). This sphere map lifts into \(S^{26}\vee S^{27}\) by \(\pi_4^S=0\). Its only possible contribution is \(\nu^2\) into \(S^{26}\), by stems 5 and 6. Thus the adjoint contribution desuspends to zero or \(\pm t\nu_{26}^2(\theta_4)_{32}\). In either case it is zero after \(\sigma\) by [the unstable degree-69 calculation](../root/theta4.md). It remains to kill \(kb\sigma\).

### A mixed James boundary

The stable image of \(\Delta\) vanishes by naturality of sphere multiplication. Hence \(E^2\Delta=0\) by Freudenthal, and \(E\Delta\) is a multiple of \(i_{33}w_{33}\) from the bottom James square. Use \(E\tau_{2n}=w_{2n+1}\), \(H\tau_{2n}=(n-1)\eta\) from [Golasiński–Mukai, equation (4.3)](https://arxiv.org/pdf/math/0408256#page=15). Thus
\[
 \Delta=e\, i_{32}\tau_{32}+P\beta,\qquad
 \beta:S^{65}\longrightarrow P_{32}\wedge P_{32},\quad e\in\{0,1\}.
\]
Here \(P\) is the relative boundary of the James pair, using the smash square as quotient through this range. All such uses below are below the first triple cell and within Blakers–Massey range. No value of \(e\) is needed.

Put \(U=EA=S^{29}\cup_{2\nu}e^{33}\), \(V=Ev'\), \(i=Ej\). We claim that \(P(V\wedge V)\beta=0\). Represent \(\beta\) in the 65-skeleton and use the induced map into \(T= (U\wedge U)^{(65)}\) with cells in dimensions \(58,62,62\). Write \(\xi:S^{65}\to T\) for this composite. The two relative degrees of \(\beta\) on the mixed cells, ordered bottom-top and top-bottom, have form \((a,-a)\). Indeed each cellular boundary into the 64-cell is \(+2\). The projected components of \(\xi\) on the mixed cells are consequently \((-a\nu,-a\nu)\). This sign uses \(1_{33}\wedge\nu_{29}=\nu_{62}\) and \(\nu_{29}\wedge1_{33}=(-1)^{33\cdot3}\nu_{62}\) in stable stems.

Choose \(\widetilde\nu:S^{36}\to U\) pinching to \(\nu\), possible since \(2\nu^2=0\). The map \(z=i\wedge\widetilde\nu:S^{65}\to T\) has components \((\nu,0)\). Interchange \(s:T\to T\) sends this pair to \((0,-\nu)\) by the sign on \(S^{29}\wedge S^{33}\). Exactness for the bottom cell of \(T\) now gives
\[
                \xi=-a(z-sz)+(i\wedge i)m\sigma
\]
for some integer \(m\). All smash groups here are in stable range. The James boundary of \(z-sz\) is zero by swapping the factors of the product pair before folding the wedge. The swap fixes the fold and induces interchange on its quotient.

To check \(m\) is even, use the coefficient of \(Sq^8\) from the 58-cell to the 66-cell in the mapping cone of a map \(S^{65}\to T\). This is additive by attaching two cones at once and using the pinch on the attaching sphere. It is unchanged by \(s\) and takes value one on \((i\wedge i)\sigma\) by restriction to the bottom cell. On \(\xi\) it is zero since the map of cones from the chosen skeletal representative of \(\beta\) has degree one on top and its source has no 58-cell. Therefore the remaining boundary is \(i w_{29}m\sigma=0\), since \(2w_{29}=0\). This proves the claim.

### Back to the bottom sphere

Consequently \(Eb=e\,i\nu_{29}\tau_{32}\). Take \(c:S^{63}\to S^{28}\) with \(Ec=\nu_{29}\tau_{32}\), possible by EHP since \(H(\nu_{29}\tau_{32})=\pm\nu^2\eta=0\) by naturality in the suspended map \(\nu_{29}\). Then \(b-ejc\) is in the kernel of \(E\) on \(A\), so
\[
                       b-ejc=[1_A,1_A]\Sigma\zeta,
                 \qquad \zeta:S^{62}\to B\wedge B.
\]
This is the second James attachment after desuspending the smash representative twice. Pinching into \(S^{32}\) sends this Whitehead product to \(w_{32}\) times the top degree of \(\zeta\). The result \(qb\) is torsion, whereas \(w_{32}\) has infinite order. Hence the degree is zero. The mixed 58-cells contribute nothing by \(\pi_4^S=0\), so \(\zeta\) comes from the bottom 54-cell.

We use \(\pi_8^S\sigma=0\), as in [the sphere calculation](../literature/keta.md). Indeed \(\eta\sigma^2=0\), and \(\langle\nu,\eta,\nu\rangle\) contains \(\eta\sigma+\epsilon\) by [Isaksen–Wang–Xu, Example 2.21](https://www.numdam.org/item/10.1007/s10240-023-00139-1.pdf#page=22). Multiplication by \(\sigma\) shuffles this bracket into \(\nu\langle\eta,\nu,\sigma\rangle=0\) since \(\pi_{12}^S=0\). This kills the two generators. Thus
\[
                         kb\sigma=e\,x^+ c\sigma .
\]

Now \(E^2(c\sigma)=\nu_{30}w_{33}\sigma=\pm w_{30}\nu^2\sigma=0\). Twice applying the EHP kernel description gives
\[
 c\sigma=\tau_{28}\delta+w_{28}\gamma,\qquad
 \delta\in\pi_{14}^S=\langle\sigma^2,\kappa\rangle,\quad
 \gamma\in\pi_{15}^S.
\]
The Hopf invariant on the left vanishes by \(\pi_8^S\sigma=0\). Therefore \(\eta\delta\pm2\gamma=0\). The [stable chart](keta.json) in stem 15 has a connected five-layer \(h_0\)-tower from filtration 4 and the separate \(\eta\kappa\) in filtration 5. In particular the latter is indivisible, since the only filtration-four symbol doubles to the other filtration-five class. It follows that \(\delta\) is zero or \(\sigma^2\), and \(\gamma\) is a sum of multiples of \(\eta\kappa\) and \(16\rho\) for an order-32 generator \(\rho\).

The [vanishing of the entire operation out of degree 55](../geometry/q_sigma.md) kills \(x^+\tau_{28}\delta\). The exponent-four theorem for the [two-primary groups of \(S^3\)](../../work/exponent/README.md) kills \(x^+w_{28}16\rho\). Finally the adjoint of \(x^+w_{28}\eta\kappa\) is the commutator on \(x\wedge x\) precomposed by \(\eta\kappa\). Factor \(x\wedge x=(x\wedge1_3)(1_{27}\wedge x)\). The first composite on the source side is \((E^{27}x)\eta\kappa\), which vanishes by the following lemma. This completes the bottom η calculation.

### The remaining Samelson term

**Lemma.** Every \(y\in\pi_{55}S^{30}\) satisfies \(y\kappa=0\in\pi_{69}S^{30}\) at two.

For the finite chart checks run `sh replay_keta.sh | diff - keta.json` in this directory. The [certificate](keta.json) uses the same [primary suspension comparison](../bockstein/ehp.md) and stable chart as [the degree-69 sphere test](../root/theta4.md). See also the [stable Adams data](https://github.com/pouiyter/morestablestems/blob/280a6c0d9b9d20dabbbf5b32ab807943cb64b123/Adams-classical-Einfty.csv#L24-L114).

In relative stem 25 on \(S^{30}\) all \(E_2\) groups below filtration 12 die by \(d_2\). The stable chart arrows are \(109\to118\), \(108\to117\), \(116\to124\), \(123\to136\). The lambda algebra agrees with its stable version throughout the necessary neighboring stems, since a word in stem at most 27 has every index below 30. Hence \(y\) has filtration at least 12. Composition with \(\kappa\) adds at least 4 by the ordinary mod-two Adams filtration. Equivalently one can compose the corresponding factorizations through maps zero on reduced mod-two homology, using the full unstable Adams resolution. The right factor is deep in stable range.

Stabilization is injective on \(F^{16}\pi_{69}S^{30}\). Indeed the second page in degree 69 from filtration 15 has dimensions \(1,1,2,1,1,1\) in filtrations 15 through 20, mapping isomorphically to the stable second page. The finite check through filtration 47 suffices by the lambda-algebra cutoff used in [the sphere test](../root/theta4.md). The first two lines support \(d_2\) by stable arrows \(298\to310\) and \(309\to319\). One class at 17 is hit by \(d_4\) from a lift at degree 70 and filtration 13 of stable class 285. That lift exists by the checked suspension row. Its possible earlier targets vanish on the required pages or map injectively to the stable targets, and naturality prevents earlier incoming differentials. The filtration-17 comparison remains an isomorphism up to this \(d_4\), as the stable target has full dimension two up to that page. The four remaining stable classes survive, so comparison is injective on the associated graded and hence on the stated filtration by separatedness.

Finally \(e_{\mathbb C}\) is injective on \(F^{16}\pi_{39}^S\). The four surviving symbols there form a connected \(h_0\)-tower starting at 17. By [the image-of-\(J\) theorem](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.pdf#page=478) there is an order-16 element \(r\) detected with that order by the complex \(e\)-invariant in stem 39. The lower filtrations are 3, 4, 5, 7, 9 with zero visible \(h_0\) actions. Hence \(8r\in F^9\). The filtration-nine symbol has a visible nonzero \(\eta\) product (chart \(245\to261\)), whereas \(8r\eta=0\). Thus \(8r\in F^{17}\), so the unique order-two element in the high cyclic group is detected, giving injectivity.

The stable class of \(y\kappa\) has zero complex \(e\)-invariant. A bottom \(K\)-theory generator extends to \(C(y)\) since \(\widetilde K^0(S^{55})=0\). Pull it back along \(C(y\kappa)\to C(y)\). Its top Chern-character component vanishes since \(C(y)\) has no degree-70 cohomology. This proves stable vanishing in filtration 16, hence the claimed unstable vanishing.

# A derivation identity for stable right factors in a finite range

This optional argument establishes some right-product constraints from the two secondary complexes themselves. It uses the *algebraic* comparison products in the primary resolutions. Thus for these constraints it is unnecessary to additionally identify a geometric composition pairing or choose bases in a lambda-algebra calculation.

Let \(x\) have absolute stem \(m\) and filtration \(s\) in the unstable Adams calculation for \(S^3\). Let \(y\) have stable stem \(r\ge0\) and filtration \(j\ge1\) in the ordinary mod-2 Adams calculation for the sphere. Sufficient conditions for the following argument are
\[
 s\ge1,\qquad m+s\ge r+j+1,\qquad m\ge r+3 .
\]
Use \(d_2\) for the actual differentials in the respective spectral sequences. For the comparison products defined below,
\[
 d_2(xy)=(d_2x)y + x(d_2y). \tag{1}
\]
In particular the right side is in the image of the incoming differential at absolute stem \(m+r-1\) and filtration \(s+j+2\), even when the computation has not constructed the source group at \(m+r\).

## Truncation and comparison

Set \(h=m+s\) and \(T=h+r+j+1\). Write \(P_i\) here for filtration \(s+i\) of the minimal unstable resolution, and \(Q_i\) for filtration \(i\) of a minimal ordinary stable sphere resolution. First take the tail \(P_i\) for \(i\ge0\). In that tail keep the subcomplex on generators of absolute stem at most \(m+r\) and quotient by generators of stem \(<m\). These are valid operations because a primary resolution differential cannot increase the stem. Work through internal degree \(T\). Every remaining generator has degree \(u\ge h\), so the free unstable module on it agrees with the ordinary free \(A\)-module in this range. Indeed \(T-u\le u\) and there is no instability relation in operation degrees at most \(u\). Treat this truncated complex as an ordinary free complex in those degrees.

Write \(C\) for the Milnor-section lift of the unstable primary differential and \(B\) for that of the ordinary stable differential. Products of maps here are written as compositions of maps of **left** free modules. Thus if \(U\) carries a source generator to \(a\) times a middle generator and \(V\) carries that generator to \(b\) times an output generator, the coefficient of \(VU\) on this path is \(ab\). This is also the convention for matrices with one track factor. In this paragraph bars signify projection to \(A\). Lift the cochain \(x\) by an ordinary primary chain comparison
\[
 \bar F_i:P_i\longrightarrow\Sigma^h Q_i,\qquad
 \bar B\bar F=\bar F\bar C .
\]
It exists in this range by freeness and exactness of the target resolution, using any initial lift of \(x\) through its augmentation. The usual homotopy comparison argument makes the scalar evaluations independent of the lift. All choices on a generator are made in its degree, so truncation is harmless. Define \(xy\) by evaluating \(y\) on \(\bar F_j\), and \(x(d_2y)\) similarly on \(\bar F_{j+2}\). For \(d_2x\) the analogous comparison starts at \(P_2\) with target \(\Sigma^{h+1} Q_0\) and lower stem cutoff \(m-1\). The free-module range is still adequate since the new generators have degree at least \(h+1\). This is precisely the primary comparison definition of these products.

## The secondary obstruction to the comparison

For the unstable complex use the simultaneous pair tracks \(H_C\) proved to exist in the secondary-equations note. For the stable complex use the usual secondary resolution with pair tracks \(H_B\), as in [Baues–Jibladze, §§3, 6 and 8](https://arxiv.org/pdf/math/0407045), transported to Nassau's algebra. Equivalently these tracks come directly from the minimal ordinary Adams tower. Both satisfy
\[
 \partial H_C=C^2,\qquad C H_C=H_C C
\]
and similarly for \(B\), where on the unstable side the equalities are asserted only at the entries actually used. Both sets of scalar kernels detect the respective \(d_2\). The pair tracks in what follows are from the original complexes. One must not impose new coherence conditions at the cutoffs.

Choose lifts \(F\) of the comparison and tracks \(G_i\) with
\[
 \partial G_i=B_i F_i-F_{i-1} C_i\quad(i\ge1).
\]
These exist because the primary squares commute. Extend \(F,G\) by zero on the generators below stem \(m\), where the right hand sides are also zero. Define
\[
 \Xi_i =
 H^B_{i+2} F_{i+2}
 - B_{i+1} G_{i+2}
 - G_{i+1} C_{i+2}
 - F_i H^C_{i+2}\, .
\]
We require \(\Xi_i\) on generators of \(P_{i+2}\) of stem at most \(m+r-1\) and internal degree at most \(T\), for \(0\le i\le j\). The differential of this expression is zero by substitution. The kernel of the crossed-algebra differential is \(\Sigma A\), so \(\Xi_i\) is a primary map into \(\Sigma^{h+1}Q_i\). It vanishes on all generators below stem \(m-1\) by degree. Moreover
\[
 B\Xi-\Xi C
 = H_B\partial G - (\partial H_B)G
   +G(\partial H_C)-(\partial G)H_C
 =0 .
\]
Here the first equality uses the two triple coherences, and the second uses the crossed-algebra identity \((\partial a)b=a(\partial b)\) from [Nassau, Theorem 1.1 and the definition following it](https://arxiv.org/pdf/1011.2471). On the kernel, multiplication by lifted matrices factors through their primary projections.

To verify the range in these substitutions, the sole unstable triple coherence is multiplied on the left by \(F_{i-1}\). Hence its output generator in resolution order has stem \(v\ge m\) and its input stem is \(w\le m+r-1\). In the topological order the equation goes from \(v\) to \(w\). Thus its parameter \(D=w-v+2\) is at most \(r+1\), and \(v\ge m\ge D+2\) by the sharper stable range in the secondary-equations note. Terms with \(D<1\) vanish by degree. The needed intermediate stems lie between \(m-1\) and \(m+r\). A pair track can increase the stem in resolution order by at most one, so \(F\) and \(G\) are defined everywhere needed. In particular the calculation keeps the extra top stem for the comparison before restricting the domain of \(\Xi\). All internal degrees stay at most \(T\), since the kernel shift and every primary degree have been included in the formula. This is a statement about the full actual resolution in the specified finite range. It does not require that every entry used to prove the abstract identity has been explicitly computed.

## Evaluation on generators

After the augmentation at \(Q_0\), \(\Xi_0\) represents \(d_2x\). In fact, on a scalar entry of the kernel (underlying internal degree difference one), neither \(BG\) nor \(GC\) contributes, because the primary differentials have positive degree and \(G\) has no degree-zero term. The term \(H_B F_2\) cannot contribute at \(Q_0\), since the smallest generator of \(Q_2\) has degree at least two. The remaining term \(F_0 H_C\) is the evaluation of \(x\) on the scalar \(d_2\) entries. Signs in the kernel agree over \(\mathbb F_2\).

Therefore \(\Xi\) is a primary comparison lift of \(d_2x\) on the required subcomplex. Evaluating \(y\) on \(\Xi_j\) gives \((d_2x)y\). At the same scalar entries the middle two summands still vanish, \(H_B F_{j+2}\) evaluates to \(x(d_2y)\), and \(F_j H_C\) evaluates to \(d_2(xy)\). This proves (1).

The simpler version of the stable-range proof gives the statement for \(m\ge r+10\) with the same internal-degree condition. For \(s=0\) on \(S^3\) there is just the fundamental class at \(m=3\), so under \(m\ge r+3\) only \(r=0\) is possible. Then (1) is tautological since all differentials in question have zero targets in absolute stem two or stable stem minus one.

When using an external table of stable \(d_2\) values one must also identify its coordinates with the computed stable resolution or use a calculation invariant under the possible changes of stable basis.


## First positive-degree comparison and hidden multiplication by two

Here is a refinement involving stable factors killed by the ordinary \(h_0\) action. Keep the notation above, write \(A_U,A_Q\) for the degree-one primary coefficient matrices on the unstable and stable sides, and \(D_U,D_Q\) for their \(d_2\)'s. Write \(T_U,T_Q\) for the degree-one coefficients of the correction \(V\) in the respective secondary resolutions, as in the hidden-extension note. The stable-side \(T_Q\) here is a coefficient of that secondary resolution. If it is not uniquely known, its uncertainty must be retained. Assume
\[
 s\ge1,\quad j\ge1,\quad m\ge r+4,\quad m+s\ge r+j+2,\quad
 A_Q y=0.
\]

Define \(\Gamma(x,y)\) in absolute stem \(m+r+1\) and filtration \(s+j\) as follows. Use the ordinary comparison \(\bar F_j\) for \(x\) in internal degree \(h+r+j+1\). Take its \(Sq^1\)-coefficients on the \(Q_j\) generators of degree \(r+j\) and apply the functional \(y\) to these coefficients. In contrast with \(xy\), this reads one higher source degree in the same comparison. Then
\[
 \begin{aligned}
 T_U(xy)+D_U\Gamma(x,y)
 &\equiv \Gamma(D_Ux,y)+\Gamma(x,D_Qy)+x(T_Qy)
                 \pmod{\operatorname{im} A_U}.
 \end{aligned} \tag{2}
\]
In particular if \(m+r=200\),
\[
 T_U(xy)\ \equiv\
 \Gamma(D_Ux,y)+\Gamma(x,D_Qy)+x(T_Qy)
 \pmod{\operatorname{im} A_U+\operatorname{im}D_U}, \tag{3}
\]
where both images are taken in absolute stem 200 and filtration \(s+j+2\). The terms on the right of (3) require unstable resolution generators only through stem 200. The omitted term in (2) is an incoming differential on a class in stem 201.

### Independence of the primary comparison

For two choices of \(\bar F\), a primary chain homotopy gives their difference as \(\bar B K+K\bar C\). In degree one only the degree-zero coefficients of \(K\) can occur. Pairing with \(y\), the first term vanishes because \(A_Q y=0\), and the second term is in the image of \(A_U\). Thus \(\Gamma(x,y)\) is well-defined modulo that image. The same argument applies to \(\Gamma(x,D_Qy)\) by ordinary commutation of \(D_Q\) and \(A_Q\). Also \(D_U\) preserves \(\operatorname{im}A_U\). The scalar primary comparison identity in degree one gives \(A_U(xy)=x(A_Q y)\), so \(xy\) belongs to the required raw kernel. For the same reason an ambiguity in \(T_Qy\) in \(\operatorname{im}A_Q\) changes \(x(T_Qy)\) only by \(\operatorname{im}A_U\).

### Proof of (2)

Use the comparison obstruction \(\Xi\) above, now through total internal degree \(h+r+j+2\) and on inputs up to stem \(m+r\), allowing comparisons through stem \(m+r+1\). The required unstable triple gaps satisfy \(D\le r+2\), which explains the two strengthened inequalities. The same proof gives a comparison lift \(\Xi\) of \(D_Ux\). Read its entries at \(P_{j+2}\) generators of degree \(h+r+j+2\), paired with \(y\) on the \(Q_j\) generators of degree \(r+j\). In the crossed algebra this is total degree two, so its kernel part is an ordinary operation of degree one. On the one hand, the result is \(\Gamma(D_Ux,y)\) modulo \(\operatorname{im}A_U\).

For the other hand project each summand of \(\Xi\) onto the kernel along the section \(u\). Concretely this additive projection takes \(a\in D_1\) to \(a-u(\partial a)\). Its restriction to the kernel is the identity.

* In \(H_B F_{j+2}\), total-degree two of \(H_B\) with degree zero of \(F\) contributes \(x(T_Qy)\). Total-degree one of \(H_B\) with degree one of \(F\) contributes \(\Gamma(x,D_Qy)\). The degree-one entries of \(H_B\) are pure kernel scalars by minimality. A degree-zero coefficient of \(F\) acts by its ordinary scalar, so it does not change the chosen splitting.
* The analogous terms in \(F_j H_C\) are \(T_U(xy)\) and \(D_U\Gamma(x,y)\). Again the primary coefficient of degree zero acts by its scalar.
* In \(B G_{j+2}\) and \(G_{j+1} C\) both factors must have total degree one. The degree-zero part of \(G\) vanishes because its boundary in that degree is zero and \(\ker\partial\) starts in degree one. On the first term pairing with \(y\) first gives \(A_Q y=0\), since the right action on \(D_1\) factors through the primary algebra. In the second term an entry of \(C\) is a multiple of \(Sq^1\) acting on the left of an entry \(g\in D_1^1\). The kernel projection of \(Sq^1 g\) is \(\epsilon(g)\,Sq^1\) in \(\Sigma A\) for an additive scalar functional \(\epsilon\), since \(A^1=\mathbb F_2 Sq^1\). Consequently the entire term lies in the image of \(A_U\). This includes the contribution of \(\mu_0 Sq^1\), since \(Sq^1\mu_0=\mu_0 Sq^1+1\).

Adding gives (2) over \(\mathbb F_2\). If \(D_Qy=0\) and the stable group in stem \(r\) and filtration \(j+2\) is exhausted by the image of \(A_Q\), equation (3) reduces simply to \(T_U(xy)\equiv\Gamma(D_Ux,y)\) modulo ordinary and incoming images. The formula uses no unknown right product at stem 201.


## Companion identity when the left factor is killed by \(h_0\)

Instead suppose \(A_U x=0\), with the same bounds \(m\ge r+4,\ m+s\ge r+j+2\) as in (2). No condition on \(A_Q y\) is needed here. For a stable right class \(y\) we define a second comparison \(\Lambda(x,y)\), again one stem above \(xy\), and prove
\[
 T_U(xy)+D_U\Lambda(x,y)\ \equiv\
 (T_Ux)y+\Lambda(D_Ux,y)+\Lambda(x,D_Qy)
 \pmod{\operatorname{im} A_U}. \tag{4}
\]

### Coefficients in a Moore module

Let \(M\) now denote the stable cofiber of \(2:S^0\to S^0\), and \(N=H^*M\), with basis \(e_0,e_1\) in degrees zero and one and \(Sq^1 e_0=e_1\). For a target resolution as above the cohomology with coefficients in \(\Sigma^{m+s}N\) is the Moore-source group of the hidden-extension note. In filtration \(s\) it has elements \((x,[z])\) with \(A_Ux=0\), \(z\) in stem \(m+1\) modulo ordinary \(A_U\) images. This also follows directly by applying Hom to the resolution, since the only differential entry acting nontrivially on the module is \(Sq^1\). Its secondary differential is
\[
 \mathcal D_U(x,[z])=(D_Ux,[T_Ux+D_Uz]).
\]
The same calculation is valid for a stable target using its ordinary stable Adams tower. In the stable case the proof simplifies, since no stable-range passage is needed.

Take a minimal ordinary free resolution \(R_*\) of \(N\), writing \(A_R,D_R,T_R\) for its operation matrices. In particular \(R_0=A\), \(R_1\) has no generator in degree less than two since \(Sq^1\) acts nontrivially on \(e_0\), and \(R_2\) starts in degree at least three. For \(X=(x,[z])\) choose a primary comparison into \(\Sigma^h R_*\) lifting this coefficient cocycle. Pairing with \(\alpha=(a,[b])\in\operatorname{Ext}_A^j(N,\Sigma^{r+j}N)\) by ordinary chain comparison defines \(X*\alpha\). Its bottom component uses the degree-zero coefficients of the comparison paired with \(a\). Its top component uses the degree-one coefficients paired with \(a\), plus the degree-zero coefficients paired with \(b\) at the next internal degree. Here \(A_Ra=0\).

The same obstruction \(\Xi\), with \(R_*\) in place of \(Q_*\), gives
\[
 \mathcal D_U(X*\alpha)=(\mathcal D_U X)*\alpha + X*(\mathcal D_R\alpha). \tag{5}
\]
We spell out why no new comparison theorem is required. The crossed-algebra proof that \(\Xi\) is a chain comparison is unchanged. Its augmentation at \(R_0\) detects both the scalar and the \(Sq^1\) component. For the scalar it gives \(D_Ux\) as before. In total degree two the term \(H_B F_2\) is absent because \(R_2\) starts in degree three. The term \(B G_2\) is absent because \(R_1\) starts in degree two and \(G_2\) has positive total degree. The term \(G_1 C\) is in the ordinary image and \(F_0 H_C\) gives \(T_Ux+D_Uz\), by the same kernel projection as in (2). Thus the augmented comparison represents \(\mathcal D_U X\). One can use its actual augmentation as a cocycle representative. If the chosen comparison into \(R_0\) is changed by a boundary after augmentation, the primary comparison product on cohomology is unchanged by the standard chain homotopy argument. At \(R_j\), evaluation on the pair \((a,[b])\) again kills the comparison-track contributions, since \(A_Ra=0\). The \(H_B F\) terms read the product with \((D_Ra,[T_Ra+D_R b])\). The \(F H_C\) terms apply \(\mathcal D_U\) to the two components of the primary product. This proves (5). All needed internal degrees and stem intervals are the same as for (2).

### The right action of an ordinary stable class

Tensoring a stable extension with \(N\) using the Cartan diagonal gives
\[
 \Delta y\in\operatorname{Ext}_A^j(N,\Sigma^{r+j}N).
\]
It commutes with the ordinary stable second differential in the form \(\mathcal D_R(\Delta y)=\Delta(D_Q y)\). Indeed smash an ordinary Adams tower of the sphere with the finite spectrum \(M\). Its transitions remain mod-2 homology null, and its quotients are wedges of suspensions of \(H\) since they are \(H\)-modules. This gives an Adams resolution of \(M\), with cohomology resolution \(Q_*\otimes N\) by the Künneth isomorphism and Cartan formula. Smashing representatives of maps from the sphere with \(M\) gives a map of exact couples, and at the primary level it is exactly tensoring cochains with the identity of \(N\). Comparison to the minimal Adams resolution of \(M\) gives the stated naturality on \(E_2\).

Define the top component of \((x,0)*\Delta y\) to be \(\Lambda(x,y)\). The bottom is \(xy\), by the projection \(N\to\mathbb F_2\). On a top-only input \((0,[z])\) the output is \((0,[zy])\), by the inclusion \(\Sigma\mathbb F_2\to N\). Both assertions follow from naturality of tensoring comparison maps. Applying (5) with \(\alpha=\Delta y\) proves (4). These definitions require only primary chain comparisons, and \(\Lambda\) is taken modulo the ordinary image. Tensoring preserves Yoneda products, giving the useful identity
\[
 \Lambda(x,y_1y_2)=\Lambda(xy_1,y_2)+\Lambda(x,y_1)y_2
                   \pmod{\operatorname{im} A_U}
\]
whenever the indicated comparisons lie in range.

### A direct formula for \(h_i\)

Put \(a=2^i\). For \(y=h_i\), \(\Lambda_a(x)=\Lambda(x,h_i)\) has an especially simple representative. In the primary differential out of a generator of internal degree \(h+a+1\), pair with \(x\) on generators of internal degree \(h\), retaining the coefficient \(v\in A^{a+1}\). The desired scalar is
\[
 \big\langle v,\xi_1^{a+1}\big\rangle .
\]
To check this use \(Q_*\otimes N\) in the primary comparison. In filtration zero lift \(x\) to copies of \(1\otimes e_0\). In the degree-one chain comparison the top component of the differential to be lifted is \(\kappa(v)\otimes e_1\), by the Cartan formula. Here \(\kappa\) is contraction by \(\xi_1\). Evaluating the stable \(h_i\)-functional on that lift pairs \(\kappa(v)\) with the primitive \(\xi_1^a\), proving the formula. In admissible words this is the coefficient of \(Sq^2\) for \(a=1\), and the sum of coefficients of \(Sq^{a+1}\) and \(Sq^a Sq^1\) for \(a\ge2\). Indeed the possible word entries under the iterated coproduct of \(\xi_1^{a+1}\) split the binary digits of \(a+1\) among the positions. For \(a\ge2\) only the indicated two admissible patterns occur.

Since \(xh_0=0\), one has \(\Lambda_1(x)=xh_1\), and for \(D_Q h_i=h_0h_{i-1}^2\) the product rule yields \(\Lambda(x,D_Q h_i)=(xh_1)h_{i-1}^2\). Thus in total absolute stem 200 equation (4) specializes, for \(i\ge1\), to
\[
 T_U(xh_i)\ \equiv\ (T_Ux)h_i+\Lambda_{2^i}(D_Ux)
 +\begin{cases}
  0,&i\le3,\\
  (xh_1)h_{i-1}^2,&i\ge4
 \end{cases}
 \pmod{\operatorname{im} A_U+\operatorname{im}D_U},
\]
using the ordinary stable values of \(D_Q h_i\) from [Adams’s theorem as stated in Theorem 1.2 here](https://link.springer.com/article/10.1007/s00222-024-01298-6) for \(i\ge4\) and the Hopf maps for \(1\le i\le3\). As in (3) the omitted term is the incoming differential on a class at stem 201. If one has only a subspace of known incoming boundaries, that subspace alone cannot replace the full ambiguity in this identity.


## Optional check on stable correction ranks

The stable cofiber \(M\) satisfies \(D M\simeq\Sigma^{-1}M\) under Spanier–Whitehead duality, by dualizing the cofiber sequence of the degree-two map. Thus the stable Moore-source spectral sequence for the sphere in stem \(r\) and filtration \(j\) agrees with that for the Moore target in stem \(r+1\) and filtration \(j\). This holds at the tower level by applying \(D M\wedge(-)\) to a sphere Adams resolution. The resulting tower is again an Adams resolution, by the same argument used for \(\Delta y\).

In this paragraph the notation \(U_f(k),A_f(k),D_f(k),T_f(k)\) refers to the ordinary **stable sphere** matrices, in filtration \(f\) and stable stem \(k\). If \(R_{r+1,j}\) is the rank of the stable Moore-target second differential, put \(K=\ker A_j(r)\), and \(C=\operatorname{im}A_{j+1}(r)\subset U_{j+2}(r)\). The Moore-source formula gives
\[
 \begin{aligned}
 R_{r+1,j}
  &=\dim D_j(r)K\\
  &\quad+\dim\big((\operatorname{im}D_j(r+1)+C)/C\big)\\
  &\quad+\dim\Big(\big(T_j(r)(K\cap\ker D_j(r))+
             \operatorname{im}D_j(r+1)+C\big)/
             \big(\operatorname{im}D_j(r+1)+C\big)\Big).
 \end{aligned}
\]
Indeed project the image first onto its bottom component and then inside the remaining top component remove the image of top-only inputs. This determines a rank of the stable correction even without a basis identification for the Moore-target table.

If the last summand vanishes, \(T_Q y\) for \(y\in K\cap\ker D_j(r)\) lies in the sum of the ordinary \(A_Q\) image and the incoming stable differential image. The former ambiguity is harmless in (3). The latter is also harmless when \(D_Ux=0\), since \(x D_Q z=D_U(xz)\) by (1) in the stated range applied to \(z\) of stem \(r+1\). Without that cycle condition, the additional term \((D_Ux)z\) must be retained unless separately controlled.


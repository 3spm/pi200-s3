# Doubling the extension across both Hopf maps

Work at two. Put \(M=S/2\), \(P_m=\Sigma^mM\) and \(T=\operatorname{cofib}((\nu,\eta):S^3\vee S^1\to S^0)\). Write \(p_\nu:T\to S^4\) and \(p_\eta:T\to S^2\) for the top-cell pinches. We also use these letters for the suspended pinches. Use sphere maps on Moore spaces by smashing with the identity. All stable signs below can be fixed by orienting the relevant cone cells. The surviving coefficient is killed by two since \(2v=0\).

Let \(A_0:P_{61}\to S^3\) have bottom \(x\) and suppose
\[
 A_0\eta_M=e\,uD+d\,\bar v\,\bar\kappa_M+\zeta p,\qquad \zeta\sigma=0.
\]
Here \(p:P_{62}\to S^{63}\) is pinch, \(D:P_6\to S\) extends \(\nu^2\) with \(D\sigma_M=0\), \(u:S^{56}\to S^3\), and \(\bar v:P_{42}\to S^3\) extends \(v\), with \(e,d\in\{0,1\}\). These are the [degree-62 factorization](../root/core/proof.md), [Moore action](../literature/right.md), and [top-cell correction](../global/y_exact.md). Use \(C=A_0\sigma_M\). Let \(w:S^{131}\to P_{68}\) pinch to \(\theta\in\pi_{62}^S\), and put \(A=Cw\).

**Conclusion.** There is an extension \(B:\Sigma^{131}T\to S^3\) of \(A\) with
\[
                 2B=d\,v N\theta\,p_\nu ,
                 \qquad N=H\widetilde\nu\in F^5\pi_{31}^S.
\]
Here \(H\) extends \(\bar\kappa\) over the cone of \(\sigma\) and \(\widetilde\nu\) is a coextension through that cone. Thus for every right lift \(L\) with pinch \((y,-\gamma)\) as in [the degree-65 calculation](../literature/nu65.md),
\[
                          2(BL)=d\,vN\theta y .
\]
There is no term with \(\gamma\). For the [choice of \(y\) killed by η](../literature/extend_eta.md), the [two attaching maps](../root/extend/threecells.md) put \(vN\) in \(F^{16}X_{73}\), and [the calculation of that subgroup](extend19.md) gives \(2(BL)=0\).

## The map \(\eta\) on \(T\)

Write \(C_\nu,C_\eta\) for the separate two-cell subcomplexes of \(T\). Let \(\ell_\nu:S^5\to C_\nu\) and \(\ell_\eta:S^5\to C_\eta\) pinch to \(\eta\) and \(\nu\), respectively. These exist by \(\nu\eta=\eta\nu=0\), and are unique by \(\pi_5^S=0\). We regard them also as maps to \(T\).

Since the bottom \(\eta\) is killed, \(\eta_T:\Sigma T\to T\) factors through \(S^5\vee S^3\). The group \(\pi_3T\) vanishes. Indeed \(\nu\) hits all of \(\pi_3^S\), and multiplication by \(\eta:\pi_1^S\to\pi_2^S\) is injective. Consequently
\[
                        \eta_T=\lambda\,\Sigma p_\nu
\]
for some \(\lambda:S^5\to T\). Its two top coordinates determine it by \(\pi_5^S=0\), so it is a sum of a multiple of \(\ell_\nu\) and a multiple of \(\ell_\eta\). The coefficient of \(\ell_\eta\) is odd. In fact if \(p_\eta\lambda=r\nu\), the two maps on \(S^5\vee S^3\) with coordinates \((r\nu,0)\) and \((0,\eta)\) agree after pullback to \(\Sigma T\) by naturality. Their difference is a multiple of the suspended attaching pair \((\nu,\eta)\), and the multiplier is odd by its second coordinate.

## Compatible choices on the Moore source

We construct \(C_+:P_{68}\wedge T\to S^3\) extending \(C\). Its restriction to \(S^{68}\wedge T\) is denoted \(X\). On \(P_{68}\wedge C_\nu\) take \(A_0\) after an extension of \(\sigma\) over \(\Sigma^7 C_\nu\), smashed with \(M\). Then \(X\ell_\nu=0\) because before applying \(x\) the intervening composite is in stable stem 12, which vanishes.

For the other cell fix a map \(a:S^{73}\to\Sigma^{62} C_\sigma\) pinching to \(\nu\), possible since \(\sigma\nu=0\). First construct a map \(G:P_{62}\wedge C_\sigma\to S^3\) extending \(A_0\eta_M\) as follows.

1. Extend \(D\) over \(P_6\wedge C_\sigma\) using \(D\sigma_M=0\). Choose its restriction on \(\Sigma^6 C_\sigma\) to be \(\nu\bar\nu\), where \(\bar\nu:\Sigma^3 C_\sigma\to S\) extends \(\nu\). This adjustment is always possible. The difference on \(\Sigma^6 C_\sigma\) factors through the top \(S^{14}\). Every class in \(\pi_{14}^S\) extends across \(P_{14}\), because the group has exponent two. Indeed its filtration-two class is \(\sigma^2\), killed by graded commutativity, and its remaining line is in filtration four. Subtract the resulting correction through \(P_6\wedge C_\sigma\to P_{14}\). After suspension and composition with \(u\) this handles the first summand. The bottom restriction followed by precomposition with \(a\) vanishes, since \(\bar\nu\widetilde\nu\in\langle\nu,\sigma,\nu\rangle=\{\sigma^2\}\) by [Baker, (3.1)](https://www.maths.gla.ac.uk/~ajb/dvi-ps/Joker-pub.pdf#page=7) and \(\nu\sigma=0\). Here \(\widetilde\nu\) is the corresponding stable coextension.
2. Extend \(\bar\kappa\) to \(H:\Sigma^{20} C_\sigma\to S\) by [the 20-stem calculation](../literature/right.md). Use \(H\wedge M\) followed by \(\bar v\) for the second summand. Its bottom restriction composed with \(a\) gives \(vN\), with \(N=H\widetilde\nu\in\pi_{31}^S\).
3. Extend \(\zeta\) over \(\Sigma^{63} C_\sigma\) by \(\zeta\sigma=0\) and pull back by \(p\wedge 1\). Its bottom restriction vanishes.

Add the three maps with their specified coefficients. Denote the bottom restriction of \(G\) to \(\Sigma^{62} C_\sigma\) by \(G_b\). Thus \(G_ba=d\,vN\).

To transfer this choice to the \(\eta\)-cell without any further Toda indeterminacy, form
\[
           Z=\operatorname{cofib}(\eta\sigma:S^{69}\to S^{61}).
\]
The homotopy pushout \(S^{61}\cup_{S^{62}}\Sigma^{62} C_\sigma\), with the first map \(\eta\), realizes \(Z\). Hence \(A_0\) and \(G\) give a map on \(Z\wedge M\). Take its pullback along \(\Sigma^{68} C_\eta\to Z\) smashed with \(M\). This map of cones has bottom \(\sigma\) and top the identity, using \(\sigma\eta=\eta\sigma\). Its bottom restriction agrees with \(C\), so the two partial extensions glue along \(P_{68}\). On the ordinary bottom, the two maps from \(S^{73}\) to \(Z\) obtained from \(a\) and \(\ell_\eta\) both pinch to \(\nu\). Their difference is in the image of \(\pi_{73}S^{61}=\pi_{12}^S=0\). This proves \(X\ell_\eta=d\,vN\), with the nullhomotopies on the full Moore source already chosen.

## The 31-stem and doubling

The extension \(H\) has Adams filtration at least four. For a minimal sphere Adams tower write \(Q_4\) for the quotient retaining filtrations \(0,1,2,3\). The restriction of \(H\) to its bottom vanishes in \(Q_4\) because \(\bar\kappa\) has filtration four. Moreover \(\pi_{28}Q_4=0\) since the sphere second page in this stem is empty in these filtrations. Hence \(H\) lifts to stage four. The coextension \(\widetilde\nu:S^{31}\to\Sigma^{20}C_\sigma\) induces zero in mod-two homology by degree, so the composite lifts to stage five.

For the last step put \(V=P_{68}\wedge T\), using the space model with bottom dimension 68, and \(W=\Sigma^{131}T\). The map \([W,V]\to[\Sigma^\infty W,\Sigma^\infty V]\) is onto by Freudenthal since \(\dim W=135=2\cdot68-1\). Choose a representative \(f:W\to V\) of \(w\wedge 1_T\). Its restriction to \(S^{131}\) is the inclusion of \(w\) into \(V\), since \(131\le 2\cdot68-2\). Thus \(B=C_+f\) extends \(A\).

There is no need for injectivity in dimension 135. The [Moore identity](../../work/lower_orderfour/criterion.md) gives \(2w=i\eta\theta\) stably, so by smashing in spectra and using the factorization of \(\eta_T\) we get a stable equality of maps \(W\to V\)
\[
   2f=(i\wedge1_T)\eta_T(\theta\wedge1_T)
      =(i\wedge1_T)\lambda\theta\,p_\nu .
\]
The last expression has an ordinary representative via \(W\to S^{135}\to S^{73}\to\Sigma^{68}T\to V\). Its suspension agrees with \(\Sigma(2f)\) in spaces since \(\dim\Sigma W=136=2\cdot69-2\) and \(\Sigma V\) starts in dimension 69. Compose with the adjoint \(\Sigma V\to BS^3\) of \(C_+\) and adjoint back. The suspension sum on maps out of \(W\) agrees with multiplication on maps to the group \(S^3\), by interchange. Thus in spaces
\[
  2B=X\lambda\theta\,p_\nu
     =d\,vN\theta\,p_\nu.
\]
The factorization of \(\eta_T\) uses bottom degree 68 and source dimension 73. All auxiliary stable maps involved in \(G\) may likewise be realized at the indicated suspensions, with smallest target bottom dimension 42 and source dimension at most 74. Precomposition with \(L\) preserves addition since the target \(S^3\) is a group, so the assertion for \(BL\) follows.

The finite chart assertions are reproduced by <code>python3 -B extend.py</code> in this directory and recorded in [extend.json](extend.json). This uses the existing stable sphere chart as input.

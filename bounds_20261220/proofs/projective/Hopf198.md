# Two protected symbols from one degree-198 input

Work at two under the primary and secondary comparisons of the project. Use \(A_n=\pi_n S^3\), \(e x=x\eta_n\), \(Jx=\eta_3 E x\), \(D=e-J\). Let \(M\) be the mod-two Moore spectrum with cells in dimensions 0 and 1 and \(P_k=\Sigma^k M\) its usual space model. Write \(U(n,s)\) for the ordinary unstable Adams second page, with the project's binary masks.

**Conditional result.** Suppose some \(\beta\in F^{13}A_{198}\) has bit 2 in \(U(198,13)\). Then
\[
  J^2\beta\text{ has exact filtration }15\text{ with mask }256,
  \qquad
  D^2\beta\text{ has exact filtration }16\text{ with mask }8.
\]
Consequently \(a+2b\ge5\) and \(a+b\ge4\) given the three known split classes. If \(2\beta=0\), then \(b\ge1\).

There is no assertion here that this input survives. All three units in \(U(198,13)\) are second cycles and there is no incoming source. Finding a permanent representative of any of the four masks \(2,3,6,7\) would suffice for the two protected symbols. The extra order condition for the last conclusion concerns the actual group.

## The square of left multiplication

The primary \(J\) columns from \(U(198,13)\) are \((0,128,0)\). At \(U(199,14)\) the \(J\) column on 128 is 256. These are compositions of filtered maps, so the composite has a filtration-15 representative with the specified symbol.

There are no incoming boundaries in \(U(200,15)\). The ordinary second matrix from \(U(201,13)\) vanishes and the third matrix from \(U(201,12)\) vanishes by the two lifts in lift201.md and protect.md. Likewise in \(U(200,16)\) the entire incoming space is the line 4 by the ordinary second matrix, delta.md and sigma16.md. No filtration below 12 occurs in degree 201.

If \(\beta\) has order two, the EHP identity in power.md supplies \(y\in A_{200}\) with \(Hy=E^2\beta\) and \(2y=J^2\beta\). The filtration-15 test then proves \(b\ge1\). This part only uses ordinary left multiplication.

## Extending the difference over the Moore space

Choose \(\bar\eta_3:P_4\to S^3\) extending \(\eta_3\) and use its suspensions on the right. On \(P_{199}\) form
\[
 W=\beta\,\bar\eta_{198}-\bar\eta_3(1_{\Sigma M}\wedge\beta).
\]
Here the second composite uses \(P_{199}\cong\Sigma M\wedge S^{198}\), and the expression can equivalently be defined by adjunction from \(\Sigma^2M\wedge S^{198}\) to \(BS^3\). The restriction of \(W\) to its bottom sphere is \(D\beta\).

Both summands have filtration at least 14. In the raw coordinates on the bottom and top respectively, the right action on the three inputs has columns \((0,128,0)\) and \((0,0,0)\), while the left action has columns \((0,128,0)\) and \((0,64,0)\). Thus \(W\) starts with pure top 64. There is no primary top ambiguity since \(h_0 U(200,13)=0\). The bottom restriction starts in filtration 15. Denote a compatible trailing symbol of that restriction by \(w\in U(199,15)\).

The raw primary equality is
\[
             h_0 w=d_2(64)=256\in U(199,16),
\]
where 64 on the right belongs to \(U(200,14)\). Indeed in layers 14 and 15 subtract the pinch of a two-layer representative of top 64 from the chosen representative of \(W\). The difference lifts off layer 14. Its primary obstruction in layer 16 is \(h_0w\) on the top and zero on the bottom, by the source Moore differential in a minimal resolution. The obstruction of the subtracted term is the pinch of the ordinary second differential. They cancel because the original class lifts through layer 16. This is an equality before quotienting by the primary top image. One may carry out the subtraction on the split primary complex, where the ordinary first differential is zero. Inserting the contractible ordinary pairs changes the obstruction by ordinary first boundaries only. Changing the lift of the difference by a primary source boundary leaves \(h_0w\) unchanged.

Now \(h_0\) on \(U(199,15)\) has columns \((256,0,0,0,0,0,256,0,0)\), and \(D\) has columns \((8,0,0,0,0,0,8,0,0)\). Thus \(Dw=8\) in \(U(200,16)\). The incoming calculation proves exact filtration. The known split representatives have filtrations 12, 13 and at least 24, so five distinct nonzero filtration quotients contribute to the length. With \(a\ge3\), this also gives \(a+b\ge4\).

## The primary comparison with a Moore parameter

For the right action use the cone calculation of delta.md. On the bottom it pairs with \(\xi_1^2\) and on the top with \(\xi_1^3+\xi_2\), since \(Sq^1 Sq^2\) crosses the two successive cells and \(Sq^2 Sq^1\) vanishes on the original cell.

For the left action apply the one-step comparison of comparison.md, §§1–2, with \(X=S^3\), \(Y=BS^3\), and the based parameter \(C=\Sigma^2M\). The map \(C\wedge X\to Y\) is adjoint to the Moore extension. It is zero on reduced mod-two homology since the source cells have degrees 5 and 6. For clarity the parameter version uses the following modifications.

* Extend the map to \(C\wedge LX\to LY\) linearly in the second variable. A linear nullhomotopy in that variable is obtained by adjunction from the null of the map to \(LY\). The simplicial enrichment of \(L\) applies pointwise to all remaining formulas. The extra innermost direction gives the one-step shift, and the coface and degeneracy identities hold with the same parameter throughout.
* On cohomology take coefficients on each reduced cohomology basis element of \(C\). The pullbacks of the looped fundamental classes give linear classes on the input GEMs after extracting these coefficients, since the maps are linear in that variable. The unstable submodule generated by the coefficients is simplicial by the coface identities and Cartan's formula. Indeed taking any square before extracting a coefficient gives a sum of squares on the input coefficients. The linear degeneracies and linear face retractions preserve these generator subspaces. The same primitive comparison in §2 therefore applies, with the two coefficients retained together. The augmentation of the input sphere has just its degree-three generator.
* The normalized map on free unstable resolutions has the form
  \[
                  F_{s+1}\longrightarrow \widetilde H^* C\otimes F_s
  \]
  where \(F\) is the ordinary minimal resolution for \(S^3\). On the domain use the comparison of the looped \(BS^3\) resolution with that of \(S^3\). The target is exact in positive resolution degree because tensoring over the field is exact. The initial coefficient is the ordinary left \(Sq^2\) class by restriction to the bottom of \(C\). There is no extra initial class on the upper cell, since \(F_1\) has generators only in internal degrees 4 and 5.

For the two components of the last chain map write \(a,b\) in bottom and top order. If \(\partial\) is the ordinary primary differential, the two comparison identities on generators read
\[
             \partial a=a\partial,\qquad
             \partial b=b\partial+(\delta\partial)a .
\]
In the second equation the extra term applies \(\delta\) to each coefficient of the domain differential and then acts on the corresponding bottom image. On the Milnor basis \(\delta\) subtracts one from the first index, giving zero if that index is zero. This is precisely the \(Sq^1\) cross term on the Moore parameter.

Run **python3 -B replay.py PATH** with the supplied source tree as PATH. The verifier rebuilds the displayed primary columns from the ordinary resolution and the comparison identities. The secondary matrices and incoming boundary claims use the separate proofs cited above. The extra offset 1000 in the output labels of left_moore.cc denotes the top component.

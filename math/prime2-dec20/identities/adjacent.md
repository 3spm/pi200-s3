# A bound on the first doubles in degree 201

Use the project's mod-two Adams filtration, stable inputs, comparison of filtered operations and convergence hypotheses. All groups are localized at two. Write \(Y=A_{199},X=A_{200},Z=A_{201}\), where \(A_n=\pi_n S^3\). Subscripts \(s\) on \(X,Y,Z\) denote **second-page** groups in filtration \(s\), and \(U(n,s)\) denotes the corresponding ordinary group in absolute stem \(n\). Masks are in the project basis. Put \(e x=x\eta\) and \(R=qH\) as in the [power-map note](power.md).

**Conclusion.** One has \(2Z\subseteq F^{15}Z\). Also \(a_{200}\ge2+b_{199}+b_{201}\), with a stronger version below. These statements do not determine whether either of the adjacent order-four counts is positive.

## Right Hopf multiplication on the known early class

Take the actual order-two class \(x_{12}\) with symbol \(3\in X_{12}\) from the supplied construction in `lower_20261215/LOWER.md`. Recall its specific form
\[
 x_{12}=BL,\quad B:W\to S^3,\quad L:S^{200}\to W,\qquad
 W=\Sigma^{131}T,\quad T=\operatorname{cofib}\big((\nu,\eta):S^3\vee S^1\to S^0\big).
\]
Here \(T\) denotes the stable three-cell complex. The pinch \(p_\nu:W\to S^{135}\) onto its highest cell takes \(L\) to the class \(y\) of Adams symbol \(h_2h_5^2\) in the stable 65-stem.

The right action \(\eta_T:\Sigma T\to T\) factors through the suspended pinch of the 4-cell. Indeed the restriction to the suspended bottom cell is null because \(\eta\) is an attaching map. The quotient is \(S^5\vee S^3\), and \(\pi_3 T=0\). For this last assertion, the map on \(\pi_3\) into the sphere from the attaching pair is onto by \(\nu\), and the map on \(\pi_2\) is injective by \(\eta^2\ne0\). Hence there is a map \(\lambda:S^{136}\to W\) with
\[
              x_{12}\eta_{200}=B\lambda\,\Sigma y .
\]
Only the factors landing in \(W\) have been compared stably. The equality of maps into \(W\) with source \(S^{201}\) holds by Freudenthal.

Now \(B\lambda\in F^{11}\pi_{136}S^3\). In detail, \(B\) has filtration at least 9, and its only possible symbol at 9 is on the bottom cell, since \(U(133,9)=U(135,9)=0\). The map \(\lambda\) is zero on reduced mod-two cohomology. The initial composite therefore starts at 10 and its symbol is the primary connecting map for the cone of \(\lambda\). Both entries from the sole \(U(131,9)\) generator to \(U(136,10)\) in the minimal resolution are **zero as Steenrod operations** of degree six.

For clarity, in the connecting-map calculation extend the bottom primary cocycle of \(B\) to the cone. Its differential on \(W\) vanishes by the choice of cocycle. On the new 137-cell its only possible coefficients are precisely the two degree-six entries just described. The obstruction to a null through filtration 10 is this differential on the new cell. A change of the layer-10 lift on \(W\) pulls back trivially along \(\lambda\) since that map is zero on cohomology. This argument needs no value for any of the cell coordinates of \(\lambda\).

The primary product on \(U(136,11)\) by \(h_2h_5^2\) is zero. The three successive columns, written as lists of masks, are
\[
 \begin{array}{c|c|c}
 \text{source}&\text{operation}&\text{columns}\\ \hline
 U(136,11)&h_2&(4,0,0,0)\\
 U(139,12)&h_5&(16,16,0,0)\\
 U(170,13)&h_5&(0,0,0,0,0).
 \end{array}
\]
This is a product in the primary resolution. No homotopy representative for \(h_5\) is assumed. The project's iterated connecting-map argument applies to the stable class \(\Sigma y:S^{201}\to S^{136}\). One can take skeleta of dimensions 204, 203 and 202 for the three stages of a stable Adams resolution of the 136-sphere, well within the Freudenthal range. The internal degrees used end at \(201+14=215<2(136+11)\), so no instability relation changes the stable product after shifting by the left filtration. It follows that
\[
                         e x_{12}\in F^{15}Z .
\]

## The vanishing at filtration 14

Since \(\pi_{201} S^3\) starts at filtration 12 and the leading \(R:Z_{12}\to X_{12}\) has image in \(\langle3\rangle\), every element of \(RZ\) lies in \(\langle x_{12}\rangle+F^{13}X\). On \(X_{13}\) the only nonzero primary \(\eta\) column is 64 in \(Z_{14}\). This column is a second boundary from \(U(202,12)\). Thus \(e F^{13}X\subseteq F^{15}Z\). We obtain
\[
                    2Z=eRZ\subseteq F^{15}Z.
\]
Only the image identity from the original comparison is needed here.

This also gives a conditional test. Primary doubling is zero on \(Z_{12}\) and \(Z_{13}\). In filtration 14 all incoming boundaries lie on 64, since \(U(202,s)=0\) for \(s<12\). Therefore a final cycle at \(Z_{12}\) must have first hidden doubling in the span of 64. We have not established a nonzero differential at \(Z_{12}\) by this test.

## Consequence for the adjacent order-four counts

Here use also the [left multiplication identity](commute.md). Write \(b_n=\dim 2A_n\) and \(a_n=\dim A_n[2]/2A_n\). Let \(Z^\circ\) consist of elements of \(Z\) whose grade-12 symbol has bit 1 zero, and put \(c=\dim(2Z/2Z^\circ)\). Then
\[
           0\le c\le 1,\qquad a_{200}\ge3+b_{199}+b_{201}-c.
\]
The first inequality follows from \([Z:Z^\circ]\le 2\).

First \(R Z^\circ\subset F^{13}X\), since the second column of \(R:Z_{12}\to X_{12}\) vanishes. Its grade-13 image has bit 1 zero. The primary contribution from \(Z_{13}\) lies in \(\langle16,4\rangle\). For the remaining contribution use the project's Moore lift \(\alpha\) of \(\sigma^2\) and the pure bottom 1 of the Moore source with cells 186 and 187 in filtration 11. This is a second cycle and its \(\alpha\)-product has symbol \(2\in Z_{12}\). Choose a representative through layer 13. The calculation of the product through layer 13 uses only its layers 11 and 12, since \(\alpha\) raises filtration. Every other representative of the same product symbol differs through layer 13 by the previous primary ambiguity.

Apply the filtered \(R\) before taking this product. The Moore source now has cells 185 and 186. The bottom at filtration 11 vanishes since \(U(185,11)=0\). Subtract the pinch of an ordinary two-layer representative of its possible top. Such representatives exist by minimality, which suffices on two layers. After precomposition the subtracted term contributes only \(\sigma^2 U(186,11)=\langle4\rangle\) through filtration 13. The remaining layer 12 contributes the image of \(H_{16}\) on \(U(185,12)\), with columns \(24,38,20,4,0\). None of these has bit 1. This is the same finite-source comparison as for the supplied Moore lift of the square of sigma.

Put \(D=e-J\), with \(J x=\eta_3 E x\). Both summands raise filtration by at least one, by suspension and the filtration-one Hopf map. In particular \(DY\subseteq F^{13}X\). Its symbols there also have bit 1 zero. For \(e\) this follows from the columns \(32,0\). For \(J\) one can use only the primary chain comparison for the suspended left composition. Here is a short test.

In minimal resolution coordinates the shifted comparison on free generators has the form \(C:P_{s+1}\to\Sigma^2 P_s\), from the suspension followed by left composition by the filtration-one Hopf map. Equivalently take the primary suspension comparison from the resolution of \(S^4\) to the suspended resolution of \(S^3\), and compose with the one-step chain comparison for \(\eta_3\). As with the other filtered operations we assume the tower realizes this primary comparison. It is enough that \(dC=Cd\) in operation degrees through 12. All generators tested have internal degree at least 199, so the low operation degrees avoid instability relations. No normalization of unknown entries of \(C\) is required.

Fix generator \(q=(200,13,0)\), where the last index starts at zero. For a pair \((n,h)\) test the generator \((n,11,0)\) in \(dCq+Cdq\) by the zero-based dual Milnor index \(h\) in degree \(200-n\). Each sum of four tests leaves just one scalar entry on the right below. Since the tested expression vanishes, both entries are zero.
\[
\begin{array}{c|c}
\text{tests}&\text{remaining entry of }Cq\\\hline
 (188,0),(188,2),(188,3),(188,5)&(199,12,0)\\
 (191,1),(191,2),(190,1),(189,2)&(199,12,1).
\end{array}
\]
This proves the assertion for \(J\). The symbols of \(2X\) at 13 belong to \(\langle32\rangle\) by \(2X\subseteq eY\).

Choose \(y_i\in Y,z_j\in Z^\circ\) whose doubles give respective bases of \(2Y,2Z^\circ\). Consider the classes \(D y_i,Rz_j\) in \(X[2]/2X\), together with the three split generators in the supplied lower-bound proof. In a dependence, the filtration-12 generator drops out by its symbol. The filtration-13 generator then drops out by its mask 1 and the bit-1 tests above, as there are no incoming boundaries in \(X_{13}\). The high split generator \(w\) satisfies \(Jw=Rw=0\) by the archived height-one calculation \(E^2w=0,\ H w=4\rho\). Applying \(J\) to the remaining dependence kills \(D y_i\) and sends \(R z_j\) to the independent \(2z_j\). Applying \(R\) next detects \(D y_i\) by \(2y_i\). Both operations kill \(2X\). Finally \(w\notin2X\), proving independence.

## Finite check

Run `python3 -B adjacent.py /path/to/source`. The supplied `f36.res` is the filtration-14, operation-degree-36 extract of the prior project's unstable primary resolution from `bockstein_20261214/theory_agent`. Its degree-\(2^i\) indecomposable coefficient is the low bit in the dual Milnor ordering. The checker reads that resolution, the shared primary \(R\) data and the Moore-source primary and second differential data, and checks the listed arithmetic. Geometric realization and convergence remain the same assumptions as in the project.


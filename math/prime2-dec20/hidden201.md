# The first hidden doubling on the filtration-12 symbol in degree 201

Write \(T_j\) for the mod-two tower retaining levels through \(j\), and \(U(n,s)\) for the ordinary second page in absolute degree \(n\). Use the geometric inputs and the product hypothesis in `lift201.md`, together with the project’s suspended finite-source tower comparison. The conclusion is
\[
 T(201,12)[1]\in\langle 64\rangle\subset U(201,14).
\]
Here \(T(201,12)\) is the correction from the pure bottom to the top of the Moore-source second differential. In particular **its bit 4 is zero**. The argument establishes no permanent cycle.

## Choosing a controlled extension

Use the maps \(A:P_{62}\to S^3\), \(w:S^{132}\to P_{69}\), \(a=A\sigma_M w\) from the degree-201 lift. In spectra set \(K=C\nu\) with cells 0 and 4. Use suspended representatives
\[
 C=S^{132}\wedge K,\quad W=C\cup_\eta e^{134}.
\]
Choose an extension \(u:P_{69}\wedge K\to P_{62}\) of \(\sigma_M\) by \(\sigma\nu=0\). The stable extension is realized by Freudenthal since its dimension is 74 and the target begins in degree 62. The actual extension
\[
 B_\nu=A u(w\wedge 1_K):C\longrightarrow S^3
\]
of \(a\) satisfies \(2B_\nu\in F^{11}\). Indeed \(Au\) has filtration at least 8 by the filtration 7 of \(A\) and the zero cohomology map of \(u\). The Moore identity \(2\,1_M=i\eta p\) gives
\[
 2(w\wedge 1_K)=(i\eta\theta_5)\wedge 1_K .
\]
This equality holds in spaces since the source has dimension 136 and the target starts at 69. The last precomposition raises filtration by at least three. The \(\eta\) factor is zero on mod-two cohomology and the filtration-two factor \(\theta_5\) admits two cohomologically zero transitions. For the latter use the stable mod-two resolution of the 70-sphere smashed with \(K\). Its layers in the filtration by powers of the fiber of the unit start at degree 70, and its transitions stay cohomologically zero after the smash by the field Künneth theorem. Skeleta of dimensions 138 and 137 suffice for the two intermediate stages, as the incoming complex has dimension 136. The skeleta and maps are in the Freudenthal range. Postcomposition respects addition because addition here uses the pinch on the suspended source.

By \(a\eta\in F^{13}\), extend \(B_\nu\) to \(b:W\to T_{12}\) using the null through this stage. Its filtration is at least 9 by the vanishing of each of the three cell groups below 9.

## Removing the extra cell from the calculation of the double

The restriction of \(2b\) to \(C\) is zero through \(T_{10}\). Thus its image through this stage is \(p^*x\) for \(x\in\pi_{134}T_{10}\), where \(p:W\to S^{134}\) pinches the extra cell. We show \(x=0\) even for nonminimal towers.

The class \(2b\) vanishes through \(T_9\), since the ninth layer is a mod-two GEM. Thus \(x|_{T_9}\) comes from a map \(\Sigma C\to T_9\) precomposed with the suspended attaching map. This precomposition factors through \(\eta^*\) on \(\pi_{133}T_9\). The map \(\pi_{133}T_9\to\pi_{133}T_8\) is zero because \(U(133,s)=0\) through 8. In fact any class lifting one level always has a first-cycle symbol, and a first boundary gives zero at that level. Hence the class comes from the ninth GEM layer and precomposition by \(\eta\) kills it.

Consequently \(x\) is represented in the tenth GEM layer. Its primary differential pulls back to zero along \(p\) because \(2b\) lifts to \(T_{11}\). Pinch induces an injection on maps to the delooped eleventh GEM, since the suspended attaching map induces zero in mod-two cohomology. The representative of \(x\) is therefore a primary cycle. Since \(U(134,10)=0\), it is a primary boundary and \(x=0\). This proves \(2b\in F^{11}\) through stage 12.

## Composition in the partial tower

Use the suspended lift \(L:S^{201}\to W\) from the degree-201 calculation. A factorization by three suspended maps inducing zero on mod-two cohomology, followed in pullback order by an ordinary map, gives homomorphisms
\[
 [W,T_j]\longrightarrow \pi_{201} T_{j+3}
\]
compatible with adjacent tower projections. Use the three suspended skeleta of the stable Adams tower in `lower_20261215/bockstein/detection.md`, shifted up by one. For each transition apply the one-level construction of `batch_20261215/transfer/PROOF.md`. Additivity holds by performing the nullhomotopies on mapping spaces out of the once-desuspended sources and looping them. With the pointed homotopy fiber model for the tower stage, the resulting map on mapping spaces out of the suspensions is a loop of a pointed map, and induces a homomorphism on components. Each one-level shift agrees with the primary connecting operation on the second page.

Apply this composite to \(b\) at \(j=12\) to obtain \(z\in\pi_{201}T_{15}\). Its filtration-12 symbol is 1 as calculated in `lift201.md`. Its double is the image of \(2b\). The filtration-11 symbol of \(2b\) comes from the two top cells by the coefficient exact sequence and \(U(132,11)=0\). The 134-cell contribution vanishes because its projection \(-\gamma\) has filtration at least five. On \(U(136,11)\) the three-step product by \(h_2 h_5^2\) vanishes by the primary calculation on the 136-sphere. Thus \(2z\) projects to zero in \(T_{14}\).

## Reading the second differential

Extend the projection of \(z\) to a map \(P_{201}\to T_{14}\) by the null of its double. Both cell groups vanish through filtration 11, hence this extension has filtration at least 12. It gives a Moore-source second cycle with bottom 1. Indeed restriction to the bottom gives the symbol of \(z\), with no incoming sources available. On the second page the pure bottom 1 exists by the zero primary doubling column. The difference is a pure top vector from \(U(202,12)\). Its differential lies in \(\langle64\rangle\), by the ordinary second differential with columns \((0,0,64)\). This proves the claimed inclusion as primary doubling into \(U(201,14)\) is zero.

All the numerical checks following the degree-201 lift are in `hidden201.py`. No index of a secondary affine system is used as an index of a third-differential chart.

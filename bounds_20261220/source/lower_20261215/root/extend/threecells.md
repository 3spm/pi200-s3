# Two attaching maps with the same secondary obstruction

Use \(X_j=\pi_j(S^3)_{(2)}\) and the tower hypotheses in [the main construction](../../LOWER.md). In [the calculation of the double](../../collective/extend.md), take \(H:\Sigma^{20}C_\sigma\to S^0\) extending \(\bar\kappa\) and the indicated coextension \(\widetilde\nu\) through \(\sigma\). Put \(N=H\widetilde\nu\). We prove
\[
                              vN\in F^{16}X_{73}.
\]
Only the indicated factorization of \(N\) is used. The key is to calculate two obstructions using **the same choice on their common bottom cell**.

## Geometric tests

Use the two arms of \(P_{62}\wedge C_\sigma\) meeting in the bottom \(S^{62}\). Define
\[
 R=P_{62}\cup_{S^{62}}\Sigma^{62} C_\sigma,\qquad
 G=\bar v(H\wedge 1_M)|_R:R\longrightarrow S^3,
\]
with the suspensions understood. The dimensions of \(R\) are 62, 63 and 70. Use the following maps into the two arms.

* Take \(b:S^{64}\to P_{62}\) pinching to \(\eta\), possible because \(2\eta=0\). Then \(Gb=\bar v\bar\kappa_M b\).
* Take \(a:S^{73}\to\Sigma^{62} C_\sigma\) pinching to \(\nu\), possible because \(\sigma\nu=0\). Then \(Ga=vN\).

Both choices can be made triple suspensions. The two cones, attached together to \(R\), have new cells in dimensions 65 and 74. On the first arm there is \(Sq^1\) from bottom to middle and \(Sq^2\) from middle to top. On the second arm the corresponding operations are \(Sq^8\) and \(Sq^4\). The bottom-to-top linear functionals in dual Milnor coordinates are
\[
               \mu=\xi_2,\qquad \tau=\xi_1^{12}+\xi_2^4 .
\]
Their reduced coproducts are respectively \(\xi_1^2\otimes\xi_1\) and \(\xi_1^4\otimes\xi_1^8\). Neither total degree is a power of two, so no primitive can be added. Restricting to the appropriate arm computes each top coefficient.

The [degree-42 extension](../../bockstein/k42.md) \(\bar v\) has filtration 8. As explained in [the calculation of the double](../../collective/extend.md), \(H\) has filtration at least 4. The stable four-step factorization still has mod-two homology-zero transitions after smashing with \(M\). It is realizable in spaces by the [skeletal argument](../../bockstein/detection.md#why-the-primary-product-detects-an-actual-composite), since the bottom target dimension is 42 and \(71+3\le82\). Hence \(G\) has a filtration-12 representative. Restriction of this factorization gives bottom primary symbol \(v\cdot g\) with mask 2 at \(U(62,12)\) by [the first certificate](../core/certificate.json). This uses the ordinary connecting-map product and the unique filtration-four symbol of \(\bar\kappa\). No assumption about survival of that raw product is needed. On the 63-cell there is an arbitrary coefficient \(c\in\mathbb F_2\). There is no 70-cell coordinate at this filtration.

## A common second-stage calculation

Write \(s=(62,12,1)\), \(t=(63,12,0)\) in zero-based generator indices. The outputs are \(o=(64,14,0)\), \(l=(73,14,0)\), \(r=(73,14,1)\). Write \(V_{ij}\) for the correction operation from input \(j\) to output \(i\) in the project's [secondary equations](../../../work/differentials/tracks.md), with the Milnor section fixed there.

On the two cones the primary arrow on the filtration-12 vector vanishes. The [verifier](threecells.py) checks all entries on each arm, including evaluations against \(\mu,\tau\) on the new cells. We may therefore extend to level 13. To compare this lift with the actual \(G\) through level 13 on \(R\), add an element of the next GEM layer on \(R\). All its cohomology coordinates extend to the two cones since restriction there is onto. The top obstruction to level 14, in the relative coordinates, computes the symbols of \(Gb\) and \(Ga\). Indeed the cone extension gives a null after restriction to the attaching sphere at level 13. Comparing that null with the lift of \(G\) through level 14 gives the obstruction on the suspended attaching sphere. This is the same principal-fibration path argument as [the hidden doubling formula](../../../work/differentials/hidden.md).

In the split primary matrices **there is no two-arrow path** from \(s\) to any of \(o,l,r\), or from \(t\) to \(o\). This is a test of supports, stronger than cancellation of the composed entries. Hence on each arm the pair composite on the selected columns and rows is strictly zero in the normalized track model. Choose the primary null constant on the intermediate coordinates used by those output rows. The track of the product in the Milnor section contributes zero, so the pair null is precisely \(V\) evaluated on the cell classes. A change of null or agreement with \(G\) contributes the primary arrow out of filtration 13. Contractible coordinates have zero projection onto the minimal outputs after splitting. This is in the stable range for the track comparison with bottom 62 and operation span at most 13.

Write \(z\) for the single common coefficient at \(U(62,13)\) in this change. There is no \(U(63,13)\) and the \(U(70,13)\) coefficient has zero \(Sq^4\) into \(U(73,14)\). The primary column of \(z\) is \((1,1,0)\) in the three outputs, from the evaluations on the two cones. Thus the two symbols at filtration 14 have representatives
\[
 \begin{aligned}
 m &=\langle\mu,V_{os}\rangle+c\langle\xi_1^2,V_{ot}\rangle+z,\\
 (l',r')&=(\langle\tau,V_{ls}\rangle+z,\ \langle\tau,V_{rs}\rangle).
 \end{aligned}
\]
One uses a single lift on \(R\) for both tests. Choosing the two bottom corrections independently would lose the conclusion.

The [three XOR witnesses](xor_rows.json) give
\[
 \langle\xi_1^2,V_{ot}\rangle=0,\quad
 \langle\tau,V_{ls}\rangle+\langle\mu,V_{os}\rangle=0,\quad
 \langle\tau,V_{rs}\rangle=0 .
\]
They use 1, 123 and 3 equations respectively. Thus \((l',r')=(m,0)\) for every admissible choice of tracks and common lift. The verifier regenerates 28,925 nontrivial equations, checks rank 15,165, and also checks each displayed identity by a direct sum of the indexed equations. The finite band is absolute degrees 37–76, filtrations 1–20, operation bound 28.

## Forcing the first coordinate to vanish

Write \(p:M\to S^1\) for stable pinch. The composite
\[
 X_{64}\xrightarrow{q}\pi_{60}M\xrightarrow{p}\pi_{59}^S
\]
takes the unique filtration-14 generator to the unique stable filtration-13 symbol. Indeed the comparison column is 1, and on the second page \(p\) is onto by the vanishing of sphere Ext in stem 59 and filtration 14. Both spaces in filtration 13 are one-dimensional. The sphere symbol is a survivor with no unresolved incoming source, Lin sphere row 542. Consequently a nonzero \(m\) would imply an actual stable image of exact filtration 13.

But \(pq(v)\in F^7\pi_{37}^S=0\). Apply the loop-space comparison by adjunction also to the Moore extension \(\bar v\). The composite with pinch vanishes on its bottom and therefore factors via the source pinch as a class \(c_0\in\pi_{38}^S\). All right factors here are triple suspensions. This gives \(pq(Gb)=\pm c_0\bar\kappa\eta\). In stem 38 the first possible filtration is four. The entire second-page group there multiplies to zero by \(g\), by the two stable relations checked in the script. Thus \(c_0\bar\kappa\in F^9\pi_{58}^S=F^{30}\pi_{58}^S\), proving \(m=0\).

It follows that \(Ga=vN\) has zero filtration-14 representative. Filtration 15 in degree 73 is empty, giving \(vN\in F^{16}X_{73}\).

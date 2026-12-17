# A permanent symbol in degree 61, filtration eight

Use the filtration, convergence and comparison hypotheses of [the degree-62 calculation](../root/core/proof.md), including the map of resolutions in [Baer, Theorem 2.5(2)](https://arxiv.org/pdf/2609.23984#page=5). Let \(t\) be the sole generator of \(U(61,8)\), for the unstable \(S^3\) second page in absolute degree 61. Then \(t\) detects a nonzero element of \(F^8\pi_{61}S^3/F^9\). The [replay](scale61proof.sh) rebuilds the matrices with [the core replay](../root/core/replay.sh), runs [the verifier](scale61proof.py) and compares the result to the [finite checks](scale61proof.json).

## The lift

The incoming sources \(U(62,f)\) for \(f\le6\) vanish. The [secondary equations](../../work/differentials/tracks.md) force \(d_2t=0\). Right multiplication by \(\eta\) commutes with the third differential by the [composition rule](https://arxiv.org/pdf/2609.23984#page=4), since the right factor is suspended and permanent. We use the following primary columns, in bit masks starting at 1.

* \(t\eta=0\) and \(\eta\) takes \(U(60,11)\) isomorphically to \(U(61,12)\). This image has no incoming \(d_2\) because \(U(62,10)=0\). Hence \(d_3 t=0\).
* The second generator of \(U(60,8)\) is a second cycle and maps to Moore row 326, supporting \(d_3\) to 340. Thus its unstable \(d_3\) in \(U(59,11)\) has first bit one by comparison with columns \([1,0]\). The primary \(\eta\) columns on the source and target are \([0,2]\) and \([1,0]\) respectively. There is no second boundary at \(U(60,12)\) since \(d_2 U(61,10)=0\). Thus \(d_3\) on mask 2 of \(U(61,9)\) hits the single line \(U(60,12)\), leaving no target for \(d_4 t\).
* \(U(61,10)\) has zero \(d_2\) and maps to Moore row 357 supporting \(d_3\) to 378. Naturality forces the corresponding third differential to exhaust \(U(60,13)\), leaving no target for \(d_5 t\).

The exact couple therefore gives a representative through stage 13. No earlier incoming boundary could have killed a comparison source used here since its Moore image survives to the indicated differential.

## Remaining targets

* In \(U(60,15)\) the single line maps to Moore row 411 supporting \(d_3\) to 441. If present on page three it must support that differential. Filtration 16 is empty.
* Filtration 17 is hit by \(d_4\) on \(U(61,13)\) by comparison with \(398\to443\). The source has zero \(d_2\) and empty third target.
* Filtration 18 is hit by \(d_4\) on mask 1 of \(U(61,14)\) by comparison with \(413\to468\). The comparison columns are \([1,2]\), and the second differential from \(U(62,12)\) kills mask 2, corresponding to Moore row 412. Mask 1 has zero \(d_2\). Its possible third target in \(U(60,17)\) maps injectively on the third page to Moore row 443 with no incoming second boundary. Its third differential therefore vanishes. The stable fourth differential forces the unstable fourth differential.
* From filtration 19 onward the paired comparison to Moore is injective on page five. Indeed the pair in degrees \(60,61\) starts at \((15,15)\) by \(5f>n+13\) and reaches \((19,15)\) on page five. The Moore filtration is at least 18 in stem 56, so [Chang, Theorems 1 and 4](https://arxiv.org/pdf/2009.02834#page=10) give a final fifth page there. Injection persists and excludes all further incoming arrows.

At \(U(60,14)\) the comparison is nonzero, but the stable target is already hit by \(d_5\) from Moore row 342 to 397. The following argument eliminates \(d_6t\).

## A shifted fiber of the comparison

Use descending stage fibers \(A_s\) for the triple-looped unstable tower and \(D_s\) for the infinite loop space of the once-suspended Moore tower at Moore filtration \(s-1\). Write \(L_s\) for the layer in the fibration \(T_{s+1}\to T_s\to L_s\) of any such tower. Homotopy in degree \(n-3\) has indices \(U(n,s)\) and \(M(n-4,s-1)\) respectively. The comparison \(q_s:A_s\to D_s\) gives the tower
\[
 G_s=\operatorname{fib}(A_s\xrightarrow{q_s}D_s\to D_{s-1}).
\]
Its layer is \(L^A_s\times\Omega L^D_{s-1}\). Indeed the induced map to \(L^D_{s-1}\) is canonically null via \(D_s\). In the path model a point consists of \(a\in A_s\) and a path to zero in \(D_{s-1}\) starting at the image of \(q_s(a)\). Project \(a\) to its layer and the path to the loop in \(L^D_{s-1}\). The fiber of this projection is \(G_{s+1}\). On the adjacent attaching map \(\Omega L^G_s\to L^G_{s+1}\) the diagonal terms are the original attaching maps, with the second looped. The only cross term is the loop of \(q\) on layers, from \(\Omega L^A_s\) to \(\Omega L^D_s\). In fact a lifted path representing the first boundary contributes precisely its \(q_s\)-image as the path coordinate, projected to \(L^D_s\).

Consequently there are natural maps from the shifted loop tower of \(D\) to \(G\), and from \(G\) to \(A\). The scalar homology of this triangular matrix gives
\[
0\to\operatorname{coker}\{U(n+1,s-1)\to M(n-3,s-2)\}
\to E_2G(n,s)\to\ker\{U(n,s)\to M(n-4,s-1)\}\to0.
\]

## A doubling test for a tower of generalized Eilenberg–Mac Lane layers

For the mod-two layers here write \(H\) for the \(Sq^1\) coefficient in the adjacent attaching matrix, acting on scalar homology. In the dimensions used here this is well defined. The composite of two adjacent attaching maps after the required loop is null, so its degree-one part says \(d_1 H+H d_1=0\). Equivalently, given a scalar cycle \(x\in\pi_d L_s\), extend it over \(P_d=S^d\cup_2 e^{d+1}\). Apply the attaching map to the adjoint on \(P_{d-1}\). Its bottom is zero in \(L_{s+1}\) and its top gives \(Hx\) modulo \(d_1\)-boundaries. This follows from the nonzero \(Sq^1\) between the cells. Varying the extension varies the top by exactly the incoming scalar image.

If \(x\) is represented by a point of \(\pi_d T_s\), then doubling this representative lifts to \(T_{s+1}\) with symbol \(Hx\) modulo those same boundaries. Indeed the chosen extension specifies a nullhomotopy of twice the projection, hence a lift of twice the representative. In the path model of the fiber, trivializing the attaching map on the bottom cell by the representative leaves on the top cell twice that representative with this nullhomotopy.

Suppose now that \(Hx=0\) and that \(\partial x\) lifts to \(y\in\pi_{d-1}T_{s+r}\), with \(r\ge2\). Choose the extension so that its attached map into \(T_{s+1}\) is zero after projection to \(L_{s+1}\), hence lifts over all of \(P_{d-1}\) to \(T_{s+2}\). Its bottom is killed by two. Its difference from the image of \(y\) there comes from the boundary of \(\pi_d L_{s+1}\), also killed by two. Thus \(2y\) dies in \(T_{s+2}\). Its lift to \(T_{s+r+1}\) has symbol \(H[y]\) and is zero upon projection to \(T_{s+2}\). By exactness this symbol is zero by page \(r\), since any required incoming differential has length at most \((s+r+1)-(s+2)=r-1\).

## The nonzero \(Sq^1\) term

Put \(a=U(59,11)[1]\) and \(w=U(60,12)[1]\). We have \(a h_0=0,\ a\eta=w,\ q(a)=340,\ q(w)=0\). In the layer comparison from \(w\) to Moore row 379, the coefficient of \(Sq^1\) is **one**.

Here is a direct check that uses no unknown higher comparison. Split scalar pairs in each of the two primary complexes as in [the primary-matrix argument](../../work/differentials/tracks.md). Project the comparison from the minimal source to the minimal target. This still commutes with the adjacent attaching matrices. For the degrees through three in question all contributing factors have absolute degree at least 59 before the three loops and the one loop for attaching. Operations are stable in this range. Equivalently one can restrict to these input and output factors on the looped layers, where cohomology has no products in the indicated degrees. Splitting on the two sides also suffices to compute \(H\) on \(G\). The maps of triangular complexes given first by inclusion of the minimal \(A\) part and then by projection to the minimal \(D\) part induce isomorphisms on scalar homology by the displayed short exact sequence. They preserve the degree-one action, since the degree-one part of a commuting square commutes on scalar homology.

Compare the two paths from \(a\) to 379. On the unstable side the only contribution is \(u\,Sq^1Sq^2\), where \(u\) is the unknown coefficient. Indeed the \(Sq^1\) out of \(a\) is zero, its \(Sq^2\) lands on \(w\), and the scalar comparison on \(U(61,12)\) is zero. On the Moore side the entry \(340\to379\) in the [Moore resolution](../../work/baer/q198.res) is Milnor mask 2 in degree three, namely \(Sq^1Sq^2+Sq^2Sq^1\). The \(Sq^1\) from 367 to 379 is zero, leaving only possible extra multiples of \(Sq^2Sq^1\). These exhaust the terms by degree and minimality. Since \(Sq^1Sq^2\) and \(Sq^2Sq^1\) are independent, \(u=1\).

Every lift of \(w\) to \(E_2G(60,12)\) therefore has \(H\)-image the nonzero class of 379 in \(E_2G(60,13)\). Its unstable \(h_0\) is zero, the lift ambiguity 367 has zero \(h_0\), and \(q(U(61,12))=0\). This class cannot be hit by \(d_2\) or \(d_3\). The group \(E_2G(61,11)\) is generated by the image of Moore row 368, whose \(d_2\) is zero. Also \(E_2G(61,10)=0\).

## Selecting a lift

Choose a lift of \(t\) in \(E_2G(61,8)\), possible since \(q(t)=0\). Its \(H\)-image vanishes since \(t h_0=0\) and \(M(58,7)=0\). The targets \(E_2G(60,10)\) and \(E_2G(60,11)\) inject into the unstable terms since rows 342 and 357 are in the comparison image. At \(U(60,11)\) there is no incoming \(d_2\). Thus the lift survives to page four by the already proved unstable \(d_2,d_3\) vanishings. It cannot be an earlier boundary since \(t\) is not.

Represent its fourth differential by a lift of the boundary to \(G_{12}\). The second-page symbol there cannot project to \(w\). Otherwise the doubling test with \(s=8,r=4\) makes its \(H\)-image zero by page four, contradicting the preceding calculation. In particular this image cannot support an outgoing differential either, since it is represented by the lift of twice the boundary. The remaining symbol lies in the image of Moore row 367. The Moore differential \(d_4(334)=367\) therefore permits adding the image of 334 to the initial lift to make its fourth differential zero. If the image of 367 is already zero on page four, no adjustment is needed. This change leaves the projection \(t\) unchanged.

The adjusted boundary now lifts to \(G_{13}\). Its projection \(y_{13}\) in \(A_{13}\) has \(q\)-image zero in \(D_{12}\). Thus its image symbol in Moore filtration 12 is zero on the second page, since it can only be a first boundary. The comparison is injective on \(U(60,13)\). Subtract a first boundary from the layer at 12 to obtain a lift \(y_{14}\) in \(A_{14}\), still with \(q\)-image zero in \(D_{12}\). Its Moore symbol is therefore zero by the third page. But \(U(60,14)\) maps injectively to row 397, which is nonzero through page five. This forces the second-page symbol of \(y_{14}\) to vanish, so \(d_6t=0\). Together with the other exclusions and convergence this proves the claim.

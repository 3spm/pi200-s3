# The two prescribed Moore coefficients in degrees 170 and 171

Use the finite-source tower and composition comparisons of [the degree-170 construction](y170.md). Take \(x\in\pi_{76}S^3\) of symbol \(U(76,9)[2]\) with \(2x=x\eta=0\). This uses [the low-filtration obstruction calculation](hopf/hopf.md) followed by [the exact correction](reduce77.md). The result below requires only these three properties of \(x\).

**Claim.** There is a filtration-11 map \(Y:P_{170}\to S^3\) with bottom symbol \(U(170,11)[2]\) and top symbol \(U(171,11)[1]\), where \(P_n=S^n\cup_2e^{n+1}\). Thus the first two cells meet [the real-projective coefficient criterion](rp31.md). Extension to the whole skeleton is a separate question. For the primary checks run **python3 -B moore170.py** with rp31.py here. The bundled source directory supplies the ordinary differentials. The required Moore second differentials are checked in [ord76.py](ord76.py).

## The source extension

Choose \(A:P_{76}\to S^3\) extending \(x\), with filtration at least 9 as in the degree-170 construction. Then \(2A=x\eta p=0\) by the Moore identity, where \(p\) denotes the pinch. Since \(P_{75}\wedge P_1\) is the cofiber of doubling on \(P_{75}\wedge S^1=P_{76}\), there is an extension
\[
                A':P_{75}\wedge P_1\longrightarrow S^3 .
\]
Here \(P_1=\mathbb RP^2\) and all smash products are of spaces.

One may arrange filtration at least 9 on both axes \(P_{75}\wedge S^1\) and \(S^{75}\wedge P_1\). The only possible earlier symbol on the second axis is a pure top in \(U(77,8)\). As in the degree-170 proof, its generator is realized by the composite of a Moore extension of the degree-62 order-two element with a coextension of \(\sigma^2\). This composite itself has order two. Indeed the Moore identity in stable range makes its double equal to the degree-62 class times \(\eta\sigma^2=0\), using the stable eight-stem calculation in the previous project's lower_20261215/comparison/keta.md. Extend that degree-77 composite over \(P_{77}\). Subtract its pullback under \(P_{75}\wedge P_1\to P_{75}\wedge S^2=P_{77}\) if needed. This preserves the first axis and cancels the earlier pure top on the second.

The two restrictions detect the entire coefficient in filtration 8. Indeed the remaining cell is in degree 78, empty through filtration 8, and the axes have no primary boundaries or earlier incoming boundaries at filtration 8. Thus \(A'\) lies in filtration at least 9. On either axis the degree-77 symbol at filtration 9 is forced to be 1. For the Moore source the second differential of the bottom symbol 2 in degree 76 and that of the pure top generator in degree 77 are equal and nonzero. The primary doubling column on \(U(77,8)\) vanishes, so no choice of primary boundary changes this coefficient. Consequently the filtration-9 cochain in degrees \(76,77,77,78\) has entries \((2,1,1,t)\), with the last entry unrestricted for this calculation.

## Two cone operations

Use the maps \(g:L\to P_{75}\) and \(v:S^{169}\to L\) of [the degree-170 construction](y170.md), where
\[
 L=(P_{76}\vee S^{138})\cup_{(i\theta_5,2)}e^{139}.
\]
Recall that \(g\) restricts to \(w_5\) on \(S^{138}\), and \(p_L v\) is a Moore coextension \(w_4\) under the pinch \(p_L:L\to P_{138}\). Define
\[
               Y=A'(g\wedge 1_{P_1})(v\wedge 1_{P_1}).
\]
Both right factors induce zero on reduced cohomology and each raises filtration by at least one. Their contributions to filtration 11 are the successive primary cone operations.

To evaluate the first operation on the subspace \(S^{138}\wedge P_1\), use \(w_5\wedge 1_{P_1}\). The cone is \(C(w_5)\wedge P_1\). In the inner cone the only positive operations are \(Sq^1\) on the Moore bottom and \(Sq^{64}\) from that bottom to the cone apex. The outer factor has just \(Sq^1\), so the Cartan formula determines all the words needed. The evaluated pair on this subspace is \((2,1)\) in degrees 139 and 140 for both values of \(t\). In degree 140 the \(Sq^{65}\) term contributes mask 2 and the \(Sq^{64}\) term contributes mask 3. There is no lower coefficient in either degree or earlier primary ambiguity.

For the second operation the low cells in degrees 77–79 contribute nothing. Before smashing, the cohomology of \(L\) splits as a Steenrod module into its two Moore blocks. Indeed the differences from degrees 76 and 77 to 138 and 139 are 61 through 63, all decomposable, so no indecomposable square crosses the gap. This splitting persists after smashing with \(P_1\). Nor can an indecomposable square go directly from a low cell to either new cone cell in degrees 171 and 172. Hence no word can cross from the low block to the cone cells.

On the high block the map of cones induced by \(p_L\wedge 1_{P_1}\) identifies the needed operations with those on \(C(w_4)\wedge P_1\). They are given by the same Cartan rule with 32 in place of 64. In degrees \(139,140,140,141\), list the inner Moore top before the outer Moore top. The coefficients then have the form \((2,u,1,v')\). The known pair is exactly the restriction to \(S^{138}\wedge P_1\). Evaluation gives \((2,1)\) for all four values of \(u\) and all eight values of \(v'\). Only the two \(Sq^{32}\) terms on the known pair contribute. The final degrees have no lower filtration, so the two stated coefficients are unambiguous. This proves the claim.

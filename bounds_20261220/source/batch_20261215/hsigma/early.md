# Early tests from the Moore lift of \(\sigma^2\)

Use the same ordinary tower, normalized secondary comparison, compatible finite-source action and filtered \(R\) premises as in [the ledger](../PROOF.md) and [the finite-source calculation](../../bockstein_20261214/right_agent/right_source.md). Denote the Moore space with top cell \(N\) by \(K_1(N)\), and the column pairing against \(\xi_1^j\) by \(H_j\). Masks start with bit 1.

## Two actual operations

Let \(M\) be the stable Moore spectrum with cells 0 and 1. Since \(\sigma\) has odd degree, \(2\sigma^2=0\). Choose \(\alpha:S^{15}\to M\) pinching to \(\sigma^2\). The Hopf class \(\sigma\) has Adams symbol \(h_3\), and \(h_3^2,h_0h_3^2\) are both nonzero in sphere Ext by the cobar tests in [early.py](early.py). The actual product has symbol \(h_3^2\), since no incoming Adams differential can reach it. A filtration-two lift would map to \(h_3^2\) in the sphere on the second page, impossible by the Ext sequence of the Moore attachment, whose connecting map is \(h_0\). The lift thus has filtration one. Its only possible primary detection is \(Sq^{16}\) from the bottom of the cone to the last cell. Indeed the jump of 15 from the other cell supports no indecomposable operation. In degree 16 the sole primitive functional is \(\xi_1^{16}\). Dualizing gives the same functional in reverse since a primitive is fixed by conjugation.

With these suspensions the stable maps are represented by maps of spaces. Their filtration-one precompositions are
\[
 K_1(N)\longrightarrow U(N+14),\quad (y,x)\longmapsto H_{16}x,\qquad
 U(n)\longrightarrow K_1(n+15),\quad x\longmapsto (H_{16}x,0),
\]
where source notation means maps from the displayed complex and the first coordinate is the top. These follow by the primary cofiber rule and commute with the third differential.

## Calculation

* The pure bottom input 1 in \(K_1(187)\) at filtration 11 is a second cycle. The primary, ordinary second and Moore correction columns all vanish. Its \(\alpha\)-image is 2 in \(U(201,12)\). Its third differential restricts to zero in \(U(185,14)\) because \(d_3U(186,11)[1]=0\) by rows 344 and 345 of r_join, with no incoming second boundary there. The first operation gives \(d_3U(201,12)[2]=0\). In particular \(p_{2384}=p_{2388}=0\).
* The pure bottom input 2 in \(K_1(186)\) at filtration 12 is a second cycle by the same tests. Its image is 38 in \(U(200,13)\). The bottom of its third differential in \(K_1(185)\) lies in the span of \(1,2,4,8\) in \(U(184,15)\). The four \(H_{16}\) columns are \(0,0,0,256\). Thus the tests on bits \(4,8,16\) vanish. All incoming second boundaries pass these zero tests. This gives \(p_{2306}=p_{2307}=p_{2308}=0\), and \(p_{2196}=0\) by r_join row 602.
* For the dual operation, inputs 1 and 8 of \(U(186,12)\) are second cycles. They give top masks 2 and 8 in \(K_1(201)\). On the sphere third target \(U(185,15)\) the columns are \(0,0,12,4,0\). In the third differentials of both inputs the coefficient on source bit 4 for these columns vanishes. For 1 this is \(p_{1243}=p_{1244}=0\) by fiber_wide row 176 and right_extension row 10, and for 8 it is \(p_{1248}=0\) by r_join row 336. The possible sphere second boundary is 16, also killed. It follows that the two top tests 2 and 8 on \(K_1(200)\) vanish on both third differentials. They descend because \(H_1\) from \(U(200,15)\) is zero. They kill every incoming Moore second boundary from filtration 14 by testing all top columns and the six bottom kernel vectors \(2,5,8,16,32,65\). Consequently \(p_{2391},p_{2392},p_{2393},p_{2394}\) vanish. Row 733 of r_join gives \(p_{2390}=p_{2392}\).

For the Moore correction use the degree-one secondary coefficient on the primary kernel, modulo the next \(H_1\), as in the [ordinary calculation](../../work/differentials/scalar.md). Run python3 -B batch_20261215/hsigma/early.py and compare with [early.json](early.json). The [compressed packet](early.json.gz) checks 135 second-layer tests using 1,330 distinct compatibility equations. The old chart and the seven imported XOR rows are checked by their explicit coordinates with zero-based row indices. No third-cycle calculation here implies final survival. The uniform numerical bounds are unchanged by these tests alone.


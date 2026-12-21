# Seven tests on doubles in degree 200

15 December 2026. This extends [the transfer bound](PROOF.md) using its hypotheses, the [power map](../../lower_20261215/comparison/scaleT.md), the actual two-cell secondary identifications for the cofibers of \(\eta,\nu\) and the specified stable Moore chart entry below. Write \(L=a+2b,\ G=a+b,\ H=a+3b\).

For a raw incoming boundary space in the ordinary second page \(U(n,t)\), use the indicated binary dot products as a **single projection per row**.

| Row | Masks |
|---|---|
| \(203,20\) | 1 and 4 together |
| \(203,21\) | 2 |
| \(201,21\) | 2 |
| \(201,22\) | 10 |
| \(201,23\) | 8 |
| \(201,25\) | 1 |

Let \(\rho\) be the sum of the six **final** projected ranks. Let \(r\) be the sum of the increases in these ranks from \(d_4\) onward, always counting modulo the earlier images. Then
\[
 \rho\le\min(7,1+r),\qquad H\le80+\rho,\qquad 3b\le74+\rho .
\]
Consequently \(b=26\) requires \(r\ge3\) and \(H=87\) requires \(r\ge6\). At \(L=64\) necessarily \(a\ge32-2\rho\). For instance \(r\le2\) would imply \(b\le25,\ H\le83\), giving 935 pairs. The available unconditional cap on \(\rho\) is seven, leaving 960 pairs.

## Tests on the abutment

An actual double \(x\) satisfies \(x\eta=0\) since \(2\eta=0\). Also \(x\nu=0\) since every double is a right \(\eta\)-multiple by the power map and \(\eta\nu=0\) in this suspension range. All products here are on the right. A leading product symbol of a zero element belongs to the raw final boundary space. This includes symbols of incoming boundaries in \(X\), represented by lifts of zero.

If \(x\) starts in filtration \(s\) and its primary product with \(\alpha=\eta,\nu\) is literally zero, the top component of \(d_2\) on the cofiber extension of its symbol with zero top correction gives the product at \(s+2\), modulo the next primary image and the incoming second boundaries. Indeed, choosing a null of the first product defines the extension through two layers on the cofiber. Lifting across the third layer on the bottom by the actual representative leaves the obstruction on the top cell. By the cofiber sequence this is the next symbol of the product. Changing the second-layer lift adds a primary product, while changing the initial top extension adds an ordinary second boundary. This uses the [finite-source comparison](../../bockstein_20261214/right_agent/right_source.md) and the same suspension convention as the [coextension calculation](../fiber/v14.md). The verifier checks both ambiguities on the tested functionals.

* **18 and 19.** In the [prefix starting at 14](../PROOF.md), the remaining allowance for double symbols at 18 lies in \(\langle1,8,16\rangle\). These symbols map to actual doubles, possibly zero, in the original tower. Their primary \(\nu\) is zero. The bit-1 values of hidden \(\nu\) in \(U(203,20)\) are \(0,0,1\), independent of the next primary image \(\langle4,24\rangle\). Thus there is an extra test at 18 if the projected boundary plane has first coordinate zero. At 19 the primary \(\nu\) columns are \((4,0,0,0,24)\). The existing \(R\) columns are \((8,8,0,0,23)\). Mask 3 is in their kernel and maps to 4 under \(\nu\). This gives one additional test if the projected boundary subspace does not contain the second axis. In total the gain is exactly two minus the projected rank for these selected tests, including the diagonal line case.
* **20.** The existing \(R\) test reads mask 12. Primary \(\eta\) and \(\nu\) into filtration 21 both have value 2 on their respective units 4 and 1 and vanish elsewhere. On unit 2, killed by all three primary maps, test 10 of hidden \(\eta\) has value one in \(U(201,22)\). It kills both ambiguities, spanned by 16 and 10. Each of the three new tests adds one when its projected boundary rank is zero.
* **21.** On second cycles the primary \(R\) rank is three. The plane \(\langle1,8\rangle\) is killed by \(R\) and primary \(\eta\). Its hidden \(\eta\) values tested by 8 in \(U(201,23)\) are 0 and 1. Next primary adjustments lie in \(\langle16,32\rangle\). The paid outgoing third differential is nonzero on unit 1, so its single restriction costs no rank on these four tests.
* **23.** The two paid third images are independent on 1 and 8. On the plane \(\langle4,8\rangle\) the third output is on the single line 32 modulo 16. Hence \(4+t\cdot 8\) is in the third kernel for some \(t\). Primary \(\eta\) at 23 and 24 is zero. The hidden value on this vector has bit 1 set in \(U(201,25)\) for either \(t\).

All ranks are taken before further ordinary losses. For a primary test followed by a hidden test, first take the primary rank and restrict the hidden calculation to the literal primary kernel. A new source restriction costs at most one total dimension, including if the displayed witness is lost. The earlier charge for an extra boundary in stem 199 is unchanged, as the new functionals have different targets. When an existing primary rank drops, its old literal kernel is still available. Ordinary incoming boundaries in stem 200 obey the tests too. This is the [rank accounting argument](../../bockstein_20261214/theory_agent/rank_bound.md).

## Controlling early incoming ranks

All projected second boundaries vanish. In the last five rows the projected third boundaries vanish as well. For \(U(201,22)\) the four nontrivial relations use rows 376, 377, 365 plus 377 of the wide fiber calculation and row 425 of the core. For \(U(201,25)\) use core 427 and wide fiber 367. The other three vanish directly in the chart.

For \(U(203,20)\), use the bottom \(h_4\) class of the stable Moore spectrum in bidegree \((15,1)\). This row is one-dimensional. Its bottom class is nonzero, also witnessed by the products below. Lin's \(C2\) database has ID 24 at level 9000 with no differential, and the second target is empty. Only the right lift through the third obstruction is used. Apply [partial right transfer](PROOF.md) in the same stable range. With a bottom class, the products are \(h_4\) on the restrictions by naturality, so there is no top-cell product ambiguity.

On the Moore source with bottom degree 189 take masks 132 and 516 in \(U(189,16)\) with zero top correction. Primary \(h_0\), ordinary \(d_2\) and the Moore correction all vanish on each. The \(h_4\) columns on the bottom are \((0,0,3,0,0,2,0,0,0,8)\), giving 3 and 11 at \(U(204,17)\). On \(U(188,19)\) they are \((0,8,0,0,0,4,0)\). Thus the product of the third differential has no bit 1 and its bit 4 reads bit 32 of the restricted differential. This vanishes by core rows 183, 189 and 191. The ordinary chart also gives zero projected output on mask 4 at \(U(204,17)\). Masks 3, 11 and 4 are independent in a four-dimensional domain. This proves the rank-one ceiling without choosing any free parameter.

## Projection

At most two missing normalizations in each of filtrations 13 and 14 need charging, since each uses just two \(R\)-directions and the other lifts are handled separately in [the previous count](../PROOF.md). Thus \(m=\min(4,I)\) suffices in place of \(I_{13}+I_{14}\). Put \(O=64-L-I\) as in [the transfer calculation](PROOF.md). The new tests add at least \(7-\rho\) to that prefix estimate. As before, \(J\) arrows land past the prefix and consume no later test. We obtain
\[
 G\ge\max(39-I,\ 48-I-m-\rho)-2O+2J,\qquad
 a\ge\max(3,10-I-J).
\]
Substitute in \(H=2L-G\) and \(3b=H-a\), giving \(H\le80+\rho-(I-m)-2J\) and \(3b\le70+\rho+m-J\). No survival of an intermediate class is assumed.

Run **python3 -B batch_20261215/transfer/seven.py** from the project root. The replay checks 54 XOR identities from 6,825 distinct input rows, the cone coordinates, chart tests, rank counts and [integer projection](seven.json). Add **--archive** to compare the extracts against both original archives in Downloads.

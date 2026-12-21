# The two unstable classes at filtration 37

Use the page comparison \(\nu_r:U_r(n,s)\to M_r(n-4,s-1)\)
of [Baer and the chain model](../highvanish/omega2.md), and the top
pinch \(q:M_r(n,s)\to S_r(n-1,s)\). Coordinates and inputs are as in
[the filtration-37 cycle test](../exponent/lower37.md). Run
**python3 -B pair37.py** with the supplied comparison files, sphere
and Moore secondary rows and the stable product file **d0lift.txt**.
The additional product file uses the stable comparison solver of that
test with product shift \((14,4)\). For the vanishing entries here
any collection of necessary chain equations forcing those zeros works.

## Third page

The primary comparison is injective on \(U_2(200,37)\) and
\(U_2(199,39)\). Its image in \(M_2(196,36)\) has basis
\(2,4,16,32,64,128\). Its image from \(U_2(201,35)\) is the entire
seven-dimensional \(M_2(197,34)\), already using the edge calculation.
The Moore \(d_2\) columns from these two Moore rows are respectively
\[
 (0,8,8,0,50,0,8,0),\qquad(0,0,32,0,0,0,6).
\]
The first map restricted to the six-dimensional comparison image has
rank two. The comparison sends unstable masks \(4,18,10,32\) to the
following masks, allowing the linear uncertainties in the comparison.

| unstable mask | Moore mask |
|---|---|
| 4 | 32 |
| 18 | 6 or 38 |
| 10 | 66 or 98 |
| 32 | 128 |

All four are cycles by naturality and injectivity at the target.
The first two span the boundary subspace by surjectivity at the
preceding source and injectivity at \((200,37)\). Thus \(U_3(200,37)\)
has basis 10 and 32.

## The outgoing test

The \(h_0\) on \(S_2(195,36)\) is zero and all its coordinates survive
as top-cell coordinates of \(M_2(196,36)\), starting at bit three.
Hence mask 10 pinches to 8 or 12. The sphere outgoing \(d_2\) columns
are \((0,1,0,0,0)\), and the incoming columns are \((4,0,0,0,0)\).
Thus both answers represent 8 on the third page.

In the [sphere chart](../lower/stable.py), label 15444 supports the
fourth differential to 16125. It is exactly \(d_0\cdot11995\) as an
\(E_2\) monomial. The full image of multiplication by \(d_0\) from
\((181,32)\) lies in the Lin span of \(2,4,8\). The calculation needs
no identification of the input vector for 11995. Since label 15444
survives the second differential and is nonzero modulo its boundaries,
it equals 8 modulo 4. Hence \(q\nu_3(10)\) survives to support that
fourth differential. By naturality, mask 10 already supports a third
differential or survives to support a fourth differential. In particular
it cannot be an incoming boundary. The proof uses no new sphere
third-differential assumption.

Combining this with the [outgoing cycle proof for mask 32](../exponent/lower37.md)
leaves mask 32 as the sole possible nonzero line at \(U_\infty(200,37)\).

## Audit of the stable third differential

The [cone obstruction](../lower/proof_eta.md) works at the level of
two consecutive layers of the minimal sphere tower. For any such pair
the lower layer injects on homotopy since the first differential is
zero. Consequently the comparison of the two boundaries in the proof
gives equality of the leading classes before quotienting by all
incoming second differentials. The possible ambiguity after choosing a
different bottom preimage lies in \(h_1\operatorname{im} D(196,34)\),
which is indeed zero. The cone row gives \(68+72=12\) over binary
coordinates and the sphere differential on this lift gives \(4+20=16\).
Only the indicated coordinate of the sphere third differential follows
from this test.

In [the Moore calculation](../exponent/pre33.md) mask 164 supplies
the required third-differential preimage. The proposed fourth-differential
preimage of label 15442 can be corrected by a bottom class because the
kernel of the pinch at \(M_3(196,35)\) is precisely the bottom line
hit by the third differential from the image of label 15034.
The surviving pinch is nonzero at the fourth page, so this correction
cannot make the source an earlier boundary. These two incoming
differentials together with the two outgoing losses exhaust the four
dimensions at \(M_3(196,36)\).

This leaves a separate test on the unstable side for whether mask 32 is
hit. In particular, its vanishing in the ordinary stable comparison
does not imply its own vanishing. Neither global bound changes here.

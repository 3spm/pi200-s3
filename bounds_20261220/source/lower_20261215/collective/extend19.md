# The high subgroup in degree 73 is an η-image

Work at two, with \(X_n=\pi_n S^3_{(2)}\), the ordinary unstable Adams filtration \(F\), and the [same tower, comparison and chart inputs](../root/core/proof.md) as in the construction of \(v\). Write \(U(n,f)\), \(S(n,f)\), \(M(n,f)\) for the unstable, stable sphere and stable Moore second pages. The comparison is \(q:U(n,f)\to M(n-4,f-1)\). All mask coordinates start at 1. Moore row numbers are from the [Lin–Wang–Xu database](https://zenodo.org/records/14875701) and sphere numbers from the [sphere chart used in the project](../../work/lower/stable.py). The two numbering schemes are distinct.

**Claim.** There is \(r\in F^{14}X_{72}\) with raw symbol 2 at \(U(72,14)\), and
\[
 F^{17}X_{73}=0,\qquad F^{16}X_{73}=\langle r\eta\rangle.
\]
This allows the indicated subgroup to be zero.

The [full replay](extend19.sh) compiles the ordinary resolution through filtration 79. It also solves the comparison equations and the [secondary equations](../../work/differentials/tracks.md), retaining coefficients through operation degree two. Its standard output agrees with the [certificate](extend19.json). The [short checker](extend19.py) uses the previously computed ordinary rows through 65 and the [stored secondary equations](extend19eq.json). Use the full replay to check the tail. Both versions use the frozen Moore resolution and the sphere and Moore chart inputs.

## High filtrations

Apply the [paired comparison argument](../../work/highvanish/comparison.md) to \(n=71,73\). The initial injection and surjection thresholds are \((17,18)\) and \((18,18)\), respectively, from \(5f>n+13\). Three steps
\[
 (i,j)\mapsto(\max(i,j+a),\max(j,i-a)),\qquad a=2,3,4
\]
give \((22,18)\) in both cases. Thus \(q\) is injective on the fifth page in \(f\ge22\). The stable filtration is then at least 21, above the cutoff of [Chang, Theorems 1 and 4](https://arxiv.org/pdf/2009.02834) in both Moore stems 67 and 69. There are no later stable boundaries in this range, so injectivity persists and no unstable boundary of length at least five can enter it.

In degree 73 the only ordinary second-page filtrations at least 22 are \(22,23,25,28,31\). At the corresponding Moore filtrations \(21,22,24,27,30\) the sole entries are respectively hit by \(d_3\), support \(d_3\), support \(d_4\), are hit by \(d_3\), and are hit by \(d_4\). The verifier checks both ends of these arrows. This removes the whole range in degree 73. The finite ordinary check suffices because the lambda word length above 79 exceeds the stem throughout these cochain groups and both neighboring stems. Every such admissible word must end in \(\lambda_0\), and appending that cycle identifies successive tail complexes in the three terms computing cohomology.

## Existence of the degree-72 representative

The comparison at \(U(72,14)\) has columns \([0,1]\) and the second differential vanishes. The Moore image of mask 2 is the unique line \(M(68,13)\), hit by \(d_6\) from \(M(69,7)\) (rows \(544\to649\)). In particular no earlier incoming arrow can hit the ordinary mask 2 or its sum with mask 1. At length six, \(q\) on the only unstable source \(U(73,8)\) is zero, and all longer sources are empty.

All potential outgoing targets below filtration 22 in degree 71 are accounted for as follows.

* \(U(71,17)\) and \(U(71,20)\) vanish.
* \(U(71,18)\) is hit by \(d_3\) from \(U(72,15)\). Each comparison is an isomorphism on the single second-page line and the Moore arrow is \(667\to705\). The ordinary source has zero \(d_2\), and an earlier incoming arrow to it is impossible by comparison.
* \(U(71,19)\) maps isomorphically to Moore row 737 supporting \(d_3\) to 774. If still present on page three it must support that differential.
* \(U(71,21)\) maps isomorphically by the high second-page range to Moore row 775 supporting \(d_4\) to 845. If still present on page four it must support that differential.

Hence none is available to receive the differential from filtration 14. The high comparison excludes all further outgoing possibilities. Convergence gives the asserted representative \(r\).

## The rank-two fourth differential at filtration 19

Here the two independent differentials follow from specified sphere arrows and products. No value is assigned to a blank Moore differential.

Let \(a,b,c\) be sphere rows 820, 821, 822 in \(S(70,14)\). The second and third outgoing targets are empty. Put \(u,v'\) equal to rows 874, 875 in \(S(71,15)\). The products and the two specified differentials are
\[
 h_1a=h_1b=u,\qquad h_1c=u+v',\qquad
 d_4 b=897,\quad d_4v'=949.
\]
Row \(u\) is a permanent cycle. Also \(b=h_1\cdot770\) and \(a+b=g\cdot350\), where \(350\in S(50,10)\) and \(S(50,11)=0\). Thus \(h_0a=h_0b=0\), while \(h_0c=852\ne0\) on the second page. For any raw vector \(x\) outside \(\ker h_0\), its \(h_1\)-multiple on page four has fourth differential 949, whereas \(d_4(h_1b)=0\). The Leibniz rule with the permanent cycle \(h_1\) proves that \(d_4x\) and \(d_4b\) are independent. In particular these classes cannot have become earlier boundaries. Since \(S(69,18)\) has dimension two, these two outputs fill it on page four.

Both \(M(70,14)\) and \(M(69,18)\) have only bottom cells, with the same dimensions as the respective sphere groups, so bottom inclusion is an isomorphism there on the second page. There is no earlier incoming boundary at \(M(69,18)\), since \(M(70,16)=0\) and the single \(M(70,15)\) supports the specified \(d_4\) from 740 to 804. Thus both sphere outputs stay independent after bottom inclusion.

For the coordinates, the [diagonal tensor minimization](../../work/baer/moore.cc) retains bottom labels \(29,30,31\) at \(M(70,14)\). At \(M(71,14)\) its retained top labels are \(29,31\). These are the free coordinates on \(\ker(h_0:S(70,14)\to S(70,15))\). Indeed the unit block from the next bottom generators to these top generators is the degree-one \(Sq^1\) block of the sphere resolution, and cancelling a unit eliminates its pivot coordinate in the dual kernel equations. Projection to mask coordinates 1 and 4 is therefore injective on that kernel. In particular mask 2 is outside the kernel. The bottom label at \(M(69,13)\) represents sphere row 770 since \(S(69,13)\) is one-dimensional, and its primary \(h_1\) in the Moore resolution is mask 4. Thus mask 4 represents \(b\). Taking mask 2 for \(x\) in the preceding calculation proves that \(d_4\) has rank two on the span of masks 2 and 4.

The comparison on \(U(74,15)\) has columns \([6,4]\), precisely that span. Its \(d_2\) is zero and \(U(73,18)=0\). Earlier incoming arrows are impossible by the independent fourth differentials of the images. Therefore the ordinary \(d_4\) has rank two and exhausts \(U(73,19)\).

## The remaining lines and the hidden η

The line in \(U(73,17)\) has zero \(d_2\) and maps onto Moore row 739 supporting \(d_3\) to 776. Thus it disappears by the fourth page. The only remaining filtration above 16 and below 22 is 20. The comparison on \(U(74,16)\) maps the one-dimensional source to Moore row 740. The ordinary \(d_2\) is zero. The \(d_3\) must vanish since its target \(U(73,19)\) has identity comparison on the second page and the stable target \(M(69,18)\) has no second boundary. Again the stable source cannot be an earlier boundary. Its \(d_4\) to 804 forces the ordinary \(d_4\) to exhaust \(U(73,20)\). This proves \(F^{17}X_{73}=0\).

Finally \(U(73,16)\) has dimension two and \(d_2 U(74,14)=\langle1\rangle\). Both primary η columns on \(U(72,14)\) and the next primary η on \(U(72,15)\) are zero. For our single column the [secondary η test](../../work/differentials/double-eta.md) therefore has no binary carry or primary ambiguity. Its \(Sq^2\) coefficients on \(U(72,14)\) are \([0,2]\), so \(r\eta\) lies in \(F^{16}\) with raw mask 2. This spans the only possible remaining quotient, even if that quotient vanishes. The claim follows.

## Application to doubling

The [two attaching maps](../root/extend/threecells.md) give \(vN\in F^{16}X_{73}\). Use the [doubling formula](extend.md) with the [choice giving \(\eta y=0\)](../literature/extend_eta.md). Write \(vN=\delta r\eta\). The maps \(\eta\theta\) and \(\theta\eta\) from \(S^{135}\) into \(S^{72}\) agree because \(135\le 2\cdot72-2\) and the stable classes commute. The vanishing of \(\eta y\) likewise holds at \(S^{134}\) since \(200\le 2\cdot134-2\). Consequently \(vN\theta y=\delta r\theta\eta y=0\) as an actual unstable composite, giving \(2BL=0\).

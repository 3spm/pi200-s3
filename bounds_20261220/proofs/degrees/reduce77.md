# From filtration 14 to exact right η vanishing

Write \(X_n=\pi_n S^3\) at two. Adopt the tower and comparison hypotheses in [the order-two correction](ord76.md), the [degree-80 test](nubit.md) and the [filtration-15 correction](corr15/README.md). Their replays should be run first. The [degree checker](check.py) includes all three tests.

**Claim.** If \(x\in X_{76}\) satisfies \(2x=0\) and \(x\eta\in F^{14}X_{77}\), there exists \(x'\) with
\[
 x'-x\in F^{12} X_{76},\qquad 2x'=0,\qquad x'\eta=0 .
\]
In particular this keeps the prescribed class in \(U(76,9)\).

We use the following consequence of the last two steps in ord76.md. For **any** \(u\in X_{76}\), if \(2u\in F^{16}\), then \(2u=0\). The filtration-16 argument there requires only that the class be a double. The pinch of its Moore comparison vanishes, and its right \(\eta\) vanishes. The remaining high subgroup injects into the localized comparison, where the group has exponent two.

## Filtrations 14 and 15

At filtration 14 the matrix of \(R:U(77,14)\to U(76,14)\) is \((1)\). If this target survives then \(R(x\eta)=2x=0\) rules out a nonzero source symbol. If it does not survive, the primary double of a representative \(u\) of \(U(76,13)[1]\) is zero in the associated graded. Both symbols at \(U(76,13)\) are realizable by ord76.md. Since filtration 15 is empty in degree 76, \(2u\) lies in filtration at least 16 and therefore vanishes. The right \(\eta\) on this symbol is the sole bit of \(U(77,14)\), so subtract \(u\) if needed.

For the second bit of \(U(76,13)\) the primary double is zero, so any representative again has order at most two. Its primary \(\eta\) is zero. The cone second differential gives precisely mask 4 at \(U(77,15)\). There is no top ambiguity in this calculation, and the primary \(\eta\) on \(U(76,14)\) is zero. Mask 1 at \(U(77,15)\) is separately removable by [the 31-sphere construction](corr15/README.md). Finally bit 2 cannot occur by [the no-incoming test](nubit.md), since \(\eta\nu=0\). All these statements are modulo incoming boundaries. We have arranged \(x\eta\in F^{16}\) while retaining \(2x=0\).

## Filtrations 16 and 18

The first bit of \(U(76,16)\) is a permanent nonboundary. Its second differential vanishes. As in [the degree-76 argument](s76.md), the third target is absent, and the fourth target at \(U(75,20)\) still injects on page four because the stable third boundary is lifted. The stable image of this source has zero fourth differential, so there is no fourth differential here. All targets of length at least five are removed by the same degree-76 argument. Its \(Q\)-image is the Moore bottom in \(M(72,15)\), local index 2. This line survives at least through page nine. Indeed among stable incoming possibilities the only unresolved one could come from \(M(73,6)\), requiring length nine to reach this target. All unstable incoming differentials have length at most eight since \(U(77,s)=0\) for \(s<8\). Thus naturality excludes every such boundary.

The \(R\)-column on \(U(77,16)\) is exactly this first bit, again excluding any contribution of \(x\eta\) there. Filtration 17 in degree 77 is empty. At 18 the map to \(M(73,17)\) is an isomorphism on second pages. There is no possible stable incoming boundary and one of the two lines supports a third differential. Consequently the unstable surviving dimension is at most one.

Choose a representative \(w\) of the surviving first bit of \(U(76,16)\). It has order two by the double test above. Its primary \(\eta\) vanishes. By the \(C\eta\) calculation in ord76.md, the symbol of \(w\eta\) is mask 1 in \(U(77,18)\), independently of the filtration-17 correction. This nonzero bit is not a boundary by the same stable comparison. Subtracting \(w\) if necessary leaves \(x\eta\in F^{19}\).

## The exact high correction

Let \(B_n:X_n\to\pi_{n-4}(J\wedge M)\) be the Moore comparison followed by height-one localization, where \(J=L_{K(1)}S\). First \(F^{19} X_{77}=F^{23}X_{77}\). At 19 and 21 the comparisons are isomorphisms onto sources of third and fourth differentials respectively. At 22 the comparison is again an isomorphism. The second differential from degree 78 removes one line, with the same rank as on the stable chart, and the other supports a stable fourth differential.

Use the paired comparison argument in the earlier project's lower_20261215/global/y_exact.md. For degrees 77 and 78 the initial thresholds are \((19,19)\), giving \((23,19)\) on page five. Since \(22>73/5+5\), the Chang comparison gives injectivity of \(B_{77}\) on \(F^{23}\). The paired thresholds for degrees 75 and 76 begin at \((18,18)\) and give \((22,18)\) on page five. The target filtration \(21>71/5+5\) gives permanent high detection in degree 75, so surjectivity in degree 76 persists at filtration 23 and above. Thus \(F^{23} X_{76}\) maps onto \(F^{22}\pi_{72}M\). This latter subgroup has order four by the two stable lines at 35 and 36, both detected under localization. The real K-theory fiber sequence gives \(\pi_{72}J=C_2\) and cyclic \(\pi_{71}J\) of order divisible by four, so \(\pi_{72}(J\wedge M)\) also has order four. This proves that \(B_{76}\) is onto from \(F^{23}\).

Choose \(a\in F^{23}X_{76}\) with \(B_{76}(a)=B_{76}(x)\). It has order at most two. Naturality under the suspended precomposition \(\eta\) gives \(B_{77}((x-a)\eta)=0\). This product is in \(F^{23}\), where the comparison is injective. Taking \(x'=x-a\) after the earlier adjustments proves the claim.

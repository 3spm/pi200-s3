# The bottom ν obstruction in degree 71

Use the [main hypotheses](../LOWER.md), including the minimal layer splitting and filtered Moore comparison. Write \(B_j\) for the tower through level \(j\), \(L_j\) for its GEM layer, \(k_j:B_{j-1}\to BL_j\) for the obstruction map, \(X_n=\pi_n(S^3)_{(2)}\) and \(q:X_n\to\pi_{n-4}(S/2)\).

**Claim.** Let \(s\in X_{68}\) satisfy \(q(s)=0\). Suppose its image at level 13 is \(x'\sigma\) for some \(x':S^{61}\to B_{13}\). Then \(s\nu=0\). This works even if the [partial lift](../collective/scale61proof.md) has a nonzero sixth differential.

## Extension at level 15

Take \(C=S^{68}\cup_\nu e^{72}\). Since \(\sigma\nu=0\) in this stable range, there is an extension \(\mu:C\to S^{61}\) of \(\sigma\). We first extend the level-13 map \(x'\mu\) up the tower. Use the [minimal obstruction argument](../geometry/level16.md) and change \(x'\) in its last layer to put \(k_{14}x'\) in the sole minimal coordinate \(U(60,14)\). This is possible because the obstruction is a first cycle. Such a change does not affect \(x'\mu\) in \(B_{13}\), since any \(S^{61}\to L_{13}\) becomes null on \(C\).

If \(k_{14}x'=0\), lift \(x'\) to \(B_{14}\). The new obstruction after precomposition by \(\mu\) is zero since \(H^{61}(C)=0\). Otherwise put \(K_j=K(\mathbb F_2,j)\) and take \(D=\operatorname{fib}(S^{61}\to K_{61})\) for the nonzero coordinate. There is a map \(D\to B_{14}\) over \(x'\), with fiber map \(K_{60}\to L_{14}\) the chosen inclusion. Also \(\mu\) lifts to \(D\), again by \(H^{61}(C)=0\).

It suffices to show that the obstruction \(k_{15}\) pulled back to \(D\) vanishes on the lifted \(C\). Only degrees 68 and 72 matter. Restriction from \(D\) to \(K_{60}\) is injective there by the Serre spectral sequence, since the other possible fiber degrees are 7 and 11. In degree 68 the restriction is zero as \(U(67,15)=0\). In degree 72 the primary entries from \(U(60,14)\) to \(U(71,15)\) are
\[
                         (Sq^{11}Sq^1,\ 0).
\]
The contractible summands are separate under the primary splitting. The class \(Sq^1\iota_{60}\) on \(K_{60}\) extends to \(a\in H^{61}(D)\) because its only possible nonzero outgoing Serre differential would target \(H^{61}(S^{61})\otimes H^1(K_{60})=0\). Thus by injectivity the degree-72 entries on \(D\) are \((Sq^{11}a,0)\). Both pull back to zero on \(C\). This proves the lift through level 15.

The bottom of the lifted \(C\) kills \(\nu\) there and agrees with \(s\) at level 13. Their difference at level 15 has filtration at least 14. Its filtration-14 symbol is a first cycle and the primary \(\nu\) column from \(U(68,14)\) is zero. Hence that difference kills \(\nu\) at level 15 as well, by the single connecting-map computation. This proves \(s\nu\in F^{16}X_{71}\).

## Vanishing in homotopy

In fact \(q\) is injective on \(F^{16}X_{71}\). Apply the [paired comparison and differential conventions](../root/core/proof.md).

* At filtration 16 the comparison takes the only line isomorphically to Moore row 666, with no incoming differential. Thus a class in the kernel has zero symbol there.
* Filtration 17 is empty. Filtration 18 is hit by the third differential from \(U(72,15)\). The second target is empty and the comparisons on both lines are isomorphisms, with Moore arrow \(667\to705\).
* At filtrations 19, 20 and 21 use the second-page isomorphism \(5f>71+13\). Filtration 20 is empty. Rows 737 and 775 at the other two filtrations support Moore differentials of lengths 3 and 4 to rows 774 and 845. Any remaining unstable line must therefore die by that page.
* From filtration 22 the comparison is injective on page five. The paired thresholds for degrees 71 and 72 go from \((17,18)\) through \((20,18),(21,18)\) to \((22,18)\). In Moore stem 67 the stable filtration is at least \(21>67/5+5\), so [Chang's theorem](https://arxiv.org/pdf/2009.02834#page=10) gives a final fifth page. Injectivity persists, and separated convergence handles all extensions.

Now \(q(s\nu)=q(s)\nu=0\) by naturality for suspended right factors. This proves the claim.

Run **python3 -B scale71.py** for the [finite certificate](scale71.json). The [core replay](../root/core/replay.sh) checks the same Moore comparison file against a fresh resolution.

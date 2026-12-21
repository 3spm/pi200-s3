# Factoring the η obstruction in the actual group

Work at two. Write \(X_n=\pi_n S^3_{(2)}\), \(U(n,f)\) for its ordinary mod-two unstable Adams second page in **absolute** degree \(n\), and \(F^f\) for the corresponding filtration. Let \(M=S/2\), \(J=L_{K(1)}S\), and use the [Moore comparison](../../../work/highvanish/omega2.md) of [Baer, Theorem 2.5](https://arxiv.org/pdf/2609.23984#page=5)
\[
 q:X_n\longrightarrow\pi_{n-4}M,\qquad
 B_n:X_n\xrightarrow{q}\pi_{n-4}M\longrightarrow\pi_{n-4}(J\wedge M).
\]
The comparison on the second page lands in \(M(n-4,f-1)\). The right actions here commute with these homomorphisms because the sphere maps used as right factors are triple suspensions. Use the tower, product and chart hypotheses of [the main proof](../../LOWER.md).

**Lemma.** There are \(u\in F^9 X_{56}\) and \(v\in F^8 X_{42}\), with \(2v=0\), such that for every \(x\in F^7 X_{61}\) satisfying \(q(x\eta)=0\),
\[
                    x\eta=e\,u\nu^2+d\,v\bar\kappa
                  \qquad\text{in }X_{62},\qquad e,d\in\{0,1\}.
\]
Here \(\bar\kappa\) is the stable class of stem 20 detected by \(g\) in filtration four. No particular value of either coefficient is needed.

The [certificate](certificate.json) was obtained by [rebuilding the matrices](replay.sh) and running [the verifier](check.py). Masks are in increasing generator order, with first bit 1. The stable row identifiers below are from the Moore database in the [Lin–Wang–Xu data](https://zenodo.org/records/14875701), with the [differential conventions of Notation 3.5](https://arxiv.org/pdf/2412.10876#page=13).

## Comparison and forced differentials

For \(n=55,62\) use the [paired comparison argument](../../../work/highvanish/comparison.md). The Mahowald isomorphism holds for \(5f>n+13\). Start with the bounds for injection in \(n\) and surjection in \(n+1\) and pass from page \(r\) to \(r+1\) by
\[
 (i,j)\longmapsto(\max(i,j+r),\max(j,i-r)).
\]
Indeed an incoming boundary can be lifted by surjectivity, and an outgoing differential can be tested by injectivity. At \(n=55\) this takes \((14,14)\) to \((18,14)\) on page five. At \(62\) it takes \((16,16)\) to \((20,16)\). At these injectivity thresholds the stable filtration \(f-1\) is at least \((n-4)/5+5\). By [Chang, Theorems 1 and 4](https://arxiv.org/pdf/2009.02834#page=10) the Moore fifth page there is final and localization detects the high subgroup. Injection persists because there are no later stable boundaries. In particular \(B_{62}\) is injective on \(F^{20}X_{62}\) by separated convergence.

The following arrows have one-dimensional unstable sources with nonzero comparison to the stated one-dimensional stable source. The final column records the actual outgoing differential and its target in the stable table.

| Unstable source | Length | Unstable target | Moore rows |
|---|---:|---|---|
| \(U(56,13)\) | 3 | \(U(55,16)\) | 330 → 349 |
| \(U(56,15)\) | 4 | \(U(55,19)\) | 350 → 392 |
| \(U(62,13)\) | 3 | \(U(61,16)\) | 414 → 444 |
| \(U(62,15)\) | 4 | \(U(61,19)\) | 445 → 503 |
| \(U(62,16)\) | 3 | \(U(61,19)\) | 470 → 502 |
| \(U(63,15)\) | 3 | \(U(62,18)\) | 471 → 504 |

Each earlier outgoing target is empty or the corresponding second differential is forced zero by the [secondary equations](../../../work/differentials/tracks.md). An earlier incoming differential would make the nonzero stable source a boundary too soon. Thus each displayed arrow really occurs by naturality. The two rows targeting \(U(61,19)\) use distinct successive quotients.

## The two factors

Take \(u\) with symbol 1 at \(U(56,9)\). Its only possible incoming source through filtration 7 is \(U(57,6)\), which already supports a nonzero \(d_2\) to \(U(56,8)\). In degree 55 the entire second page consists of single lines in filtrations \(13,14,16,19,22,26,27\). The finite computation goes through 65. This suffices since a lambda word of length greater than its stem must end in \(\lambda_0\), and right multiplication by this cycle then identifies the three successive cochain groups computing the tail, including each adjacent stem.

* In filtration 13 the image under \(q\) supports \(d_4\) at Moore row 322. If still present on page four this line must support that differential, so it cannot receive the \(d_4\) from filtration 9.
* At 14 a nonzero \(d_2\) is forced. The lines at 16 and 19 are hit by the first two arrows in the table, before a differential from filtration 9 could reach them.
* At 22 the comparison is an isomorphism on the second page and Moore row 437 supports \(d_2\).
* At 26 and 27 the injection from page five precludes any later incoming boundary.

This proves survival and hence existence of \(u\). Take \(v\) with symbol 1 at \(U(42,8)\) by the [degree-42 calculation](../../bockstein/k42.md). That argument excludes all possible differentials, forces \(F^{10}X_{42}=0\) and checks the zero \(h_0\) coefficient at filtration 8, giving \(2v=0\).

## Removing the successive symbols

The table removes all lines in degree 62 in filtrations 13 through 19. Hence \(F^{13}X_{62}=F^{20}X_{62}\), and \(B_{62}\) is injective there.

Start with \(x\eta\in F^8 X_{62}\). The lines at 8 and 10 are empty. A nonzero symbol at 9 would give mask 2 after multiplication by \(\nu\) in \(U(65,10)\). The only possible incoming differential there is \(d_2\) from \(U(66,8)\) with image spanned by mask 4. The product of actual representatives gives a tower lift, so its mask cannot support an outgoing differential. This contradicts \(\eta\nu=0\), and gives \(x\eta\in F^{11}\).

In filtration 11 the comparison has columns \([1,1]\) into the single Moore row 380 in stem 58, filtration 10. This row has no incoming boundary. The only possible source in stem 59 at filtration at most 8 is row 369 at 8, with zero \(d_2\). Hence \(q(x\eta)=0\) forces any representing symbol to have mask 0 or 3. Multiplication of \(u\) by \(\nu\) gives mask 1 in \(U(59,10)\), and the next \(\nu\) matrix has columns \([3,0]\). Subtract \(e\,u\nu^2\) with this matching symbol, leaving a class in \(F^{12}\).

At filtration 12 the \(d_2\) columns are \([2,0]\). The possible symbols in the kernel have masks 0 and 2. The stable right product of \(v\) with \(g\) has mask 2, by the independent resolution lift in the replay. Thus subtracting \(d\,v\bar\kappa\) leaves a class in \(F^{13}\). These subtractions are valid even if a raw product symbol is an incoming boundary. In that case its coset in the associated graded is zero, and the same is true of the matched symbol. For the passage from stable right products to representative symbols see [the connecting-map argument](../../bockstein/detection.md#why-the-primary-product-detects-an-actual-composite). For \(v\bar\kappa\) its dimension bound is \(42+20+3\le 2\cdot42-2\) for realizing the four transitions, and \(62+12<2(42+8)\) for the algebraic lift.

Finally \(B_{62}(x\eta)=0\), and both subtracted terms map to zero since \(\pi_6J=\pi_{20}J=0\) by the [real K-theory fiber formula](../../../work/package/first.md). Injectivity on \(F^{13}\) kills the entire remainder. This proves the asserted equality in homotopy, including any additive extensions.

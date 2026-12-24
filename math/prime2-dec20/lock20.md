# One further rank through filtration 20

Use the tower, signed comparison, finite-source and ordinary chart hypotheses of `longer.md`, `seven.md`, `lock20boundary.md` and the cut at 14. All masks are decimal. Denote the ordinary rows at 199, 200, 201, 202 and 203 by \(Y_s,X_s,Z_s,W_s,V_s\). Use \(K(n)\) for the Moore source with top cell \(n\), \(j\) for pinch and \(C\) for the coextension of \(\eta\). The relevant comparison \(R\) acts on ordinary and two-cell sources, as in the supplied finite-source comparison. In particular its map on the \(\eta\) cofiber commutes with the second differential, bottom restriction and top pinch.

**Claim.** Suppose \(Z_{17}[2]\) is a raw final cycle and the projections on masks 1 and 4 of incoming boundaries at \(V_{20}\) have joint rank two. Then
\[
 \sum_{t\le20} c_t\ \le\ 12+y_{17}+y_{19}+y_{20}
                        +I_{13}+I_{14}.
\]
Here the \(y\)'s count losses of the existing ordinary \(R\) tests from additional boundaries in stem 199. The claim allows further ordinary incoming losses in stem 200. The proof counts normalized relative doubles through 20 before projecting them to the absolute tower.

## An extended vanishing statement

For every partial lift starting at \(W_{16}\) and continuing through 18, its right \(\eta\) vanishes through 18 in the interval. Indeed the ordinary second cycles at 16 have basis \(3,5,8\) and both \(\eta W_{16}\) and \(\eta W_{17}\) vanish. In the \(\eta\) cofiber with top 204 the second differentials on these bottom symbols with zero top correction are top-only, with entries \(8p_{180},8p_{180},0\) in \(V_{18}\). Apply \(R\) to the first of these calculations. The input maps to a top-only class because \(R W_{16}=0\), and every such class has zero second differential because \(d_2 V_{16}=0\). On the output, \(R(8)=24\) in \(W_{18}\), nonzero modulo \(\eta Z_{17}=\langle32\rangle\). Thus \(p_{180}=0\). The cofiber description of the next product symbol gives the assertion. Equivalently, there is an extension over the cofiber through 18, and changing its bottom lift by classes from layer 17 onward does not change the product through 18.

The same assertion holds for every lift beginning on \(W_{15}\) with symbol in \(\langle32\rangle\). In fact \(Y_{14}[32]\) has second and third differentials zero, with no incoming second ambiguity at its third target. Use a lift through 17. Its \(\nu\)-product gives a lift of \(W_{15}[32]\) through 18. Its right \(\eta\) is zero through 18 by \(\nu\eta=0\). This also follows by extending \(\nu\) across the \(\eta\) cofiber, a filtration-one operation with bottom \(\nu\). Subtract this particular lift when the symbol is 32. The difference starts at 16 after removing first boundaries, so the preceding paragraph applies. This argument needs only a finite lift of \(Y_{14}[32]\).

## Excluding the literal symbol 2

Let \(A\) be the subgroup of actual homotopy on the tail starting at 14 with first symbol in \(D=\langle2,8,16\rangle\subset X_{14}\). Initial first boundaries can be removed by exponent-two connecting images. Suppose a double \(2y\), \(y\in A\), vanishes through 19 in this tail and has a representative \(x\) starting on layer 20 with symbol 2. The chosen null through 19 extends \(y\) over \(K(201)\) through 19. The continuing obstruction is \(jx\) on \(K(200)\) by the same two-fiber argument used in the joint calculation at 17.

Apply \(C\) to this extension. Its leading symbol in \(W_{15}\) is zero or 32. In the raw Moore coordinates at 14, the three nonzero coextension columns are \(8\mapsto32\), \(16\mapsto64\) and \(640\mapsto16\). Column 16 is excluded by the second differential. Column 640 has bottom 5, and the basis of the bottom kernel is \(2,5,8,16,32,65\), so it cannot occur on a vector with bottom in \(D\). The coextension has obstruction \(Cjx=x\eta\). This begins at 22 because the primary \(\eta\) on \(X_{20}[2]\) vanishes. Thus the coextension gives a partial lift \(w\) through 21. Its obstruction \(u\in Z_{22}\) has \([10]u=1\) by the hidden \(\eta\) test at 20. The two ambiguities \(\eta X_{21}\) and \(d_2 W_{20}\) are killed by that functional.

By the extended vanishing statement, \(w\eta\) starts at 19. The remaining argument of `lock20boundary.md` now applies to this particular lift, even though \(w\) itself may start at 15. For clarity, \(\eta Z_{22}=0\) and the hidden \(\eta\) on the basis \(2,4,8,16\) has values \(8,0,8,0\) in \(W_{24}\). Bit 8 kills all next primary changes and the incoming second and third images there. Hence the obstruction of \(w\eta\) starts at 24 with bit 8 set.

Remove the actual cycle spanning \(V_{19}\) supplied by \(\eta^2 Z_{17}[2]\). The remaining symbol in \(V_{20}\) lies in the third cycles \(\langle3,4,8,16\rangle\). An actual raw boundary with bit 1 available by hypothesis removes its 3 component. The remaining \(4,8,16\) are the image of \(\eta W_{19}\), and all of \(W_{19}\) consists of second cycles. Add a corresponding correction through 21 to \(w\). Its obstruction changes \(u\) only by a third incoming boundary, killed by test 10. After the subtractions the product starts at 21, so its obstruction at 24 is in the second and third images and cannot have bit 8. This contradiction excludes 2. The proof uses the actual lift of the original double to identify the obstruction. It does not assume that an arbitrary relative symbol extends.

## Counting the ranks

Count \(2A\) through 20 with the filtration in the tail starting at 14. Its rank through 18 is at most \(3+y_{17}\). This is the normalized part of the cut at 14 in `longer.md`. In detail, the doubles vanish through 16, the joint test at 17 leaves at most \(y_{17}\) dimensions modulo the two paid lines from 14 and 15, and in the relative kernel the coextension test at 18 excludes bit 2 on the four second cycles. In grades 19 and 20 the primary \(R\) tests give upper bounds \(3+y_{19}\) and \(3+y_{20}\) on the dimensions of the respective raw preimages of double symbols. They apply after absolute projection even when the projected element is zero. In grade 20 this tested space contains the literal vector 2 in its primary kernel. The argument above excludes that vector from the raw preimage of the relative doubles, including their relative boundary ambiguity. Thus the grade-20 allowance falls to \(2+y_{20}\). Projection to the absolute tower cannot increase length through 20, even when symbols move to a later filtration.

The remaining cost through 20 is at most \(4+I_{13}+I_{14}\). The first two grades cost \(1-z_{12}\) and at most \(3+I_{13}\) by the existing actual order-two directions. At 14 the \(R\)-images 67 and 56 are available apart from at most \(I_{14}\) directions, and 68 is an actual order-two direction when \(z_{12}=0\). Together with \(D\) these span the ordinary second cycles. Subtract available actual order-two lifts before passing to the tail. This costs at most \(I_{14}+z_{12}\) further directions. Adding these terms proves the claim.

In particular, equality \(a+3b=87\) in the previous ledger would require no extra incoming losses, full prefix allowance \(7+y_{17}\) through 18, and both allowances \(3+y_{19}\) and \(3+y_{20}\) in grades 19 and 20. It also requires both hypotheses of the claim by the seven tests and the shifted endpoint count. Their sum contradicts the displayed bound, giving \(a+3b\le86\).

Run `python3 -B lock20.py /path/to/extracted/Pi200-New-Chat` with the directory containing `batch_20261215`. The check uses only the supplied chart and matrix inputs. As in the preceding work, the comparison and convergence assumptions are mathematical premises.

## Uniform form used in the numerical certificate

It is enough above to have an incoming raw boundary at \(U(203,20)\) with bit 1 set. If none exists, use the hidden \(\nu\) test on the literal mask 16 in grade 18 from [seven.md](../source/batch_20261215/transfer/seven.md). Its hidden value has bit 1 set, independent of the next correction. The primary kernel of \(\nu\) contains the entire relative plane \(\langle1,8,16\rangle\) at 18 and these relative symbols give actual double symbols, possibly zero, in the absolute tower. This cuts one dimension at 18 in place of the saving at 20. If \(I_{17}>0\) we may allow that dimension back. Thus in all cases
\[
 \sum_{t\le20} c_t\le 12 + y_{17}+y_{19}+y_{20}+I_{13}+I_{14}+I_{17}.
\]
This only uses the indicated ordinary input at 17 when \(I_{17}=0\). Both of its earlier outgoing costs are zero. In particular the two hypotheses of the initial claim do not enter the numerical bound as additional assumptions.

The allowance through 20 is 43. The remaining generator tests at 21 and later give 10, plus one high split. The losses at the ordinary sources and the targets in stem 199 together cost at most twice the total extra outgoing rank in stem 200. Allowing all other missing dimensions once gives
\[
 G\ge42-I_{13}-I_{14}-I_{17}-2(64-L),
\]
with a saving of at least \(I_{13}+I_{14}+I_{17}\) on that last loss budget, since those ranks are incoming and cannot reduce the stem-199 tests. Equivalently \(G\ge42-2(64-L)\). This gives \(a+3b=2L-G\le86\).

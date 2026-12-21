# A common obstruction test at 24

Use the chart conventions, one-step pullbacks on the principal tower, and finite-source hypotheses of [transport17](transport17.md). Write \(V=U(203)\), \(W=U(202)\), \(Z=U(201)\), \(Y=U(199)\). The test at the target is bit 8 in \(W_{24}\). It kills incoming second and third boundaries there.

Each of
\[
                    V_{17}[4],\qquad V_{18}[8],\qquad V_{18}[4]
\]
has a partial lift through 23 with obstruction killed by this test. These lifts are needed only through the indicated finite window. In particular this assertion does not prove permanence of any of the symbols.

## Ordinary products

First, on any partial input starting with \(U(195,22)\), the \(\sigma\)-product vanishes through 23 and its value in \(W_{24}\) has bit 8 zero. The two primary columns vanish. The two hidden columns computed using the \(\sigma\)-cone are \(4p_{505}\) and zero, and \(\sigma U(195,23)\) lies in the line 16.

Take \(U(196,16)[2]\) or \(U(196,17)[1]\). Their primary \(\sigma\) products are the first two symbols in the assertion. Each source lifts through 20. The second and third tests vanish, and the full target of the possible fourth test from 16 is the second image at \(U(195,20)\). The next obstruction at \(U(195,21)\) can be reduced to 0 or 4. Change the partial lift by the two third sources \(U(196,18)[2,17]\), whose columns are 1 and \(2+4p_{2010}\) without second ambiguity.

The key point is
\[
                       4=\nu U(192,20)[1]\quad\text{at } U(195,21).
\]
The latter input lifts through 23 by its second and third tests. Subtract the \(\nu\)-product of that partial lift from the obstruction if necessary. Its \(\sigma\)-product vanishes in the required window by the stable relation \(\nu\sigma=0\), as stated in [Strickland's discussion of Toda's calculations, p. 13](https://strickland1.org/toda/toda.pdf#page=13). To see the length explicitly, the source is available through 23, and the composite is needed through 24. There is only one new terminal GEM, where the path comparison for a null composite is trivial by the dimension argument in [transport17](transport17.md). At the lower endpoint one may retain the original cutoff 20. The remaining obstruction starts in 22, where the preceding \(\sigma\)-test applies.

In all the obstruction calculations below, removing an earlier leading symbol means lifting the difference off that layer. A connection from a changed preceding choice can be subtracted before continuing. In particular, the connecting class of a partial lift carries the whole later obstruction, even when its first symbol is zero. If a subtraction is made just for a product test, its image is controlled in the same window before lifting the residual difference. In the ordinary calculation the only changes on passing back from the cutoff 20 to the target at 24 come from layers 21 and later, once the actual \(\sigma\)-product of the \(\nu\)-term has been nulled. More explicitly, choose the null after shifting the starting layer of that term to 21. The possible difference on layer 20 is in a GEM, where a degree-10 composite track from the lower-dimensional source has zero projection by dimension. Thus the comparison holds already from 21. At 24 the remaining incoming second and third changes miss bit 8.

## A Moore lift for the third symbol

Take \(m=512\) in \(M(189,17)\). Its second differential is zero, and its product with \(\alpha\) has symbol \(V_{18}[4]\). We show that the \(\alpha\)-product of its relative obstruction starting in \(M(188,20)\) vanishes through 23 and passes the test in 24 after the permissible earlier corrections.

**Removing layer 20.** The original third equations put the symbol in \(\langle4,16,256\rangle\), including the second boundary 16. The entire obstruction is a connecting class, so is a third cycle. But 256 has third image 64 modulo \(\langle2,24\rangle\), and the two pure tops have zero third image. Thus only pure tops 4 and 16 remain. Each can be subtracted with a lift through 23 on \(U(188,20)\) followed by pinch. On a pinch \(\alpha\) acts by \(\sigma^2\). The first \(\sigma\) has zero primary symbol on these two inputs. Its image therefore starts at \(U(195,22)\), and the ordinary test above applies. These subtractions preserve the existence of the remaining obstruction through 23.

**Clearing the bottom at 21.** The bottom of the original obstruction is the ordinary obstruction of the restriction of \(m\). A top pinch does not change it. Its symbol at 21 is a second and third cycle in \(U(187,21)\), hence lies in
\[
              \langle8,16,1+2p_{373}\rangle .
\]
Indeed 4 has nonzero second column, and units 1 and 2 have third columns \(p_{373}\) and 1 with no second ambiguity. The bottom masks 8 and 16 are removable by second sources in \(M(189,19)\) with bottom 1 or 8. To remove \(1+2p_{373}\), use the connection of a two-layer representative of \(M(189,18)[256]\). Its second obstruction is pure top 16 at 20, removable as before. Its bottom is the third obstruction of \(U(188,18)[1]\), namely \(1+2p_{373}\) modulo 8 and 16. This is why the shared coefficient matters. We only used a mixed **two-layer** representative here, so no mixed third-cycle assertion about 256 is needed. These connecting changes can be made on the initial lift with symbol \(m\).

What remains at 21 is pure top. In \(M(188,21)\) the pure top coordinates are \(1,2,4,8\), and the ordinary 16 has zero pinch. The only forbidden ordinary second column on the top is 1, whose value 2 stays nonzero in the mixed chart. The allowed ordinary top representatives extend through 23. Their first \(\sigma\) lands on layer 22, so the same second \(\sigma\)-test applies. Subtract these pinches.

**Clearing one bottom at 22.** The bit 4 of the bottom at 22 can also be removed by a connecting correction from the original source. Take \(M(189,19)[2048]\), with bottom 32. Its second obstruction is pure top 12 at 21, already handled. On its bottom the third value in \(U(187,22)\) is
\[
                    22+2p_{1055}+32(p_{1470}+p_{1472})
\]
with zero second ambiguity. This has bit 4 set. The subtraction after removing the intervening top 12 therefore clears mixed mask 32. The preceding pure tops and their corrections can be removed in order, or chosen together by first projecting to the bottom. Through this step the remaining partial obstruction extends through 23. Only two layers, 22 and 23, are now needed. A second obstruction from the remaining symbol at 22 is allowed. The full source at 22 has raw coordinates \(1,2,4,16,32,64,128,256\). An arbitrary pure top contributes to the product only by two primary \(\sigma\) columns here, and the first of them vanishes on every input of \(U(188,22)\). We can therefore add a two-layer top with mask 2, if needed, to replace mask 64 by 66. This reduces the remaining check to
\[
                          \langle1,4,16,66,128,256\rangle.
\]
The primary \(\alpha\) is zero at 22 and 23, so changing the representative on the next layer has no effect.

## The last mixed calculation

It remains to test the first hidden \(\alpha\) at 22 on the displayed space. We already handled pure tops. For the others use the following three second cycles. In each row the operation in the middle is the smash product on Moore sources.

| Source in filtration 21 | Moore operation | Symbol at 22 | Initial \(\alpha\) on the source |
|---|---|---|---|
| \(M(187)[2564]\) | \(\eta_M\) | 256 | \(Z_{22}[16]\) |
| \(M(185)[32]\) | \(\nu_M\) | 322 | 0 |
| \(M(181)[32]\) | \(\sigma_M\) | 338 | 0 |

All three inputs extend through 23. Commute the sphere factor with \(\alpha\) through 24. The first row passes the test by the zero hidden \(\eta\) of 16 at \(Z_{22}\) and the next primary \(\eta Z_{23}\) columns. The second passes because \(\nu Y_{23}=0\), and the third because \(\sigma U(195,23)\subseteq\langle16\rangle\). The three middle outputs span \(256,66,16\). 

For 128 take the extension \(E\) of \(\eta\) applied to the second cycle \(U(186,21)[8]\). The composite from the sphere in degree 202 to that in 186 is dual, up to sign, to the composite of the dual of \(\alpha\) with the coextension \(C\) dual to \(E\). A stable map of spheres represents its own Spanier–Whitehead dual under the sphere identifications up to sign. Use the dual factorization. The first symbol in \(M(201,22)\) vanishes by the primary dual column. Its restriction to the bottom at 23 also vanishes, because that restriction is a \(\sigma^2\)-product and \(\sigma U(193,22)=0\). Thus the remaining symbol at 23 is pure top, whose coextension has no bit 8 in \(W_{24}\). This proves the test for 128.

The terminal comparisons have a source lift through 23 and require only one more stage. The single-layer path argument of [transport17](transport17.md) applies at both ends, or one can compare from layer 21 and use that the incoming images from layers 21 and 22 at 24 miss bit 8. No claim about a free fourth or higher coefficient was required.

The [verification program](late24.py) computes the raw second operations, common third images including their possible boundaries and all comparison columns used here.

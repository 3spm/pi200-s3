# Partial lifts and the order-four rank

15 December 2026. Use the hypotheses of the [previous calculation](jumps.md), including the actual accelerated and Bousfield–Kan tower comparisons, finite-source compatibility, signed tracks, exponent, support, chart and convergence. All numbers below are conditional on those inputs. For \(X=\pi_{200}(S^3)_{(2)}=C_2^a\oplus C_4^b\) the new result is
\[
                  \boxed{15b\le389,\qquad b\le25.}
\]
This removes \((8,26),(9,26)\) and leaves [951 integer pairs](../../outputs/Pi200-longer-allowed.csv). It also gives
\[
 D_5\le23,\quad D_6\le22,\quad D_7\le21,\quad
 J_4,J_5\le22,\quad b+D_5\le48,\quad b+2D_5\le71 .
\]
\(D_d\) counts independent actual doubles with filtration jump at least \(d\), and \(J_d=D_d-D_{d+1}\). [Rank table](../../outputs/Pi200-longer-bounds.csv) · [integer combinations](longer.json) · [program](longer.py).

## A finite interval on which doubling is natural

Write \(P[i,j]=\mathrm{fib}(Y_j\to Y_{i-1})\), with \(Y_j\) retaining layers through \(j\), and \(L_i=P[i,i]\). Work in high abelian homotopy degrees. For \(j\ge i\) take
\[
 A(i,j)=\mathrm{im}\big(\pi P[i,j+1]\longrightarrow\pi P[i-1,j]\big).
\]
Equivalently take the image through \(j\) starting at \(i\), divided by connecting images from the single layer \(L_{i-1}\). This extends the [two-layer construction](../../bockstein_20261214/R_secondary.md). Maps inducing \(E_2\)-isomorphisms induce isomorphisms here. Indeed filter the image by the first nonzero layer \(t=i,\ldots,j\). A representative zero below \(t\) in \(P[i-1,j]\) can also be lifted starting at \(t\), by exactness after restricting the longer lift below \(t\). Its symbol lifts through \(j+1\), so it is in the raw cycles through \(d_{j+1-t}\). Its ambiguity is all incoming boundaries from layers \(i-1,\ldots,t-1\), through \(d_{t-i+1}\), again by the interval exact sequence. Both lists include the first page. This identifies the finite associated quotients and suffices even for nonsplit group extensions.

There is a natural homomorphism
\[
       \Delta:A(i,j-1)\longrightarrow A(i+1,j),\qquad [u]\longmapsto[2u].
\]
Choose \(u\) on \(P[i,j]\). The errors in this choice come from \(L_j\) and the connecting image from \(L_{i-1}\), both killed by two. The leading layer of \(2u\) is zero and it lifts through \(j+1\) since the obstruction group on that layer has exponent two. Thus it is in the indicated image. In particular its target retains the distinction between boundaries coming from \(i\) and those coming from \(i-1\).

Use \(R\) from the [actual tower zigzag](../../bockstein_20261214/R_comparison.md). On the accelerated free group on \(S^2\) let \(\iota\) be induced by a degree minus one map of \(S^2\). Three facts matter.

1. On each \(A(i,j)\) of the input, \(\iota\) acts as negation. Transport to the ordinary tower of \(S^3\) by the natural comparison. The suspension map is homotopic to inversion on the group \(S^3\). The projections of the product give an \(E_2\)-isomorphism from the tower of \(S^3\times S^3\) to the product of towers. Indeed in the free simplicial algebra calculation of that comparison take the tensor product of the two free resolutions. It is free on the two sets of generators, resolves the tensor product over the field, and indecomposables modulo positive operations split as their direct sum. Thus the product also splits on \(A\). The map induced by multiplication is a homomorphism with both axis restrictions the identity, hence is addition. Apply it to the graph of inversion.
2. On homotopy of **each input layer** of the accelerated tower, \(\iota\) acts as the identity. In [Bousfield–Curtis, Theorem 7.3 and §8](https://math.mit.edu/~hrm/palestine/bousfield-curtis-spectral-sequence.pdf#page=12) the single-weight groups are natural in mod-two homology. On one sphere generator the restricted Lie terms have only power-of-two weights, since every bracket of restricted powers of one generator vanishes. The lambda operations multiply the weight by powers of two. Hence in a band \([2^s,2^{s+1})\) only its first weight contributes. The projection onto it is an isomorphism on homotopy, by the finite weight filtration. Degree minus one fixes the mod-two generator.
3. On the accelerated intervals \(R\iota=R\) on homotopy. The James–Hopf map is natural for the smash square, on which the degree is plus one. This works before passing to the limit by the [weight estimate](https://msp.org/agt/2019/19-1/agt-v19-n1-p03-s.pdf#page=21) used in the zigzag. A based homotopy on the smash square induces compatible homotopies on the free group quotients by functoriality, using simplicial models and simplicial homotopies or a cylinder. The second factor of \(R\) then preserves the equality.

Suppose \(u\) lifts from layer \(i\) through \(j\) in the input of \(R\). By the first fact, on \(P[i,j]\) write
\[
              (1+\iota)u=\partial w+\mathrm{inc}\,z,
\]
where \(w\) is on \(L_{i-1}\) one degree higher, and \(z\) on \(L_j\). Both are first cycles. For \(w\) restrict to the initial layer. For \(z\) take the obstruction to the next layer. In both cases the second fact makes the result zero, and the connecting term extends. Thus
\[
                 2Ru=\partial Rw+\mathrm{inc}\,Rz.                 \tag{1}
\]
In \(A(i,j)\) the first term drops out. If \(Rw\) is a raw final cycle it also drops out in \(A(i+1,j)\), since it can then be lifted through \(j\). These conclusions transfer across the zigzag by naturality of \(\Delta\) and of terminal \(E_2\) symbols. No inverse map on raw first layers is needed.

One more detail concerns an input through 17. Its obstruction to 18 is a first cycle represented in \(U(200,18)\) by a second cycle, since the actual connecting map lands in the full remaining tower. The second cycles span \(1,2,8,16\) and \(R\) vanishes on them. Consequently the image by \(R\) can be extended through 18 after changing the lift on layer 17 to remove a first boundary. This keeps its class in \(A(i,16)\), hence keeps its double through 17. Existence of such an extension transports by the projection \(A(i,17)\to A(i,16)\).

## Which inputs last long enough

All masks here are decimal. Let \(p=I_{12}\), and \(v=v_{15}+v_{16}+v_{17}\le\min(1,p)\) as in [the protected-column calculation](jumps.md). Let \(y_{17}\) count the additional losses of the ordinary primary and hidden \(R\) tests at 17 from stem-199 boundaries. Use their full test domain, including the hidden test on 4 at target 18.

* In \(U(201,14)\), inputs 1 and 2 are second and third cycles, with \(R\)-images 67 and 56. In \(U(201,13)\) use 2 and 4, with images 16 and 4. Both are third cycles by the [early calculation](../hsigma/early.md) and the ordinary chart.
* Mask 4 at 13 comes from \(U(194,12)[1]\) by \(\sigma\). Its input has zero third differential. The fourth target \(U(193,16)\) has second cycles \(2,4\) and the \(\sigma\) columns are \(44,0,0\). Hence mask 4 lasts through 17.
* Mask 2 at 13 can fail at 17 only if \(y_{17}\ge1\). The calculation follows below. Write \(e\) for its possible loss, so \(e\le y_{17}\).

Use the Moore space with top cell \(N\), denoted \(K(N)\), and the [actual filtration-one lift](../hsigma/early.md) \(\alpha\) pinching to \(\sigma^2\). Its primary action reads \(H_{16}\) on the bottom. At \(K(187)\) in 13 the pure bottom 1 is a second cycle. Its product is 108 in \(U(201,14)\). Among the units of 108 only 8 has nonzero third differential and its output has bit 64. The bottom of the Moore third target belongs to the second cycles of \(U(185,16)\), namely \(2,4,8,16\). Their \(H_{16}\) columns are \(0,4,0,64\). Thus the paid third image is \(64+c\,4\) modulo the paid second line 10. In particular it has no extra 34 component.

At \(K(187)\) in 12 take bottom 1. Its second differential is a possible top 3, cancellable by the top unit 1 with second differential 3. Its product is mask 2 at 13. The ordinary bottom third differential is zero modulo 16. Choose its actual obstruction on the bottom to start at 16, by changing layer 13 by bottom 4 if needed. This change is available on the Moore source through 14 since \(h_0\) is zero there and \(d_2(4)=16\) on the bottom.

Let \(w'\) be the resulting Moore obstruction starting at 15 on \(K(186)\). Its first symbol is top-only \(jz\) for \(z\in U(186,15)\). Then \(d_2 z=0\) because \(w'\) lifts and pinch is injective on \(U(185,17)\) by \(h_0 U(185,16)=0\). Subtract the pinch of a lift of \(z\) through 17. Its product with \(\alpha\) is zero through 17 since this composite is \(\sigma^2\) and the first \(\sigma\) on \(U(186,15)\) is literally zero. The residual obstruction starts at 16. Its bottom symbol is a second cycle in \(U(185,16)\) because the subtracted pinch has zero restriction and the bottom is still the restriction of the full obstruction. Here one uses the ordinary minimal coordinates, removing initial first boundaries. Its product through 17 therefore lies in \(\langle4,64\rangle\). Naturality of the relative connecting map gives this same bound on the fourth obstruction of mask 2 modulo earlier incoming boundaries. This calculation needs only the displayed finite lift of \(z\).

After the paid lines \(10,64+c\,4\), a nonzero fourth differential of 2 therefore makes the literal 4 an ordinary boundary. The [hidden test](../../bockstein_20261214/theory_agent/rank_bound.md) on 4 reads 32 at stem 199 in 18, independent of next primary choices and paid boundaries. This forces the claimed loss \(y_{17}\). [Matrix entries](longer-input.json) are extracted by [longer-input.py](longer-input.py).


## Cutting the double subgroup through 18

Write \(c_t=\dim\operatorname{gr}^t(2X)\). We prove
\[
 \sum_{t\le18}c_t\le7+y_{17}+n_{13},\qquad
 0\le n_{13}\le \min(2,I_{13},y_{17}+p-v),\qquad n_{14}=0.       \tag{2}
\]
Here \(n_{13}\) is an allowance for unavailable directions of the plane \(16,4\), and \(n_{14}\) the corresponding allowance for \(67,56\). Only doubling through the indicated cutoff is in question.

First apply (1) at \(i=14,j=17\) to the two lifted inputs at 14. In \(A(14,17)\) the only possible terminal symbol of their doubles is in \(R U(201,17)=\langle112\rangle\). This group is represented in \(P[13,17]\). The [coextension test](../../bockstein_20261214/theory_agent/c17.md), with [its required bit](../c17/proof.md), vanishes on doubles in this interval and on the incoming boundaries from 13 and later, and reads one on 112. Indeed the pinch of a double vanishes, and only Moore boundaries with sources at least 13 occur. Thus both images have double zero through 17 in this interval. They can be extended through 18 as above. Their doubles at 18 are allowed to be arbitrary when using them to normalize at 17.

Now use \(i=13,j=17\) on the available inputs at 13. If \(p=v\), mask 2 of \(U(201,12)\) is a raw final cycle. This is immediate for \(p=0\). For \(p=v=1\), if it failed, an independent raw final cycle would remain. Its pinch, the actual Moore lift of bottom 3, and the protected pinch of 2 would span all possible second cycles at \(V_{12}\). The [protected-column argument](jumps.md) would give \(v=0\), a contradiction. Since \(R U(202,12)=\langle2\rangle\), the connecting term in (1) vanishes even in \(A(14,17)\). The same test on 112 shows that both available images have double zero through 17. If \(p>v\), work instead in \(A(13,17)\). The doubles through 17 in the absolute tower then have combined rank at most one, since the terminal \(R\)-image has rank one. Restricting to their kernel costs at most \(p-v\). Together with the possible fourth loss this costs at most \(y_{17}+p-v\) directions.

If \(i_{18}=0\), there are no ordinary incoming boundaries at 18 on pages two and later, since none were paid there. All the chosen input directions through 17 at 13 can therefore be taken through 18. Apply (1) at \(j=18\) in \(A(13,18)\). The absolute symbols of their doubles at 18 lie in \(R U(201,18)=\langle17,24,16\rangle\), all with bit 2 zero. If \(i_{18}>0\), the entire actual row at 18 has dimension at most three and no bit test is needed there. Independently, actual order-two lifts from the plane at 13 always leave at most \(I_{13}\) missing directions. Use the better of these two constructions.

For clarity, here is the passage from these finite lifts to actual ranks. The quotient at 12 contributes at most \(1-z_{12}\) doubles. At 13 there are six places, with the actual order-two direction 1 and at least \(2-n_{13}\) independent partial directions just constructed. Take the subgroup of actual inputs at 13 whose first symbol lies in their span. Complementary inputs cost at most \(3+n_{13}\) doubles. For inputs in the subgroup, subtract the corresponding partial representatives through 18. The differences now start at 14 and their doubles agree with the original doubles through 17 in the absolute tower. When \(i_{18}=0\) any change of double at 18 has bit 2 zero. Initial first boundaries may be removed by connecting images of a GEM, which do not change doubles.

Use these differences in \(P[14,18]\). Their doubles are zero through 16 by the [first hidden matrix](../fiber/v14.md). To count their **absolute** image at 17, normalize the first symbols as in the [joint test](../fiber/v17.md). Subtract the partial representatives 67 and 56 and, if available, the actual double 68 from filtration 12. These changes preserve the absolute double through 17. The possible absence of 68 costs at most \(z_{12}\), paid by the missing double at 12. In this last normalization one can use actual lifts for 68. For 67 and 56 their doubles are zero even in \(P[13,17]\), but need not vanish in \(P[14,17]\). We count the span of **normalized** double symbols at 17 before projecting, which bounds the absolute image there. The projected symbols are actual double symbols, so the ordinary primary and hidden \(R\) tests apply. The coextension and simultaneous tests apply in the interval. Thus the absolute rank there is at most \(y_{17}+z_{12}\).

For the rank through 18, a possible relative symbol at 17 killed by projection needs particular care. If \(i_{18}>0\), use the absolute row cap three directly. If \(i_{18}=0\), choose the normalizations at 14 from inputs lifting through 18, again because there are no incoming boundaries there. Equation (1) at 18 limits their **absolute** doubles to the same plane with bit 2 zero. Thus we can use the normalized differences themselves for both rows, allowing at most \(z_{12}\) complementary inputs as before. In \(P[14,18]\) their relative symbols at 17 have dimension at most \(y_{17}\) modulo the two paid boundaries from 14 and 15, by exactly the joint test. In the kernel of this relative projection their doubles start at 18 and have bit 2 zero by the [cutoff test](../fiber/v14.md). Their absolute images at 18, including all subtracted corrections, then lie in the three-dimensional plane of second cycles with bit 2 zero. The relative symbols already counted at 17 cost at most their rank even if they project to zero at 17 and reappear at 18. This gives a combined allowance of \(3+y_{17}+z_{12}\).

The tests here require lifts only through 18. Indeed for a partial input with double represented starting at 17, extend it over the Moore source through 16 by the chosen null of that double. The relative connecting image through 18 is the pinch of the chosen double. Its coextension through 19 and its shifted comparison through 17 are determined by this restriction, since the shifts are \(+1,-1\) respectively. A further bottom obstruction on layer 19 contributes only from 20 and 18 respectively. The [simultaneous next-symbol proof](../fiber/v17.md) therefore applies with the same common correction. For the ordinary hidden test one uses equality of the absolute doubles through 17 and independence of the next primary correction. No assertion about permanence of the subtracted partial classes enters.

Adding \(1-z_{12},3+n_{13},3+y_{17}+z_{12}\) proves (2). The two rows named “partial 13” and “partial 14” suffice with the old rows of [jumps.py](jumps.py) for \(15b\le389\). All multipliers are in the entry for \(b\) of [longer.json](longer.json). They include the three shared losses, so a failed partial normalization cannot be charged again for free.

## Additional rows for longer jumps

Use the notation of [the jump model](jumps.md). There are no extra incoming losses through 14. The second differential from 12 is zero by the [earlier injectivity test](../PROOF.md) and \(i_{15}\le p\). Write \(d,f\) for the ranks of the third and fourth arrows from \(U(201,13)\). The possible extra incoming ranks through 16 and 17 are bounded by \(p+d\) and \(p+d+f\), respectively. The third arrow from 14 has only its paid rank one.

The \(R\)-image of the kernel through page three at 13 still contains the whole plane \(16,4\). Through page four it loses at most \(y_{17}\) by the computation above. Restriction to final cycles costs at most the remaining ordinary outgoing rank, and the independently constructed split 1 remains. Thus
\[
  3+i_{15}+i_{16}\le a_{13}+p+I_{13},\qquad
  3+i_{15}+i_{16}+i_{17}\le a_{13}+p+I_{13}+y_{17}.
\]
One may measure \(v_{17}\) on the raw preimage of actual doubles, including ordinary boundaries, since this is all the generator and split deductions use. Its rank is at most \(c_{17}+q_{17}\), where \(q_{17}\) counts ordinary incoming rank from 12 at 17. All incoming arrows from 13 onward are killed by the coextension test. Since \(i_{15}+i_{16}+q_{17}\le p+d\), the first inequality also holds with \(v_{17}-c_{17}\) added on its left.

Finally the doubles from 14 reaching 18 in the original tower have at most three places there plus \(i_{17}\) for dimensions moving past 17 under projection. The two paid boundaries at 17 are already present at the cutoff. From 15 the leading symbol at 14 is zero so the joint test gives \(m_{15,17}\le y_{17}\). From 19 primary doubling is zero, and the two-step symbol at 21 vanishes by the [second-page kernel](bshort.md) and zero primary from 20. Thus a double starting there and reaching 22 has a pinched symbol hit through page three, with zero allowance by [the third calculation](bshort.md). The additional ordinary target charges through 21 use sources only through 18 since all second arrows have been paid.

The program combines the inequalities with nonnegative integer multipliers. The certificates for \(D_5,D_6,D_7\) give \(6D_5\le143,\ 3D_6\le68,\ 3D_7\le65\). Those bounds do not require the finite-interval normalization in (2). To regenerate the optimization use `python3 -B longer.py --generate` in this directory. The saved combinations use only integer arithmetic for evaluation.

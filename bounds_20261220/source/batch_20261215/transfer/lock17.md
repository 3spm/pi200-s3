# The coextension test on the extra source 2048

Assume the filtered and signed comparisons on finite sources used in [the cutoff at 14](../fiber/v14.md) and [the Moore lift](../hsigma/early.md). Use \(K(N)\) for the Moore source with top cell \(N\), \(V_s\) for \(K(201)\) in filtration \(s\) and \(W_s\) for \(K(200)\). Write \(E\) for extension of \(\eta\) over the Moore space, \(C\) for coextension, \(\alpha\) for the filtration-one Moore lift pinching to \(\sigma^2\), and \(H_d\) for the primary coefficient dual to \(\xi_1^d\).

**Claim.** On a Moore lift of \(2048\in V_{13}\) through 17 the fifth obstruction in \(W_{18}\) has \([8]C=0\), with the same test on earlier ambiguities from 14 onward. On a pure pinch this is test \([2]\) of \(U(200,18)\). The claim uses no permanence assumption for 2048.

## First two layers of the coextension

The input is \(E\) applied to \(U(199,12)[1]\). Indeed its bottom is 32 and top zero, by the two primary coefficients \(H_2\) and \(\xi_1^3+\xi_2\). Choose any two-layer representative of 1. The stable composite used by \(CE\) in stem 3 is an even multiple of \(\nu\), because it has filtration at least two and \(\nu\) generates the 2-local stable 3-stem with nonzero filtration-one symbol. The \(\nu\)-product has symbol 8 at \(U(202,13)\). Its primary and first hidden doubles vanish, and \(h_0\) on \(U(202,14)\) is zero. Thus the coextension of this two-layer representative after applying \(E\) vanishes through 15. Equivalently, take any lift of the \(\nu\)-product through 15 and double it there. Such a lift exists by \(d_2(8)=0\). Its last-layer choice is killed by doubling. The composite on the original two layers determines precisely this restriction, as its shift is two.

Changing the lift with leading symbol 2048 changes the next coextension symbol by \(C V_{14}\subseteq\langle16,32,64\rangle\) in \(U(202,15)\). Here one must allow top 16 in \(V_{14}\) since the difference need only be a first cycle. The earlier proof treated the plane \(16,32\). For a source lifting through 17 the coextension lifts through 18. Use the right \(\eta\)-product of the whole coextension. Its first symbol in \(U(203,16)\) is either zero or 16.

## A lift of 16 with controlled fourth obstruction

Take the pure bottom 16 on \(K(189)\) in 15. It is a Moore second cycle. Apply \(\alpha\) to a lift through 17. This gives a lift through 18 of \(U(203,16)[16]\). Its obstruction through 20 is the product by \(\alpha\) of the original Moore obstruction \(w\) in layers 18–19 on \(K(188)\). The bottom of \(w\) in 18 is a multiple of 128, modulo \(32,72\), by the ordinary third chart at \(U(188,15)\). Remove those second boundaries by changing the layer-16 lift. This is possible on the Moore source since all \(h_0\) on \(U(188,16)\) vanish.

The bottom 128 is \(\eta\) on \(U(186,17)[2]\). Subtract the Moore extension \(E\) applied to a two-layer representative of that unit if this component occurs. Its \(\alpha\)-product through 20 is zero. Indeed the stable composite has stem 16 and filtration at least two. Its only possible second-page detection is \(h_1h_4\), as verified in the cobar complex by [lock17.py](lock17.py). Its action is zero since \(H_{16}\) on \(U(187,18)\) vanishes. The remaining top-only symbol of \(w\) on 18 can be removed by the pinch of a two-layer ordinary lift. Its product is \(\sigma^2\), zero through 20 since the first \(\sigma\) on \(U(188,18)\) is zero. What remains in layer 19 contributes only \(H_{16}U(187,19)\subseteq\langle2\rangle\). In particular the product obstruction starts in 20 and has bit 4 zero.

## Comparing the actual \(\eta\)-product

At \(U(203,17)\) all third differentials on \(2,4,8,16\) have tested bit 4 zero. To see this, pure bottom \(8,64,256\) on \(K(189)\) in filtration 16 are Moore second cycles. Their \(\alpha\)-products are \(6,8,16\) and the entire target bottom contributes through the same \(H_{16}U(187,19)\). Also 4 is \(\sigma\) of \(U(196,16)[2]\), a third cycle. The incoming second boundaries into \(U(202,20)\) have bit 4 zero.

Compare the actual \(\eta\)-product above with the lift constructed using \(\alpha\), taking the zero lift when the first symbol is zero. Their difference starts in 17. Its bit 1 is detected by bit 1 of \(R\) into \(U(202,17)\), since the columns are \(35,0,0,0,0\). The two images have bit 1 zero individually.

* For the \(\eta\)-product, \(R\) kills each of \(16,32,64\) at \(U(202,15)\). Thus the next possible image is in \(\eta U(201,16)=\langle8,16,32\rangle\).
* For the \(\alpha\)-product the bottom 16 in \(U(188,15)\) has \(R=0\). The possible top on 15 can be removed by the pinch of a two-layer representative. It contributes through \(\sigma^2 U(188,15)\subseteq\langle8\rangle\). The remaining layer 16 contributes through \(H_{16}U(187,16)\), with columns \(20,0,52,8,0,32\).

The second boundaries into \(U(202,17)\) also have bit 1 zero. The difference of lifts through 18 therefore contributes only a third differential from the tested kernel at 17, modulo second boundaries. Its obstruction on 20 has bit 4 zero. By naturality with \(\eta\), this reads bit 8 on the obstruction in \(U(201,19)\), since the columns there are \(0,2,2,4,2\). The earlier coextension ambiguities are killed as in [the cutoff proof](../fiber/v14.md). This proves the claim.

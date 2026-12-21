# The fourth differential at filtration 16

Under the hypotheses of [the protected-column calculation](protect.md), [the signed calculation](delta.md) and [the lift in degree 201](lift201.md), together with the project's [primary comparison for R](../source/bockstein_20261214/R_comparison.md) on two-cell sources, one has
\[
                 d_4 Z_{12}=0,\qquad i_{16}=0.
\]

Let \(K(N)=S^{N-8}\cup_{\sigma}e^N\). Write \(p^*\) for precomposition with its top pinch, and use raw coordinates with the top bits first. Both \(p^*\) and \(R\) have filtration shift zero and commute with the differentials. They commute with each other because the pinch is suspended. The symbol calculations below are on the second page. On a pure top, passage to the two-cell chart quotients by the primary \(\sigma\)-image.

Take \(x=2\in U(202,12)\), which is a second cycle. Its \(R\)-image is \(z=2\in Z_{12}\), a third cycle by [protect.md](protect.md). Thus \(R d_3 x=0\) on page three. There are no incoming second boundaries at \(X_{15}=U(200,15)\), so a representative of \(d_3 x\) must lie in the literal kernel of
\[
 R:Z_{15}\longrightarrow X_{15},\qquad (276,40,256,0,256).
\]
That kernel is spanned by 8 and 20. The first is a second boundary from \(U(202,13)\) and the second is \(\sigma\) on \(U(194,14)[1]\). Consequently \(p^*x\) is a third cycle on \(K(202)\), even without knowing whether \(x\) itself is a third cycle.

Now use
\[
                       p^* d_4 z=R d_4(p^*x)
\]
on \(K(200)\) in filtration 16. Raw bit 8 is well-defined there through the fourth page. The primary \(\sigma\) image from \(U(193,15)\) is the line 4. All incoming second columns from \(K(201)\) in filtration 14 vanish. The entire second page on \(K(201)\) in filtration 13 is spanned by pure tops \(1,2,8,16,32\). Each is a pinch from a second cycle at \(Z_{13}\), where every third differential vanishes by [delta.md](delta.md). Hence there are no incoming third boundaries either.

The right hand side has bit 8 zero already on the second page. Indeed the raw basis on \(K(201)\) in filtration 16 is \((1,4,8,16,64,128)\). The four pure tops contribute by the ordinary \(R\) columns \((1,0,2,4,0)\), none containing 8. The last two inputs are bottom masks 2 and 4 at \(U(193,16)\). Their contributions to the top use the coefficient dual to \(\xi_1^8\) of the comparison, since the attaching map has Hopf invariant one and only \(Sq^8\) can act nontrivially across this gap modulo decomposables. In the project's primary export, both entries to the top bit 8 are identically zero, including every free coefficient.

By [protect.md](protect.md), \(d_4 z\) has a representative in \(\langle4,8\rangle\). The preceding test excludes 8. The ordinary second image in \(X_{16}\) already contains 4. This proves \(d_4 z=0\). The other unit of \(Z_{12}\) lifts through 17 by [lift201.md](lift201.md). Together with the vanishing from 13 this removes every additional incoming rank in filtration 16.

Run `python3 -B sigma16.py` in the proof bundle. The test uses the ordinary and two-cell coordinates and the compressed primary comparison file `r16.txt.c.gz`.

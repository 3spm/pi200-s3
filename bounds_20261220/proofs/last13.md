# Vanishing of the last fourth differential from filtration 13

Under the hypotheses of [the two-layer comparison](sigma17.md), [the preceding five units](five13.md), the [extension calculation](delta.md) and the project's [bit-128 proof](../source/batch_20261215/c17/proof.md), one has
\[
                    d_4 Z_{13}=0,\qquad i_{17}=0.
\]

The five-unit result reduces this to the sum \(z=3\) of the first two units. On \(U(202,13)\) the second columns are \((8\lambda,8,8,0)\), and the primary \(R\) columns are \((3,0,0,16)\). Choose the second cycle \(b=1+2\lambda\) mapping to \(z\). Write \(y=d_3 b\) in \(Z_{16}\), with no second boundaries there. By [delta.md](delta.md), \(R y\) is a second boundary at \(X_{16}\), hence lies in the line 4. The \(R\) columns \((1,0,2,4,0)\) give
\[
                        y\in\langle2,8,16\rangle .
\]

## Removing 8 before applying the signed comparison

Write \(K(N)\) for the Moore source with top cell \(N\) and \(E\) for the right extension of \(\eta\) over that source. Its columns on \(U(202,13)\) and \(Z_{16}\) respectively are
\[
             (0,2048,2048,0),\qquad (256,8,512,1024,0).
\]
On \(K(203)\) at 17 the mask 1024 is on the bottom, and all incoming second columns from \(K(204)\) at 15 vanish.

In \(K(204)\) at 14, the class 2048 has a third obstruction which is pure top. Indeed precompose the second cycle 1024 on \(K(201)\) at 13 with \(\nu_M=1_M\wedge\nu\) in the stable range. The result is \(2080=2048+32\). The primary coefficients on the two corresponding cells are dual to \(\xi_1^4\), and the cross term to \(\xi_1^5\), by the Cartan formula on the smash with the \(\nu\)-cone. By the [plane calculation](../source/batch_20261215/transfer/plane16.md) the third image of 1024 lies in \(\langle4,8,4096\rangle\) including the second ambiguity, and each of these is killed by \(\nu_M\). Finally 32 is the pinch of an ordinary second cycle in \(U(204,14)\), so it contributes only a pure top.

Thus \(E y=d_3(Eb)\) is pure top and the second image cannot change its bottom. The displayed columns exclude 8, giving \(y\in\langle2,16\rangle\). In particular \(R y=0\) already on the second page.

## Reading the trailing obstruction

The first hidden \(R\) on each of the two remaining units of \(Z_{16}\) pairs to zero with all five tests
\[
                       1,\quad 4,\quad 10,\quad 48,\quad 80
\]
at \(X_{17}\). They are independent and annihilate both the next primary image 112 and the incoming second boundary 10. The signed calculation applies entry by entry before summing the output coordinates, since the scalar \(R\) columns and the \(Sq^1\) columns on both input units vanish. Hence both composites have no primary path of total operation degree one on either input. Additivity on their span follows from the two-layer group after quotienting by the trailing ambiguity.

By the two-layer comparison applied to the third obstruction of \(b\), the fourth obstruction of \(Rb=z\) is therefore a multiple of 112 modulo incoming boundaries through page three. The primary \(\eta\) column on 112 at \(X_{17}\) is 128 at \(Z_{18}\), while \(\eta z=0\) on the second page. Bit 128 kills every earlier boundary there by the project's bit-128 proof. Naturality forces the multiple to vanish.

This concludes the calculation for filtration 13. Both units of filtration 12 have zero fifth differential by [lift201.md](lift201.md) and [sigma17.md](sigma17.md). The second and third images from 15 and 14 are the already charged lines 10 and \(64+4p_{1251}\) modulo 10, so the additional incoming rank at 17 is zero.

Run `python3 -B last13.py` and `python3 -B R20sign.py` after the preceding checks. The latter extends the signed replay of `R17sign.py` to all ten tests using the same triangular archive and thirteen additional rows from the same source, included directly in the script.

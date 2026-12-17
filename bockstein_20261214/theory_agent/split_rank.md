# Simultaneous order-two and generator tests

Replay with `python3 -B theory_agent/split_rank.py` in the parent directory, after [rank_bound.py](rank_bound.py). This uses the [length ledger](../bounds.py) with \(L_0=67\), [the generator tests](rank_bound.md), [the filtered comparison](../R_comparison.md), and all their hypotheses. The primary version needs the filtered comparison on actual classes, the ordinary secondary doubling formula and the rank inputs used for \(L_0\). It does not use a mixed secondary symbol of \(R\). The stronger version also assumes the signed mixed comparison of rank_bound.md.

## Recovering the cost of late incoming arrows

In the notation of [cut37](../cut37.md), the proof of its bound in fact gives
\[
 \ell\,\operatorname{im}(\pi_{197}U_{36}\to\pi_{197}U_{14})\le 2.
\]
Indeed the projection to \(N_{34}\) has the same length estimate independent of the endpoint. Its kernel projects from \(C_{35}\). Start the cone tower at \(C_{14}\). The proof of vanishing of the cone from index 35 on by page four is unchanged, since all primary, second and third cycles and boundaries needed use layers with indices at least 32. The images in this fixed stage are separated under the same finiteness and contractible inverse-limit assumptions as in [cone.md §1](../../work/highvanish/cone.md). In detail a point of the intersection of the images of all later stages has a compatible system of lifts by finiteness. It therefore lifts from the inverse homotopy limit. This proves the displayed estimate.

For the exact couple of \(U\) index layers by their **absolute** spherical filtration \(t\), so layer \(t\) starts at \(U_{t-1}\). For \(t\ge37\), project \(\pi_{197}U_{t-1}\) into its own layer. This gives all actual cycle symbols. To compute the graded image at the endpoint \(U_{14}\), quotient by the symbols of the kernel of \(\pi_{197}U_{t-1}\to\pi_{197}U_{14}\). These kernel symbols are precisely the incoming boundaries with source filtration at least 15. This is the exact-couple description of the boundary filtration, since passing the endpoint from \(U_s\) to \(U_{s-1}\) adds the obstruction of the layer \(s\), of rank \(\operatorname{rank}d_{t-s}\) into \(t\). At \(U_0\) all sources have been included. Thus the displayed image bound counts both the actual tail and the ranks of all incoming arrows with source below 15.

Here the spherical-to-\(U\) comparison in [Baer, Theorem 2.5, Step 1](https://arxiv.org/pdf/2609.23984#page=4) is used at the level of resolutions as in cone.md. Its primary quotient removes \(\Lambda(1)\). This subcomplex contains only words in \(\lambda_0\), is concentrated on the bottom diagonal and maps isomorphically onto that diagonal in the sphere primary homology. Indeed neither an incoming primary boundary there nor a primary differential from it is possible, since the only positive-index factor in any word one stem higher is \(\lambda_1\) and both \(\lambda_0,\lambda_1\) have zero differential. This gives an isomorphism on page two above the bottom diagonal. All higher incoming arrows to the bottom diagonal vanish since the degree tower on \(\pi_3S^3\) is permanent. Thus the isomorphism above the bottom persists by induction on pages. For the projected tail length it suffices that the initial homotopy map is injective and sends spherical \(F^{37}\) to the image from \(U_{36}\).

In particular a differential out of stem 201 in filtrations 13 or 14 still costs one unit of the global length even when its target lies above the prefix.

## Four directions outside the doubles

Write \(I\) for the sum of the final outgoing ranks in stem 201 at filtrations 13 and 14, less two. The two already counted are \(d_2(16)=4\) and the [nonzero \(d_3(8)\)](../compat_agent/incoming17.md), both from filtration 14. All the other paid incoming arrows in the length ledger start later. In particular the coupled 21–22 allowance is from [filtration 19](../../work/differentials/m19.md). At 27 through 36 the original incoming ranks use second boundaries and the hidden double at 36 of a second boundary at 34. That symbol is zero already upon projection to the stage of the original source at 32, because the original boundary vanishes there and doubling commutes with projection. Thus its charge is independent of arrows from below 15. The supplementary incoming charges occur by short differentials from later sources, including [m30](../../work/rankopt/m30.md), [p31](../../work/rankopt/p31.md) and [m33](../../work/thirdpage/m33.md). Additional arrows from 13 and 14 land at filtration at least 16, by \(d_2=0\) at 13. The tail argument above handles all targets beyond 36. Consequently
\[
 O=67-L-I\ge0
\]
and \(O\) still includes every extra outgoing rank in stem 200 and every extra prefix loss in filtrations 12 through 15.

The geometric \(R\) kills doubles and has image of exponent two by the sign argument in rank_bound.md. The primary columns into stem 200 are
\[
 R_{201,13}=(16,16,4,0,0,0),\qquad
 R_{201,14}=(67,56,0,0,0,0,0).
\]
Restricting these two matrices to the raw final cycles costs at most \(I\) in total rank. Indeed both paid noncycles at 14 are in the kernel of its primary matrix and independent modulo the final cycles, since the first has nonzero \(d_2\) and the second is a second cycle with nonzero \(d_3\). Raw final cycles are symbols of actual lifts under the convergence hypotheses. Possible incoming boundaries at the **source** require no deduction as their images have to be boundaries at the target.

* At 13 there are no target boundaries by low vanishing in stem 201. There are no leading doubles either, since the stem-200 prefix below 12 is exhausted and \(h_0\) out of 12 vanishes.
* At 14 the only possible target boundaries come by \(d_2\) from 12 and lie in \(\langle 2,8,32\rangle\). All doubles into 14 come from the first hidden doubling \(T_{12}\), since \(h_0\) out of 13 is zero. Both columns of \(T_{12}\) have coordinate 1 zero. The coordinate 16 functional on \(T_{12}\) equals the same coordinate functional on \(D_{12}\) in stem 200. Thus it vanishes on every actual cycle. This calculation uses the hidden doubling formula on \(\ker h_0\), where the primary columns vanish literally. Coordinates 1 and 16 on 67 and 56 form the identity matrix.

Hence the four directions, after any loss of at most \(I\), are independent in \(X[2]/2X\). The high split class has a different filtration and contributes one more. As \(X=C_2^a\oplus C_4^b\),
\[
 a\ge5-I,\qquad G=a+b\ge G_0-2O.
\]
The second inequality uses [the generator tests](rank_bound.md) with \(G_0=35\) for the primary comparison and \(38\) for the signed mixed comparison. None of the \(I\) arrows consume a tested generator dimension, as they are incoming after the direct prefix.

Substitution gives \(3b+I\le134-5-G_0\) and \(2b+O\le62\). Thus **\(b\le31\) using primary \(R\)** and **\(b\le30\) using signed mixed \(R\)**. At \(L=67\) one must have \(a\ge5\). The individual lower bound on \(a\) without any equality assumption remains one. The extreme ledger cases in [split_rank.json](split_rank.json) are integer possibilities only.

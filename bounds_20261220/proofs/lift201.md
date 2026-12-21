# A lift of the first degree-201 symbol through level 17

Use the project's mod-two tower, finite-source comparison, product and stable-chart hypotheses. Let \(T_j\) retain layers through filtration \(j\) and \(F_j\) be the fiber over \(T_{j-1}\). Let \(U(n,s)\) denote the sphere second page in absolute degree \(n\). All masks are in the project basis.

**Result.** Mask 1 in \(U(201,12)\) lifts through \(T_{17}\). In particular its pinch in the Moore-source group \(V_{12}\) is a raw cycle through the fifth differential. This is a finite-page result. No permanence is asserted.

The prior project references below are relative to the root of the full computation. Run `python3 -B lift201.py /path/to/full-project` to check the new primary data. The two earlier geometric inputs are the chosen degree-62 order-two element in `batch_20261215/products/six.md` and the right lift of `lower_20261215/bockstein/detection.md`, suspended once.

## The obstruction at the first Moore space

Write \(P_n=S^n\cup_2 e^{n+1}\), with pinch \(p_n\). Use the stable Hopf actions on these Moore spaces in their Freudenthal ranges. Choose \(A:P_{62}\to S^3\) extending the order-two class \(x_{62}\) of symbol \(1\in U(62,7)\). The two cells start at filtrations 7 and 8, so the extension has filtration 7 and its symbol is unique. For the known class \(x_{61}\) of symbol \(1\in U(61,7)\), we have
\[
                A\eta_M\equiv x_{61}\nu p_{63}\pmod {F^{10}[P_{63},S^3]} .
\]

Indeed the cone of \(\eta_M\) has the cohomology of \(C\eta\wedge M\) with the indicated shift. The filtration-8 symbol is given by the connecting map on that cone. Its bottom is zero, by the ordinary η column on \(U(62,7)\). The words from that input to the two top coordinates \(U(64,8)\) are respectively empty and \(Sq^2 Sq^1\) alone. This latter word carries the bottom of the cone to the upper new cell by the Cartan formula. Thus the top is mask 2, exactly the ordinary ν column on \(U(61,7)\). Here and below a pure top symbol is understood modulo the primary image of 2. This computation uses the primary resolution on the suspended two-cell coefficients, as in the connecting-map proof in `lower_20261215/bockstein/detection.md`.

The difference consequently starts in filtration 9. The whole filtration-9 group on \(P_{63}\) is a second boundary. Indeed \(U(64,9)=0\) and the single line at \(U(63,9)\) is hit by \(d_2\) from \(U(64,7)\). To see the differential, multiply the source by σ to get the generator of \(U(71,8)\), whose second differential is nonzero by `lower_20261215/geometry/zeta.md`. Right multiplication by the actual σ commutes with the second differential. Since the primary 2 column on \(U(64,7)\) vanishes, that source extends on the second page to \(P_{64}\). Its differential restricts to the required bottom generator. This proves the congruence.

As \(\nu\sigma=0\), the congruence gives \(A\eta_M\sigma_M\in F^{11}[P_{70},S^3]\). Its symbol at 11 is purely on the top cell since \(U(70,11)=0\).

## The obstruction in degree 133

Take a Moore coextension \(w:S^{132}\to P_{69}\) of \(\theta_5\). Its cone has bottom \(Sq^{64}\), as in `lower_20261215/geometry/x61.md`. Put \(a=A\sigma_M w\). Its filtration-9 symbol is 1 by the successive columns on \(U(62,7)\) and \(U(69,8)\). In this computation \(U(70,8)=0\) so there is no top-cell ambiguity. There is no earlier incoming source in degree 133. We have
\[
                        a\nu=0,\qquad a\eta\in F^{13}\pi_{133} S^3.
\]
The commutations past \(w\) hold in the stable range for \(P_{69}\), since the source dimensions are at most \(135\le 136\). The first follows from \(\sigma\nu=0\). For the second, precompose \(A\eta_M\sigma_M\) by \(\Sigma w\). This raises filtration once. The resulting symbol at 12 is zero because the previous symbol was purely top and \(p_{70}\Sigma w\) has filtration 2. This proves the extra step.

## Retaining the correction after the right product

Set \(C=S^{132}\cup_\nu e^{136}\), \(W=C\cup_\eta e^{134}\). Extend \(a\) to an actual map on \(C\). Use a lift of \(a\eta\) to \(F_{13}\) to specify a null in \(T_{12}\), obtaining a map \(b:W\to T_{12}\). It starts in filtration 9. The restriction of its symbol to the ν cone is uniquely specified by the bottom because the 136-cell starts in filtration 10. The 134-cell may have a free coefficient in filtration 9. This coefficient makes no contribution below, since the projection of the right lift to that cell has filtration 5.

Use the suspended right lift \(L:S^{201}\to W\) of \((y,-\gamma)\) from `lower_20261215/literature/nu65.md` and `lower_20261215/bockstein/detection.md`. It has filtration 3, with \(y\) detected by \(h_2h_5^2\) and \(\gamma\in F^5\pi_{67}^S\). The composite \(bL\) lifts through \(T_{17}\). Here is a direct relative nullhomotopy argument.

Replace the η-cell by a cell attached along \(\eta(-\gamma):S^{200}\to S^{132}\), obtaining \(W'=C\cup_{\eta(-\gamma)}e^{201}\) with its natural map to \(W\). The map \(L\) lifts up to homotopy to \(W'\). Indeed the map of cofiber sequences is the identity on \(C\) and \(-\Sigma\gamma\) on the quotients. The projection of \(L\) lifts to the identity on the new quotient, whose connecting image is zero by naturality. Choose a lift of the identity and adjust its difference from \(L\) by a class in \(\pi_{201}C\). This stable argument is valid in spaces by Freudenthal. The chosen lift of \(a\eta\) in \(F_{13}\), composed with \(-\gamma\), lifts to \(F_{18}\) by the same five-step filtration comparison as in the finite right product. In the fiber of \(T_{17}\to T_{12}\) this gives a null, so the extension on \(W'\) to \(T_{17}\) can be taken to agree over \(T_{12}\) with the pullback of \(b\). This is the path description of the homotopy fiber, where the null in the lower stage is part of the lift. Precomposing with the chosen lift of \(L\) proves the assertion.

Finally the leading symbol of \(bL\) at filtration 12 is the primary product on the ν cone. The three successive connecting maps are defined in the interval of layers 9 through 12, as in `lower_20261215/bockstein/detection.md`. All dimensions there shift up by one. In the stable ν-cone basis of stem 69, filtration 3, the new primary product matrix has columns \((1,0)\) in \(U(201,12)\). The line pinching to \(h_1^2 h_6\) pairs to zero. It factors through a coextension of \(h_1\) across ν followed by \(h_1 h_6\), and the \(h_6\) columns on all of \(U(138,11)\) vanish. Since the pinch to the stable sphere is an isomorphism there, the other line, represented by the lift of \(h_2 h_5^2\), pairs to 1. The η-cell contributes nothing because its pinch is invisible at filtration 3. There are no earlier incoming sources in degree 202. This completes the finite-page claim.

## Consequence for the split and generator estimates

Here \(T_j\) in the construction above means the truncation retaining layers through \(j\). For the following comparison we use the relative interval of [the protected-column argument](protect.md) starting at layer 13. This convention avoids confusing the tower of truncations with the tower of fibers.

In that argument, up to and including grade 17 the entire missing kernel in grades 15–17 is generated by the connecting image of \(Z_{12}[2]\). Indeed \(Z_{12}[1]\) has zero connecting image on this interval by the lift just proved. Consequently the subgroup called \(P\) there agrees with \(D'\) through 17. In particular no omitted source at 12 costs a split test through 17. Both units have zero third differential. Of their fourth differentials only the second can contribute. The known second image in grade 16 has already been charged, and all possible additional third images from 13 are zero by [the signed calculation](delta.md). Thus \(i_{15}=0\) and \(i_{16}\le 1\).

For the Moore input at 12 the extension of mask 3 and the two independent pinches exhaust the second kernel. The first extends indefinitely. The pinch of unit 1 now lasts through 17. The pinch of unit 2 has zero tested obstruction by the protected-column argument in the original [jump calculation](../source/batch_20261215/transfer/jumps.md). This remains true on the surviving domains of every linear combination, by subtracting the first two lifts. Therefore the shared loss \(v\) in grades 15–17 is zero. No conclusion about the next obstruction of unit 1 is needed.

The estimates valid simultaneously are
\[
 \begin{aligned}
 \sum_{s=15}^{16}(a_s+I_s)&\ge3, &
 \sum_{s=15}^{17}(a_s+I_s)&\ge4,\\
 \sum_{t\le17}c_t+z_{12}+\sum_{t=15}^{17}i_t&\le4+y_{17}.
 \end{aligned}
\]
In the first two formulas the primary images \(40\), \(1,2\) and \(112\) are tested as in [the proof for the second unit](protect.md). The last formula is the same cumulative length calculation, now with zero extra cost from the omitted layer. Include the independent split factors at 12 and above 37, and the original estimates \(a_{13}+I_{13}\ge3\), \(a_{14}+I_{14}\ge2\). Put \(p=I_{12}\), \(k=\sum_{s=13}^{17}I_s\), \(O=64-L-p-k\), where \(L=a+2b\) and \(G=a+b\). We have
\[
 a\ge11-k,\qquad G\ge41-\min(1,p)-2O .
\]
The second inequality uses [the cutoff through grade 18](proof18.md) with the enlarged subgroup in [the protected-column argument](protect.md). We have not dropped a possible sixth differential from layer 12 into grade 18. Hence
\[
 \boxed{3b-a=2L-G-2a\le65+\min(1,p)-2p\le65.}
\]
The factors in this argument are counted with the induced filtration on the quotient by actual doubles. No claim is made that a finite-page class is a permanent cycle.

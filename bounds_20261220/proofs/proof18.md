# The cutoff at 13 through filtration 18

Use the ordinary, signed and finite-source comparisons, chart and endpoint assumptions of `plane16.md`, `lock17.md` and `jumps.md`. All three notes are in `batch_20261215/transfer`. Run `python3 -B check18.py PATH`, with PATH the unpacked project directory containing `batch_20261215`. The check uses the supplied ordinary, Moore and Hopf-cone coordinates.

## The ordinary fourth differential

Bit 8 in \(U(201,19)\) kills every incoming ordinary differential through page four. The page-two and page-three assertions are the same as in `fiber/v14.md`. For page four let \(\beta\) start in \(U(202,15)\) and lift through 18. The argument in `lock17.md` extends to arbitrary such \(\beta\) by two observations.

1. The right \(\eta\)-product starts in \(U(203,16)\) in \(\langle8,16\rangle\). Both directions admit comparison lifts. Use the Moore lift \(\alpha\) of \(\sigma^2\) on pure bottoms 16 and 32 in filtration 15 on \(K_1(189)\). These are Moore second cycles. Their products are 16 and 24. On **both** bottoms the ordinary third image in \(U(187,18)\) lies in \(\langle128\rangle\) modulo \(32,72\), and their primary \(R\)-images vanish. Thus the construction and \(R\)-test for bottom 16 in `lock17.md` apply to 32 as well.
2. The primary \(R\) on \(U(202,15)\) has columns \((0,0,20,8,0,0,0)\). It suffices that the right \(\eta\)-product on \(U(201,15)[4,8,16]\) has zero bit 1 through filtration 17. Each unit has primary \(\eta\) zero. The pure bottom on the \(\eta\)-cone \(K_2(203)\) has zero second differential on each of these three units. By the cone comparison this gives the hidden product modulo \(\eta U(201,16)=\langle8,16,32\rangle\), which has bit 1 zero. This uses only the three corresponding columns in `cones-b.json.gz`. Thus \(R(\beta\eta)=(R\beta)\eta\) also has bit 1 zero through 17.

For clarity, the commutation is needed on two layers. For a cohomologically zero right map, choose the representative through layer \(i+2\) in the two-layer image construction of `R_secondary.md`. The first layer and the obstruction in layer \(i+3\) vanish after precomposition because they are maps to GEMs. Changes from layer \(i+2\) and the connecting image of layer \(i-1\) are killed as well. This defines the shifted map on the two-layer images. It is natural for tower maps and hence for the inverses of comparison isomorphisms on these images. This applies to both \(\eta\) and \(\alpha\). At the second layer the remaining ambiguity is a second boundary. The cone used for the comparison at top dimension 204 only needs second-page compatibility.

Here are the remaining steps of the comparison. The obstruction for each \(\alpha\)-lift through 20 is obtained by applying \(\alpha\) to a Moore obstruction in 18–19. Remove \(32,72\) in its bottom using layer 16, where primary doubling vanishes. Remove 128 using the Moore extension of \(\eta\) on \(U(186,17)[2]\). Its composite with \(\alpha\) contributes zero by the stable \(h_1h_4\) calculation in `lock17.md` and the vanishing of \(H_{16}\) on \(U(187,18)\). A remaining top in 18 can be removed by pinch since \(\sigma\) on \(U(188,18)\) vanishes. Thus the product obstruction starts at 20 and is in \(H_{16}U(187,19)\subseteq\langle2\rangle\). For its \(R\)-test the bottom at 15 vanishes after \(R\), so the possible top contributes only \(\sigma^2 U(188,15)\subseteq\langle8\rangle\), and the following layer contributes via \(H_{16}U(187,16)\) with columns \((20,0,52,8,0,32)\).

Subtract the matching sum of comparison lifts from \(\beta\eta\) through 18. The difference starts in 17. Its bit 1 is zero because it is detected by bit 1 of \(R\), with columns \((35,0,0,0,0)\), and the second boundaries into \(U(202,17)\) have bit 1 zero. The third images of \(2,4,8,16\) have bit 4 zero in \(U(202,20)\) by the same \(\alpha\)- and \(\sigma\)-tests as in `lock17.md`, and second boundaries have bit 4 zero too. Therefore the product obstruction has bit 4 zero. Naturality and the columns \((0,2,2,4,2)\) of \(\eta\) from \(U(201,19)\) give the claimed bit-8 vanishing.

## A Moore test and its dimension cost

Write \(V_s=M(200,s)\), \(W_s=M(199,s)\), and use the test \([8]C\) on \(W_{18}\). Every incoming Moore boundary starting at 13 or later passes it. Indeed the primary \(C\) out of \(V_{13}\) is zero, so by naturality its fifth differential maps into the ordinary earlier boundaries just tested. The later sources use at most the fourth differential. On the pinch of \(U(200,18)\) this reads bit 2. The ordinary second differential has columns \((0,0,1,0,0)\), so its four-dimensional kernel now permits only three directions. There are no paid incoming boundaries at 18.

Repeat `plane16.md` with \(A=\pi_{200}T_{13}/\operatorname{im}\pi_{200}T_{19}\), \(D=2A^\circ\), and \(K\) the kernel of projection onto \(F^{13}X/F^{19}X\). The actual order-two class at 13 still permits removing bit 1 before lifting. Grades 15, 16 and 17 of \(D\) have dimension at most \(1,1,1+y_{17}\), respectively. At 18 take the full preimage in raw final cycles, which includes boundaries from 13 onward. Its pinch is zero in the cutoff and hence passes the test, so this raw preimage has dimension at most three. Taking the length of \(D\), then projecting, then adding \(1-z_{12}\) from filtration 12 gives
\[
 \sum_{t\le18}c_t+z_{12}\le 7+y_{17}.
\]
More precisely, write \(k_t=\dim\operatorname{gr}^t K\) for \(15\le t\le18\). By the endpoint argument the excess incoming rank already present at the cutoff is \(i_t-k_t\), which is zero at 15 and \(\delta\) at 16. The omitted sources are at 12, so \(\sum k_t\le p=I_{12}\). At 17 and 18 each incoming dimension already present reduces the preceding raw allowance by one. Thus
\[
 \sum_{t\le18}c_t+z_{12}+\sum_{15\le t\le18}i_t\le7+y_{17}+p+\delta.
\]
At 18, projecting can add at most \(k_{15}+k_{16}+k_{17}\) moving directions, giving \(c_{18}\le3+i_{15}+i_{16}+i_{17}-\delta\).

The same test on the absolute tower can be lost only from \(V_{12}\) on page six. Denote its loss by \(v_{18}\). The argument of `jumps.md` applies for this extra page. The protected symbol \(w=j(2)\) has coextension starting at 15, so its sixth obstruction lands among ordinary boundaries through page four, killed above. The actual extension of 3 and \(w\) therefore still give the protected plane. The total outgoing rank after page two from \(V_{12}\) is at most \(p\). Consequently
\[
 c_{18}+i_{18}\le 3+v_{18},\qquad \sum_{15\le t\le18}v_t\le\min(1,p).
\]

With \(k=\sum_{s=13}^{17}I_s\), \(O=64-L-p-k\), the prefix allowance through 18 is 34. The later and high tests contribute 14 as before. The second prefix inequality therefore gives \(G\ge41-p-\delta-2O\). The unchanged splits give \(a\ge11-p-k\) and \(a\ge10-k+\delta-\sum_{15\le t\le17}v_t\). Subtracting these three estimates from \(2L\) gives \(3b-a\le66+\sum_{15\le t\le17}v_t\le67\).

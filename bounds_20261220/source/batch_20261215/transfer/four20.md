# Pinched actual doubles in filtration 20

Use the premises and notation of [jumps](jumps.md), [the seven tests](seven.md) and [the finite-source comparison](../../bockstein_20261214/right_agent/right_source.md). Set \(p_t=c_t-e_{4,t}\) and \(q_{20}=c_{20}-e_{5,20}\). Then
\[
 p_{20}\le y_{20},\qquad
 q_{20}\le \min(2+y_{20},1+I_{16}+i_{19}+p_{20}),\qquad
 q_{20}+p_{19}\le3+I_{16}+p_{20}.
\]
In particular if \(I_{16}=i_{19}=y_{20}=0\), there is at most one ordinary double dimension detected through Moore page four at 20 and none through page three.

[Matrix check](four20check.py) augments the simultaneous third calculation by the last available source column \(n=204\). It imposes no incoming boundary equations there, and adds no extra left-comparison equations on that column. Zero in the auxiliary 205 slots implements the empty common-boundary constraint, with all third targets in columns 203 and below. The matrices retain the free coefficients. The run checks 87,136 third coefficients with 82,133 pivots. Masks are decimal with the top component in the low bits.

## The third boundary at 20

The only nonzero possible columns of \(V_{17}\to W_{20}\) are top 2 giving an ordinary boundary, 144 giving a multiple of 64 outside the pinch, and 8 (pure bottom 1) giving a vector in \(\langle2,8,16\rangle\). There are no incoming second boundaries here and no top first indeterminacy. After subtracting ordinary boundaries, any nonzero contribution to \(p_{20}\) thus has a representative \(x\in\langle2,8\rangle\) with the **single** source 8. Its bit 16 in the Moore output must vanish since no other column can cancel it. The primary \(R\) of 8 at 20 reads 4, so this direction costs \(y_{20}\). We exclude the remaining possibility \(x=2\).

Write \(w\) for the connecting image in Moore layers 20–21 of a representative of source 8 through 19, taking its full continuing obstruction. Let \(x'\) be an actual lift of 2, available because the adjusted symbol represents an actual double or an ordinary boundary. The difference \(w-jx'\) starts on 21. Its bottom is an ordinary incoming boundary into \(U(199,21)\) from 17 or later. Every such boundary has bit 1 zero. Indeed \(\nu\) reads bit 1 onto 4 at \(U(202,22)\), where the incoming second and third images vanish. The only nonzero \(\nu\) column of \(U(200,17)\) is 8 in \(U(203,18)\). This is \(\sigma\) of \(U(196,17)[1]\), a third cycle, with the entire fourth target \(U(195,21)\) killed by \(\sigma\). Thus the fourth image also has zero tested bit by naturality. The coextension \(C\) on \(W_{21}\) has columns
\[
 (0,16,0,0,0,16,\ 8,16,0,0,0).
\]
Consequently the difference contributes zero to test 10 at \(U(201,22)\).

The image of source 8 by \(C\) is 8 in \(U(202,18)\). Its obstruction starts at 22 because \(Cj(2)=0\) on the primary layer. All incoming second and third boundaries into \(U(201,22)\) lie in \(\langle4,10,16\rangle\), killed by test 10. The fourth differential on 8 is killed too. Indeed 24 lifts to mask 48 in the \(\eta\)-cofiber calculation with top 204 at 18, a second and third cycle. The second cycles at its fourth target with top 203 at 22 restrict to \(\langle4,10,16\rangle\). The complementary 16 is \(\sigma\) of \(U(195,17)[4]\), also a third cycle, with the fourth target mapping into \(\langle16\rangle\). Thus \(Cw\) pairs to zero. This contradicts the [hidden \(\eta\) value](seven.md) of one on mask 2 in that test, since \(Cjx'=x'\eta\). This proves \(p_{20}\le y_{20}\).

## The fourth boundary at 20

The only possible third columns from \(V_{16}\) are top 1, giving precisely the ordinary third column in \(\langle2\rangle\), and bottom 1, giving a multiple of 256, modulo the second line 4. A third cycle can therefore have its top 1 removed independently as the pinch of an ordinary third cycle. This changes its fourth image by an ordinary boundary modulo earlier Moore images. On the remaining columns \(C\) has image in \(\langle16,32\rangle\) at \(U(202,17)\), both second boundaries. At \(U(201,21)\) the second and third incoming images vanish. Consequently after ordinary boundary adjustment all fourth hits pass \(Cj\), which reads bit 4 onto 2. The primary \(R\) test reads the sum of bits 4 and 8. Hence \(q_{20}\le2+y_{20}\).

For the joint estimate take independent directions counted by \(q_{20}\) and choose partial halves in layers 16–20 by Moore exactness, as in [jumps](jumps.md). Mapping their leading symbols modulo incoming boundaries and actual order-two representatives costs at most \(1+I_{16}\) dimensions. Indeed the ordinary second cycles have dimension four, with paid boundary 4 and independent order-two candidates 1 and 2 from \(R\), losing at most \(I_{16}\). In the kernel subtract those actual representatives and connecting images. This preserves the double in the absolute tower and allows a start in 17.

The relative doubles from 17 vanish through 18 by primary doubling. At 19 the relative symbol lies in \(H=\langle4,8\rangle\) by the Moore second inverse image in [bshort](bshort.md). Here all ordinary units at 19 are second cycles, so this test applies even to partial halves. The symbol is an absolute boundary, costing at most \(\dim(H\cap B_{19})\le i_{19}\). In the kernel the relative double starts on 20 and its pinch is hit from 17 or later, so its absolute image costs at most \(p_{20}\). Finally the same \(H\) contains all representatives for \(p_{19}\) after ordinary boundary adjustment, by the two third columns from \(V_{16}\) above. Thus \(p_{19}+\dim(H\cap B_{19})\le2\). Adding the costs proves the stated estimates.

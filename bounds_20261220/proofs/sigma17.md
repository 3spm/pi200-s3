# The fifth differential on the second filtration-12 unit

Use the hypotheses and notation of [protect.md](protect.md), [sigma16.md](sigma16.md), [the primary comparison](../source/bockstein_20261214/R_comparison.md) and [the signed secondary comparison](../source/bockstein_20261214/R_secondary.md). The conclusion is
\[
                  d_5(Z_{12}[2])=0.
\]
Together with [lift201.md](lift201.md), both filtration-12 units therefore lift through level 17. This leaves no contribution from 12 to the incoming ranks through 17.

Write \(K(N)\) for the mod-two Moore source with top dimension \(N\), \(p\) for its top pinch and \(\alpha\) for precomposition by the filtration-one lift of \(\sigma^2\). On the second page its operation is \(H_{16}\) of the Moore bottom. We use \(B_r\) for the full subspace of incoming boundaries through page \(r\) in the second page, with \(B_1=0\).

## Retaining two layers of an obstruction

For \(r\ge2\), in the notation \(P[i,j]=\operatorname{fib}(T_j\to T_{i-1})\) of the signed secondary comparison, use the group
\[
 D_t^{(r)}=
 \frac{\operatorname{im}\{\pi_nP[t,t+2]\to\pi_nP[t,t+1]\}}
 {\operatorname{im}\{\pi_{n+1}P[t-r+1,t-1]\to\pi_nP[t,t+1]\}} .
\]
Use the corresponding groups of maps for Moore sources. The denominator is the connecting image and lifts to every longer interval. This is the signed comparison's \(D_t\) when \(r=2\). Projection to the first layer gives
\[
 0\longrightarrow E_2(n,t+1)/B_r\longrightarrow D_t^{(r)}
 \longrightarrow \ker(d_2:E_2(n,t)\to E_2(n-1,t+2))/B_{r-1}
 \longrightarrow0 .
\]
Indeed the initial symbol of the denominator runs through the boundaries from \(t-r+1\) onward, ending in \(t\). When that symbol vanishes, lift the preceding representative through \(t\). Its next obstruction gives exactly the boundaries from the same starting cutoff ending in \(t+1\). First boundaries at both ends are included in this description. This is also the proof of the two-layer sequence in the signed comparison with a longer preceding interval.

The relative obstruction of a page-\(r\) input starting at \(t-r\) gives an element of this group by taking its connecting image through \(t+1\). Changing the partial lift adds the displayed denominator. A boundary representative extends through all subsequent layers in the relative tower, since it is itself a connecting image. Thus this construction is natural, with initial symbol \(d_r\), and when that vanishes its trailing symbol is \(d_{r+1}\) modulo \(B_r\). Every backwards comparison which is an isomorphism from page two is invertible on these groups by the exact sequence.

We also use the shift
\[
                     \alpha:D_t^{(r)}(K(N))\to D_{t+1}^{(r)}(S^{N+14})
\]
with the corresponding suspension on mapping groups. It agrees with the one-stage refinement of the [partial right product](../source/batch_20261215/transfer/PROOF.md). For naturality across the comparison zigzag one can compute it directly. Choose a representative through \(t+2\), precompose and lift off layer \(t\). Such a lift exists because the precomposition is zero on mod-two cohomology. Its ambiguity comes from the connecting image of layer \(t\). Changes of the original lift through \(t+2\) come from the last GEM layer and pull back trivially. The result extends one further level since its obstruction pulls back trivially in that GEM. A change from the preceding interval maps to a connecting image from the shifted preceding interval, by the same lifting off its first layer. Equivalently use the path refinement in the cited proof on the representative and the preceding interval. This description makes the shift natural under maps of towers, in particular
\[
                            \alpha R=R\alpha
\]
on these two-layer groups. The ordinary primary operation on both end terms is \(H_{16}\) on the bottom. The shift commutes with the two-layer obstruction construction by the relative connecting maps.

Here is a useful special case at \(t=15\) on \(K(186)\). Suppose an element of \(D_{15}^{(2)}\) has pure top initial symbol. Its bottom restriction then has a trailing symbol \(s\in U(185,16)/B_2\). Its \(\alpha\)-image has zero initial symbol and trailing symbol \(H_{16}s\) modulo \(B_2\) at \(X_{17}\). To see this, the initial top is an ordinary second cycle because pinch in its second target is injective, by \(h_0U(185,16)=0\). Subtract the pinch of a two-layer representative which lifts one further step. That term acts through \(\sigma^2 U(186,15)=0\) at 17. This uses the two successive filtration shifts on the pinch, whose composite with \(\alpha\) is the actual \(\sigma^2\). What remains is computed by the primary operation on the trailing layer. Equivalently the incoming second boundary 8 at \(U(185,16)\) has \(H_{16}\)-image zero.

## A map on the fifth obstructions

Let \(u=U(187,11)[1]\), \(x=Ru=U(186,11)[1]\), and take \(v\) on \(K(187)\) in filtration 11 with pure bottom \(x\). The class \(u\) is a third cycle by the ordinary chart. The Moore class \(v\) is a third cycle by [protect.md](protect.md), and \(z=\alpha v=Z_{12}[2]\).

A representative \(y\) of the fourth obstruction of \(u\) belongs to \(\langle1,2,16\rangle\) in \(U(186,15)\). In fact the second columns there are \((0,0,32,0,0)\). On the remaining units \(1,2,8,16\) the third differential pairs with mask 6 as \((0,0,1,0)\), and that test kills the second boundaries. The \(R\) columns at this source are \((0,0,1,8,16)\). Hence \(Ry\) is zero or 16, the latter a second boundary from \(U(186,13)[4]\). Thus \(x\) is a fourth cycle.

We claim
\[
                    d_5 z=H_{16}(d_5 x)\pmod {B_4(X_{17})}.
\]
To bound the ambiguity, first verify
\[
                  H_{16} B_4(U(185,16))\subset B_4(X_{17}).
\]
The \(H_{16}\) columns on \(U(185,16)\) are \((40,0,4,0,64)\). The second image is 8. The only possible extra third column is \(2p_{1250}+4p_{1251}+16\) modulo 8. Its image \(4p_{1251}+64\) is the third column on \(Z_{14}[8]\) modulo 10.

For fourth boundaries, every unit of \(U(186,12)\) extends as a Moore second cycle on \(K(187)\). Indeed the pure bottom second columns there are \(3\lambda,0,0,3\) for a binary \(\lambda\), and the first top column is 3. The ordinary third differential vanishes, with incoming second line 16 at \(U(185,15)\). In the two-layer third obstruction of such a Moore extension, remove that line on the bottom by subtracting the obstruction of the pure bottom 4 on \(K(187)\) in 13. This works because \(h_0\) on that bottom is zero and its second image restricts to 16. Now the leading obstruction is pure top. The special case above identifies its shifted trailing symbol with \(H_{16}\) on the ordinary fourth obstruction, modulo already handled third and second boundaries. The shifted source is a third cycle since the leading obstruction is pure top, so its fourth image pays this symbol. This proves the inclusion.

For \(v\), the same reasoning applies to its two-layer fourth obstruction. At \(U(185,15)\) the incoming boundaries through page three still span just 16, by the vanishing of the third differential from \(U(186,12)\). Remove this bottom line as before. The resulting pure-top obstruction shifts to the fifth obstruction of \(z\), and the trailing bottom of the unshifted obstruction is \(d_5x\) modulo \(B_4\). The inclusion just proved gives the claim.

## Using the comparison before the Moore lift

Let \(Y\in D_{15}^{(2)}\) represent the two-layer fourth obstruction of \(u\), so its initial symbol is \(y\) above. We can lift \(Y\) across bottom restriction to \(Y_M\in D_{15}^{(2)}(K(187))\). On the initial units \(1,2,16\) choose respectively the pure bottoms \(1,2\) and the mixed vector with top 4 and bottom 16. These are Moore second cycles. The trailing bottom is adjustable arbitrarily since \(h_0U(186,16)=0\).

Apply \(R\) to \(Y_M\). If necessary subtract the two-layer second obstruction of the pure bottom 4 from filtration 13, as above. Call the result \(W\). Its initial symbol is pure top, and the trailing symbol of its bottom agrees with \(d_5x\) modulo \(B_4\). Indeed the uncorrected restriction represents \(RY\) in \(D_{15}^{(4)}\) by naturality, and the subtracted connecting image vanishes in this quotient. The special case now gives \(H_{16}(d_5x)\) modulo \(B_4\) as the trailing symbol of \(\alpha W\).

The correction itself contributes zero after the shift modulo \(B_2\). The shifted source has symbol \(H_{16}(4)=100\) in \(Z_{14}\), a second cycle with zero third differential. Thus it suffices to test \(R(\alpha Y_M)\). The initial symbol of \(\alpha Y_M\) in \(Z_{16}\) belongs to \(\langle2\rangle\), since the columns of \(H_{16}\) on \(U(186,15)\) are \((2,2,0,8,0)\). The primary \(R\) kills 2, and the next primary ambiguity is \(\langle112\rangle\) at \(X_{17}\).

The first hidden \(R\) on \(Z_{16}[2]\) pairs to zero with both masks 4 and 80 at \(X_{17}\). Both tests kill 112 and the second boundary 10. For the signed comparison, the initial scalar column vanishes and so does the \(Sq^1\) column out of \(Z_{16}[2]\). Thus there are no paths of total operation degree one in either composite on this input. Even for the sum of target coordinates in test 80 the normalization therefore applies before adding the tested entries, and the test kills changes of the first lift. The two signed reductions use 43 and one mixed equation, respectively.

Finally \(d_5 x\) is represented by a second cycle in \(U(185,16)\), where the only nonzero second column is on 1. Hence \(H_{16}(d_5x)\) has a representative in \(\langle4,64\rangle\). In this last inference one must keep the preceding correction in the same representative. Explicitly the trailing bottom of \(W\) agrees with \(d_5x\) up to \(B_4\), so is itself represented by a second cycle since every such boundary is a second cycle. Apply \(H_{16}\) to that very representative. The two tests 4 and 80 restrict to the two independent coordinates on this plane. They vanish on the shifted representative modulo \(B_2\), so the representative is zero. The claimed fifth vanishing follows.

## Replay

Run `python3 -B sigma17.py` and `python3 -B R17sign.py` after the earlier checks. The latter uses the arithmetic of `delta_milnor.py`, the primary comparison export and `r17raw.json.gz`. That file contains 15,225 triangular rows selected from the full project's `higher_comparison_workspace/secondary_extension/u_v8_28.json`. It supplies the ordinary secondary coordinates used by the signed mixed comparison. The replay treats those coordinates as independent until after adding the 44 mixed relations. It then reduces all 163 resulting coefficient equations using the selected rows. As elsewhere the tower and track identifications are project hypotheses.

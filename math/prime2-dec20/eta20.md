# A joint exclusion at 17, 18 and 20

Use the chart and tower assumptions of [transport17](transport17.md), [the earlier obstruction at 20](lock20.md) and [the common test at 24](late24.md). As before, $c_t$ is the grade of the subgroup of doubles with its induced filtration. The variables $i_t$ count additional incoming losses at $X_t$, $I_t$ count additional outgoing losses at $Z_t$, $z_t$ count additional outgoing losses at $X_t$, and $y_t$ count lost ordinary $R$-tests. We prove

$$
c_{17}+c_{18}+c_{20}
 \ \le\ 6+y_{20}+z_{12}+I_{13}+I_{17}+\sum_{t=15}^{20} i_t .
$$

By the [single-direction test](transport17.md), [the test at 18](proof18.md), [no16](no16.md) and [last13](last13.md), one has $c_{17}\le1$ and $c_{18}\le3$. At 20 the four raw places have one ordinary $R$-test with columns $(0,0,4,4)$, giving $c_{20}\le3+y_{20}$. Thus the only case to exclude is

$$
c_{17}=1,\qquad c_{18}=3,\qquad c_{20}=3+y_{20},
 \qquad z_{12}=I_{13}=I_{17}=\sum_{15}^{20}i_t=0.
$$

In this case the raw subspace of actual grade-20 doubles contains the literal vector 2 by equality in the primary test. There is no incoming ambiguity there. Similarly at 18, the second kernel omits 4 and the coextension test omits 2, so all of $\langle1,8,16\rangle$ occurs. The [hidden $\nu$-test on 16](lock20.md#uniform-form-used-in-the-numerical-certificate) then gives a raw incoming boundary with bit 1 set in $V_{20}$. Moreover $Z_{17}[2]$ is a raw final cycle.

Take a half of the specified double at 20. By [transport17](transport17.md) it can be normalized into $D$ at 13, since the one complementary direction is needed at 17. The double vanishes through 19 on the tail starting at 13. Indeed the omitted grade-12 sources at grades 15 through 19 have zero additional image, and the already paid lines at 16 and 17 come from grades 14 and 15 on this tail. Take a Moore extension through 19, with obstruction the pinch of the continuing double. Normalize the top at 13 as before using $I_{13}=0$. By that same comparison its coextension $w$ starts at $W_{15}$ in

$$
\langle2,4,8,16,32\rangle .
$$

It extends through 21 because the leading $\eta$ on 2 at 20 vanishes. As in [the earlier argument](lock20.md#excluding-the-literal-symbol-2), its obstruction beginning at $Z_{22}$ pairs to one with test 10, and $w\eta$ lifts through 23 with obstruction having bit 8 in $W_{24}$.

We show that this is impossible by removing the part of $w\eta$ through 18 with maps whose obstructions at 24 miss bit 8. We do not change the obstruction of $w$ when choosing these comparison maps. There are three steps.

## A comparison for 16 at 15

Because $z_{12}=0$ the actual double with symbol 68 in grade 14 is available. It has order two. On the tail starting at 14 it admits a Moore lift through 17. The omitted sources at 12 and 13 give no additional incoming boundaries through 17, and the paid ones at 16 and 17 are on this tail. At $M(201,14)$ the second cycles over 68 have coextension 16 or $16+32$ and $\eta_M$-image zero or a pure top 32.

Apply $\eta_M$ first. The possible top 32 at 15 can be subtracted using the pinch of the $\nu$-product on $Y_{14}[32]$. That product exists through 18 and has zero $\eta$-product through 18, as in [lock20](lock20.md). At 16 the residual bottom is 0 or 16. Indeed the hidden $\eta$ of 68 is zero with next change 16, and no second boundaries. To remove 16, use the Moore extension of $\eta$ applied to

$$
X_{15}[128+p_6\cdot 1] .
$$

This is a second cycle in **both** branches. Its extension has raw mask 256 or 260 on $M(202,16)$. Following by coextension gives an even multiple of $\nu$ by the stable degree-three calculation of [lock17](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/batch_20261215/transfer/lock17.md). The primary $\nu$ is 0 or 2 at $V_{16}$, the primary and hidden doubles of 2 both vanish and $h_0 V_{17}=0$. Thus this comparison contributes zero through 18.

What remains at 16 is a pure top. It is represented by an ordinary second cycle since the ordinary second image 64 stays nonzero under pinch there, and $h_0 Z_{15}=0$. The hidden $\eta$ test on all such $W_{16}$ cycles is zero by [lock20](lock20.md#an-extended-vanishing-statement). At 17 the whole primary Moore coextension is zero. Interchanging $\eta_M$ with coextension uses the single-layer lower-end comparison of [transport17](transport17.md) from the starting layer 14. We have therefore obtained a comparison lift with symbol 16 or $16+32$ and $\eta$-product zero through 18. Subtract it if needed, remembering that only the restriction through 18 is being computed.

## The symbol 2

For 2 use the $\sigma$-product of $U(195,14)[2]$, whose second and third obstructions vanish. The $\eta$-product of the source starts in $U(196,16)$ in the span of 4 and 32. On both symbols the primary and hidden $\sigma$ are zero. All next-layer changes are in $\sigma U(196,17)=\langle8\rangle$ at $V_{18}$. The products commute through 18 because the source is available through 17 and the single-stage comparison applies. Thus this contribution through 18 is removable by the common test for $V_{18}[8]$.

## The symbols 4, 8 and 32

Take the corresponding combination of $1,2,32$ on $Y_{14}$, initially lifted only through 15. Use the right extension $\bar\nu$ over the $\eta$-cone, with bottom $\nu$, as in [lock20](lock20.md). This gives a partial class on the cone with top 204 through 16. Its bottom has the required symbol on $W_{15}$. Compare it with the restriction of the remaining $w$ through 16 extended over that cone. Such an extension exists because the primary $\eta$ of the three symbols is zero. Choose the null on its lower layers to match the leading cone symbol, by adding a pure top from $U(204,15)$ if necessary. Every such first symbol has a two-layer representative.

The obstruction of the latter cone class beginning at 17 is the pinch of the $\eta$-product of this residual $w$, by taking the two fibers in opposite orders. The bottom is available through 18. The two choices of extension with matching symbol at 15 have obstructions differing at 18 by the second image from the cone at 16. This is exactly the quotient in the two-layer image group $D_{17}^{(2)}$. The pure-top pinch is injective at 17 and 18 since $\eta W_{16}=\eta W_{17}=0$. For precision when the bottom is needed on a further layer, the comparison for 16 above can use the actual Moore lift through 19 on the tail at 14 since the omitted sources give no additional incoming images. For the symbol 2 the chosen representative extends through 18. Its subtraction could leave a bottom obstruction at 19, which does not affect the two layers 17 and 18 of the cone obstruction. Alternatively do the symbol-2 calculation on the product alone using the ordinary $\sigma$ comparison.

The earlier second obstruction at $U(198,16)$ is in $\langle32,1024\rangle$, with the two possible terms $32p_5$ and $1024p_6$ from input 1. Its extension under $\bar\nu$ has only a top 4 or zero at 17. Match top 4, if present, with the pinch of the comparison product $\sigma U(196,16)[2]$ of [late24](late24.md). We now have a trailing difference in $V_{18}$. To test it, apply $R$ on the cone as in the two-layer comparisons of [proof18](proof18.md). On the two possible inputs 32 and 1024 the primary $R$ is zero, and on $U(196,16)[2]$ it is also zero. Naturality places the trailing difference after $R$ in the sum of

$$
\bar\nu U(197,17)=\langle1041,12,24,4,16\rangle,
 \quad j\sigma U(195,17)\subseteq\langle24,4,16\rangle,
 \quad B_2=\langle16\rangle
$$

in the $\eta$-cone with top 202. Here $j$ denotes top pinch. The ambiguity of the original cone comparison has already been divided out and maps to $B_2$.

Since 1041 has a unique bottom component, every pure top in this span misses bits 1 and 2. The only top identification is $\eta Z_{17}=\langle32\rangle$. The ordinary $R$-columns of $V_{18}$ are $(30,17,0,24)$, so the trailing difference before $R$ lies in $\langle4,8\rangle$. If the initial combination at 15 is zero, one may instead use the vanishing of $\eta$ on all second cycles at $W_{16}$ through 18 directly. This completes the removal by [late24](late24.md).

## Contradiction

Subtract the indicated comparison lifts from $w\eta$ through 23. The residue begins at 19 and its obstruction still has bit 8 at 24. The last part of [lock20](lock20.md#excluding-the-literal-symbol-2) now applies. Remove the actual $V_{19}$ cycle from $\eta^2 Z_{17}[2]$. The third cycles at 20 are $\langle3,4,8,16\rangle$. The boundary with bit 1 removes the 3 component. The remaining three symbols are primary $\eta$-products from $W_{19}$. Correct $w$ through 21 by such a second-cycle lift. Its obstruction changes by an incoming third boundary, killed by test 10, so bit 8 at 24 remains. With the residue starting in 21 that bit must now vanish, a contradiction.

The [local verification](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/eta20.py) checks the two secondary branches, the pure-top conditions and the cone comparisons. It uses the [common chart code](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/chartcalc.py). The [numerical certificates](../../data/baseline_787/bounds.py) impose the displayed inequality and the independent rank-one bound at 17.

# The remaining direction at filtration 17

Use the hypotheses and notation of [transport17](prime2-dec20/transport17.md), including the cut at 14, its signed cone comparison, the finite-source comparisons and the earlier rank test on 4. Write $e$ for right multiplication by $\eta$, $M(n,s)$ for the Moore source with top degree $n$, $E$ for extension of $\eta$, and $C$ for its coextension. As there, $X_s,Y_s,Z_s,W_s,V_s$ have degrees $200,199,201,202,203$. All masks are binary vectors written in decimal, and $[a]$ denotes binary dot product with $a$.

Let $c_t=\dim\mathrm{gr}^t(2X)$ with the induced filtration. Use the loss variables of [the joint exclusion at 20](prime2-dec20/eta20.md). We obtain

$$
\begin{aligned}
c_{17}&\le y_{17},\\
c_{18}+c_{20}&\le 5+y_{20}+z_{12}+I_{13}+I_{17}+\sum_{t=15}^{20} i_t .
\end{aligned}
$$

The coextension of a normalized Moore lift starts in the same five-dimensional subspace regardless of its bottom at 13.

## A signed input for the comparison in degree 199

In the $\nu$-cofiber with top degree 204 the second differential on the pure bottom 68 in filtration 14 has value
$$
4p_{414}+16p_{415}
$$
on the top in filtration 16. This follows from the original affine two-cell chart before imposing extra parameter values. The raw source mask is $68\cdot64=4352$.

In fact $p_{415}=0$. On each of $4,64$ in $X_{14}$ the primary $\nu$-column vanishes literally. In the ordinary resolution there is no intermediate factor on a two-arrow path from either input to the tested unit 16 of $V_{16}$. The signed coefficients dual to $\xi_1^4$ are both zero by the ordinary triangular equations. To interpret these, apply the cone argument of [delta](prime2-dec20/delta.md) on the $\nu$-cofiber. Choose the first null in the supported factors. The second arrow to the tested factor is zero there, so the test reads the indicated signed coefficient. The only possible changes from the next layer are in $\nu X_{15}=\langle2,8\rangle$. There is no carry from adding the two zero primary columns. This proves the required statement even though the individual units can have other second obstructions.

## The third differential from degree 199

Assume the filtered Moore comparison of [powerlift](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/powerlift/README.md) and the finite-source operations of [right source](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/bockstein_20261214/right_agent/right_source.md) in the bounds archive. Write $M$ for the Moore source and $N$ for the $\nu$ cofiber, indexed by the upper cell. A coordinate test $[m]$ pairs its argument with the mask $m$ over the field of two elements. Let $x$ and $x'$ be masks 1 and 2 in $U(199,12)$.

**Claim.** The signed vanishing on mask 68 above implies $[66]d_3x=0$, or equivalently $p_{2075}=p_{2177}$ in the ordinary chart.

Write $L:U(n,s)\to M(n,s)$ for the Moore-parameter comparison, with components $G$ on top and $R$ on the bottom. Write $j$ for the operation induced by the pinch onto the top cell. The primary equations through $n=202$ and $s=16$ give the following identities, where $u$ is the $G$ scalar at $(5,2)$ and $w$ is an undetermined coefficient.

$$
\begin{aligned}
 Lx &= j((1+u)x+wx')+(0,1),\\
 {}[64]G(198,15)&=[5]+u[64],\\
 {}[96]R(198,15)&=[7].
\end{aligned}
$$

Use the operation $T:M(n,s)\to N(n+5,s+1)$ called `M_to_Cnu` in the finite-source calculation. On $(0,1)$ at $(199,12)$, the lower output is zero and the upper output is 2, a primary $\nu$ image from $U(201,12)$. Consequently $TLx=Tj((1+u)x+wx')$. Both $x$ and $x'$ are second cycles.

On $N(203,16)$ take the upper test $[16]$. It kills the primary $\nu$ images, which are spanned by 2 and 8. On the incoming $d_2$ from $N(204,14)$ the only possibly nonzero value is $p_{415}$ on mask 256. The test therefore has the same value $p_{415}$ on mask $4352=256+4096$. This is the pure lower representative of 68 in $U(200,14)$. The signed calculation above shows that this value vanishes. Thus the test is defined on the third page.

The primary pullback through $T$ on $M(198,15)$ is $[64]$ on top plus $[96]$ on the bottom. Its pullbacks through $TL$ and $Tj$ are $[2]+u[64]$ and $[64]$, respectively. Naturality of $d_3$ gives

$$
 [2]d_3x+u[64]d_3x=(1+u)[64]d_3x+w[64]d_3x'.
$$

The ordinary chart gives $[64]d_3x'=0$, $[2]d_3x=p_{2075}$ and $[64]d_3x=p_{2177}$. This proves the claim without choosing $u$ or $w$.

## A test on five columns of degree 202

For any partial lift $w$ from layer 15 through 18 with symbol in
$$
 B=\langle2,4,8,16,32\rangle\subset W_{15},
$$
the obstruction at $Z_{19}$ has bit 4 zero. We prove vanishing on tests 8 and 12 separately. At this target the second image of $W_{17}$ vanishes and all third columns of the second cycles $3,5,8$ at $W_{16}$ vanish with no second ambiguity.

Test 8 vanishes on every such fourth obstruction by [the ordinary fourth differential](prime2-dec20/proof18.md#the-ordinary-fourth-differential).

For test 12 use the alternative basis $8,16,32,2,20$ of $B$.

1. The first three are products by $\alpha$, the Moore lift pinching to $\sigma^2$, on the pure bottoms $2,4,8$ of $M(188,14)$. These Moore symbols are second cycles. Choose lifts through 16. Their third obstructions on $M(187,17)$ can be made pure top. Indeed the ordinary bottom third columns vanish modulo $40,128,16$ and those second boundaries can all be removed on the Moore source by changing layer 15, since $h_0 U(187,15)=0$. Consequently the products extend through 18. To read the next obstruction, split the two-layer connecting class at 17–18 into the pinch of a two-layer ordinary lift of its top and a remainder supported on 18. The pinched part contributes through $\sigma^2 U(187,17)=0$, since the first $\sigma$ has image in 16 and the next kills 16. The remainder contributes by the bottom columns $(2,0,2,0,0)$ on $U(186,18)$. Both contributions have zero test 12.
2. The last two are the $\sigma$-products of $2,4$ on $U(195,14)$. Those inputs are second cycles, with third columns $0,12p_{1966}$ and zero second ambiguity. For the combination needed after step 1, the third obstruction must vanish before taking the product. Indeed $\sigma(12)=16$ at $Z_{18}$ and this is nonzero modulo the second image $\langle64\rangle$ of $W_{16}$. The existence of $w$ through 18 excludes it. That input therefore lifts through 17 and the resulting product through 18 has obstruction in the image of $\sigma U(194,18)$ with columns $(30,16,0,0,0)$, all killed by $[12]$.

After matching the first symbol, any residual lift begins at 16 and adds only the earlier images already treated. Thus the two tests vanish, proving the bit-4 assertion.

## Application to the double

Use $p_{2075}=p_{2177}$ from [the comparison in degree 199](#the-third-differential-from-degree-199) with the signed input above, and $p_{2075}=p_{2178}$ from [the degree-198 argument](prime2-dec20/projective/p2178.md). We prove
$$
 c_{17}\le y_{17}.
$$
It suffices to consider $y_{17}=0$ by [transport17](prime2-dec20/transport17.md). Take a half of a double in filtration at least 17. Normalize as there, remove the initial involutions and use the Moore extension $m$ through 16 with obstruction the pinch of a representative of the double. Its bottom in grade 13 belongs to $D+\langle32\rangle$ in the notation of that proof.

The extra Moore direction 2048 with bottom 32 can now be represented through 16 as follows. Take $u=1$ on $Y_{12}$ through 14. The leading symbol of $Eu$ is 2048. Its obstruction in layer 16 is $E(d_3u)$, with no second ambiguity at $U(198,15)$ on the input side. The raw extension columns there are
$$
 (0,4100,0,0,0,0,4,4096).
$$
Hence the obstruction is literally $4(p_{2075}+p_{2177})+4096(p_{2075}+p_{2178})=0$. This gives a lift of 2048 through 16 whose coextension is zero through 15 by the first two layers of the [2048 calculation](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/batch_20261215/transfer/lock17.md). The choice at layer 16 does not affect that conclusion.

Subtract this partial lift if needed, for the calculation of the leading coextension only. The remaining Moore lift has bottom in $D$ and extends through 16. By the coextension part of [transport17](prime2-dec20/transport17.md), its coextension starts in 15 with symbol in $B$. That argument uses the lift only through 16 for this conclusion. In particular the top discrepancy at 13 is removable through 16, and the third obstruction of the auxiliary Moore input is forced to be pure top as there. The original $Cm$ therefore starts in 15 in $B$. We retain the original continuing obstruction $e$ of the double.

Let $a$ be the representative of the grade-17 double. Bit 128 of $ea$ at $Z_{18}$ vanishes by the third columns from $B$ and the second image from $W_{16}$ as in [transport17](prime2-dec20/transport17.md). Since $R$ annihilates actual doubles, its primary test modulo 8 also vanishes when $y_{17}=0$. The columns $(11,4,0,4,12,4,8)$ for $R$ and $(0,32,0,32,224,32,64)$ for $e$ leave $\langle4,10,34,64\rangle$. Subtract a paid incoming line $64+4p_{1251}$ modulo 10 if needed. This change is realized by adding the pinch of an ordinary partial lift from $Z_{14}[8]$ through 16 to $m$. It changes the coextension symbol by 32, still in $B$. We may thus take $a\in\langle4,10,34\rangle$, on which $ea$ is literally zero in grade 18.

The coextension of this adjusted lift extends through 18. By the five-column test its obstruction in $Z_{19}$ has zero bit 4. But the bit-4 hidden $e$ coefficients on $4,10,34$ are $0,0,1$ respectively. These are the signed ordinary coefficients dual to $\xi_1^2$. On each input unit there is no intermediate path to the tested factor, and the repeated primary 32 on the two sums contributes no carry since $h_0 Z_{18}=0$. The next primary $e X_{18}$ also has zero bit 4. This excludes 34, including its translates by 4 and 10.

The line 10 is paid. If 4 remains, the [earlier hidden $R$ test on 4](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/batch_20261215/fiber/v17.md#rank-and-normalization) loses rank, which requires $y_{17}\ge1$. This proves the bound.

## The simultaneous bound at 18 and 20

Use the [joint exclusion](prime2-dec20/eta20.md). With $c_{18}\le3$ and $c_{20}\le3+y_{20}$ the only case to exclude has equality in both bounds and all displayed loss terms other than $y_{20}$ zero. Exactly as there, the literal 2 occurs as a double at 20, a boundary with bit 1 occurs at $V_{20}$, and $Z_{17}[2]$ is a final cycle.

A normalized half of this double admits a Moore extension through 19 on the tail from 13. Make the top at 13 agree with the sum of the auxiliary lift $Av$ and the extra representative 2048 if needed. All top discrepancies can be removed through 19 since $I_{13}=0$. The earlier argument used $c_{17}=1$ to put this half in $D$ in order to get its coextension in $B$. The calculation above puts the coextension in $B$ directly, leaving the lift through 19 and its continuing obstruction intact. The comparison for 16, the removal of the other four symbols and the contradiction at $W_{24}$ in that proof apply unchanged.

## Numerical effect

Adding these two rows to the [754-pair baseline](../data/baseline_754/allowed.csv) gives $3b-a\le53$ and $a+3b\le76$. The first removes $(6,20),(9,21)$ and the second removes $(23,18),(20,19),(17,20),(14,21)$. This leaves **748 pairs**. The [integer combinations](../data/duals_filtration17.json) are checked by [bounds_current.py](../data/bounds_current.py). The [three losses](15-prime2-comparison/) then reduce the list to 674.

The three calculations below use an extracted [archive/pre-simplify](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify) at the path given by the shell variable A. They read the signed rows, cone and ordinary columns, and solve the Moore comparison needed above. The last comparison uses a C++17 compiler.

```sh
python3 -B math/filtration17/signed.py "$A"
python3 -B math/filtration17/columns.py "$A"
python3 -B math/filtration17/edge.py "$A"
python3 -B data/bounds_current.py
```

# Three losses in the 200-stem

Under the chart, tower, convergence and signed comparison hypotheses below, the [eleven-cell calculation](../16-prime2-eleven-cells/detector.md) implies

$$
\boxed{p_{2099}=p_{2315}=p_{2424}=1}.
$$

In particular there are two extra outgoing ranks in the 200-stem, at 14 and 15, and an extra incoming rank at 19. Both outgoing ranks can be removed from the budget for erasing generator tests. Together with [the filtration-17 result](../13-prime2-filtration17.md), this leaves **674 candidate pairs** before [the filtration-20 step](../17-prime2-filtration20.md).

## Conventions

Write $U(n,s)$ for the unstable second page and $X_s,Y_s,Z_s$ for its groups in degrees $200,199,201$, respectively. Use the [original affine chart](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/chartcalc.py) for the ordinary $p_i$. Label the two second-page parameters on $Y_{14}[1]$ by $q_5,q_6$ to distinguish them from third-page parameters. A mask encodes a sum of basis vectors, with addition by XOR. A bracket after a group specifies a vector. A bracket before an expression tests its binary dot product with that mask.

Let $e$ denote right multiplication by $\eta$. Let $M(n,s)$ denote the **stable Moore target**. We use the [filtered comparison with the Moore target](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/batch_20261215/fiber/v17.md)

$$
 q: U(n,s)\longrightarrow M(n-4,s-1).
$$

In this notation $p_{5518}$ is the stable joint chart coefficient $[1024]d_3 M(195,13)[16]$. The [eleven-cell argument](../16-prime2-eleven-cells/detector.md) proves $p_{5518}=1$. The Moore **sources** used below for the left Hopf operation have a different role. Use the finite-source and one-step comparison hypotheses of [the Moore-parameter calculation](../prime2-dec20/projective/Hopf198.md), [the joint identity](../prime2-dec20/joint24.md) and [the cone calculation](../prime2-dec20/delta.md). In particular the signed mixed and ordinary track coefficients must be taken in the same coordinates.

There are two ways to transfer the stable calculation. The [Moore interchange argument](../16-prime2-eleven-cells/swap.md) gives $p_{5518}=p_{2099}$ directly. The next section instead gives $p_{5518}=p_{2424}$. The left Hopf operation below identifies $p_{2099}$ and $p_{2424}$, so either transfer suffices.

## From the stable target to $Z_{16}$

We first prove

$$
 [1024]d_3 M(195,13)[16]=[4]d_3 Z_{16}[16].
 \tag{1}
$$

For $x=Y_{14}[1]$ the primary maps and second differential are

$$
 qx=M(195,13)[16], \qquad e^2 x=Z_{16}[16],\qquad
 d_2x=32q_5+1024q_6\ \text{in }U(198,16).
$$

Both displayed images are second cycles. We must allow $x$ itself to have nonzero second differential.

Choose a two-layer lift of $x$ on 14–15. Its connecting class $w$ on layers 16–17 starts with $z=32q_5+1024q_6$. Both $q$ and $e^2$ vanish on $z$ on the primary page. The transformed connecting classes therefore start one step later than the nominal shift. By naturality, their symbols on that next layer are representatives of the two third differentials in (1). Indeed the first obstruction of each transformed lift is zero, so lift it one more layer. The next obstruction is the lift of the transformed connecting class, modulo incoming second boundaries. Those boundaries on the stable side span 12 and on the ordinary side are zero.

Here is the two-layer comparison on $w$. On $U(198,17)$ both $[1024]q$ and $[4]e^2$ are the functional $[16]$. Thus changing the last layer of $w$ has equal effects on the two tests. It suffices to compare them on any two-layer lifts of the units 32 and 1024. Such lifts exist by minimality, and the comparison adds on the two-layer group because the tested images have moved off their first layer.

Write $H_q$ for the signed mixed scalar and $V_e$ for the ordinary secondary coefficient dual to $\xi_1^2$. For $u=32,1024$ the two signed identities are

$$
 [1024]H_q(u)+[70]V_e(u)
   +[1024]u\cdot [4]V_e(Y_{17}[8])=0.
 \tag{2}
$$

The leading $e$ is zero on 32 and is $8$ on 1024. It then vanishes on all of $Y_{17}$. The pullback of $[4]$ along $e:Y_{18}\to X_{19}$ is $[70]$ by the columns $(0,12,4,8,0,0,4)$. These explain the two terms for the successive right products.

To justify (2), use the two-layer representative on the bottom of the cone of $\eta$. Identify its first obstruction on the cone with the top pinch of $eu$. Allow this pinch to be nonzero. In the comparison of nullhomotopies one now compares the first arrow with that pinch, keeping a two-layer lift of $eu$ as reference. The homotopy to the pinch can be chosen inside the factors reached by the first arrow, since the pinch is supported there as well. The next arrow to each tested output is zero on these factors. Thus the homotopy contributes zero, and so does a reference null in those same factors for the tested coordinates. The relative next symbol is the tested $V_e(u)$ plus the primary image of the last layer of the input. The reference lift, when present, has leading unit 8. Use the same supported null for its product on the next cone, which is possible since $e(8)=0$. There is no intermediate factor on a two-arrow path from that unit to bit 4, so its contribution is $[4]V_e(Y_{17}[8])$. This gives the last term of (2). Changes of reference contribute twice with opposite signs.

For the mixed comparison the primary $q$ column is zero and there is no intermediate path on either side to the tested output. The same choice of input null gives $[1024]H_q(u)$ plus the next primary term. Those next primary terms cancel by the agreement on $U(198,17)$. Each calculation here uses a single input and at most one intermediate leading unit, so no repeated nonzero primary column has been added.

[The signed computation](bridge.py) checks the path conditions and (2). For each unit it adds the listed [8 or 55 mixed relations](rows.json) to the left side. The mixed unknowns cancel. The coefficients of the remaining primary parameters reduce to zero using the triangular secondary relations and the two auxiliary vanishings in the filtration-17 comparison. This proves (1) for **both** values of each of $q_5,q_6$.

## A second way to reach the same ordinary column

Let $\bar J$ be the left Hopf operation with a Moore parameter, as in [Hopf198](../prime2-dec20/projective/Hopf198.md). On $U(n,s)$ it gives a Moore-source symbol with bottom in $U(n+1,s+1)$ and top in $U(n+2,s+1)$. Follow it by the Moore coextension $C$ of $\eta$ and write $F=C\bar J$. This shifts ordinary degree by three and filtration by two. In the cone of $C$ the crossing operations from the two Moore cells to the last cell pair respectively with $\xi_2$ and $\xi_1^2$. Thus $C$ takes the sum of the degree-three operation tested at Milnor mask 2 on the bottom and the usual $\eta$ on top.

The primary comparison equations through degree 203, filtration 18 and operation width 18 give the following rows. The three letters denote undetermined scalars.

| Input | Bottom of $\bar J$ | Top of $\bar J$ | $F$ |
|---|---:|---:|---:|
| $U(198,14)[1]$ | $256+128a'$ | $64+128+32b'+256c'$ | $16$ |
| $U(197,17)[114]$ | 0 | 0 | 0 |
| $U(197,17)[4]$ | 0 | 0 | 0 |
| $U(197,17)[32]$ | 0 | 0 | 0 |
| $U(197,17)[128]$ | 8 | 64 | 4 |

The [column computation](columns.py) keeps every undetermined scalar. On the source and its image the chart gives

$$
\begin{aligned}
 d_3 U(198,14)[1]&=114p_{2093}+4p_{2094}+32p_{1251}+128p_{2099},\\
 d_3 Z_{16}[16]&=4p_{2424}.
\end{aligned}
$$

Neither target has a second boundary. Naturality gives $p_{2099}=p_{2424}$. The [earlier joint identity](../prime2-dec20/joint24.md) gives $p_{2315}=p_{2099}$. Together with (1) and the stable calculation these prove the boxed equality.

## Three dimensions lost

Use the [grade variables](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/batch_20261215/transfer/jumps.md). Let $z_s$ count the extra outgoing ranks from $X_s$ and $i_t$ the remaining losses at $X_t$, including extra incoming ranks.

1. The column $d_3 X_{14}[2]$ equals $6p_{2315}=6$ modulo the previously counted line 8 in $Y_{17}$. Thus $z_{14}\ge1$.
2. The column $d_3 Z_{16}[16]=4$ in $X_{19}$ gives $i_{19}\ge1$.
3. Set $v=128+q_6\cdot 1$ in $X_{15}$. The second columns of 128 and 1 are $8q_6$ and 8, respectively. Thus $v$ is a second cycle and $ev=16$ in $Z_{16}$. By naturality, $w'=d_3v$ satisfies $ew'=4$ in $X_{19}$. This forces $z_{15}\ge1$. There is no second-boundary ambiguity in either $Y_{18}$ or $X_{19}$.

The first and third ranks delete different source directions. The second deletes a target at a third filtration.

## Two boundaries that preserve the tests at 17

Use the James–Hopf operator $R$ and [generator tests](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bockstein_20261214/theory_agent/rank_bound.md). For the ordinary test losses $y_s$ use ranks on the full allowed test domains, before imposing further outgoing restrictions. At 17 the ordinary tests are the primary comparison modulo the paid line 8, and the hidden comparison on unit 4 modulo the next primary image. We can first divide by the two new boundaries without reducing these ranks.

* In $Y_{17}$, the primary $R$ columns are $(11,4,0,4,12,4,8)$. The line 6 misses their span even after adjoining 8. Thus the primary rank is unchanged.
* In $Y_{18}$ the full primary ambiguity is $\langle92\rangle$. Write $h$ for the hidden $R$ symbol on $X_{17}[4]$. The earlier calculation gives $[32]h=1$. We also have $[70]h=0$. Indeed the [signed mixed equation](hidden.py) with source $(200,17,2)$ and shifted output $(201,19,2)$ in position zero has precisely this combination of hidden terms. The remaining terms are multiples of entries 1, 3 and 4 (zero-based) in $d_2 X_{17}[4]=0$. Both the leading $R$ and the degree-one primary column on the source are zero, so the two-layer calculation has no intervening path or carry.

Now $[70]$ is the pullback of $[4]$ by $e$ at $Y_{18}$, so $[70]w'=1$. Both $[32]$ and $[70]$ kill 92. The functional
$$
 [32]+([32]w') [70]
$$
kills $w'$ as well and still takes value 1 on $h$. Thus the hidden rank on 4 survives the new boundary. This argument needs no value for $[32]w'$. In particular the proof of $c_{17}\le y_{17}$ still applies. If neither comparison loses rank, the primary kernel modulo 8 is unchanged, and the final test on 4 still excludes it.

Each further boundary can erase at most one retained rank by first taking the primary image and then using hidden tests on the literal primary kernel. Through target 30 the earlier [payments at 21](../prime2-dec20/twentyone.md) and [24](../prime2-dec20/late24.md) are in other target degrees. With the two new boundaries this gives

$$
 y_{16}+y_{17}+y_{19}+y_{20}+y_{21}+y_{22}
 +y_{24}+y_{25}+y_{26}+y_{29}+y_{30}
 \le \sum_{s=12}^{28}z_s-4 .
$$

This row counts only ordinary comparison losses. It does not add the separate auxiliary Moore charge at 17. No separation between that charge and either new boundary is needed.

## One outgoing direction leaves the splitting tests intact

Write $I_s$ for the extra outgoing rank at $Z_s$, and $a_s$ for the number of split order-two summands assigned to grade $s$. The [four split tests](../prime2-dec20/protect.md), with the [filtration-12 ambiguity removed](../prime2-dec20/sigma17.md), can now be sharpened to

$$
  \sum_{s=15}^{17}(a_s+I_s)\ge5 .
$$

Indeed the four possible independent split symbols in that argument are $40$ at 15, $1,2$ at 16 and $112$ at 17. They are tested by restricting the primary $R$ on $Z_s$ to the subspace of raw final cycles. At 16 the columns of $R$ are $(1,0,2,4,0)$, and the two relevant coordinates are the images of units 1 and 4. All five source units are second cycles, with no previously charged outgoing rank at 16. The newly established $d_3 Z_{16}[16]=4$ shows that unit 16 lies outside the final cycles. But its $R$-column is zero.

More explicitly, let $K$ be the raw final cycles in $Z_{16}$. Their codimension is $I_{16}$. The space $K+\langle16\rangle$ has codimension $I_{16}-1$ and exactly the same $R$-image as $K$. The rank cost of restriction at 16 is therefore at most $I_{16}-1$. Using the original costs $I_{15},I_{17}$ on the other two tests leaves at least $4-I_{15}-(I_{16}-1)-I_{17}$ independent split symbols. This argument improves an allowance on the loss of the four tests. It assumes no extra surviving class.

## Integer projection

The [four row combinations](../../data/duals_comparison.json) in [the current grade model](../../data/bounds_current.py) have denominator one. In order they bound $(a-1)+b$, $(a-1)+2b$, $(a-1)+3b$, and $3b-(a-1)$ by $54,55,72,50$. Restoring the high split summand gives

$$
 a+b\le55,\qquad a+2b\le56,\qquad a+3b\le73,\qquad 3b-a\le49 .
$$

The last two imply $6b\le122$, so $b\le20$. Together with $a\ge4$ and $b\ge0$ these give 674 pairs. The three rank losses alone added to the 748-pair result would leave 691. The two preserved comparison ranks remove twelve more. The split estimate sharpens $3b-a\le51$ to $3b-a\le49$, removing $(4,18),(6,19),(7,19),(9,20),(10,20)$.

## Calculation files

For the mathematical inputs use the root of [archive/pre-simplify](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify) as the shell variable A. The primary calculation builds the left comparison solver with C++17. The three scripts address only the new equations and columns. See [the detector files](../16-prime2-eleven-cells/detector.md#finite-calculation) for the separate stable input.

~~~sh
python3 -B math/15-prime2-comparison/bridge.py "$A"
python3 -B math/15-prime2-comparison/columns.py "$A"
python3 -B math/15-prime2-comparison/hidden.py "$A"
python3 -B data/bounds_current.py
~~~

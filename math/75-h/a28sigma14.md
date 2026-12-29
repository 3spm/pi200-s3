# The five initial symbols at 14

Use the ordinary signed tower and finite-source comparison hypotheses of §§60, 66, 74 and 75. All layer endpoints are inclusive. Write
$$
 B_s=U(185,s),\quad N_s=U(184,s),\quad Q_s=U(192,s),\quad
 A_s=U(191,s),\quad D_s=U(190,s).
$$
The letters $X,Y,T$ denote the layers in stems 200, 199, 198, respectively.
A mask on a source denotes a vector and one on a test denotes a binary dot product.

The [two signed calculations](a28sigma14.hpp) prove that the following symbols have relative representatives in degree 199 through layer 27 for which **both** obstruction tests 4 and 8 at $T_{28}$ vanish.
$$
           Y_{14}[8,16,64],\qquad Y_{15}[2,8],\qquad Y_{16}[140].
$$
In particular if a degree-200 class through 27 starts at 14, its $R$-image through 26 has a lift through 27 whose initial symbol at 14 can be removed without changing those obstruction tests. Indeed the five allowed masks $8,32,68,115,124$ of [the five short lifts](a29x14.md) have primary $R$-image $80,64,0,80,0$, in that order. To read the obstruction use [the one-step endpoint comparison](../74-theory/power.md#an-incoming-space-in-degree-198). By [§60](../60-targets15/#why-grade-18-lifts-one-step-farther), test 6 at $Y_{28}$ pulls back from the sum of tests 4 and 8 on the image obstruction. The assertion here handles the initial grading and leaves the problem of later starts to the other comparisons.

## Lifting the first product

Begin with the five starting vectors $B_{12}[2,4,8]$ and $B_{13}[1,2]$. Also include $B_{14}[25]$. The two successive primary $\sigma$ products are as follows.

| Input | First product | Second product |
|---|---|---|
| $B_{12}[2]$ | $Q_{13}[2]$ | $Y_{14}[8]$ |
| $B_{12}[4]$ | $Q_{13}[4]$ | $Y_{14}[16]$ |
| $B_{12}[8]$ | $Q_{13}[8]$ | $Y_{14}[64]$ |
| $B_{13}[1]$ | $Q_{14}[1]$ | $Y_{15}[10]$ |
| $B_{13}[2]$ | $Q_{14}[2]$ | $Y_{15}[2]$ |
| $B_{14}[25]$ | $Q_{15}[11]$ | $Y_{16}[140]$ |

The first signed calculation takes each of the first five starting vectors separately. On its upward closure project to all scalar outputs in $N$ through 18 except $N_{18}[32]$. The relevant outputs form an antichain and the intervals across are direct or empty, with all tested entries zero. The direct lift argument of [§60](../60-incoming32/) supplies a lift through 17 with only bit 32 possible at 18. This is corrected by the second column of $B_{16}[1]$.

For the sixth input use the lift of $B_{14}[25]$ through 20 in [§63](../63-lift185/) and restrict it to 18. In fact the following argument works for any degree-185 lift through 18 starting at 14 or earlier. All changes to the lift occur in layers 16 or later.

The next obstruction in $N_{19}$ is a raw cycle. Its bit 1 is zero by the second test 16 in $U(183,21)$. Remove bit 2 by the second column $B_{17}[4]\mapsto N_{19}[18]$. This change may alter bit 16. Thus one can take a lift $b$ through 18 whose obstruction at 19 lies in the span of 4, 8 and 16.

Take the connecting representative of $b$ on layers 19 through 21. Precompose with $\sigma$. The primary product is zero into $A_{20}$ and the next test $A_{21}[1]$ also vanishes. For the latter check the cone of $\sigma$ using the direct or empty intervals from those three possible inputs at $N_{19}$ and **all** inputs at $N_{20}$. In this projection the entry is the coefficient of $Sq^8$. As in [the cone calculation](a29cone.md) the product is zero on the last single layer, so the extension into that layer has no effect on the value. Consequently $b\sigma$ extends through 20 with test 1 zero at 21. Use the constant null on the extra cell at 19. Lifting off 19 in another way could only add a second image from $Q_{19}$, contained in the line 6 by [the ordinary chart](../44-doubling/ordinary28.txt). The remaining ambiguity at 20 is a first boundary, hence zero. The other coordinates of $A_{21}$ can be removed by
$$
               Q_{18}[2]\ \longmapsto\ A_{21}[4],
          \qquad Q_{19}[1]\ \longmapsto\ A_{21}[6].
$$
In the first case the second obstruction is zero. This gives a lift through 21 with the prescribed initial $Q$ symbol.

## Obstructions in layers 22 through 26

The following argument applies to any degree-192 lift through 21 if changes from layer 19 onwards are allowed. A connecting class is available through every finite layer used below.

The third test $D_{25}[1]$ on $A_{22}$ is $(p,1,0,0)$, where $p=p_{373}$. It has no second ambiguity. The third column of $Q_{19}[2]$, also with no second ambiguity, is $1+2p$ at $A_{22}$. These are rows of [the ordinary chart](../44-doubling/ordinary28.txt). Thus after this correction only bits 4 and 8 remain at $A_{22}$.

Use one joint projection and retain every later input in stem 191 through layer 29. The signed test verifies antichains of contributing inputs and outputs and direct or empty intervals across. Write the possibly relevant input coordinates in this order.
$$
 a=A_{22}[4],\quad b=A_{22}[8],\quad
 i=A_{23}[1],\quad j=A_{23}[2],\quad k=A_{23}[4],\quad
 u=A_{25}[2],\quad v=A_{26}[1],\quad w=A_{27}[1].
$$
Here the letters stand for coefficients. The table is triangular, with terms on previously vanishing coefficients omitted as indicated.

| Output | Row | Other allowed terms |
|---|---|---|
| $D_{26}[1]$ | $i$ | |
| $D_{26}[2]$ | $b+i+j$ | |
| $D_{27}[16]$ | $k$ | |
| $D_{27}[32]$ | $u$ | |
| $D_{28}[4]$ | $pb+(1+p)j$ | $i$ |
| $D_{29}[16]$ | $v$ | $b,j$ |
| $D_{29}[8]$ | $a+v+w$ | $j,k$ |
| $D_{30}[2]$ | $w$ | $b,i,j,k,u$ |

In the fifth row $p$ is a new arbitrary bit. All rows must vanish on a lift through 30. Thus $i=k=u=0$, then $b=j=0$, then $v=w=a=0$. In particular there is no remaining obstruction at 22. Use the table afresh at each later start, with earlier coordinates zero. At 23 only bit 8 is possible, removed by $Q_{21}[2]$. Layer $A_{24}$ is empty. At 25 the allowed bits 1, 4, 8 are removed by the following columns.
$$
 Q_{23}[1]\longmapsto 9,\qquad
 Q_{22}[1]\longmapsto 4,\qquad
 Q_{21}[8]\longmapsto 8 .
$$
The signed test checks vanishing of the earlier obstructions of these columns. At 26 only bit 2 remains.

## Taking the second product

Take the resulting $q$ through 25 and its connecting class on layers 26 through 28. Precompose with $\sigma$. The last projection allows $A_{26}[2]$ and every input at $A_{27}$. It has zero $Sq^8$ entries on $T_{27}$ and both $T_{28}[4]$ and $T_{28}[8]$. As at the first product, the resulting relative representative extends through 27 and the two asserted tests vanish at 28. Here a possible second image from $Y_{26}$ is contained in the line 32, so changing the null at 26 cannot affect either test. The first boundary from 27 is zero. All changes to $q$ occur strictly above its initial layer. The initial products are therefore precisely those in the table, and $10+2=8$ in binary coordinates.

## Replay

From the repository root run

    python3 -B math/75-h/a28sigma14.py

The script also accepts `--window primary`, `--window early` and `--window late` separately.
The [driver](a28sigma14.py) uses the primary comparison of [§60](../60-targets15/upper.py). The early calculation uses the [§71](../71-unit2/) chart on stems 175 through 205 and grades 9 through 21 with widths 19, 18, 16, 14, 12, 10. It incorporates the second parameters 2, 5, 6 of [§69](../69-incoming/) and the third parameter 1158 of [§71](../71-unit2/). The late calculation uses the [§70](../70-grade21/) chart on stems 177 through 207 and grades 20 through 32 with two additional widths 8 and 6. Both calculations use the primary cutoff 21 and the relations of [§67](../67-chi/).

# The eta source on 68 does not supply the last pinch bit

Write $Y_s=U(199,s)$ and $D_s=M(196,s)$. Suppose $y$ on $Y_{12}[2]$
lifts through 16. Use the coherent lift $B$ of $F=\sigma H_2$ and
the right product $e$ with $\eta$. In the
[image groups](../66-hidden19/#retaining-three-layers), use $y$ in
$Q(11;12,15;16)$ and $m=By$ in $Q(10;11,14;15)$.
Then in $em=B(ey)$ through grade 15 the joint Moore symbols at
14 and 15 can be taken as
$$
          (D_{14}[8t+64r],\ D_{15}[2v+8r]), \qquad t,r,v\in\mathbb F_2,
$$
after adjoining 11. In particular if $r=0$ this source contributes
no top label at 15. As in [the eta restriction](../74-theory/b14.md),
these are symbols of the specified component, prior to any separate
correction of the ordinary source.

## A mixed test in degree 199

The primary comparison of $Y_{12}[2]$ lies on $M(195,11)[4]$.
This is a bottom inclusion. Subtract the bottom of a lift of
$S(195,11)[4]$ through 15 as in
[the first two grades](../74-theory/b14.md#removing-the-first-two-grades).
Its product vanishes through 15 and its pinch vanishes identically.
The changed $m$ starts at 12.

The [mixed scalar test](mixed_scalar.md) on $Y_{12}[2]$ shows that
$Fy$ has no bit 2 at $S(194,12)$. In detail the primary sphere
comparison of this input is zero. The third scalar at bit 2 is
zero on a direct or empty interval. Every primary comparison of
$Y_{13}$ is zero and the three second columns from $S(195,10)$
each have zero at the tested bit. Both ambiguities therefore vanish
at this bit. This applies on adjoining layer 10, the same lower
cutoff as for $m$. A representative beginning at 12 has this bit
unchanged by any connecting change from 10 or 11, since only that
second image and a first boundary can enter.

The retained top labels at $M(195,12)$ are $1,2,4$ in the sphere
on units $8,16,32$ respectively. The pinch of $m$ is $Fy$, so
**unit 16 of $M(195,12)$ is zero**.

## Using the product

Apply the [joint product rows](../74-theory/b14.md#the-right-product)
with the same lift through 15. The earlier scalar tests exclude
$M(195,12)[1,8]$ and $M(195,13)[64]$. Remove the coefficient on
$M(195,13)[4]$ by the indicated bottom lift. This gives a change
from $M(197,12)[1]$ and at most bit 2 at 15. Unit 16 of
$M(195,12)$ was the only possible remaining input to units 1 and
16 of $D_{15}$. Unit 4 there is zero and unit 8 reads the same
$r$ as unit 64 at 14. Here $r$ and $t$ are respectively the
coefficients of units 8 and 16 of $M(195,13)$.
This proves the formula. When this is the only contribution at
14 apart from units 8 and 16, the test at $M(195,17)[2]$ on a
lift through 17 forces $r=0$, including all corrections at 15 and 16.

Run the [checker](eta68.py) with the sphere window and conventions
of [the mixed comparison](mixed_low.md).

    python3 -B math/75-h/eta68.py

# The R image of the lift on unit 8 at 19

Use [the ordinary comparison](z19lift.md), the
[calibration at 19](c19cal.md) and the
[shifted power identity on images](adjhopf.md). As there,
$B[i,j]$ includes both ends. If $z$ is a degree-201 class on
$B[19,28]$ with symbol $Z_{19}[8]$, then
$$
                 \boxed{(Rz)|_{21}=0\text{ on } B[19,21].}
$$
Here use a representative through 28 of the
[positive-gap image](../66-hidden19/#retaining-three-layers)
$Q(18;19,27;28)$ after applying $R$. The same conclusion holds
for longer lifts. In particular none of the lifts giving the
test $\theta_8$ supplies the symbol $X_{21}[18]$ by this operation.
This says nothing by itself about a half at 19.

## Reducing the first comparison to grade 20

There is no change through 21 from the lower auxiliary layer 18.
Indeed the second and third columns from $Z_{18}$ are zero
and the second columns from $Z_{19}$ are zero by
[the ordinary check](z19lift.py). The first symbol of $Rz$
vanishes. The only possible symbol at 20 is $X_{20}[8]$ or
zero. Indeed at least three of the four directions are lost by
27 by the [saturation count](v27.md#the-sources-of-saturation)
and 8 extends over the tail by [the boundary from 17](v20.md).
For the same reason, if the symbol at 20 is zero, only
$X_{21}[18]$ or zero is possible next, by the five losses at 21
and [the lift over the tail](../70-grade21/).

Take the adjusted $j=Jx+\gamma$ through 22 from
[the calibration](c19cal.md#constructing-the-obstruction) with
$x$ starting at $X_{18}[2]$. The symbol of $j$ is $Z_{19}[8]$
and $Rj$ through 21 is supported on the line $X_{21}[1]$.
Indeed on the accelerated towers before applying the comparison
$c$ the restriction through 21 of $qHj$ is contributed by
$qH\gamma$ alone since $HJ=0$. This contribution starts on the
last layer. Its first symbol under the comparison is $G(20)$
modulo unit 1 as calculated there, hence lies in that line.
One may subtract the corresponding $Z_{21}[1]$ correction
through 22 since its primary $R$ image is 1 and there is no
first scalar differential in ordinary coordinates.

Represent $z-j$ through 22 by $\zeta$ from 20. In positive-gap
notation the low equality through 21 is in $Q(18;19,21;22)$.
The zero symbol at 19 allows a representative from 20 by
exactness, with a lift through 22. Compute $R\zeta$ first in
$Q(19;20,21;22)$ and then adjoin 18. This computes the same
class by naturality. In reading it through 21 on $B[20,21]$
there is no further change since the second columns from 19
vanish. In particular neither a splitting on the accelerated
layers nor a choice of the primitive of a first boundary is
required.

The primary $R$ columns at 20 in increasing order are
$3,1,2,0,12,0$. Their span misses 8. Thus the initial symbol
at 20 vanishes, and
$$
              \zeta_{20}\in\langle 7,8,32\rangle.
$$

## A double with just one auxiliary layer

For each such $\zeta$ its double is zero on $B[20,22]$.
Indeed the two ordinary columns on units 1 and 4 through
22 are equal, and the only other possible nonzero
column from grades 20 and 21 is on $Z_{20}[16]$, excluded
above. These columns are direct in the same comparison.

Apply the [shifted equality](adjhopf.md) from
$Q(19;20,21;22)$ into $Q(20;21,22;23)$. It gives
$$
                 eR\zeta=2\zeta=0\quad\text{on }B[20,22].
$$
This uses a lift through 22 of the input. No identity on an
arbitrary ordinary interval is needed. Now $R\zeta$ through
21 is supported at 21 with symbol either zero or 18, up to
the line on 1 if the correction to $j$ was omitted. The
right product from 18 has bit 16 one on $Z_{22}$ and the
product from 1 has it zero. No second column from $W_{20}$
changes this bit. Thus 18 is excluded, proving the assertion.

## Verification

Run `python3 -B math/75-h/r19eight.py` at the root.
The [signed check](r19eight.hpp) uses stems 190 through 207,
grades 19 through 23, widths 14, 12, 10 and at grade 21 the changed basis of
[the comparison at 21](e21edge.md), so its unit 16 at 21
is the original mask 18. It checks the double and the right
product including the possible connecting changes from 20.
The second and third columns at 18 and 19 are separately
checked by [the ordinary replay](z19lift.py).

# A relative half can be moved from 21 to 22

Use the hypotheses of [the finite power identity](../74-rank/correction.md),
the [low right-product calculation](../74-theory/r21.md), and
[the grade-21 calculation](../64-eta21/). Write $Y,X,Z$ for the ordinary
three-sphere layers in degrees 199 through 201. For the terminal
class $v=X_{35}[21]$ we have
$$
 \boxed{v\in 2\pi_{200}P[21,35]\quad\Longleftrightarrow\quad
        v\in 2\pi_{200}P[22,35].}
$$
Thus already a half on $P[21,35]$ forces the
[stable ninth differential](at21.md)
$d_9 S(196,25)[2]=S(195,34)[3]$.
The argument applies to every class supported at 25 or later
in place of $v$ in the displayed equivalence.

## Reading a double through 23

In [the relative image notation](../66-hidden19/#retaining-three-layers)
use
$$
 Q_{200}(20;21,30;31)\xrightarrow{R}Q_{199}(20;21,30;31)
         \xrightarrow{e}Q_{200}(21;22,31;32).
$$
The composite is shifted doubling. Indeed on the accelerated
towers choose a representative through $[21,31]$ and apply the
finite identity on this fibre. Use the zero-shift comparison $c$
back to the three-sphere as in [the product argument](../74-theory/matching.md#products-on-the-image-groups).
Through $[21,31]$ a connecting change from the single layer at 20
is killed by either doubling or the right product. So is a change
on the last layer at 31. Both results lift off 21 and through 32
since single layers are elementary and $e$ kills them. This proves
the equality on image groups and transfers it to the ordinary tower.

For any $x$ on $P[21,31]$, the initial symbol is zero or 18
by the grade-21 calculation. Its primary $R$ image is respectively
zero or 20 by [the Moore comparison](../55-joint21/power.md).
For a representative $y$ of this $R$ image on $P[21,31]$ the
[low table](../74-theory/r21.md#the-early-columns-and-the-right-product)
with zero auxiliary input gives
$$
       [16](ey)_{23}=[2]y_{21}+[16]y_{21}.
$$
Here $ey$ vanishes through 22 and the table uses the same tested
bit in both bases. The bit is well defined on the group through
$[21,23]$ because $d_2 Z_{21}=0$. Hence $2x$ vanishes through
$[21,23]$ only if $x_{21}=0$.

## Keeping the terminal equality

Take $2x=v$ on $P[21,35]$. By the preceding test $x$ lifts to
$x'$ on $P[22,35]$. Its initial symbol there is zero or 4 by
[the third kernel and sixth test](../44-doubling/through28.md#the-next-obstruction).
The [short signed check](half21.hpp) gives a Moore extension on
$X_{22}[4]$ through 24. Indeed all intervals from this input to
the obstruction cells in stems 199 and 200 through 24 are direct
or empty. Both scalar and $Sq^1$ entries, respectively, are zero.
Work in the upward closure of this input. The reached obstruction
cells are incomparable by the direct-interval check and all other
cells have zero obstruction group, so the one prescribed input
suffices, as in [the relative lift at 22](../44-doubling/through28.md#a-lift-through-27).
Any difference from this lift starts at 23, where all primary
doubling columns vanish. Thus $2x'=0$ through $[22,24]$.

The difference $v-2x'$ on $P[22,35]$ is connecting from a
single layer $Z_{21}$. Its restriction through 24 vanishes, so its
source lifts through $[21,24]$. The [third test and incoming
calculation](../60-incoming32/#remaining-possibilities-at-grades-21-through-23)
exclude bit 1 on this source and give a connecting lift on
$Z_{21}[2]$ over the whole tail. Consequently the difference is
zero on $P[22,35]$ as required. Inclusion proves the converse.

## Replay

Run from the repository root.

    python3 -B math/75-h/half21.py

The [driver](half21.py) uses the 771 columns and ordinary chart of
[the boundary test at 20](at20.md#reproduction) in original coordinates.

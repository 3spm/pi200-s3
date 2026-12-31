# The stable image of a five-sphere source at 20

Use the [finite comparison](../74-theory/finite.md), the [filtered
insertion](adjhopf.md), and the signed stable hypotheses of
[the terminal test](v.md). Write $L$ for the stable sphere tower
and $C$ for the five-sphere tower, with both endpoints of an
interval retained. Use the original Lin coordinates.

For every degree-201 class $z$ on $C[20,30]$, the restriction of
$\sigma z$ to $L[16,22]$ is represented by a class beginning
at grade 21 with symbol **zero or 16**. This symbol determines
the restriction. In particular, if that symbol is zero and
$z$ extends through 33 with obstruction $Hv$ at 34, the stable
class $S(195,34)[3]$ has to be hit from grade 23 or later.

## The involution associated to a five-sphere class

Write $A,B'$ for the three-sphere and classifying-space towers,
$c$ for the [zero-shift comparison](../74-theory/power.md)
and $q$ for the weight-two extension of $\eta_3$ into $B'$.
Then $q z$ is defined on $B'[21,31]$ and $2q z=0$ on that
interval by the [finite identity](../74-rank/correction.md).
The [insertion argument](adjhopf.md#returning-along-the-comparison)
with $I=[21,31]$ gives a class $r$ of degree 200 on $A[21,31]$
with
$$
      c r=q z\text{ on }[20,30],\qquad
      \sigma r=\eta\sigma z\text{ on }[19,29].
$$
That argument allows an arbitrary $z$ before specializing to a
Hopf image.

Use the [relative images](../66-hidden19/#retaining-three-layers).
The first equality identifies the images of the two classes in
$Q(20;21,30;31)$ by the comparison $c$. Shifted doubling carries
this group to $Q(21;22,31;32)$ and commutes with $c$. Indeed it
kills a change on the last layer as well as a connecting change
from the single layer at 20. The result lifts one step further
and off the initial layer by elementarity. This is the same
comparison as in the [half argument](half21.md#reading-a-double-through-23).
Thus for an ordinary representative of $r$ on $[21,31]$ its
double vanishes on $[21,31]$ itself.

The same half argument now excludes the symbol $X_{21}[18]$,
the only nonzero possibility. In layer 22 only mask 4 remains
by the [third kernel and sixth test](../44-doubling/through28.md#the-next-obstruction).
This is a third image from $Z_{19}$. Removing that connecting
class preserves the image on $[19,23]$ and leaves a representative
from 23. The [primary stabilization](c20sigma.py) misses bit 1
of $S(197,23)$ on every unit of $X_{23}$. Consequently on
$L[16,23]$ the class $\eta\sigma z$ is represented by a terminal
symbol missing bit 1. Here one may retain the ordinary restriction
through 24 of a lift through 25 before stabilizing and projecting
through 23. All identities on the shorter intervals use the
images of lifts with room at both ends.

## Removing the stable symbols

The boundary $y=\phi z$ lifts off grade 20. Its symbol at 21
misses bit 1 by the [early rows](../74-theory/r21.md#the-early-columns-and-the-right-product),
which through grade 26 already imply this restriction. The
[primary stabilization](c20sigma.py) is zero on all four
remaining units. The [power formula](../74-theory/power.md)
gives $2\sigma z=\pm\sigma U y$, with $U$ the identity on the
accelerated layers. Thus the primary double of the symbol of
$\sigma z$ at 20 is zero in $S(196,21)$. In this step take the
representative from layer 21 of $y$ before applying $U$. The
equality is on the interval beginning at 20, so the only possible
ambiguity in the doubled symbol is a first boundary. The
[primary double test](adjhopf24.md#the-stable-double) excludes
bits 1 and 8 at 20.

The [stable calculation](c20stable.hpp) supplies connecting
classes with the following symbols. The inputs are in stable stem
197 and outputs in 196. Letters in the last column are binary,
with no asserted value.

| Input | Output grade | Symbol |
|---|---:|---|
| $16[64]$ | 20 | $2+4a+16b$ |
| $18[8],18[1]$ | 20 | $4,16$ |
| $18[2]$ | 21 | $2$ |
| $18[1]+18[4]$ | 21 | $4+16d$ |
| $19[8]$ | 21 | $8$ |
| $18[16]$ | 22 | $1+2f$ |
| $19[16]$ | 22 | $6$ |
| $20[1],20[8]$ | 22 | $2,8$ |

For each prescription work in its upward closure. The inputs
form an antichain, the reached obstruction cells through the
indicated grade form another antichain, and all intervals across
are direct or empty. The scalar columns sum to zero through the
preceding grade and to the stated symbol in the last grade.
This gives lifts with the prescribed obstructions by the
[common projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
Their connecting classes extend over the entire tail and
become zero on adjoining layer 16 and all higher layers.

Apply the first two rows to move $\sigma z$ to 21.
The direct scalar into $S(195,24)[2]$ from $S(196,21)[1]$
is one and no other input at 21 through 23 precedes this output.
Thus unit 1 cannot occur at 21. The next three rows leave only
unit 16 there.

If the remaining unit is absent, the last three rows remove
the whole layer at 22. Thus any two choices reduced to the same
symbol have the same restriction on $[16,22]$. All the corrections
used are connecting classes that lift over the entire remaining
interval, so in the vanishing case a source extending through 33
can be taken from 23 with unchanged obstruction at 34.

## A relative test on the remaining symbol

On unit 16 at 21 the primary right $\eta$ product vanishes.
Its product at $S(197,23)$ has bit 1 equal to one on $L[21,23]$.
Indeed in the cone calculation the only predecessor of this
output in stem 196 from 21 onward is the given unit, with a
direct $Sq^2$ entry one. No stem-198 input at 21 or 22 precedes
the output. With zero initial auxiliary choice the null through
21 extends over 22 by the vanishing primary column and minimality.
The test is unchanged by other nulls starting at 21.

This test is **relative**. The identifications with $r$ above
are made after adjoining earlier layers. The test at 23 by
itself gives no contradiction to the description of $\eta\sigma z$
there.

## Replay

    python3 -B math/75-h/c20sigma.py
    python3 -B math/75-h/c20stable.py

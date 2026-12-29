# The ordinary sources at 13

Use the [short lift criterion](a29sigma.md#a-criterion-for-subtracting-short-lifts)
with $B$ the stable Moore comparison and $p$ the stable pinch.
Put $D_j=M(196,j)$ and $T_j=S(195,j)$. We prove that the
three [short lifts](a29cone.md) with initial symbols
$$
                        X_{13}[38,20,4]
$$
each have a Moore image through 15 represented by a class starting
at 15 whose symbol has zero pinch. Here the three masks denote
separate inputs.

Consequently we can clear all initial symbols at 13. Indeed the
[symbols lifting through 27](../74-outgoing/finite20.md#length-and-the-low-symbols) form
the kernel of bit 8. First subtract the
[actual involution](../prime2-dec20/no16.md#a-first-restriction)
with symbol 1, preserving the given obstruction at 29. In the
remaining space a basis is $32,38,20,4$. On 32 use the particular
[lift through 20](../74-global/lift.md) whose Moore image
[starts at 16](../74-global/rank-one.md#proof). These four
short lifts suffice on restricting the ordinary class through 18.
After their subtraction the difference starts at 14 with a lift
through 18. The removed terms contribute zero in the quotient
of the short lift criterion.

## The first two stable layers

For any of the three products, use the simultaneous comparison of
[the cone](a29cone.md) with $a=12$. Write $b$ for the ordinary
bottom in stem 185, extending through 17. Write $m$ for the stable
Moore-target map on the two-cell source, through 15. Its bottom
$w$ is in stem 181. Its product with $\alpha$ agrees with the
Moore image of the chosen ordinary lift through 15, after adjoining
layers down to 10.

One may take $m$ to start at 12. On the initial two-cell input
at ordinary 12 the top is zero, and both the scalar and $Sq^1$
parts of the [primary comparison](a29ordinary.py) vanish on
the bottom units $2,4,8$. This computes the Moore-source value
through 11 modulo first boundaries. Since $m$ agrees with that
comparison through 13 on adjoining 10, its value through 11
vanishes there. Lift it off those layers. Any discrepancy on
adjoining them again is a connecting class extending over the
tail.

The initial symbol of $w$ lies in $M(181,12)\langle1,4\rangle$.
Indeed the [mixed third test](a29ordinary.hpp) for the
[Moore fibre](a29sigma.md#producing-the-two-inputs) has zero
projection to bits 2 and 8 on each input. The primary comparison
from $U(185,13)$ is zero. There is no earlier stable second
change since $M(182,10)=0$, and the sphere-source first
differential is zero. This also explains why a choice of earlier
null does not change the stated bound.

## The right eta test

We first remove bit 1 of $w$ at 12. Take $b$ in the upward
closure used in the [cone calculation](a29cone.md). For each
of the three initial units the [same check](a29cone.hpp)
finds no successors in $U(186,13)$, $U(186,14)$ or the factor
$U(186,15)[8]$. On the cone of $\eta$ the lift on the bottom
therefore extends with zero auxiliary inputs through 14.
The obstruction on the top at 15 has bit 8 zero, since
the tested factor is still outside that closure. Thus $b\eta$
is represented from $U(186,15)$ with bit 8 zero.
Use $b$ through 17 with $Q(11;12,16;17)$, so its product is
retained through 17 with a lift through 18. On lifting off
the zero layers through 14 we may therefore use the mixed
third test on this representative from 15.
The primary comparison on the indicated subspace of $U(186,15)$
is zero. At $M(182,15)[1]$ both the
[mixed third columns](a29ordinary.hpp) on that subspace and
the primary columns on $U(186,16)$ vanish.

On the other hand the [Moore test](a29ordinary_q.hpp) reads
the first bit of $w$ at 12 on this same factor of $w\eta$.
Indeed the $Sq^2$ entry from unit 1 is one, the entry from
unit 4 is zero and every correction at 13 or 14 gives zero.
There are no predecessors from $M(183,10)$ through $M(183,13)$
to this factor. Thus the test survives all changes of null.
One can project onto its downward closure in the cone of
$\eta$. There is no possible intervening input on the auxiliary
cell leading to the tested factor, and the contributing interval
is direct.

For the comparison take $b$ in $Q(11;12,15;16)$ in the
[image notation](../66-hidden19/#retaining-three-layers).
Right multiplication by $\eta$ and applying $B$ commute into
$Q(11;12,15;16)$ in the stable tower. The bottom $w$ agrees with
$Bb$ through 14 on adjoining 10, with a lift through 15, so its
product computes the same test. The two evaluations force bit 1
to vanish.

## The other bottom bit

The remaining unit 4 at $M(181,12)$ pinches to $S(180,12)[1]$.
The retained top labels are $1,4$ and the primary double on
$S(180,12)$ has columns $0,2,0$. Apply the
[simultaneous sphere tests](alpha15.md) to $w$ and $c=pw$.
Here $w$ extends on the Moore source through 15 starting at 12.
The bottom $Bb$ has a lift through 16 and its next obstruction
is the comparison of the ordinary obstruction at 18.
This follows by applying $B$ to the connecting lift as in
[the finite comparison](../74-theory/b14.md#the-finite-comparison).
The equality with $w$ through 15 on adjoining 10 permits the
same extension and obstruction on the relative representative.
Indeed the difference is a connecting class from layers 10 and
11, which lifts over the tail. Thus all hypotheses of the
sphere tests hold. They give
$$
              c_{12}[1]=0,\qquad c_{14}[1]=c_{14}[2]=0.
$$
The latter two equations hold on moving the bottom to 14.
In particular $w$ is zero on layer 12.

## The top at 12 and the bottom at 13

For the two-cell source through 15 use the
[stable Moore obstruction tests](a29ordinary_q.hpp).
On the bottom, bit 1 at $M(180,15)$ reads bit 1 of $M(181,13)$.
On the top, bit 4 at $M(181,15)$ reads bit 4 of $M(181,13)$,
and bit 32 reads bit 2 of $M(182,12)$ once the bottom at 12
has vanished. These tests include all corrections at 13 and 14.
Each is direct with just the indicated nonzero predecessor.
Therefore the top at 12 lies in $M(182,12)\langle1,4\rangle$
and the bottom at 13 lies in $M(181,13)\langle2\rangle$.

The top on 12 extends separately through 15. Its second
columns are zero and its third columns lie in the line on 24
in $M(181,15)$, the second column of $M(182,13)[1]$.
The direct entries for this adjustment are included in the
same test. On composing the top pinch with $\alpha$ we get
a $\sigma^2$ product. Its first $\sigma$ column on units
1 and 4 at 12 is zero, and the primary $\sigma$ on all of
$M(189,14)$ is zero. Hence the product vanishes through 15.
Subtract the pinched lift. The resulting $m'$ starts at 13
with bottom still equal to $w$ on adjoining 12. This operation
uses no earlier bottom correction. In particular the bottom
symbol at 13 is unchanged since first boundaries on the sphere
source vanish.

The primary $Sq^{16}$ columns from $M(181,13)$ are $8,0,68$.
Only the bottom matters for this one-step product, since
$\alpha$ pinches to $\sigma^2$. Thus $m'\alpha$ can be taken
from 15.

## Pinching the product

Retain $m'$ in $Q(12;13,14;15)$ on the Moore source. Its pinch
into the sphere target has bottom zero at 13 since
$M(181,13)[2]$ is a bottom inclusion. The bottom therefore
starts at 14, with bits 1 and 2 zero by the sphere tests above.
To see independence after changing lower representatives,
the [same signed check](alpha15.hpp) finds no predecessor of
either of these two factors from $S(181,10)$ through $S(181,13)$.

In the resulting map on the two-cell source, the top at 13
belongs to $S(181,13)$. Its second columns at $S(180,15)$
are $5,0,4$, and $h_0$ from $S(180,14)$ has columns
$0,0,2,0,4$. Bit 1 of the top must therefore vanish. Clear bit 4 on the top
by the connecting class from the bottom of the suspended source
at $S(181,12)[2]$. Its primary double is 4. This change preserves
the class in $Q(12;13,14;15)$, and the two tested coordinates
of the new bottom at 14 are still zero.

The remaining top unit 2 at 13 extends through 15 since its
second column is zero. After subtraction of this top pinch
the map starts at 14. The pinched part contributes zero on
$\alpha$, since the first $\sigma$ column on $S(181,13)[2]$
is zero. On the remainder only the primary $Sq^{16}$ column
on the bottom at 14 matters. Its columns are $4,128,0,0,0$,
and both relevant coordinates vanish.

This computes $p(m'\alpha)$ in $Q(13;14,15;16)$, hence it
is zero on adjoining 13. The product $m'\alpha$ already has
a representative from 15. The pinch of its symbol must lie
in the incoming space from 13 and 14 as well as in the kernel
of $h_0$. Their [intersection is zero](a29source.md#applying-the-condition-at-15).
This proves the claimed property at the required cutoffs.

## Replay

    python3 -B math/75-h/a29cone.py
    python3 -B math/75-h/alpha15.py
    python3 -B math/75-h/a29ordinary.py

The mixed window is the [ordinary and Moore fibre](a29sigma.md#replay)
on stems 174 through 193 and layers 9 through 20.
The stable Moore tests use stems 164 through 190 and layers
8 through 20 with widths $16,15,13,11,9$. The $Sq^1$
comparison is computed with the primary solver and output
ordering of the [simultaneous lift](../74-global/lift.py).

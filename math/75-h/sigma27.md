# Stabilization through 27 of the ordinary classes from 22

Use the hypotheses of [the common marked comparison](mixed_scalar.md),
the [low symbol of the power operation](r23half.md#the-low-symbol) and
[the two eta tests](eta25.md). Intervals include both ends.
Write $X,Z$ for the three-sphere layers in degrees 200 and 201
and $U,V,W,A$ for the stable layers in stems 196 through 199.

For any degree-200 class $x$ on $B[22,31]$,
$$
              \boxed{\sigma x=0\quad\text{on } L[21,27].}       \tag{1}
$$
Here $\sigma$ uses the [positive-gap images](../66-hidden19/#retaining-three-layers).
In particular the restriction is taken on $L[21,27]$ and not
only after passage to absolute stages.

## Retaining grade 21 while removing earlier connecting classes

First, for every degree-201 class on $B[19,21]$ its stabilization
on $L[18,20]$ is zero. In ordinary coordinates $\sigma$ is zero
from $Z_{19}$ on the primary page. Its columns from $Z_{20}$
are supported on $W_{20}[16,32]$. The same support holds for
the next column from $Z_{19}$, up to changes by the indicated
primary columns and second images.

For the last fact, use the marked fibre of the comparison
$B_j\to B_{j-2}\xrightarrow{\sigma}L_{j-2}$ with three suspensions
in the target. Its stable subobject places $(n,s)$ in physical
position $(n+2,s+2)$. This is the [two-block calculation](mixed_scalar.md)
with underlying shift zero. The [check](sigma27.hpp) reads the
ordinary inputs at 19 with stable component zero, and arbitrary
ordinary inputs at 20. The second column on $Z_{19}$ vanishes
in both blocks. At physical grade 22 the projected obstruction
on $W_{20}$ misses the first four bits. All mixed intervals
to these bits are direct or empty. In fact the same is true
to the last two bits. Changing the stable input at physical
20 adds a second image from $A_{18}$.

For clarity we use a lift only through physical 21. At the
next layer the ordinary obstruction need not vanish. On the
accelerated interval the comparison through physical 22 uses
only the ordinary class through 20. Its obstruction in the stable
summand of the split layer is the obstruction to continuing
the stable null, even if the obstruction in the quotient is
nonzero. This is the relative connecting square, or equivalently
the calculation with a given null as in [the calibration at 19](c19cal.md#constructing-the-obstruction).
Start the null on the split first layer with zero stable component.
It extends on the next layer since the primary matrix is diagonal,
then through physical 21 by the second column. Projection to the
stable summand in the third differential retains precisely the
result after adjoining stable 18, just as in the [scalar comparison](mixed_scalar.md#the-scalar-test).
No mixed carry enters this projection since all the mixed second
columns in the sum are zero and the primary matrices are diagonal.
The two pure second columns from $A_{18}$ are 48 and 32 by
[the stable computation](eta25.md). They remove what remains.

It follows that in computing (1) we may work modulo connecting
changes from layers 19 and 20. More precisely, the map
$$
 Q_B(21;22,27;31)\xrightarrow{\sigma} Q_L(21;22,27;31)
$$
factors through $Q_B(19;22,27;31)$. An element lost upon adjoining
the two earlier layers is the connecting class of a lift on
$B[19,21]$. After admitting grade 21 on the output this is the
connecting image from the restriction of that lift through 20.
Stabilize first. The restriction is zero on $L[18,20]$ by the
calculation above, hence its connecting image on $[21,27]$
is zero. This argument can be made on accelerated representatives
and transferred on the image groups. For the kernel, a class
mapping to zero has a representative on $[22,31]$ whose image
on $[19,27]$ is zero, so the required preimage through 21 exists
by exactness before transfer.

## A lift from 23

By [the sixth and third tests](../44-doubling/through28.md) the
only possible nonzero symbol at 22 is 4, a third image from 19.
Remove it. At 23 the symbols through 26 are contained in
$\langle 2,12,16\rangle$, with 2 and 16 connecting from 20
by [the low symbol calculation](r23half.md#the-low-symbol).
If 12 occurs through 31, the coefficient $\alpha$ of
[§70](../70-grade21/#the-common-projection-at-26-and-30) is
zero. This uses only the obstruction at 30. Thus, as in the
low symbol calculation, take $z$ from $Z_{22}[2]$ through 33.
Then $Rz$ supplies this direction at 23.

Here the agreement through 23 in that calculation already holds
after adjoining down to 19. Indeed the changes to $z$ with masks
$10,4,16$ come from ordinary degree 202 at 20 and 19 by
[the third columns](../60-incoming32/#remaining-possibilities-at-grades-21-through-23).
The comparison $Jx'$ there uses $x'$ starting at 20, and the
agreement off grade 22 uses just this initial interval. Thus
one may subtract $Jx'$ after adjoining 19. It is killed by $R$
on that same retained interval. The difference from 23 has
bit 4 one on $Z_{23}$ and hence on the $R$ image at $X_{23}$.
The comparison is through 23 as an image from 24. A representative
for the $R$ image starting at 23 can be continued with the same
initial symbol since it agrees on $[19,23]$ with the restriction
of a class lifting through 31. The discrepancy on the initial
layer is connecting from $[19,22]$ and extends over the entire
tail. This gives the asserted match in the quotient used above.

## The restriction of the stable Hopf image

For this choice of $z$ one has
$$
                         (Fz)|_{25}=0\quad\text{on } L[20,25],
                    \qquad F=\sigma H .                        \tag{2}
$$
In fact [the four marked rows](hbeta.md#four-direct-rows)
put the image on the last layer with bit 2 zero. To keep the
lower endpoint in this assertion, use the
[split first-layer rule](fz21.md#applying-the-comparison)
with ordinary start 22. The marked lift uses stable input
zero at physical 22, and every correction to the stable null
starts at physical 23 or later. It therefore computes the
operation
$$
             Q_B(21;22,27;28)\longrightarrow Q_L(20;21,25;26).
$$
Increasing the upper cutoff first is harmless since $z$ lifts
through 33. Thus the terminal representative at 25 lifts through
29 with the prescribed low restriction. The second kernel and
fourth test in [the reduction at 25](v.md#the-next-three-possible-sources)
leave only the second image 8, since bit 2 is zero. This proves (2).

Use [the shifted equality](shifteta.md) with $Hz$ beginning
at 21 to identify $\sigma Rz$ with $\eta_{(1)}Fz$ on
$L[21,27]$. In this step $z$ can be retained through 32
as an image from 33. The chosen return of $qHz$ agrees with $Rz$
on the retained image, by the zero-shift comparison. On the
stable input take $Fz$ on $[20,26]$ as an image from 27.
By (2) one may use a terminal symbol at 26. The right product
through 27 is therefore supported on $V_{27}[16,32]$ by
the [primary columns](eta25.hpp). The one-step shift matters
here. In particular a change of representative invisible after
adjoining stable grade 20 is invisible on the product after
adjoining 21.

## Finishing the calculation

After the preceding changes we have only a contribution from
24 onward. Grades 24 and 25 are exhausted by pages five and
six by [the page calculation](../44-doubling/#identifying-the-page).
Their incoming representatives are thus available from 20
onward. At 26 all directions are removed by the second, third
and seventh images, the last from 19 by
[the seventh test](../44-doubling/#a-seventh-differential-into-grade-26).
The remaining term starts at 27. The [primary comparison](sigma27.py)
takes all of $X_{27}$ into the span of $V_{27}[16]$.

We have represented the full sum on $L[21,27]$ by a terminal
symbol in $\langle 16,32\rangle$. This representative must
lift through 31 because the original class does. Explicitly,
restrict the lift to 26, where it vanishes, and use the null
giving the prescribed symbol at 27. A change of that null is
a connecting class extending through the tail. On such a lift
the stable test at $U_{31}[8]$ reads just bit 16, by the
[direct columns](eta25.hpp) including all later corrections.
Thus bit 16 is zero. Unit 32 is the second image from $W_{25}[2]$.
This proves (1).

## Replay

    python3 -B math/75-h/sigma27.py
    python3 -B math/75-h/eta25.py

The first driver uses the primary stabilization of
[the comparison calculation](../74-theory/j34.md) through degree
201 and grade 28, with no gauge conditions. The marked calculation
uses physical degrees 187 through 203, grades 18 through 25 and
widths 14, 13, 11, 9, 7, 5 with the common placement. The second
driver also checks the pure stable terminal columns.

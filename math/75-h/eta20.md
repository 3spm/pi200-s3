# An earlier stable right product

Use the hypotheses of the [stable test](v.md) and the signed
diagram with basis changes of [the lift at 24](moore.md).
Write $L$ for the stable tower. Take the Moore spectrum
$M=S^{194}\cup_2 e^{195}$ and a coextension $f:S^{196}\to M$
of $\eta$, as in [the two products](wlift.md).

Suppose $m$ on $M$ is defined on $L[20,25]$, with zero bottom
symbol at 20. Suppose the absolute image of $m f$ through 25
extends through 33. Then the only possible remaining test on
this product for extension through 34 is the coordinate
$$
                     \beta=[1]S(194,24)
$$
of its **bottom** in this signed diagram. More precisely, the
product can be reduced, modulo classes extending through 34,
to a source starting at 25 with symbol
$\beta\,S(196,25)[2]$ modulo the second image.
In particular if $m$ comes entirely from the top, any such
product extends through 34. This permits ordinary $\eta$ products
from filtration 20 in the [stable argument](hopf24.md#the-stable-projection).

## Removing the fourth image before composing

The unit $S(196,16)[1]$ admits a lift through 19. Its direct
entries on stem 195 through 19 are zero, and the entry to
$S(195,20)[8]$ is one. The outputs reached in this list
are incomparable and all the tested intervals direct or empty,
by the [checker](eta20.hpp). Lift in its upward closure and take
the connecting class from 20 onward. The indicated bit is one,
and a correction from 17 or 18 contributes zero to that bit.
It suffices here that this is a connecting class.

Add its pullback on the top cell to $m$ if necessary, so that
the top bit 8 at 20 equals the bottom bit 8 at 21. This operation
preserves the bottom and changes nothing on the absolute tower.
The bottom coordinate at 24 used below is read on the prescribed
bottom. No bottom input from 21 onward precedes that coordinate.

## The cone test

Use the [Moore cone convention](wlift.md#computing-the-two-products).
The three input stems are 194 on the bottom, 195 on the top
and 197 on the auxiliary cell. Their entries to stem 196 use,
respectively, the second degree-three Milnor coefficient, $Sq^2$
and the scalar. Test all of 21 and 22, and bits 4 at 23 and 2 at 25.
Allow every correction on the bottom from 21 and on the other
cells from 20. The contributing predecessors form an antichain
and so do the reached outputs, and every interval across is
direct or empty. The only nonzero contributions are as follows.
In the table each summand denotes the specified input bit.

| Output | Sum |
|---|---|
| $S(196,22)[1]$ | $S(194,21)[8]+S(195,20)[8]$ |
| $S(196,22)[2]$ | $S(194,21)[4]+S(195,20)[2]+S(195,21)[4]+S(197,20)[1]$ |
| $S(196,22)[8]$ | $S(197,20)[8]$ |
| $S(196,25)[2]$ | $S(194,24)[1]$ |

The first sum vanishes by the chosen change on the top.
Use the two auxiliary coordinates to make the other sums at
22 zero. Both auxiliary inputs start at 20, with no predecessor
among the inputs. Thus there is a null through 22.
No stem-196 cell from 22 up to either of the later tested outputs
precedes it. As in the [Hopf argument](hopf24.md#the-stable-projection)
we can therefore read the two later tests as earlier obstructions
are cleared, including the changes from connecting classes.

By the [stable leading symbols](v.md#the-next-three-possible-sources),
the zero test at 23 eliminates the possible source there.
At 24 remove the second images and the
[lift of the remaining unit](moore.md). That lift is itself
a right product through 25 on a bottom starting at 21 in
stem 195 with auxiliary changes at 20 or later. It can be
subtracted on the Moore top without changing the bottom test.
The remaining class has the indicated bit at 25. The only
other symbol there compatible with the lift through 33 is a
second image. This proves the assertion.

The calculation makes no claim that a particular partially
defined Moore map extends through 25, or that its last coordinate
vanishes. The use of an actual map through 25 avoids a choice
of null on the obstruction at that layer.

## Replay

    python3 -B math/75-h/eta20.py
    python3 -B math/75-h/moore.py
    python3 -B math/75-h/v.py

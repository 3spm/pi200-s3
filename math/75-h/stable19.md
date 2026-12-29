# An earlier starting point for the stable eta test

Use the hypotheses of [the stable test](v.md). Suppose a stable
stem-195 class $t$ starts at 18 and lifts through 24. On passing
to the absolute tower one may move $t$ to 19 with symbol zero
or $S(195,19)[4]$. The product $\eta t$ clears through 22 with
zero remaining test at $S(196,23)[4]$. Thus a summand of this
kind on the Moore top is allowed in the [argument from 22](at22.md).

## Proof

On a lift from 18 the direct scalar tests on $S(194,20)[8]$
and $S(194,22)[2]$ read bits 1 and 2 of the initial symbol,
respectively. Each has exactly one predecessor in the input
stem. Thus only bits 4 and 8 remain at 18. The unit
$S(196,15)[32]$ lifts through 17 with obstruction at 18
equal to 4 up to 8. Its signed entries to the lower tests
are zero and all the reached outputs are incomparable. The
second column on $S(196,16)[2]$ gives 8. Remove the two bits
at 18 by these connecting classes. The direct test at
$S(194,21)[4]$ now forces bit 1 at 19 to vanish.

To remove bit 2 at 19, take $A=S(196,15)[4]$,
$B=S(196,15)[32]$ and $C=S(196,16)[2]$. Use the
[signed check](stable19.hpp) on all outputs in stem 195 through
19. Up to the unused bit 4 at 19 the only possible rows are

| Input | $18[4]$ | $18[8]$ | $19[2]$ |
|---|---:|---:|---:|
| $A$ | $p$ | $q$ | $1+p$ |
| $B$ | 1 | $r$ | 1 |
| $C$ | 0 | 1 | 0 |

Here $p,q,r$ are local binary coefficients. The inputs and reached
outputs form separate antichains, with all intervening intervals
direct or empty. The sum $A+pB+(q+pr)C$ therefore lifts through
18 and has obstruction at 19 equal to 2 up to 4. Subtract its
connecting class if necessary. This changes nothing absolutely.

For unit 4 there is **no path** to any stem-194 or stem-196
output through 23 in the signed diagram. Lift this unit in its
upward closure on the cone of $\eta$ with zero initial auxiliary
coordinate. The two absent output stems are exactly those of
the bottom and the product obstructions. Thus it has a lift
through 23 whose product vanishes through 23.

Subtract this particular lift through 23 if necessary.
The difference starts at 20. Apply the
[stable cone test](eta20.md#the-cone-test) to this difference,
using the auxiliary choices through 22. The product through 23
is unchanged because the subtracted lift has zero product there.
This argument does not extend the cone calculation to 25.

## Replay

Use the linked cone test for the rows from 20 on and run

    python3 -B math/75-h/stable19.py

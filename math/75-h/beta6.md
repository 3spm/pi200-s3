# A sixth differential measuring the bit at 21

Use the diagram of [the two eta coefficients](etaoutput.md), with
$X,Y,D$ denoting stable stems $200,199,198$. In the binary
coordinates of that diagram let
$$
              \beta=D(T_{20}[1],B_{28}[8])
$$
as there. Here the two-argument $D$ denotes a scalar entry.
The result is a stable differential, with decimal class numbers
denoting labels in [the staircase](../41-incoming37/stable.md).

$$
                  d_6(13301)=\beta\cdot 14207 .
$$

Precisely, the source lifts through 26 and the equation gives
its connecting symbol at 27 modulo shorter arrivals, regardless
of whether the source was itself incoming. The target bit cannot
be removed by a shorter arrival. Thus $\beta=1$ forces the source
to be nonzero at page six and the target to admit a connecting lift
over the entire tail.

## The scalar calculation

Take the inputs
$$
     Y_{21}[2],\qquad
     q Y_{22}[4],\qquad Y_{23}[1],
     \qquad q=D(Y_{21}[2],D_{26}[8]).
$$
The [signed projection](beta6.hpp) verifies that the inputs and
all reached scalar tests through 27 in the upward closure are
separate antichains, with direct or empty intervening intervals
and no test preceding an input. The sum on all the tests is
exactly $\beta D_{27}[2]$. This uses equality of the two direct
entries for $\beta$ in the same placement, without substituting
any free label. By [joint projection](../42-two-obstructions/)
this gives the required partial lift. No input in stem 199
from grade 22 through 26 precedes $D_{27}[2]$.

The second incoming columns from $X_{19}$ give units 4 and 8
at $Y_{21}$. The third column from $X_{18}[1]$ gives unit 1
with zero second column. All three directions therefore have
connecting representatives with no further obstruction. These
are exactly the kernel of $h_1$ at $Y_{21}$, where the only
nonzero column is unit 2 mapping to $X_{22}[8]$. In particular
$13301$, with nonzero $h_1$ product $13621$, differs from
$Y_{21}[2]$ only by such directions.

At $D_{27}$ the second kernel is spanned by units 1 and 2,
and the second incoming vanishes. There is a third incoming on
unit 1 from $Y_{24}[1]$. In the staircase the second column on
$14208$ is nonzero and the third incoming from $13840$ is $14206$.
Hence $D_{27}[2]$ agrees with $14207$ modulo that shorter arrival.

## A consequence for the kappa product

There is a conditional incoming at the upper edge of the chart.
If $\beta=1$, label $23628$ in $S(226,35)$ is an arrival of
length **at most five**. In fact take the lift with exact source
$13301$ and exact obstruction $14207$ by the connecting changes
above. Apply the [shifted product](right.md#filtration-shift-and-the-last-obstruction)
by $\kappa$ twice. The chart products are
$$
 13301\longmapsto16982\longmapsto21819,\qquad
 14207\longmapsto18218\longmapsto23628 .
$$
The resulting partial lift begins at 29 and has this obstruction
at 35. But $21819$ has level 9000, so has a lift through 35 even
if it is a boundary. Subtracting gives a source from 30 through 34,
as claimed. The chart records level 7 with unspecified source for
$23628$. This does not exclude an earlier arrival.

## Replay

    python3 -B math/75-h/beta6.py

# A double from grade 29 and a test in degree 199

Use the [grade model](../../data/baseline_787/transfer/jumps.py) and the
ordinary chart, finite-source, signed comparison and convergence hypotheses
of the [grade-28 calculation](../44-doubling/through28.md) and the
[tail calculation](../51-tail/). Write $Y_s,X_s,Z_s$ for the ordinary
layers of degrees 199, 200 and 201, and $e$ for right composition with
$\eta$. We obtain
$$
\begin{aligned}
 z_{29}+i_{32}+m_{29,32}&\ge 1,\\
 c_{29}+i_{29}&\le 1+i_{32},\\
 \sum_{s=13}^{35}z_s&\le 23+i_{32},\\
 m_{30,34}&=0 .
\end{aligned}
$$
In particular if $z_{29}=i_{32}=0$, doubling takes the remaining line
at 29 onto the remaining line at 32. Thus in that case $c_{29}=0$,
$i_{29}=1$ and $c_{32}=1$.

## Two products with the same leading symbol

In the relative tower on grades 29 through 32 consider either of the
following products.

| Initial symbol | Product in degree 200 |
|---|---|
| $X_{29}[4]$ | Doubling |
| $Y_{29}[4]$ | $e$ |

We show that **every** such product, after passage to the absolute tower
through grade 32, has a representative supported at 32 with
$[5]=1$. Here a bracket on a vector denotes its binary mask and as a
test denotes binary dot product. We use the
[signed order on cells](../42-two-obstructions/#longer-signed-equations).
All the interval and coefficient checks below are in the
[same calculation](check.hpp).

First take a lift in the upward closure of the indicated input.
All intervals to cells one stem lower through 32 are direct or empty
and their scalar columns vanish. Hence such a lift exists. Indeed
the obstruction cells in this closure are incomparable and have only
the initial cell as strict predecessor. One can lift over them on
the diagram of their predecessors and then lift over the remaining
cells, whose obstruction groups vanish.

For the two inputs, the primary $Sq^1$ and $Sq^2$ products respectively
have symbol $u=X_{30}[64]$. Composition preserves the upward closure
and vanishes on the initial layer. This uses the ordinary two-layer
product formula, or equivalently the Moore and $\eta$ attaching maps
on the cohomology of the source. In both closures the only degree-200
cell after the input through 31 is $u$, and neither tested cell
$X_{32}[1],X_{32}[4]$ belongs to the closure.

Fix a lift $\alpha$ of $u$ in its own upward closure through grade 32.
There are no further degree-199 or degree-200 cells in this closure.
Since $u$ is above both inputs, we can subtract the same $\alpha$
from either product after removing its initial layer. Exactness
then places the difference at grade 32 in the respective closure.
It misses both tested cells.

## Removing the boundary and allowing all corrections

Use the connecting class of $Z_{28}[8]$, taken in its upward closure
on grades 29 through 32. It maps to zero in the absolute tower. Every
interval to a degree-200 cell is direct or empty, so all these output
cells are incomparable within the closure. Its columns through 31
are zero except for the very same $u$. In grade 32 the coordinates
on 1 and 4 are respectively zero and one.

To read these coordinates, project to the predecessors of each
output inside the closure, including the input. This is precisely
the direct connecting operation. The class $\alpha$ belongs to the
same closure and has zero projection to the two tested coordinates
since $u$ does not precede either of them. Subtracting $\alpha$ leaves
a class supported at 32 with the stated test values. Equivalently,
after deleting the input each output in the closure has no strict
predecessor, so projection reads its coordinate directly. Subtract
the connecting class from the preferred products above. The result
is supported at 32 and has $[5]=1$.

Now a change of lift starts at 30. Its product is zero through 31
since every relevant primary column at 30 vanishes. On the interval
from 30 through 32, project to the downward closure of the two tested
outputs. No degree-199 or degree-200 cell at 30 or 31 precedes either
one. The projected change of lift thus comes from a single layer
where its product vanishes. Consequently a terminal representative
of this product projects to an incoming boundary in this subdiagram.
Only a second column from $Z_{30}$ can contribute. Its two coordinates
agree, since the sole column meeting either coordinate is that on 1
and it meets both. These second columns restrict to the subdiagram
by naturality and there is no adjacent scalar differential. This
proves that all changes of lift add zero to $[5]$.

## Passing to the grade model

In $X_{32}$ the second columns from $Z_{30}$ in unit order are
$$
 13+\epsilon 64+\delta 256,\quad 8,\quad 0,\quad 64+256,\quad 0 .
$$
The second columns out of $Z_{29}$ are $6,0,0,0,0$. On its second
kernel, the four third columns into $X_{32}$ are $64,64,0,0$.
They are direct, with the next second columns as the usual ambiguity.
Hence the space of raw boundaries through page three is
$\langle13,8,64,256\rangle$, annihilated by $[5]$. These four
dimensions are [the incoming ranks already counted at 32](../44-doubling/#other-primary-images-and-incoming-ranks).

Suppose $i_{32}=0$. The product test then gives a nonzero symbol
at 32 for any actual representative of either input. In particular
$Y_{29}[4]$ cannot be an incoming boundary, since the latter could be
represented by an actual lift mapping to zero absolutely. The
[target count](../49-targets/#grades-20-through-37) allows at most
two raw cycles at $Y_{29}$. Its incoming space contains 8 by the
[second differential](../34-doubling/#reserving-ten-outgoing-dimensions)
and is contained in $\langle4,8\rangle$. Indeed the two tests there
on 1 and 2 exclude their span, and $4$ lifts through those same
tests by the upward closure calculation above. Thus the incoming
rank is at most one. This saves one target in the
[bound of 24](../51-tail/#consequences). For $i_{32}\ge1$ the
unchanged bound suffices.

At $X_{29}$ only the class of 4 modulo the two boundaries 8 and 16
remains on [page four](../prime2-dec20/transfer29.md). The boundary
16 already accounts for $i_{29}\ge1$. If $z_{29}=0$, 4 has a lift
over the tail, including if its class is zero. With $i_{32}=0$ the
nonzero double just proved excludes a boundary or a double at 29,
since $4X=0$. It gives $m_{29,32}=1$. Indeed any change of the half
starting at 30 doubles to zero through 32 in the absolute tower.
Its product has terminal test zero by the correction argument, so
it cannot cancel the detected symbol. Equivalently the filtration
of $2X$ by the starting grades of halves has no later source for
this symbol. When $z_{29}>0$ there is no remaining direction at 29.
When $i_{32}\ge1$ the first two inequalities follow from the grade
allowance $c_{29}+i_{29}\le2$.

## The next possible start

At $X_{30}$ the only remaining direction is represented by 3.
Indeed [four incoming directions](../44-doubling/through28.md#a-fourth-incoming-direction-at-30)
are $4,16,32,64$. In the [third calculation](../22-prime2-filtration30/)
the remaining two units 1 and 2 both have column 2 at $Y_{33}$ by
the signed check, so their sum gives the last candidate.

Take their joint upward closure through 34. No further degree-200
cell occurs. Every interval to a degree-199 cell is direct or empty,
and the two columns agree through 34. As before this gives a lift
of 3, and its double is zero since its projection to the two initial
factors is zero after doubling.

For a difference starting at 31, the second test on $Y_{33}[8]$
reads the sum of all three coordinates and $Y_{34}[32]$ reads
only bit 1. All the tested intervals are direct or empty, with no
correction reaching the latter test from 32. Only 6 is left, a
second boundary from $Z_{29}[1]$. Remove its connecting representative.
At 32 the second kernel is supported on $1,4,8,64,256$. From these
inputs there is no degree-200 successor through 34 except possibly
$X_{34}[1]$. The lift in the upward closure exists by the zero second
columns. Its double is therefore supported on that one cell, killed
by the second column from $Z_{32}[1]$. Changes from 33 have zero
primary double. Thus every half starting at 30 doubles to zero
through 34. The [exhaustion of grades 35 through 37](../51-tail/)
and the split high involution then give $2F^{30}X=0$.

## Verification

    python3 -B math/52-middle/replay.py

The [driver](replay.py) restricts the ordinary columns and primary
resolution of the [grade-28 replay](../44-doubling/through28.py) to
stems 184 through 210 and grades 24 through 34. It checks 1,487
columns and 18,839 primary arrows, with the same finite replacement
as there. The secondary width is 18. The retained widths after the
primary are 17, 15, 13, 11 and 9. The calculation uses the equations
through span seven, retaining only scalar entries at the last span.

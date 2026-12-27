# Three $\nu$ products and a connecting class

We construct the last four rows in the [table of lifts](README.md#removing-the-early-symbols).
All the $W$ readings in this file use the same early diagram as the
coextension. We write $w_{s,j}$ for bit $j$ at grade $s$.

## The three inputs through 20

We first construct three relative lifts in stem 199. A listed sum of
input units specifies an antichain in the early diagram. Each $\delta$
is a binary coefficient chosen separately for that row.

| Check | Input |
|---|---|
| [First](nu32.hpp) | $Y_{14}[32]+Y_{15}[4]+Y_{16}[64]+\delta Y_{16}[8]$ |
| [Second](nu8.hpp) | $Y_{15}[20]+Y_{16}[64]+\delta Y_{16}[8]$ |
| [Third](nu6.hpp) | $Y_{15}[1]+Y_{16}[96]$ |

In each case restrict to the upward closure of the indicated units.
Every stem-198 cell there through grade 20 is a direct endpoint,
and these endpoints form an antichain. Thus one can compute all
obstructions at once. In the first two rows let $\delta$ be the
coefficient on $T_{18}[4]$ from the sum omitting the last unit.
The whole vector of scalar entries from that sum equals $\delta$
times the vector from $Y_{16}[8]$. For the third row the sum is
already zero. By the [upward closure argument](../44-doubling/through28.md)
we obtain lifts through 20 supported on the respective closures.

## Extending each input through 24

Use the late diagram for the next steps. Every obstruction at a cut
has a connecting representative on the whole tail, so its leading
symbol is a raw final cycle. At $T_{21}$ and $T_{22}$ such a symbol
has bit 1 zero. For $T_{21}$ the test at $U(197,27)[4]$ reads exactly
that bit. For $T_{22}$ the sum of $U(197,25)[1]$ and $U(197,27)[2]$
does the same. The [two checks](t22.hpp) include all later
corrections and verify the antichains and direct intervals.

The remaining obstructions are covered by the following
[scalar columns](extend.hpp). Each input lifts through the preceding
grade. Use its upward closure through the displayed target,
including the earlier obstruction rows, just as above.

| Target | Input | Column |
|---|---|---:|
| $T_{21}$ | $Y_{18}[4]$ | 6 |
| $T_{21}$ | $Y_{19}[4]$ | 4 |
| $T_{22}$ | $Y_{19}[2]$ | 2 |
| $T_{22}$ | $Y_{20}[2]$ | 4 |
| $T_{23}$ | $Y_{19}[1]$ | 8 |
| $T_{23}$ | $Y_{18}[16]+pY_{20}[2]$ | 12 |

In the last row $Y_{18}[16]$ gives $4p$ at 22 and $12(1+p)$ at
23. The columns of $Y_{20}[2]$ at these grades are 4 and 12.
This proves the row for either $p$. The second differential on
the four units of $T_{23}$ has columns $3,1,0,0$ on bits 1 and 2
in stem 197. Hence every obstruction there belongs to $\langle4,8\rangle$.
There is no $T_{24}$. This extends all three lifts through 24,
changing them only from 18 on.

## Reading the products

Composition with $\nu$ raises filtration by at least one, so each
product extends through 25. Indeed its obstruction there is the
composite of the obstruction at a single layer with $\nu$, which
acts trivially on that layer. The later corrections do not change
the product through 17.

Use the cone of $\nu$ on the early input closures. The crossing
operation reads the $Sq^4$ coefficient. Work in the indicated
upward closure first, then project to each tested coordinate.
Every interval from an input to that coordinate is direct or empty.
No extra unit of stem 199 or auxiliary unit of stem 203 above a
chosen input can intervene in such an interval. There is no earlier
$W$ predecessor from 15 on for $W_{16}[1,8]$ or $W_{17}[1,2,4]$.
These are the projections used in the [main argument](README.md#the-low-coordinates-of-the-coextension).

The first product starts at $W_{15}[32]$, has bits 1 and 8 at
16 equal to 0 and 1 respectively, and reads 0 on both $W_{17}[3]$
and $W_{17}[4]$. The second starts at $W_{16}[8]$ and reads 1 and
0 on the same two tests. The third starts at $W_{16}[6]$ and reads
0 on both. The coefficients $\delta$ do not affect the stated tests.

## The connecting class

Use the upward closure of $V_{12}[2]$ through 15. It contains no
stem-202 cell, so the unit lifts through 15 in that closure.
Its connecting image starts in $W_{16}$ and extends over the tail.
For the tests in grades 16 and 17 the [direct scalars](v12.hpp)
give
$$
 w_{16,1}=p_{1011}+p_{1012}=1,\qquad
 w_{17,1}+w_{17,2}=w_{16,8},\qquad w_{17,4}=0.
$$
Here we used the [degree-73 comparison](../31-prime2-degree73/).
All relevant intervals from the chosen unit are direct or empty,
and the same projections apply. This gives the row with
$\tau=w_{16,8}$ without deciding that coefficient.

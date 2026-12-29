# A Moore source representing the two consecutive tests

Use the ordinary minimal tower of the three-sphere with the hypotheses of
[§52](../52-middle/) and [§73](../73-doubles/). Write $P[i,j]$ for its
relative interval, $A_j(n)$ for the absolute stage group through $j$ in
degree $n$, and $U,T,Y,X,Z$ for the layers in degrees 197 through 201.
Write $M=S^{198}\cup_2e^{199}$, $i$ for its bottom inclusion and
$f:S^{200}\to M$ for a coextension of $\eta$. There are two products
of a map $m:M\to P[27,31]$,
$$
                    x=m f,\qquad y=(m i)\eta .
$$
The two coordinates
$$
     a=[8]T_{27},\qquad b=[1]T_{28}
$$
of the bottom are defined on every such map, and each pair of bits is
attained. In the absolute tower both products vanish through 28.
Their representatives at 29 modulo the known boundaries are
$$
                  (a+b)X_{29}[4],\qquad(a+b)Y_{29}[4].
$$
When $a=b$, their representatives through 30 are
$$
            \boxed{x=aX_{30}[3],\qquad y=aY_{30}[3].}             \tag{1}
$$
In particular the two tests at 30 can be made using products of a
**single map**, even if one or both of the displayed symbols are
incoming. Any $m$ extending through 35 must have $a=b$.

## Realizing the points

For $a=1$ prescribe
$$
             T_{27}[8],\quad bT_{28}[1],\quad Y_{27}[8]
$$
with the third on the top cell. The only possible obstructions through
31 in the upward closure are on the top cell, at $T_{31}$. The
columns from $T_{27}[8]$ and $Y_{27}[8]$ on units 1 and 2 are both 3,
and cancel. The only remaining outputs are 16 and 32. On these two
bits the corrections $T_{29}[2], T_{30}[8]$ give the two unit
vectors. Their earlier obstructions vanish as well. This constructs
both maps. The other two pairs follow by addition.

The [signed check](wlift.hpp) verifies that the inputs and reached
outputs separately form antichains with all intervals across direct
or empty. For the top obstruction the contributions are $Sq^1$ on
the bottom and the scalar on the top. Thus the table gives lifts
in the upward closure by the
[direct construction](../60-incoming32/#direct-columns-and-partial-lifts).

## Computing the two products

For an arbitrary $m$, the following rows force the indicated
relations in order. At each row we have discarded the inputs
previously shown to vanish.

| Obstruction | Sum of input bits |
|---|---|
| $U_{29}[8]$ | $[4]T_{27}$ |
| $U_{30}[1]$ | $[1]T_{27}$ |
| $U_{31}[1]$ | $[2]T_{28}$ |
| $U_{31}[4]$ | $[1]T_{29}$ |
| $T_{31}[1]$ | $[8]T_{27}+[8]Y_{27}$ |

In particular the top has $[8]Y_{27}=a$. There is no predecessor
of $T_{28}[1]$ among the inputs, so $b$ is additive without a choice
of representative.

Use the cone of $\eta$ on the bottom map. In the projection through
30, only $T_{27}[8]$ and $T_{28}[1]$ give bit 4 at $Y_{29}$, and
the former gives 3 at $Y_{30}$. All other outputs are confined to
$Y_{29}[8],Y_{30}[16]$. There is a [second image](../73-doubles/)
on each, from $X_{27}[16],X_{28}[4]$ respectively. A connecting
representative removing 8 cannot change the bit 1 test at 30 by
[§70](../70-grade21/#the-common-projection-at-26-and-30). The raw
symbol there on a lift through 33 is in $\langle3,16\rangle$.
Equivalently the direct column on $X_{27}[16]$ through 30 has
only the output $Y_{29}[8]$.

For $x$ use the cone of $f$, with the top null represented by
auxiliary inputs in $Z$. The contributions from the two Moore
cells are the second Milnor coefficient in degree three and the
$Sq^2$ coefficient respectively. Indeed $Sq^2 Sq^1$ reaches
the last cell from the bottom while $Sq^3$ does not, as in
[the earlier coextension](../74-global/lift.md#matching-the-lift-through-the-next-layer).
The following are all nonzero columns on the projection, using
scalars for the four auxiliary inputs. At 30 only the units 1, 2
and 8 are tested.

| Input | $X_{28}$ | $X_{29}$ | $X_{30}$ tested part |
|---|---:|---:|---:|
| $T_{27}[2]$ | 2 | 18 | 0 |
| $T_{27}[8]$ | 0 | 8 | 2 |
| $T_{28}[1]$ | 0 | 4 | 0 |
| $T_{28}[4], T_{28}[8], Y_{27}[2]$, each | 0 | 8 | 2 |
| $Y_{27}[4]$ | 8 | 0 | 0 |
| $Y_{27}[8]$ | 0 | 4 | 3 |
| $Y_{28}[8]$ | 0 | 16 | 0 |
| $Z_{25}[8]$ | 10 | 18 | 0 |
| $Z_{26}[1]$ | 2 | 2 | 0 |
| $Z_{27}[1]$ | 0 | 8 | 2 |
| $Z_{26}[2]$ | 0 | 16 | 0 |

Eliminate $X_{28}[8]$ then $X_{28}[2]$ with the first two auxiliary
rows. This also clears $X_{29}[2]$. Use the remaining rows to clear
$X_{29}[8]$ and $X_{29}[16]$. This leaves $a+b$ on $X_{29}[4]$.
When that vanishes, the equal columns to $X_{29}[8]$ and
$X_{30}[2]$ on all inputs other than $Y_{27}[8]$ leave the
tested part $a\cdot3$ at 30. The four omitted bits there are
[known boundaries](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30).

In both tables the contributing inputs have no predecessors among
the allowed inputs, including all later corrections, and all
reached outputs are incomparable in the tested projection.
All intervals used across are direct or empty. As in
[the product calculation of §73](../73-doubles/#the-test-for-every-lift-from-28),
one keeps the prescribed map on the initial cells and computes
the obstruction on the last cell, projecting to the downward
closure of the indicated tests. The auxiliary inputs are free
to specify there and no earlier obstructions remain. Thus the
same choice of input projections computes all the displayed
outputs for a given lift.

Finally $f$ is zero in reduced cohomology. If $m$ extends through
35, the obstruction to extending it to 36 therefore pulls back
to zero along $f$. The resulting $x$ lifts through 36. This
excludes $a+b=1$ by [the nonzero seventh differential](../60-stable29/).

## Verification

Run `python3 -B math/75-h/wlift.py` from the repository root. The
[driver](wlift.py) uses the original ordinary basis, signed widths
and chart input of [§52](../52-middle/replay.py).

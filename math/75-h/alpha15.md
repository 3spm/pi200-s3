# A second Moore extension excludes both pinch bits of the alpha input

Use the [simultaneous comparison](a29cone.md) for one of the three
inputs in $U(185,12)$, with ordinary bottom $b$ through 17.
Write $m$ for the **bottom restriction** of its Moore-target class
on the Moore source. Suppose that class has been lifted off 11
through 15 and that the initial symbol of $m$ at 12 lies in
$M(181,12)\langle1,4\rangle$. These are the two initial conditions
used here. Write $c=pm$ for the sphere pinch and put
$$
 C_j=S(180,j),\qquad D_j=S(181,j),\qquad E_j=S(182,j).
$$

Then the initial symbol of $m$ has zero bit 4. Moreover if $c$
is represented from 14 after adjoining 11, then the initial symbol
there has zero **bits 1 and 2**. These are the retained labels for
the two contributions from $M(181,14)[4,8]$ to the pinch at 15
after applying $\alpha$.

## The two doubles

Use $m$ in $Q(11;12,14;15)$ with the
[positive-gap convention](../66-hidden19/#retaining-three-layers).
On $[12,15]$ in the minimal Moore tower its double vanishes
because it is the bottom restriction of a Moore-source map.
In particular $2m=0$ in $Q(12;13,15;16)$ by the
[one-step shift](v.md#stable-image-and-the-relative-comparison).

Transfer this equality to the sphere tower smashed with the
Moore spectrum. The [Moore identity](../prime2-dec20/identities/structure.md)
$2_M=i\eta p$ gives $i\eta c=0$ on $[12,15]$ itself, since the
shifted group is an image in that interval. By exactness for
the smashed Moore sequence there is a sphere class $s$ in
degree 181 on $[12,15]$ with
$$
                       \eta c=2s.
$$
Take $s$ in $Q(11;12,14;15)$ and transfer this equality back to
the minimal sphere model in $Q(12;13,15;16)$. Thus it holds on
$[12,15]$ there, with $s$ lifting through 15. The lower endpoint
matters in this step.

Next choose a longer lift of $m$ itself. Take $b$ in
$Q(11;12,16;17)$, so $Bb$ is in $Q(10;11,15;16)$.
By the matching of the bottom, its representative through 16
agrees with $m$ through 14 on adjoining 10. The difference
through 14 on the interval beginning at 11 is therefore
connecting from 10. Correct this by a connecting lift over the
whole tail. Now lift off 11, choosing the agreement with $m$
through 14. The last choice can be adjusted by a connecting
class from 11, again lifting over the whole tail. This gives
$m$ in $Q(11;12,15;16)$ without changing its image in
$Q(11;12,14;15)$. In particular the preceding equality
$\eta c=2s$ is preserved on $[12,15]$.

Pinching this longer lift gives $2c=0$ on $[12,16]$ by $2p=0$
on the smashed tower and the one-step comparison from
$Q(11;12,15;16)$ to $Q(12;13,16;17)$. The connecting map at 17
to $Q(16;17,17;18)$ reads the primary comparison of the
obstruction of $b$ at 18 by naturality. All changes above are
connecting lifts and preserve this obstruction.
The [primary columns](alpha15.py) of $B$ on $U(184,18)$ are
$96,0,0,0,0,0$. The first pinch is 38 by the retained top labels
$1,2,4,8$ on units $16,32,64,128$ and the $h_0$ columns
$0,0,16,24,8,16$. In particular the obstruction is zero at
$S(179,17)[1]$.

## Joint tests in the sphere

The $h_0$ columns at $C_{12}$ are $0,2,0$, with retained top
labels $1,4$ on $M(181,12)[4,8]$. Thus $c$ starts at $C_{12}$
with at most bit 1. Denote its signed coordinates by $c_{j,k}$
on the unit $k$ at $C_j$, and similarly use $s_{j,k}$ for $s$.
The scalar tests at $S(179,16)[2]$ and $S(179,17)[1]$ give
$$
                   c_{13,1}=c_{14,2}=0.
$$

Use a null of the double of $c$, with auxiliary $D$ coordinates
$d_{j,k}$ starting at 12. At
$C_{16}[8,16]$ the tests, after the preceding vanishings, give
$d_{12,1}+d_{13,1}=d_{13,1}=0$. The test at $C_{16}[32]$
therefore gives $c_{12,1}=c_{14,1}$.

Finally use a null of $\eta c-2s$ on $[12,15]$, with auxiliary
$E$ inputs starting at 12. Its tests at $D_{15}[8,32]$ read
$$
                s_{12,1}+e_{13,1}=c_{14,1}+e_{13,1}=0 .
$$
The lift of $s$ through 15 gives $s_{12,1}=0$ at $C_{15}[2]$.
This proves $c_{14,1}=c_{12,1}=0$.

The [signed checks](alpha15.hpp) include all corrections on these
tests. The contributing inputs are incomparable and so are the
reached outputs, with direct or empty intervals across. Hence
the [joint projection](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
applies to the scalar and cone tests with the same $c$ coordinates.
For the last cone, use the attaching map to the wedge of the two
input spheres with components $\eta$ and $-2$. Its entries on the
top are the $Sq^2$ and $Sq^1$ entries respectively. In particular
the auxiliary $D$ coordinates for the first cone and the $D$
coordinates of $s$ are independent.

The argument applies again to a representative from 14 whenever
one is available in $Q(11;12,14;15)$. All equations remain valid
because the shifted products agree on $[12,15]$ and the longer
lift can again be matched as above. In addition no cell in
$D_{10},\ldots,D_{13}$ precedes either $C_{14}[1]$ or $C_{14}[2]$.
Thus these two tests are insensitive to any incoming changes
from those layers. The $h_0$ columns from $C_{14}$ are
$0,0,2,0,4$ with retained labels $1,2,8$ on
$M(181,14)[4,8,16]$. The second columns of $D_{13}$ are $5,0,4$.

## Replay

    python3 -B math/75-h/alpha15.py

The sphere window uses stems 169 through 198 and grades 7 through
20, with widths $16,15,13,11,9$. The signed computation uses
no chart constraints.

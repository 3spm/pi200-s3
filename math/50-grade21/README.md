# One direction at grade 21

Under the [same hypotheses and conventions](../47-nu22/) we prove
$$
                         c_{21}+i_{21}\le1 .
$$
This includes representatives of zero. The new step is to control
the product on an entire three-grade interval, including the two
possible early source grades. In the notation of the
[earlier comparison](../44-doubling/sigma12.md),
$$
 \nu\big(\pi_{201}[12,14]\big)
 \subseteq \operatorname{im}\big(\pi_{204}[12,22]\to\pi_{204}[12,14]\big).
 \tag{1}
$$

Write $N,L,A,B$ for the layers of stems $188,189,192,191$,
respectively. We first extend the two partial lifts starting at
$L_{12}[2]$ and $L_{13}[1]$ through grade 20. In each case the double
will remain zero through 16 in the interval starting at that input.

## The obstruction at 19

Use the [lift from 12](../44-doubling/sigma12.md#a-lift-from-stem-189-starting-at-12)
and the [lift from 13](../46-nu/#two-more-partial-lifts-in-stem-189)
through 18. Both use the input antichain
$$
     L_{12}[2],\ L_{13}[1],\ L_{14}[2],\ L_{15}[4],\ L_{16}[32]
$$
with the unused coordinates set to zero. On its upward closure
through 19, the stem-188 cells form an antichain. All intervals
from these inputs to those cells are direct or empty. In the same
signed calculation as the lifts, the [three rows](earlier.hpp)
$$
                 N_{17}[4],\quad N_{19}[2],\quad N_{19}[8]
$$
sum to zero. Thus for the simultaneous lifts the coefficients on
2 and 8 in the next obstruction agree.

The obstruction is a raw final cycle and misses bit 16 by the order
check. The [ordinary cycle test](../46-nu/#the-remaining-obstruction)
puts it in $\langle2,4,64\rangle$. The equality just proved removes
2. Use $L_{16}[4]$ and $L_{16}[128]$ to cancel 4 and 64. Their
columns at 19 are 4 and 68 and their earlier obstructions vanish
by the [triangular calculation](../47-nu22/#lifts-in-stem-189).
These corrections have double zero through 16.

## Detecting the remaining obstruction by a product

Take the lift through 19 just constructed, writing $w\in N_{20}$
for its obstruction. The primary $\nu$ column on the initial symbol
is zero for both starts. Hence the product through 19 starts at
least at 14. It lifts through 20, with obstruction at 21 equal to
$$
                        \nu w=[2]w\cdot B_{21}[1].
$$
Here and below $[m]w$ is binary dot product. Indeed the connecting
class in $[20,21]$ composes with $\nu$ by naturality. The product is
zero on a single layer, and on the two layers its symbol is the
primary column. There is no adjacent scalar differential. A choice
of lift through 20 of the product therefore has the indicated
obstruction at 21. The lift can be taken to start at 14 by exactness
at the lower cut.

For any such partial lift in stem 192, test the four outputs
$$
               B_{17}[16],\quad B_{18}[2],\quad B_{18}[4],\quad B_{21}[1].
$$
The [signed test](target.hpp) verifies that the contributing inputs
from grade 14 form an antichain in grades 14 and 15. The outputs
form an antichain too and every contributing interval is direct.
Use the [common choice of corrections](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
Writing $u_i$ for the coordinates at $A_{15}$, the first row, the
sum of the middle two and the last row are
$$
       u_1+u_8,\qquad u_1+u_8+u_4,\qquad
       q(u_1+u_8)+r u_4 .
$$
No values of the two scalars $q,r$ are needed. The first three
outputs vanish, so bit 1 at 21 vanishes too. This proves $[2]w=0$.

To remove bit 1 of $w$, take the lift from $L_{15}[8]$ with the
corrections on $L_{16}[4]$ and $L_{16}[128]$ in the same triangular
calculation. These two corrections solve the two equations at 19
and leave the value one on $N_{20}[1]$ unchanged. This lift has zero
double through 16 and the same product test gives bit 2 zero in
its obstruction. Now bit 8 is zero as well, since the
[raw cycle test at 20](../47-nu22/target.hpp) reads $[1]+[8]$.
Cancel the remaining 4 and 16 using $L_{16}[1]$ and $L_{17}[1]$ as
in the triangular calculation. This completes both lifts through 20.

## The whole product through 22

Apply the [Moore comparison through 22](../47-nu22/#moore-products-through-22)
with $j=17$ to these two lifts. The proof only needs the double
zero through 16, the lift through 20 and the fixed upper intervals.
It gives a product from grade 12 starting on $D_{13}[2]$ and one
from grade 13 starting on $D_{14}[24]$, where $D=U(204,-)$.
Together with the two lifts starting on 8 and 32 already constructed
there, this lifts the whole space $\langle8,16,32\rangle$ at grade
14 through 22.

In [the interchange of $\nu$ and the Moore lift](../44-doubling/sigma12.md#interchanging-ν-and-the-moore-lift),
use the new Moore extension of the lift from 12. The comparison is
on $[12,14]$. Its early pure pinch term still vanishes there after
the two primary $\sigma$ products. The remaining difference is
supported in the indicated three-dimensional space at 14 and
therefore lifts through 22. Thus the product of the protected lift
of $Z_{12}[2]$ with $\nu$ lifts through 22, including its term at
14. The other unit has an actual lift and the products on the
remaining interval starting at 13 have symbols in
$\langle8,16\rangle$ at 14. This proves (1).

## The test on doubles

Take a representative of a double, possibly zero, starting at 21.
As in [the three tests](../44-doubling/sigma12.md#applying-the-three-tests),
normalize the half and extend its double over the cone of $\nu$.
Subtract the pinch of a lift from $D_{14}[32]$ through 22 so that
the extension starts at 15. Agreement of the bottoms through 21
holds in $[12,21]$ since all the $Z_s$ below 12 vanish. Correct the
last layer to obtain agreement through 22.

The prescribed bottom null through 20 determines a top class on
$[12,20]$ whose obstruction in $[21,22]$ is the $\nu$ product of
the representative up to sign. The top class through 14 has zero
pinch, hence lies in the left side of (1). Subtract a lift from
(1). What remains starts at 15. Since the product raises filtration
it lifts through 21. Its obstruction has bit 8 zero by the
[obstruction calculation at 22](../47-nu22/#the-obstruction-at-22).
The primary $\nu$ columns on $X_{21}$ are $24,16,0,0,0,0$.
Consequently **bit 1 vanishes on every representative**. The
third kernel has dimension three with this bit nonzero as a
functional. Its kernel contains the literal unit 8, which fails
to lift through 27. Only one dimension is left. No incoming ranks
are prepaid at 21, so this proves the claimed inequality.

## Reproduction and count

The [product replay](replay.py) combines the bundled resolution and
ordinary columns of [§45](../45-no15/) and [§44](../44-doubling/through28.md).
It checks agreement on the overlap, retaining the earlier incoming
arrows at grade 18. The window has stems 183 through 206 and grades
11 through 27, with 1,663 columns and 27,946 primary arrows. Use the
[longer signed calculation](../42-two-obstructions/#longer-signed-equations)
with the stable truncation $D_s=235-(s-11)$ and terminal stage 28.
The secondary width is 17. The retained widths after the primary
are $16,14,12,10,8,6,5,4,3,2$. Later equations can constrain
even the direct entries of span seven used here. The initial lifts
and [earlier row identity](earlier.hpp) run together in §45.
The two calculations meet at the ordinary obstruction, so they
require no choice of common higher coordinates.

    python3 -B math/45-no15/replay.py
    python3 -B math/50-grade21/replay.py
    python3 -B data/bounds_current.py

The first two commands also accept the archive and primary input
options of §45. The new row raises $a+b$ from at least 18 to at
least 19, leaving [150 pairs](../../data/duals_grade21.json) from
[158](../../data/duals_targets.json).

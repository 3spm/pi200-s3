# A rank shared by incoming boundaries at 21 and doubles

Use the [grade model](../../data/baseline_787/transfer/jumps.py)
and the hypotheses of the [absolute test](../50-grade21/)
and [filtered Moore comparison](../prime2-dec20/powerlift/).
Write $Y_s,X_s,Z_s$ for the respective layers in degree 199, 200, 201
and let $r$ be the rank of incoming boundaries at $Y_{21}$ from
the sources $X_{13},\ldots,X_{19}$. We claim
$$
                  r+c_{21}\le 3+z_{12}+i_{18}+(i_{19}-2).
$$
Indeed, $r\le3$ by the [target count](../49-targets/) and
$c_{21}+i_{21}\le1$ by the absolute test. It suffices to
exclude the simultaneous assumptions
$$
       r=3,\quad c_{21}=1,\quad z_{12}=i_{18}=i_{21}=0,
       \qquad i_{19}=2 .
       \tag{1}
$$

## Classes for the normalization

Under (1), each of $Z_{13}[2], Z_{13}[4], Z_{14}[1], Z_{14}[2]$
lifts through grade 21. All four pass pages two and three by
[the ordinary chart](../44-doubling/#a-zero-first-symbol-at-13).
Later incoming ranks at $X_{17},\ldots,X_{21}$ are exhausted.
At 17 the [two lines](../45-no15/) are second and third images.
At 18 and 21 there are no incoming ranks. At 19 and 20 the only
images are the [two third columns](../31-prime2-degree73/) and
[one third column](../20-prime2-degree177/) respectively. These
assertions concern ordinary boundaries from all sources. Thus
none of the four symbols supports a further differential through
21, including the case of an earlier hit.

Apply the [Moore transfer](power.md#transferring-the-moore-lift) with bottom
degree 200. This gives four classes in the relative intervals from
their indicated grades through 21, with respective bottom symbols
$$
              X_{13}[16],\quad X_{13}[4],\quad
              X_{14}[67],\quad X_{14}[56].
$$
These are the [primary columns](../44-doubling/#a-zero-first-symbol-at-13).
Their doubles vanish through 21 in the corresponding intervals.
They need not lift any farther. We also have the actual
[involution and double](../prime2-dec20/no16.md#a-first-restriction)
with symbols $X_{13}[1]$ and $X_{14}[68]$, using $z_{12}=0$.
The latter is killed by two because the actual group has exponent
at most four.

For any bottom lift from 14 through 20 the grade-14 symbol lies
in $\langle67,56,68,8,32\rangle$. Indeed the second test in
$Y_{16}$ reads $[69]$ and the third test in $Y_{17}$ modulo the
second line 8 imposes $[70]=0$. Here we use the [ordinary columns](../45-no15/ordinary.txt) and $p_{2315}=1$ from [§15](../15-prime2-comparison/). Therefore the last three classes
available at 14 allow us to reduce to $\langle8,32\rangle$.
This change preserves the obstruction at $Y_{21}$ since all three
classes lift through 21. It preserves the double through 21 in the
absolute tower whenever the bottom is given that far.

## Cost of three incoming directions

Use the [joint signed calculation](check_joint21.hpp) in the
interval starting at 14. The contributing grade-14 units 8 and 32
have no grade-15 stem-200 successors. Write $u_j$ for the
coordinate with bit $j$ at $X_{15}$. The ordinary tests
$Y_{17}[8]$ and $Y_{18}[64]$ give
$$
                      u_1=u_{64},\qquad u_{128}=0.
$$
For each of the following three lists the sum of the direct
entries vanishes on every allowed input, including all later
corrections. Use the sum of the two columns for bits 1 and 64.
$$
 \{Y_{21}[2]\},\qquad
 \{Y_{21}[1],Y_{20}[1]\},\qquad
 \{Y_{21}[8],Y_{20}[1]\}.
$$
For each list the contributing inputs and the outputs are
antichains, and every intervening interval is direct or empty.
The [common correction argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
applies first to the two tests on $u$ and then to each sum, using
the same initial restriction through grade 15. The last two sums
therefore force bits 1 and 8 to vanish at 21. Bit 2 vanishes by
the first sum.

On every raw final cycle in $Y_{21}$ the functional $[30]$
vanishes. Indeed the [test](check_power21.hpp) on $U(198,26)[2]$
reads this functional with no later input. Thus from grade 14
or later the total image at $Y_{21}$ is contained in the line
$\langle20\rangle$. Under (1) the page-eight differential from
$X_{13}$ has rank at least two, by taking the quotient by the
earlier images. The six-dimensional input has
[already lost one direction by 18](../45-no15/). Hence at most
three raw directions in $X_{13}$ lift through 21. We have exhibited
three independent ones, the units 1, 4 and 16.

## Applying the same normalization to a half

Take an actual half with nonzero double starting at 21.
We can [start the half at 13](../prime2-dec20/no16.md#a-first-restriction).
Restrict through 21. Remove the initial symbol using the three
lifts just exhibited. By exactness what remains starts at 14.
Normalize again at 14 as above. In this way we obtain a class
$x$ on $[14,21]$ starting on bits 8 and 32 and having the prescribed
absolute double through 21. No claim about an actual lift of this
modified half is needed.

Extend the bottom $x$ over the Moore source with cells 200 and 201.
As in the [grade-15 argument](../52-first/), an extension through
a grade is a null of the double through that grade. The next top
obstruction is a symbol of the double with this choice of null.
Choose zero top at grade 14 and $u_4 Z_{15}[1]$ at 15.
The direct entries to the top through 16 are zero. At 17 the
obstruction from the bottom is $64(u_1+u_{64})+10u_4$ and the
top adds $10u_4$, giving zero. Thus an extension exists through
17 with these initial coordinates, keeping the prescribed bottom.

The grade-18 obstruction vanishes since it represents zero absolutely
and $i_{18}=0$. At 19 it lies in $\langle2,4\rangle$, since
$i_{19}=2$. Cancel it by the pinches of the third columns of
$Z_{16}[1], Z_{16}[16]$. At 20 the only possible nonzero symbol of zero
is 8 by [§28](../28-prime2-mask9/) and [§42](../42-two-obstructions/), cancelled by the pinch of $Z_{17}[2]$ and its third column.
These changes do not affect the chosen coordinates through grade 15.

Use this Moore extension through 20 for the four tests
$$
        X_{21}[16],\quad X_{21}[32],\quad
        Y_{21}[16],\quad X_{19}[8].
        \tag{2}
$$
Their sum vanishes. Here is the verification including the
two-step intervals. In the joint signed calculation sum the
unshifted entries on each allowed input. Use $Sq^1$ from the
bottom to the top and scalars for the same cell of the source.
The result vanishes on each input after grouping
$X_{15}[1]+X_{15}[64]$ and $X_{15}[4]+Z_{15}[1]$.
All contributions are direct apart from the latter pair to
the two outputs at $X_{21}$.

More explicitly, project to the downward closure of (2) as in
the common correction argument. Removing its four outputs leaves
a diagram through grade 20. Restrict the same Moore extension to
this diagram. The output at 19 vanishes by that extension. The
obstruction on the bottom at 21 vanishes by the prescribed bottom
lift, and restriction detects the full degree-200 cohomology of the
Moore source. Remove the prescribed zero
initial coordinates. In this projection retain every possible
later input of stems 200 and 201. Apart from the two middle
cells $X_{17}[2],X_{17}[8]$ the contributing inputs form an
antichain. All four exceptional intervals have precisely these
two middle cells. The binary first arrows into each middle cell
from the pair are $(Sq^1,1)$. The two binary last rows to bits
16 and 32 are both $(Sq^1,Sq^1)$. Compress the middle antichain
as in the [signed construction](../42-two-obstructions/#longer-signed-equations).
The two last rows are identical as lifted operations. Applying
them to the common middle null gives identical tracks and hence
zero in the sum. The two section tracks for the composite are
also identical, since both the first matrix and the last row
agree. Thus the difference of the two obstruction coordinates
reads exactly the sum of the residual unshifted pair entries.
Equivalently, compare the two null tracks of the same composite
before evaluating on the Moore source. Their difference is a
loop, represented in signed coordinates by that residual sum.
This also explains why corrections on the two middle cells
cannot change the result. The direct terms use the same
projection throughout.

In (2) the bottom test at 21 and the top test at 19 vanish by
the specified lifts. Thus bits 16 and 32 of the final top
obstruction agree. This symbol represents the prescribed
absolute double. It has bit 1 zero by the
[absolute test](../50-grade21/), so in the
[third kernel](../53-joint/#counting-the-loss) it belongs to
$\langle18,8\rangle$. Equality of bits 16 and 32 leaves only
$\langle8\rangle$. The [literal 8 fails by 27](../42-two-obstructions/),
whereas the representative of the actual double lifts over the tail.
Indeed the chosen null through 20 can be used on the actual double
since it agrees through 21 with the double of the modified half.
This contradiction excludes (1).

## Count

In the bound of 24 from [the target count](../51-tail/#consequences)
the three ranks at $Y_{21}$ occur separately from the
[one saved at 29](../52-middle/) and
[one at 32](../52-high/). Deduct $3-r$ in addition to those
savings to obtain
$$
 \sum_{s=13}^{35}z_s+c_{21}
           \le 20+i_{32}+i_{34}+i_{18}+i_{19}+z_{12}.
$$

The [integer certificates](../../data/duals_shared21.json) give $a\ge16$.
Together with the [grade-23 result](../54-grade23/) this excludes
$(15,6)$ and $(15,7)$, leaving 99 pairs.

## Verification

The [late signed calculation](../54-grade23/late.hpp) includes both
[ordinary and Moore rows](check_joint21.hpp) and the [test on the
degree-199 cycles](check_power21.hpp). Run
`python3 -B math/54-grade23/replay.py --window late` and
`python3 -B data/bounds_current.py`. The [separate Moore calculation](power.md)
also gives $z_{21}\ge3$. Only its transfer argument and the $[30]$
test on $Y_{21}$ are needed here. The count uses the joint inequality
and makes no additional charge for this separate lower bound.

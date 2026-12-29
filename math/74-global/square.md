# The Moore product is zero

Use the notation and hypotheses of [the two products](products.md).
There is a further simplification of the rank test,
$$
                         y_\alpha=0,\qquad
              r=1+\dim\langle y_e\rangle .
$$
Thus it suffices to decide the right $\eta$ product on the sphere
input to settle this rank. In particular $X_{13}[38]$ lifts
through 21. This statement concerns the ordinary group. A Moore
extension of the resulting lift would require a separate argument.

## The coordinate

On a class of degree 199 starting in layer 19, use the two tests
$$
        [1]Y_{20}+[b]Y_{21},\qquad b\in\{1,8\}.
$$
Here $b$ is a mask local to this calculation. For each pair of
outputs take their downward closure in $P[19,21]$. There are no
other cells of stem 199 in the ideal, and no cells of stem 200.
The outputs are incomparable. Thus the two coordinates can be
read together on a class, by projecting onto this ideal.

Both tests descend to the image of the group in $P[16,21]$.
Indeed, the kernel is the connecting image from $P[16,18]$.
Adjoining those layers, the only cells of stem 200 below
either output are $X_{16}[1]$ and $X_{18}[4]$. They are
incomparable, with direct entries one to **both** outputs.
Hence either sum is zero on every connecting class, by the
[common projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
The [new signed check](square.hpp) makes all these tests after
the change of basis described below.

## Contributions from the Moore input

Use the [decomposition](products.md#the-two-parts-of-the-moore-class)
of $w\alpha$ as the sum of $d\alpha$, $t\bar\eta\alpha$ and
$p\sigma$. The first term starts at 21 and is supported on
$Y_{21}[16]$. For the second term, the map
$\bar\eta\alpha=\pm\alpha^\vee\widetilde\eta$ can again be
used in the projected calculation. To see this, work first in
$P[18,21]$ keeping only the specified last cell at 21. The class
$t$ extends there and the comparison with the specified shift
holds for the same reason as in the decomposition.

Project to the ideal of the two test cells in this interval.
The bottom of $t\alpha^\vee$ is $t\sigma^2$, zero through 20 by
the two primary columns, and there is no bottom group in the
retained last cell. Hence $t\alpha^\vee$ factors through a
pinch of a class of degree 198. Its symbol at 18 must be zero.
Indeed $\alpha^\vee$ acts trivially on mod-two cohomology for
degree reasons, and the pinch on a single layer is injective.
This matters here since the ideal may contain a cell of stem
198 at 18. There are none at 19 or 20, so the pinch is zero.
To pass back to classes starting at 19, observe that the kernel
of adjoining layer 18 on this ideal is generated at most by
$X_{18}[4]$, whose two entries cancel. Thus the second term
also gives zero on both tests.

## Changing basis before the second factor

For $p$ the allowed initial symbols in $A_{18}$ are spanned by
$19,28,32,320$ by [the first shift](products.md#the-first-factor-of-the-square).
The [driver](square.py) replaces units $1,4,64$ by $19,28,320$,
respectively, applying the change to the primary matrices and
both ordinary charts. Reversing the changes recovers the original
input. The four allowed input units now have labels $1,4,32,64$.
The correction $A_{19}[1]$ is zero, since this unit alone has a
nonzero scalar into $H_{21}[2]$. None of the four initial units
precedes that correction, so the test applies with the same
coordinate in the product calculation.

For the product $p\sigma$, there are no residual $Sq^8$ entries
on either output for any of these four inputs or any permitted
correction at 19 or 20. The following table lists every intervening
path. The last two columns give the degree and Milnor mask in
time order.

| Input units | Middle cell | Target | First | Last |
|---|---|---|---|---|
| $A_{18}[4,32]$ | $U(195,19)[16]$ | $Y_{21}[1]$ or $Y_{21}[8]$ | $(4,2)$ | $(5,2)$ |
| $A_{19}[2,16,32]$ | $U(197,20)[2]$ | $Y_{21}[8]$ | $(6,2)$ | $(3,3)$ |

These are exactly the two paths $a,b$ in the
[cone calculation of §66](../66-hidden19/sigma.md#two-values-on-the-cone-of-sigma).
There each was calibrated to zero. Both composites vanish in
the Steenrod algebra separately and the middle nulls on the cone
are unique up to homotopy. Hence the path contributions add as in
that calculation. No path of length three remains in this basis.
The tests therefore vanish on $p\sigma$.

Finally remove the initial symbol in $Y_{19}$ and the raw cycle
at $Y_{20}$ as in [the rank argument](products.md#returning-to-the-rank).
Those changes are in the kernel just considered. On the resulting
last-layer representative both tests give the corresponding bits
of $Y_{21}$. They vanish on the ambiguity of mask 20.
In particular $[8]y_\alpha=0$. Together with $[2]y_\alpha=0$
and joint injectivity this proves the assertion.

## Replay

Run the checks in [the original product argument](products.md#replay)
and then

    python3 -B math/74-global/square.py

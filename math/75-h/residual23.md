# The remaining eta test from filtration 23

Use the stable tower and the two classes $a,b$ of
[the eta projections](a32eta20.md). Write $T,U,V,W$ for stable
stems $195,196,197,198$, and $B$ for stem 194. For a lift $t$ in
stem 195 on $L[18,28]$, suppose the following hold.

* Its symbol at 18 is zero.
* On $L[18,24]$ we have $\eta t=2p$ with $p$ in stem 196
  starting at 18 on zero or $U_{18}[8]$.
* For every extension of $p|_{21}$ over
  $S^{196}\cup_2 e^{197}$ on $L[18,21]$, the top symbol at
  18 has bits $1,4,8$ zero.

The last condition need only be checked when the extension exists.
These conditions imply that after the reductions below the residual
$r$ starts at 21, with bit 1 zero at 21 **and** bit 1 zero at 23.
Thus
$$
               (\eta r)|_{28}=0
$$
on $L[18,28]$. In particular on adjoining the earlier layers the
original product through 28 is the sum of the products of the
subtracted copies of $a,b$.
No annihilation by two is required of either of these two classes
or of the residual on $[21,26]$.

## Reducing the bottom while retaining the product through 24

Lift $t$ off 18. In the stable signed calculation the direct
test $B_{21}[4]$ excludes $T_{19}[1]$. On $U_{20}[2]$ the cone
of $\eta$ reads the sum of bits 1 and 2 at $T_{19}$. The Moore
cone on $p$ reads zero there. Indeed both products vanish through
19, using zero auxiliary inputs, and there is no contribution on
this test from any of $V_{18},V_{19}$. Thus the equality through
20 gives $T_{19}[2]=0$.

Remove $T_{19}[4]$ if necessary by the connecting class of
$$
                U_{15}[16]+U_{16}[2].
$$
As in [the Moore removal](hmoore19.md#removing-the-top), both
scalar columns through 18 have just $T_{18}[8]$ and only the first
has $T_{19}[4]$, with no other tests through 19. For the product
with $\eta$ through 17, use auxiliary $W_{15}[2]$. The only
nonzero entries through 17 on top are two ones into $V_{17}[8]$,
from $U_{16}[2]$ and this auxiliary. Hence the product of the
source is zero through 17. By naturality of the connecting map,
the product of the connecting class is zero on $L[18,28]$.
Here one first connects the lift through 18 into $[19,28]$.
Including into $[18,28]$ gives the connecting class of its
restriction through 17.

At 20 use [the reduction by a partial multiple](a32nu.md).
The test $B_{22}[4]$ excludes bit 2. To remove bit 8 use the
connecting class of $U_{16}[1]$. Its scalar outputs through 19
vanish and the indicated bit is one. Its $Sq^2$ column through
17 vanishes, so the same argument preserves the product on
$L[18,28]$. Remove bits 4 and 32 by the incoming masks 36 and
32 from $U_{17}[1]$ and $U_{18}[4]$ respectively. The former
source has zero product on layer 17 and the latter change already
vanishes on adjoining 18. Remove bit 16 by the partial multiple,
whose product vanishes on $L[19,28]$. These arguments preserve
the product as a relative class even when the bottom itself has
changed.

In the coordinates of the eta projections, unit 1 at 20 denotes
the old mask 5. Write the remaining symbol in these coordinates
when removing bits 4 and 32. Subtract $a$ for bit 1 at 20,
then lift off 20 and subtract $b$ for bit 1 at 21. Both products
have nulls through 25 in the indicated cones, starting no earlier
than 20. Thus for the result $r$ on $[21,28]$ we still have
$$
                  \eta r=2p\quad\text{on }L[18,24].
$$
This handles changes of the earlier representatives without
identifying a higher coordinate across different diagrams.

## The two readings at 24

Use the final signed placement of the eta projections. For $r$,
add the auxiliary $V_{20}[1]$ on the cone of $\eta$ with coefficient
the bit 4 at $T_{21}$. Among all lower corrections, the only top
test through 23 is $U_{22}[2]$ reading exactly that bit plus this
auxiliary. The additional test $U_{24}[4]$ reads just the bit 1 at
$T_{23}$. In particular $\eta r$ vanishes on $[18,23]$ and the
chosen null gives this last bit on the next layer.

Consequently $2p$ also vanishes through 23 on this interval.
Use a Moore extension of $p$ through 23. On restriction through 21
its top symbol has zeros at $V_{18}[1,4,8]$ by hypothesis.
Allowing every other top input, the tests
$U_{20}[16],U_{21}[4]$ now read the lower coefficients
$u_{19,2},u_{20,1}$ respectively, so both are zero.
With these zeros, the two top tests $U_{23}[1],U_{24}[4]$
read the same sum
$$
                u_{20,16}+u_{21,4}+v_{19,16}.
$$
The extension already exists through 23, so the second test
vanishes. This applies to every null of $2p$ through 23.
The top obstruction with prescribed bottom through 24 is the
next coordinate of the product for that null. Since the products
agree on $[18,24]$, one can use the null from the eta cone, and
hence $[1]r_{23}=0$.

Equivalently, the ambiguity in comparing the two coordinates
comes from connecting classes of arbitrary lifts in stem 197 on
$[18,23]$. Adding such a lift on the Moore top is another
extension, already covered by the same calculation.

## From the residual to filtration 24

For clarity, make the [reduction from 21](a32early.md#reducing-to-the-product-from-24)
in the same placement as the two readings. Use the incoming
**symbols** proved there. The connecting changes from
$U_{19}[32],U_{19}[1],U_{20}[8]$ are zero after adjoining 18.
The change from the sum $U_{17}[1]+U_{17}[4]$ has zero product
after adjoining 18, since right composition by $\eta$ vanishes
on a single layer. Thus after each of these changes we can read
the bit at $T_{23}[1]$ again by the two readings above. It remains
zero. No higher coefficient of a connecting lift is transferred
between diagrams.

First $B_{23}[2]$ excludes $T_{21}[8]$. Remove unit 16 at 21
using the incoming second image. In order, the tests
$B_{24}[8], B_{25}[8]$ exclude $T_{22}[4],T_{23}[4]$, and
$B_{25}[32]$ excludes $T_{23}[16]$. Now $B_{27}[16]$ reads
$t_{24,4}$ and $B_{28}[8]$ reads $t_{24,4}+t_{21,2}+t_{21,4}$.
The remaining symbol at 21 is zero or mask 6. Remove it by the
incoming mask 6 modulo 16 and the second image just used.

From 22, $B_{24}[8]$ excludes unit 4. Remove unit 1 there by the
incoming lift from $U_{19}[1]$ **before** testing $B_{25}[2]$.
With bit 1 zero, this test gives bit 2 at 22. Remove unit 8
by the incoming second image. At 23, with bit 1 still zero, use
$B_{25}[8],B_{25}[32]$ to exclude bits 4 and 16, then $B_{26}[4]$
to exclude bit 8. Finally $B_{28}[1],B_{28}[4]$ read $t_{25,1}$
and $t_{25,1}+t_{23,2}$. This clears 23. The
[product from 24](a32early.md#the-product-from-24) vanishes
on $L[24,28]$. All changes since forming $r$ preserve its product
on adjoining 18, proving the assertion.

All the new tests are direct or empty on the active inputs. The
[checker](residual23.hpp) tests all remaining columns and the
two antichains for each projection.

## Auxiliary columns and replay

For the Moore comparison, the bit 2 of the second column from
$V_{17}$ reads only bit 1. The second columns of $V_{18}$,
in increasing unit order, are $16,0,16,4,0,0$. On $U_{21}[4]$
only $V_{18}[1]$ contributes among all inputs from 18 and 19.
Thus the third column of mask 5 at $V_{18}$ has bit 4 even
with arbitrary corrections at 19.

Run the eta projections first for the two established equations
used at spans three and five, then the simultaneous residual checks.

    python3 -B math/75-h/a32eta20.py
    python3 -B math/75-h/residual23.py

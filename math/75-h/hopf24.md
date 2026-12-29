# Reducing the Hopf preimage from 23 onward

Use the hypotheses and notation of the [Hopf preimage](v27.md),
the [terminal test](v.md) and [finite comparison](hopf.md).
Write $W$ for the three-sphere layer of degree 202 and $L$ for
the stable tower. The right product $e$ is precomposition by
the suspended $\eta$.

Suppose the class $c$ of [the preimage calculation](v27.md) has
a lift through 33. Assume its absolute restriction through 27
has the form $H z$ with $z$ on $B[23,28]$. Then the absolute
restriction of $\sigma c$ through 25 extends through 34.
Consequently the obstruction of $c$ at 34 cannot be $H v$,
where $v=X_{35}[21]$. The hypothesis on $z$ here excludes the
additional possibility $Z_{22}[2]$ in that calculation.

## Two incoming directions at grade 24

Use the signed window of [the incoming test at 34](u.md). We first
show that $X_{30}[4]$ cannot occur in the obstruction of a lift
starting at $Z_{24}$ and defined through 29. Use the following
ordered list of eight tests.
$$
 X_{27}[1,4,8,32],\quad X_{28}[1,8,2],\quad X_{30}[4].
$$
Allow all $Z$ coordinates at grades 24 through 29. The
[checker](hopf24rows.hpp) verifies that the contributing inputs
and the tested outputs each form an antichain and every interval
across is direct or empty. The tests use the same coordinates by
the [joint projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift).

On the first seven tests there is a lower triangular submatrix
with ones on the diagonal. Its columns in order are
$$
 Z_{24}[4,2],\quad Z_{25}[16,2,1,8],\quad Z_{26}[1].
$$
All eight tests vanish on each of the following vectors.
$$
 Z_{24}[7]+Z_{25}[3],\qquad Z_{24}[12],\qquad Z_{25}[5].
$$
They also vanish on every unit at 26 or later other than
$Z_{26}[1]$. The three vectors are independent by their
respective nonpivot bits $Z_{24}[1], Z_{24}[8], Z_{25}[4]$.
Together with the later units they span the kernel of the first
seven tests. These seven vanish on a lift through 29, so the
eighth vanishes as claimed.

Now apply [the last direction at grade 24](../60-incoming32/#the-last-direction-at-grade-24).
There a lift of $W_{19}[17]$ through 22 can have only 0 or 8
as obstruction on $Z_{23}$. The latter case would give a lift
starting at $Z_{24}$ through 29 with bit 4 on $X_{30}$. Hence
the former holds. The fifth image of $W_{19}[17]$ and the third
image of $W_{21}[2]$ exhaust the raw third kernel at $Z_{24}$.

## The raw symbols

For every $z$ as above, take a degree-200 class $x$ on the
three-sphere starting at 21 or later and defined through 26,
and a further degree-200 class $q$ on $A[24,25]$, such that
$$
                    z=e x +J q  \quad\text{through 25}
$$
in the absolute group. The difference through 26 thus has a
representative starting at 26. The following list suffices for
$x$, with the $J$ correction specified below.

| Start of $z$ | Start of $x$ |
|---|---|
| $Z_{23}[8]$ up to 32 | $X_{21}[8]$ |
| $Z_{23}[32]$ | $X_{22}[8]$ |
| $Z_{25}[5]$ up to 32 | $X_{23}[12]$ |

For the first row take the [lift of $X_{21}[8]$ through 25](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
It extends through 26 after corrections starting at 23. Indeed
at $Y_{26}$ the [raw bound](../49-targets/) is three,
exhausted by the [second and third images](../57-moore/survival.md)
from 24 and 23.

The product extends through 27. Its primary symbol at 22 is
zero. Take zero initial auxiliary coordinate at $W_{21}$ on
the cone of $\eta$. The [direct $Sq^2$ test](hopf24.hpp)
from $X_{21}[8]$ to $Z_{23}$ gives 8. No correction at
$X_{22}$ reaches bit 8. On that layer the only nonzero primary
products are $X_{22}[2,8]$ to $Z_{23}[16,32]$ respectively.
The product lifts through 27, so bit 16 is absent by the
[third columns](../60-incoming32/#direct-columns-and-partial-lifts).
Thus we have the first row up to 32.

For the extension through 28 its obstruction on $X_{28}$ can
be taken in the line on 8. Indeed this is the primary product
of the remaining obstruction at $Y_{27}$ by the
[one-step obstruction rule](right.md#filtration-shift-and-the-last-obstruction)
and the [right columns](hopf.py). To clear 8 if needed, use
$Z_{25}[8]=J X_{24}[2]$ from the [preceding calculation](hopf.md).
Choose a lift of $X_{24}[2]$ through 25. Its $J$ image through
26 extends through 27 since $J$ kills the second column
$Y_{26}[16]$. At 28 its obstruction is 8 modulo the second
image 2, which can itself be removed by a correction at 26.
This extra term has zero stabilized Hopf image through 25 by
the [relative correction argument](hopf.md#correcting-the-obstruction-at-28).

To remove the remaining bit 32 the second product uses the [lift through 27](../44-doubling/through28.md#a-lift-through-27)
and the primary column to $Z_{23}[32]$. The last product is
the [relative product through 32](../60-incoming32/#an-eta-product-from-grade-23).
At $Z_{23}$ remove the connecting class with bit 2 from
[the calculation through 22](../60-incoming32/#remaining-possibilities-at-grades-21-through-23).
This leaves only the two products in the first rows.

At $Z_{24}$ remove the two connecting directions proved above.
This leaves $Z_{25}$, where
the only possibilities are 5 and 32 and their sums. The unit 32
is incoming and the last row of the table gives the remaining
direction. All changes by connecting classes are made in the
absolute group with representatives through 28.

## The stable projection

By the [Hopf comparison](hopf.py) the stabilized Hopf map is zero
on $Z_{26}$. Consequently
$$
          \sigma c=e u\quad\text{through 25},\qquad u=\sigma Hx.
$$
Here $u$ has a representative starting at 21, since the primary
comparison vanishes on $X_{21}[8]$. To track cutoffs, the sum
$x$ is defined through 26. Thus $u$ is defined through 25.
The product with $e$ is ordinary precomposition on these
absolute groups. The corrected left product disappears after
applying $\sigma H$ by the same relative correction argument.

On the sphere cone of $\eta$, the primary right product from
$S(195,21)$ lands in the line $S(196,22)[2]$. Cancel this by the
second column of $S(197,20)[1]$. The product has zero obstruction
on $S(196,23)[4]$ and $S(196,25)[2]$ in the following precise
sense. Take the bottom lift defining $u$. Every contributing
input to those tests in stem 195 from 21 onward or stem 197
from 20 onward is absent in the [signed calculation](moore.md).
No stem-196 cell from 22 up to the respective target precedes
either test. Consequently, while removing earlier symbols by
changing the auxiliary null in degree 197, both projected
obstructions are zero. The statement also applies to the
difference after subtracting the particular lift at 24 in the
cited calculation. Through 25 that lift too is given by a right
$\eta$ product on a bottom starting at 21 with the indicated
choice of auxiliary null.

More explicitly, the product through 25 has a lift through 33
since $\sigma c$ does. After clearing level 22 use
[the stable reductions](v.md#the-next-three-possible-sources).
The only possible leading unit at 23 after incoming subtractions
would be 4, excluded by the first zero test. Remove the second
images at 24 and then subtract the [lift through 34](moore.md)
if bit 4 is present at 24. Thus the remaining class starts
at 25. Its only possible leading unit after incoming
subtractions would be 2, excluded by the second zero test.
These changes through 25 use only auxiliary coordinates at 20 or
later and the specified bottom changes. Hence the absolute class
through 25 extends through 34.

If the obstruction of $c$ were $H v$, subtract such an extension
from the stabilization through 33 and lift the difference off 25.
This gives a stable source starting at 26 with obstruction
$S(195,34)[3]$, contrary to [the terminal test](v.md).

## Replay

Run the following at the repository root.

    python3 -B math/75-h/hopf24.py
    python3 -B math/75-h/hopf.py
    python3 -B math/75-h/factor.py
    python3 -B math/75-h/moore.py

The first test uses the ordinary data of §44, replacing unit 16 by
mask 18 at $X_{21}$ and unit 4 by mask 12 at $X_{23}$. It reads
the stable right product in the unmodified Lin resolution. The
test of eight ordinary rows is included in the third command.
The final command checks the common stable cone projection in the
same window used to lift the surviving unit at 24.

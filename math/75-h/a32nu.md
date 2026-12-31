# Removing the sixteenth unit at 20

Use the [stable signed tower](../41-incoming37/stable.md), with
$L[i,j]$ denoting the interval of layers $i$ through $j$ inclusive.
Let $S(n,s)$ be the Lin second page and put $T_s=S(195,s)$,
$U_s=S(196,s)$. We have
$$
   \boxed{\text{There is a lift of } T_{20}[16]\text{ through }28
          \text{ with }\eta\text{ product zero on }L[19,28].}
$$
The initial representative of the product construction below
vanishes at 19. The assertion about the null uses this layer.

## The partial multiple

In stem 192 take the three inputs
$$
           S(192,19)[1],\quad S(192,21)[1],\quad S(192,21)[2].
$$
Prescribe coefficients $1,1,\lambda$ in their joint upward
closure. Through 27 in stem 191, the first two scalar columns
coincide off the units 1, 4 and 8 at 27, and the third column
is exactly unit 1 at 27. Choose $\lambda$ to cancel the bit 1.
The inputs and reached obstruction outputs are separate antichains,
no output precedes an input and all cross intervals are direct
or empty. Thus the [joint projection](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
produces $b$ on $L[19,26]$ whose obstruction at 27 is in the span of units 4 and 8 in $S(191,27)$.

Write $C=S^{195}\cup_\eta e^{197}$. Since $\nu\eta=0$ stably,
extend $\nu$ over $C$ to a map $\bar\nu:C\to S^{192}$.
The obstruction to lifting $(b|_{25})\bar\nu$ through 28 is
$$
        (\partial_{[27,28]} b)\circ(\Sigma^{-1}\bar\nu)
$$
included into $[26,28]$, up to sign, by naturality.
First try to extend the prescribed connecting
class over the cofiber of $\Sigma^{-1}\bar\nu$, with cells
$191,195,197$. Choose zero auxiliary inputs on the added cells
at 27. At 28 the obstruction for the cell of degree 195 is given
by the primary $Sq^4$ column on the symbol at 27, since the
two-cell restriction attaches by $\nu$. This column from both units is zero. For the cell
of degree 197 no primary operation at all occurs from either
input to $U_{28}$ except possibly on unit 8. These are all the
tests by the one-layer primary calculation. Hence the composite
on $[27,28]$ factors through the top sphere $S^{196}$ and lands
in the terminal image of $U_{28}[8]$. This image is zero after
including layer 26 by the second column on $S(197,26)[2]$.
It follows that $(b|_{25})\bar\nu$ extends through 28. On the bottom sphere
it has symbol zero at 19 and $T_{20}[16]$ at 20, the primary
$Sq^4$ column on $S(192,19)[1]$ with zero auxiliary input at 19.
Use the null at 19 from this cone calculation when lifting the
bottom class off layer 19. The extension over $C$ proves the
assertion about its product.


## Consequence for the stable test at 32

Let $t$ be any lift in stem 195 starting at 17 or later through 28.
Its absolute $\eta$ product through 28 agrees with one on a class
starting at 20 whose initial symbol is **zero or unit 1**.

Indeed first remove grades 17, 18, 19 by
[the earlier reduction](a29low.md#stable-lifts-starting-at-17).
The second column tested on $S(194,22)[4]$ excludes bit 2 at 20.
The input $U_{16}[1]$ lifts through 19 with obstruction having
bit 8 one at 20. Subtract the resulting connecting lift if necessary.
Unit 32 is a second image from $U_{18}[4]$ and mask 36 a third image
from $U_{17}[1]$. Remove the resulting bits 4 and 32, then use
the partial multiple just proved to remove bit 16. The last change
preserves the absolute product, with no assertion about preserving
$t$ or its Moore lifts.

If the remaining symbol at 20 is zero, the
[reduction from 21](a32early.md#reducing-to-the-product-from-24)
shows the product vanishes unless bit 1 at 21 or the specified
bit 1 at 23 occurs. This applies in particular to the
[stable detection of the second test](xi.md#stable-detection-of-the-second-test).
There is no assumption that every remaining possibility occurs.

## Replay

Run the [signed check](a32nu.hpp) from the repository root.

    python3 -B math/75-h/a32nu.py

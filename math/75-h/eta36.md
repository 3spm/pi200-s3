# Relative eta products through 37

Use the ordinary signed and comparison hypotheses of
[§73](../73-doubles/), with the inclusive relative intervals and
positive-gap image groups of [§66](../66-hidden19/#retaining-three-layers).
Write $V_s,T_s,Y_s,X_s$ for the ordinary layers in degrees
$197,198,199,200$, respectively. There are relative lifts
$$
                 Y_{32}[6]\text{ through }36,\qquad
                 Y_{31}[3]\text{ through }35.                 \tag{1}
$$
There is also a lift $y$ of $Y_{29}[4]$ through 35 with
$[1]y_{31}=1$ for which **both** $ey$ and $Jy$ through 35
admit lifts through 37. More precisely, for the same input in
$Q(28;29,34;35)$ both shifted products in $Q(29;30,35;36)$
lie in the image of $Q(29;30,35;37)$. None of these assertions
requires an absolute survivor at the input or output.

## Two small spaces of obstructions

A raw cycle at $Y_{37}$ lies in $\langle4,16,128\rangle$.
Indeed the [raw bound of three](../49-targets/#grades-20-through-37)
is attained by the second images $20,4,144$ from
[$X_{35}$](../74-theory/cuts.md#two-kinds-of-temporary-doubles).
In particular bits $8,32,64$ vanish.

The primary right eta product of $T_{35}$ is zero. In increasing
unit order the secondary $Sq^2$ columns to $Y_{37}$ are
$$
                          4,24,16,32,64,4 .
$$
These are direct or empty intervals by the [signed check](eta36.hpp).
Use the [three-layer composition argument](../52-high/#a-boundary-at-32-forces-one-at-34)
on a raw cycle. On the intermediate layer the top primary
obstruction is zero and there is no first scalar, so there is no
carry. The only correction comes from the primary column out of
$T_{36}$, which reads bit 128 into bit 128. Thus the product,
represented starting at 37, has bits $8,32,64$ equal respectively
to bits $2,8,16$ at $T_{35}$. It is itself raw, by lifting off the
initial layers of the right product. Consequently
$$
            Z_\infty(T_{35})\subseteq\langle1,4,32\rangle.   \tag{2}
$$

At $T_{36}$ the second rows on bits $1,8,64$ in $V_{38}$
are the masks $4,108,196$. Thus on a raw cycle, bit 4 is zero,
bits 64 and 128 agree, and bit 32 is the sum of bits 8 and 64.
The primary left product $J$ to $Y_{37}$ on units
$1,2,8,16,32,64,128$ has respective columns
$0,0,\epsilon,4,32,0,128$, where $\epsilon\in\langle4,16\rangle$,
by [the primary check](eta36.py). It takes raw cycles to raw
cycles by the shifted map of towers. This uses the initial
page-two symbol before any incoming second images. The forbidden
bit 32 of the output therefore gives
$$
        Z_\infty(T_{36})\subseteq\langle1,2,16,200\rangle,
        \qquad [8]=[64]=[128]\text{ on this space}.            \tag{3}
$$
In particular (2) and (3) apply to connecting obstructions,
since a connecting lift extends over the whole tail.

## The lifts in (1)

For $Y_{32}[6]$ use the two indicated units, with optional
corrections $Y_{33}[4],Y_{33}[16]$. All input cells form an
antichain. In their upward closure the reached $T$ outputs
through 35, together with bits 1 and 2 at 36 if reached, form
an antichain with direct or empty intervals from the inputs.
Thus the [direct lift argument](../60-incoming32/#direct-columns-and-partial-lifts)
applies with the same choices throughout. The two initial columns
are zero through 33 and both give 8 at 34. At 35 both miss
bit 32 and the two corrections give exactly 1 and 4. By (2)
these suffice to make the entire obstruction zero. At 36 all
four inputs miss bits 1 and 2. The
[through-36 test](../73-doubles/#coordinates-through-36)
makes bit 8 zero for any such partial lift. By (3) only bit 16
can remain. This is the second column on $Y_{34}[2]$, so a
correction gives the desired lift.

For $Y_{31}[3]$ use the two initial units and the optional
corrections $Y_{32}[8],Y_{33}[4],Y_{33}[16]$. The same direct
interval conditions hold for the outputs through 35. The initial
units miss every output through 33. Both read one on bit 2 at
34 and apart from that can reach only bit 8 there. The first
correction has precisely this column 8. All three miss bit 32
at 35. Now use (2) and the last two corrections as above.

For use with products, the latter window also checks zero primary
right product on both initial units at 31 and secondary $Sq^2$
column $X_{33}[32]$ on each. The unit $Y_{33}[32]$ has zero
second differential, zero primary right product and secondary
$Sq^2$ column $X_{35}[32]$. These are direct columns before
any corrections on the intermediate layer.

## Simultaneous products from 29

Take $R a_4$ in $Q(28;29,34;35)$, with $a_4$ the
[partial class](../74-theory/cuts.md#two-kinds-of-temporary-doubles)
starting on $X_{29}[4]$ through 35. Its symbol at 29 is
$4+\epsilon8$ by the [primary comparison](../60-targets15/upper.py).
Subtract the boundary from $X_{27}[16]$ if needed, as in
[the relative test at 29](adjhopf.md#the-relative-obstruction-at-29).
Use a representative on $[29,35]$. The coordinate $[1]y_{31}$
is additive here and unaffected by connecting changes from 28
by the [predecessor check](../73-doubles/#coordinates-through-36).
Add the second lift of (1) if needed to make it one.
The obstruction at 36 now has bit 8 zero by that same test.
As in (3), after a correction from $Y_{34}[2]$ the residual
obstruction is in $\langle1,2\rangle$.

On these two units both primary products $J,e$ vanish. To see
why this gives the asserted endpoints, use the connecting test
$$
   Q(c;a,b;b+1)\longrightarrow Q(b+1;b+2,b+2;b+3).
$$
Take a representative through $b+1$ and read the obstruction at
$b+2$ on page two. A change at $b+1$ gives a first boundary,
and a connecting class from $[c,a-1]$ extends through all higher
layers. Conversely a first boundary is removed by changing
the layer $b+1$. Thus the kernel consists precisely of the image
from $Q(c;a,b;b+2)$. The test is natural for shifted tower maps
and page-two comparisons. In particular it commutes with $J$
on passing through the accelerated tower. For $e$ one can also
take the connecting obstruction on the two layers $[36,37]$
directly. Its product there is the primary right column on
the lower symbol. Vanishing allows a lift through 37, and the
chosen null on the initial layer can be kept. This proves the
claim about both products.

## Replay

    python3 -B math/75-h/eta36.py

The left test uses the comparison of [§73](../73-doubles/left.cc)
through grade 36 with the same operation limit 12. The signed
tests use the unmodified primary input of [§41](../41-incoming37/)
on grades 29 through 41, then the [§73 input](../73-doubles/end.py)
restricted to stems 182 through 211 and grades 28 through 36.
Only the latter test uses chart rows. No undetermined signed
coefficient is transferred between the two windows.

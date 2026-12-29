# The extra rank at 29 requires a source at 13 or 14

Under the hypotheses of [the relative obstruction](adjhopf.md#the-relative-obstruction-at-29)
and [the mixed scalar test](mixed_scalar.md), a degree-200 class
$x$ through 28 with obstruction $Y_{29}[4]$ **cannot start at 15
or later**. Thus if $A_{29}=1$, after the
[early removals](../74-outgoing/) and the subtraction of the
[actual involution at 12](../57-moore/first.md#counting-the-loss)
one must use layer 13 or 14. The known direction $8$ at the target
can be removed by $X_{27}[16]$, which does not change the early
layers.

Write $B$ for the [Moore comparison](../74-theory/b14.md) and
$p$ for the pinch. Use $F=pB=\sigma H_2$, with
$D_s=M(196,s)$, $T_s=S(195,s)$ and $U_s=S(196,s)$.
The pinch uses the [coherent lift](../74-theory/a29.md#a-coherent-moore-lift).
Signs do not matter on the initial symbols.

## Sufficient condition on the Moore image

Suppose that $Bx$ through 25 has an absolute representative
from 15 with a lift through 26, and that the pinch of the
initial $D_{15}$ symbol is zero. We claim this is impossible.

In the notation of [the image comparison](../66-hidden19/#retaining-three-layers)
take the representative in $Q(14;15,25;26)$ and pinch.
The sphere result has a representative $t$ from 16 lifting
through 26. Its double is zero on $[15,25]$. Indeed on the
smashed tower $2p=0$ on that very interval. To retain the
lower endpoint under the comparison, double from
$Q(14;15,24;25)$ into $Q(15;16,25;26)$ by the
[one-step shift](v.md). Thus the image of the double through
$[15,25]$ vanishes also in the minimal model. Changes coming
from the single layer 14 double to zero.

Now the [relative two-torsion test](a29low.md#the-relative-condition-at-16)
leaves just $T_{16}[64]$ modulo incoming changes. The
[Moore boundary](a29boundary.md) removes this unit. These
changes are made after using the relative doubling condition.
The [removals at 17 through 19](a29low.md#stable-lifts-starting-at-17)
give an absolute representative through 25 from 20.
But the connecting class of $\eta t$ through 25 on $[26,34]$
is $S(195,34)[3]$, zero through 33 and nonzero at 34, by the
[relative obstruction](adjhopf.md#the-relative-obstruction-at-29)
and its [source argument](a29low.md#applying-the-comparison).
Indeed take $y=\partial x$ on $[29,37]$ in
$Q(28;29,36;37)$. Applying $F$ gives the connecting class of
$Fx$ through 27 in $Q(27;28,35;36)$. On including down to 26
and restricting to 34 this is the connecting class of the
absolute restriction through 25, hence of $t$ through 25.
Precomposing by $\eta$ gives $F(ey)$ there by naturality,
as in equation (2) of the relative obstruction.

Now take the composite of the representative of $t$ on
$[20,25]$ with the pinch $S^{194}\cup_2 e^{195}\to S^{195}$.
Its bottom is zero, and composing with the coextension of
$\eta$ gives $\eta t$. Since its absolute restriction extends
through 33, the [stable product test from 20](eta20.md)
extends it through 34, a contradiction.

## Applying the condition at 15

Take $x$ starting at 15 and use $Q(14;15,27;28)$.
Its initial symbol belongs to the [third kernel](../58-grade15/)
$\langle65,2,4,8,16,32,256\rangle$. In particular bit 128 is
zero. The [primary Moore comparison](../74-theory/b14.py)
is zero on this entire space. Thus $Bx$ in $Q(13;14,26;27)$
can be represented from 15. In the minimal tower, removing
a first boundary at 14 preserves a lift through 27.

It is essential to control the initial pinch of this representative
before making any other absolute changes. The
[mixed comparison at 15](mixed_low.md) makes $Fx$ zero through
$[13,15]$. Hence the pinch symbol at 15 lies in the incoming
image from layers 13 and 14. The first differential is zero and
the [second columns](a29source.hpp) on $U_{13}$ are
$467,466,0,0$. The pinch symbol is also killed by $h_0$, since
it is the primary image of a Moore symbol. The $h_0$ columns
on $T_{15}$ are $4,64,0,0,16,8,32,0,128$, so on the two
incoming generators the images are 244 and 240. These are
independent. The pinch symbol is therefore zero, giving the
sufficient condition above.

## Replay

    python3 -B math/75-h/mixed_low.py
    python3 -B math/75-h/a29boundary.py
    python3 -B math/75-h/a29source.py

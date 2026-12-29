# A Moore boundary removes the stable unit 64 at 16

Use the signed stable hypotheses and the notation of
[the source bound at 29](a29low.md). Put
$T_s=S(195,s)$, $U_s=S(196,s)$ and $D_s=M(196,s)$, where
$M$ is the stable mod-two Moore target. Then
$$
                  T_{16}[64]\quad\text{is incoming}.
$$
Here incoming means that a connecting class on the whole tail
has precisely this initial symbol.

## A lift on the Moore target

In the unmodified basis and window of
[the parity calculation](../74-global/parity.md), take
$a=M(197,12)[4]$. The [signed check](a29boundary.hpp) tests
every output in stem 196 through grade 16. The reached outputs
are incomparable and all intervals to them are direct or empty.
All entries through 15 are zero. The entries at 16 on masks
$8,16,32,64,128,256$ in that order are
$$
                         0,1,0,0,1,0.
$$
Thus by [lifting in the upward closure](../60-incoming32/#direct-columns-and-partial-lifts)
there is a lift through 15 with connecting symbol
$D_{16}[144+u]$, where $u$ lies in the lower copy on $1,2,4$.
No choice of the three lower coefficients is needed.

## Pinching the connecting class

Use the [two-cell convention](../74-global/alpha.md).
The retained upper coordinates of $D_{16}$ have sphere labels
$2,4,8,16,64,128$ respectively by the [tag check](a29boundary.py).
The pinch lands in the kernel of $h_0$ on $T_{16}$.
The [primary columns](a29low.hpp) are
$2,0,0,0,16,16,0,0$. Hence the omitted bit 1 is zero and
bit 32 equals bit 16. In particular the pinch of this
connecting symbol is exactly $T_{16}[4+64]$.

For precision first take the connecting class into a tail
starting at 16, retaining at least one layer beyond each cut
used. The pinch commutes with connecting maps on the smashed
tower and with its [image comparison](../66-hidden19/#retaining-three-layers).
Its absolute image vanishes, and its initial symbol is the
specified primary pinch because the denominator at that cut
comes just from layer 15. There is no first differential on the
minimal sphere tower. Equivalently, on the absolute tower lift
the pinched representative through 15 and take its obstruction
at 16. A change in the last lift has zero first differential.

The second columns of $U_{14}[4]$ and $U_{14}[8]$ in the
[source bound](a29low.md#the-relative-condition-at-16) are
244 and 240. Their sum is 4. Adding both connecting classes to
the pinched one proves the assertion. We do not have to decide
on which page the direction first becomes incoming.

## Replay

    python3 -B math/75-h/a29boundary.py
    python3 -B math/75-h/a29low.py

# A source bound for the relative obstruction at 29

Use the notation of [the relative obstruction](adjhopf.md#the-relative-obstruction-at-29)
and the signed hypotheses of [the stable test](v.md). Suppose that $x$ is
a degree-200 lift through 28 with connecting symbol $Y_{29}[4]$.
Then **$x$ cannot start at 17 or later**. If it starts at 16, the
stabilized Hopf image $t=\sigma H_2x$ must have symbol
$$
                   S(195,16)[64]
$$
after the connecting changes described below. The bound concerns the
start of the partial class, without assuming a permanent representative.

## Stable lifts starting at 17

Write $T_s=S(195,s)$, $D_s=S(194,s)$ and $U_s=S(196,s)$ in this
section, in the original sphere basis. Every class in stem 195 on
the stable tower from 17 through 25 agrees **absolutely** with one
starting at 20. In fact it suffices to lift through 22 to move the
starting point. All the changes are connecting classes, defined over
the whole tail.

Here are the [signed tests](a29low.hpp). At each indicated start
the target has exactly one predecessor in the input stem, with
scalar entry one.

| Start | Test | Excluded bit |
|---:|---|---:|
| 17 | $D_{20}[1]$ | 1 |
| 17 | $D_{19}[2]$ | 2 |
| 18 | $D_{20}[8]$ | 1 |
| 18 | $D_{22}[2]$ | 2 |
| 19 | $D_{21}[4]$ | 1 |

The units $U_{14}[2,16,32]$ have no earlier scalar outputs and give
respectively $8,4,16$ at $T_{17}$. This removes 17. For the next
two layers the scalar entries from the indicated inputs through
19 in stem 195 are zero except as follows.

| Input | $T_{18}[4]$ | $T_{18}[8]$ | $T_{19}[2]$ | $T_{19}[4]$ |
|---|---:|---:|---:|---:|
| $U_{15}[4]$ | $p$ | $p$ | $1+p$ | $p$ |
| $U_{15}[16]$ | 0 | 1 | 0 | 1 |
| $U_{15}[32]$ | 1 | 1 | 1 | 0 |
| $U_{16}[2]$ | 0 | 1 | 0 | 0 |

The inputs and reached outputs are separate antichains and every
interval across is direct or empty. Thus one may use the columns
simultaneously by [the projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
In particular the last two inputs remove both remaining bits at 18.
For 19 one can take the second input plus the fourth to obtain unit
4. The first plus $p$ times the third gives 2 up to 4. Both sums
cancel at 18. The exclusions and removals exhaust all three layers.

## The relative condition at 16

Suppose $t$ starts at 16 and $2t$ vanishes on including layer 15.
The direct tests $D_{18}[1]$ and $D_{18}[8]$ exclude bits 1 and 2.
The test $D_{18}[16]$ then excludes bit 8. The second image from
$U_{15}$ into $T_{17}$ is zero, so the primary double in $T_{17}$
must vanish. On the remaining inputs it reads the sum of bits
16 and 32 in the coordinate 16. Hence the initial symbol lies in
$$
                 \langle4,48,64,128\rangle .
$$
The second columns of $U_{14}[4]$ and $U_{14}[8]$ give 244 and 240.
The direct column $U_{12}[64]$ gives 128 with zero earlier scalar
entries through 15. Modulo these three incoming directions the
remaining symbol is zero or 64. These are now absolute changes,
after use of the relative condition. A zero symbol permits all
the removals from 17 on.

## Applying the comparison

Use [the image groups](../66-hidden19/#retaining-three-layers).
For a start $s$ of $x$ retain $Q(s-1;s,27;28)$ and apply $\sigma H_2$,
which shifts the four cutoffs down one. At $s=17$ the initial
primary column is zero on the entire layer. Thus the image has a
representative from 17 through 25. The same conclusion for any
later start follows by including 17 before applying the map.

For $s=16$ the primary column is again zero. To keep the relative
condition, first take the representative from 16 on the accelerated
side and apply $\sigma H_2$ there. Its image from 15 is killed by
two on that interval by [the sign argument](../74-outgoing/finite-hopf.md).
Its symbol at 15 is a first boundary. Subtract a connecting class
from the single elementary layer 14 to clear it. This class itself
is killed by two, so the adjusted image is still killed by two
from 15. Transfer using $Q(15;16,25;26)$ to obtain exactly the
relative condition used above.

Thus, unless the stated bit at 16 remains, $t$ through 25 can be
represented absolutely from 20. By [stabilization of the finite
operation](adjhopf.md), the stable connecting class of $\eta t$
on $[26,34]$ is $S(195,34)[3]$, zero through 33 and nonzero at 34.
But the [stable product test from 20](eta20.md) then extends
$\eta t$ through 34. This contradiction proves the bound.

## Replay

The stable window has stems 170 through 198 and grades 8 through 24.
The primary Hopf computation uses the same comparison as the
[source test at 23](v23.py).

    python3 -B math/75-h/a29low.py

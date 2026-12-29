# Two ranks of the Hopf operation through 21

Keep the hypotheses and definitions of [the seven pinches](joint.md).
In particular $G_s$ retains the layers strictly below $s$ and $L_s$
is the actual image. Let $V_s$ for $s=28,32$ be the image in degree
199 through 21 of the following map, and $V_\infty$ the image on
actual classes.
$$
 G_s\longrightarrow I_{s-2}(200)\xrightarrow R I_{s-2}(199)
        \longrightarrow I_{21}(199).
$$
Here $I_i$ is the one-step image through layer $i$. These images
are elementary since $R$ kills doubles. We obtain
$$
 \boxed{\begin{aligned}
 2F^{20}G_{32}&=0,\\
 \dim V_{32}/V_\infty&=A_{32},\\
 A_{28}+\Delta_1\le\dim V_{28}/V_{32}
          &\le A_{28}+A_{29}+A_{30}-z_{23}.
 \end{aligned}}                                                   \tag{1}
$$
Thus the extra rank $A_{32}=1$ requires a half starting at most at
19, and $g=25$ at [rank one](../74-global/rank-one.md) requires $\dim V_{28}/V_\infty\ge2$.

## Vanishing

Suppose $x\in G_{32}$ maps to zero in $V_{32}$. Take the $R$ image
through 30 and a lift through 31. This lift starts at least at 22.
All its symbols through 27 can be removed. Indeed the raw cycle
bounds of [§49](../49-targets/ranks.hpp) use only the following layers.

| Initial layer | 22 | 23 | 24 | 25 | 26 | 27 |
|---|---:|---:|---:|---:|---:|---:|
| Bound | 1 | 1 | 3 | 3 | 3 | 4 |
| Last layer needed | 29 | 23 | 27 | 28 | 30 | 31 |

The [incoming ranks](../57-moore/survival.md) saturate these bounds,
so a connecting representative removes each initial symbol in turn.
At 28 remove the units $1,8,16$ by the [known images](../60-targets15/).
The right product $e$ vanishes absolutely through 31 by the
[two-column cancellation](../73-doubles/#the-test-for-every-lift-from-28).
That calculation permits arbitrary corrections on the bottom from
29 through 31. Its two columns for the remaining units $2,4$ at 28
agree, so it works on their sum as well, without the longer exclusion
of that sum on actual classes. This computes the product of the
original one-step image through 30. By the [finite identity](correction.md)
and [invariance of doubles](../74-theory/finite.md#what-passes-through-the-ordinary-comparisons)
it is $2x$ in $G_{32}$.

Both projections defining $V_{28}$ and $V_{32}$ vanish on $F^{20}$.
Indeed through 27 [saturation](../57-moore/survival.md) removes
layer 20 and leaves at most $X_{21}[18]$ by
[the Moore test](../55-joint21/power.md) and
[failure of 8](../42-two-obstructions/). Its primary $R$ image
is $Y_{21}[20]$, an incoming boundary. This proves the first assertion
of (1).

By the [common comparison](shared.md),
$E_{32}[2]$ is the image of $F^{28}G_{32}$ in $E_{32}=G_{32}/L_{32}$.
Consequently $E_{32}\to V_{32}/V_\infty$ kills $E_{32}[2]$.
Conversely any element of the kernel has a representative
with zero image in $V_{32}$ after subtracting an actual image.
This representative has zero double by the first argument. Thus
the quotient has rank $\dim 2E_{32}=A_{32}$, proving the second
assertion of (1). Also
$$
             B_{32}\cap L_{32}=2L_{32},\qquad\Delta_2=0.
$$
Indeed if $2x\in L_{32}$, then $x$ agrees modulo $L_{32}$ with
a class starting at 28, which doubles to zero.

## Earlier projection

On $V_{28}$ the right product through 22 computes $2x$ through 22.
It separates representatives of a basis of
$$
       (B_{28}\cap L_{28})/\operatorname{im}(B_{32}\to G_{28})
$$
even modulo $V_{32}$. To see this choose halves in $G_{28}$ for
those representatives. If a sum of their $R$ images comes from
$G_{32}$, subtract that class from the sum of the halves. The
double still belongs to $B_{28}\cap L_{28}$ and vanishes through
22. By the [endpoint proof](joint.md#finite-doubles-through-27)
the only later symbol possible for a nonzero double in $G_{28}$
is at 27. The terminal space intersects $L_{28}$ trivially, so
the double is zero.

There is one more independent direction if $A_{28}=1$. Choose
$x$ with nonzero connecting test $[6]$ at $Y_{28}$. The halves
just used have zero test by the [relative calculation](relative.md#reading-the-two-ranks)
since their doubles are actual images. Any class from $G_{32}$
has zero obstruction there as well. The two tests at $T_{28}$ in
[the primary comparison](../60-targets15/#why-grade-18-lifts-one-step-farther)
read bits 2 and 4 of the connecting symbol. They vanish whenever
the $R$ image is zero through 21. Indeed take a lift of that image
through 27, which then starts at least at 22, and apply the two
tests of §60 to its obstruction. Naturality identifies it with
the primary $R$ image on the connecting symbol by the
[one-step endpoint comparison](../74-theory/power.md#an-incoming-space-in-degree-198).
Thus the extra direction survives modulo all those already counted.

For the upper bound both projections factor through restriction
through 19 by the $F^{20}$ vanishing. The loss in that restriction
image from $G_{28}$ to $G_{32}$ counts only the incoming dimensions
at $Y_{28},\ldots,Y_{31}$ from sources at most 19, by
[the restriction count](relative.md#orders-and-consequences).
The [fixed images](../60-targets15/#reading-the-signed-rows) and
the [sixth image from 22](../44-doubling/through28.md) have later
sources. The remaining ranks are at most $A_{28},A_{29},A_{30},0$.
When $z_{23}=1$ one of these dimensions at 30 is from 23 by
[§70](../70-grade21/). This proves (1).

Finally $\Delta_0\le S_{21}$. When $d=0$ the half
[through 27](../57-moore/survival.md) on $X_{15}[69]$ already
provides the dimension at 18 in the image of $B_{28}$ through 23.
An actual double at 21 always contributes independently. Thus the
only possible deficit is at an unused surviving 21.

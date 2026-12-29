# Doubling in two cokernels of the ordinary tower

Take the [ordinary tower](flags.md) and the signed and convergence
hypotheses of [§52](../52-middle/) and [§73](../73-doubles/).
Use $G_u=\pi_{200}T_{<u}$, where $T_{<u}$ retains the layers
strictly below $u$. Define
$$
 D_{s,t}=\operatorname{coker}(G_{t+1}\to G_s),\qquad
 D=D_{28,31}\oplus D_{32,34}.
$$
Use $A_j$ for the additional incoming rank at $Y_j$ from the
[global count](../74-global/) and $\ell$ for log-order at two.
The two cokernels have exponent dividing four. Their exact invariants are
$$
\boxed{\begin{array}{c|cc}
 & \ell & \dim 2(-) \\
 D_{28,31} & 6+A_{28}+A_{29}+A_{30} & 2+A_{28} \\
 D_{32,34} & 5+A_{32}             & A_{32}.
\end{array}}                                                     \tag{1}
$$
In particular the additional ranks at 28 and 32 cost an independent
relative double each. These are **relative** groups. Their doubles
need not survive in $G=\pi_{200}(S^3)_{(2)}$.

## Relative obstructions

Write $P[s,t]$ for the fibre of $T_{<t+1}\to T_{<s}$.
The connecting map identifies $D_{s,t}$ with a subgroup of
$\pi_{199}P[s,t]$. Each connecting representative $y$ lifts over
the whole tail by taking the connecting map into the full fibre.
The double is detected by the obstruction to extending $y$ over
$S^{199}\cup_2 e^{200}$. A chosen extension through an earlier
stage is a null of $2y$ there. Its next obstruction is the layer
representative of $2y$ determined by that null, as in
[the Moore argument](flags.md). In particular whenever a lift
through the penultimate layer exists, the resulting last symbol
is a raw final cycle. To see this, extend the bottom over the tail.
The chosen null identifies its double with a class in the remaining
fibre, before any quotient by incoming images.

For $s=28$, in the original ordinary basis put
$$
 \alpha=[6]y_{28},\quad \beta=[8]y_{28},\quad
 \gamma=[16]y_{28},\quad \rho=[2]y_{29},\quad u=[4]x_{28}.
$$
Brackets on a test mean binary dot product. Here $x$ denotes
a top-cell correction. The coordinate $\rho$ is read on the common
input projection below. In particular $\alpha$ is the sum of two
bits, independent of any choice of basis on the raw cycles.

The [signed check](relative.hpp) gives every obstruction through
30 and the indicated tests on the next obstruction. The two
intervals are calculated separately.

| Interval | Output | Value |
|---|---|---|
| $[28,31]$ | $Y_{29}$ | $\beta\cdot8$ |
| | $Y_{30}$ | $(\alpha+u)\cdot16$ |
| | $[16]Y_{31}$ | $\alpha+z(\alpha+u)$ |
| | $[32]Y_{31}$ | $\gamma+\rho$ |
| | $[64]Y_{31}$ | $\rho+u$ |
| $[32,34]$ | $Y_{33}$ | $0$ |
| | $[32]Y_{34}$ | $[2]y_{32}$ |

The coefficient $z$ is the scalar on $X_{28}[4]\to Y_{31}[16]$.
The two bottom entries on units 2 and 4 of $Y_{28}$ are both
$1+z$. No specialization of $z$ is needed.

For the [common projection](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
take every input of stem 199 or 200 from the first layer through
the penultimate one. Keep all outputs of stem 199 through the
penultimate layer and the tested outputs at the end.
In each interval the contributing inputs are incomparable, as
are the reached outputs, and every interval between them is direct
or empty. Here contributing and reached include every nonempty
interval even if the entry vanishes. Hence restriction to the
intersection of the input upward closure and output downward
closure reads a common set of input coordinates. The only relevant
operations are $Sq^1$ from the bottom and scalars from the top.
This includes top corrections at $X_{30}$ and $X_{33}$ respectively.
For existence of a partial extension use the same projection with
the bottom fixed, as in [§73](../73-doubles/#the-test-for-every-lift-from-28).
One can prescribe the top at the first layer. On later layers the
only obstructions to extending the null are on stem 199.

## Reading the two ranks

If $\beta=1$, the double already has nonzero projection through 29.
Otherwise choose $u=\alpha$ to annul every obstruction through 30.
By [the raw bound at 31](../74-outgoing/#counting-the-dimensions)
and [the three incoming directions](../60-targets15/#reading-the-signed-rows)
the resulting symbol at 31 lies in $\langle 8,32,80\rangle$.
Its bits 16 and 64 agree. The table therefore forces $\rho=0$,
so the symbol is
$$
                 \gamma\cdot32+\alpha\cdot80\pmod{\langle8\rangle}.
$$
Here 8 can be removed by $X_{29}[1]$ inside the interval. Conversely
any extension through 31 must pass the displayed tests, including
the equality $u=\alpha$. This proves that
$$
             2y=0\text{ in }D_{28,31}\quad\Longleftrightarrow\quad
             (\beta,\gamma,\alpha)=0 .
$$
The three tests are additive on the first layer. The incoming space
there contains $1,8,16$ and excludes the vector 6 by
[§49](../49-targets/#grades-20-through-37). Thus their joint rank
is $2+A_{28}$. They vanish on every double since the first layer
is elementary. In particular the entire cokernel has exponent at
most four.

For the second interval the [raw space at 34](../52-high/#targets-through-grade-36)
has the four second images $1,4,72,64$ and one further image
with bit 32 set. The four second images are removable inside the
interval using $X_{32}$. Hence $2y=0$ in $D_{32,34}$ exactly when
$[2]y_{32}=0$. The test has rank $A_{32}$ by the
[second kernel and incoming plane](../60-targets15/#the-possible-targets-from-23).
Again its vanishing on doubles gives exponent at most four.

## Orders and consequences

Filter $D_{s,t}$ by the images of $G_v$ in $G_s$ for $s\le v\le t+1$.
The factor at $v$ measures the incoming space at $Y_v$ modulo
the images from sources in $[s,v)$. Indeed changing a lift while
fixing its projection to $G_s$ amounts to adding a class in
$\pi_{200}P[s,v-1]$. The full incoming counts are the
[adjacent counts](../74-outgoing/#counting-the-dimensions) with
[the compulsory images](../60-targets15/#reading-the-signed-rows).
The dimensions to subtract are as follows.

| Interval | Layers | Full incoming ranks | From within the interval |
|---|---|---|---|
| $[28,31]$ | $28,29,30,31$ | $3+A_{28},1+A_{29},1+A_{30},3$ | $0,0,1,1$ |
| $[32,34]$ | $32,33,34$ | $2+A_{32},2,5$ | $0,0,4$ |

In the first interval the internal images at 30 and 31 are
respectively 16 and 8. The tests above with zero bottom exclude
any further image at 31, since $u=0$ then. In the second interval
there are only the four second images at 34. This proves (1).

With $S,r,g=a+b$ from [the global projection](../74-global/), we obtain
$$
 \ell D=11+\sum_{j=28,29,30,32} A_j,\qquad
 g=41+S-r-\ell D,\qquad
 \dim 2D=2+A_{28}+A_{32}.
$$
At [rank one](../74-global/rank-one.md), $g=25$ would require $D\cong(\mathbb Z/4)^4\oplus(\mathbb Z/2)^7$.
A bound $\ell D\le14$ or $\dim 2D\le3$ would give $g\ge26$.
Neither upper bound follows from (1) alone.
For both cokernels at the common upper cutoff 36 see the
[full-tail comparison](shared.md).

Run `python3 -B math/74-rank/relative.py` at the repository root
with assertions enabled. The replay uses the unmodified columns,
ordinary charts, widths and signed equations of [§52](../52-middle/replay.py).

# Detecting the second test by a half through grade 27

Use the hypotheses and notation of [the joint test](xi.md), the
[filtered Hopf lift](wj.md) and [coevaluation](w.md).
Let $T_s=S(195,s)$ and $U_s=S(196,s)$ be stable layers in Lin's
coordinates. Write $P_n=S^n\cup_2 e^{n+1}$.

For a degree-200 class $x$ on the absolute three-sphere tower
through 29 with $2x=0$, choose an extension $m$ on $P_{200}$ there.
There is a stable class $b$ in stem 196 through 27 obtained by a
filtered comparison from $m$. It satisfies
$$
                     2\widetilde b=(\eta\,\sigma H x)|_{28}
$$
for every lift through 28. After modifying $m$ by a pinch, one can
make $b$ lift through 29. With this normalization one has
$$
       \boxed{\xi(x)=[8]\partial_{30}\widetilde b_{29}}              \tag{1}
$$
for **every** lift of $b$ through 29. Thus it suffices to produce
one such $b$ surviving this test to prove $\xi(x)=0$. This statement
does not assert that all halves arise from the comparison.

For $x$ starting at $X_{19}[16]$, $m$ can be taken from 19 by
[the relative extension argument](xi27.md#the-extra-equation).
Before the normalization at 29 the comparison then gives a
representative of $b$ from 18 with symbol supported on $U_{18}[8]$.
One may remove that symbol by a connecting change from 15. The
pinch correcting at 29 may be taken from 19 or later as well.

## The comparison

Apply $\widehat W$ of [the path model](wj.md#a-path-model) to a
Moore input and use coevaluation on the two parameters. As in
[the operation $L$](w.md#dualizing-the-moore-comparison-on-its-parameter),
an input on $P_n$ is represented after adjunction on $P_{n-2}$.
The output on $P_{n-2}\wedge P_1$ now has target $\Omega C$ with
$C$ the accelerated five-sphere tower, one cutoff lower than the
three-sphere input. Precompose by the suspended coevaluation from
$S^n$ and stabilize. Denote this operation by $\mathcal P$.
The stable stem is $n-4$ and the filtration shift is $-1$.
In particular
$$
                         \mathcal P p^*=\sigma H
$$
for the pinch $p$ on the old Moore input. Indeed coevaluation
followed by pinching the old factor restricts to the bottom of
the new factor. This uses no identification of the chosen null
of $2H$ with a cochain null.

Take the image through 28 of the lift $m$ through 29. Apply
$\mathcal P$ to this image to obtain $b$ through 27, with a lift
through 28. The comparison transfers on one-step images and
commutes with shifted doubling, exactly as for $L$. Thus through 28
$$
       2\widetilde b=\mathcal P(2m)=\mathcal P p^*(ex)
                     =\eta\,\sigma H x .
$$
Here $2m=p^*(ex)$ uses $2\,1_{P_{200}}=i\eta p$.
The last product takes the image through 27 of a lift through 28
and composes with $\eta$ with shift one. In particular the
[joint formula](xi.md#stable-detection-of-the-second-test) gives
$$
          2\partial_{[29,33]}\widetilde b=\xi(x)[T_{33}[4]] .
                                                               \tag{2}
$$
All signs in these doubles are immaterial.

## The first obstruction

On the Moore input the two primary matrices of $\mathcal P$ are
$(G,F)$ with $F=\sigma H$ on the top. They satisfy the same
equations as the [primary preimage](c18stable.md#primary-comparison-to-the-stable-sphere),
without requiring the same solution. In detail, write $(F,B)$ for
the matrices on a sphere input with Moore target as in
[the relative Moore calculation](hmoore19.md#primary-moore-comparison).
Let $\partial_1$ contract each coefficient against $\xi_1$.
The two middle cells evaluate to one under coevaluation, so
$G=B+\partial_1 F$, by the two-cell Cartan rule. No operation
from the lower cell to the top cell of the smash occurs in this
evaluation, since the sphere generator pairs in the middle degree.
Equivalently the diagram with Moore source has primary matrix
$\left(\begin{smallmatrix}d&0\\ \partial_1 d&d\end{smallmatrix}\right)$.
As $\partial_1$ is a derivation, the equations on the two comparisons
give
$$
             d'F=Fd,\qquad d'G=Gd+F\partial_1 d .
$$
The [primary check](pdouble.py) uses no seed for this pair,
only rows in degrees at least 130, and operation widths 12 and 11.
Use separately the usual seeded comparison for $F$.

The obstruction of a lift of $b$ through 28 to lifting through
29 is $\mathcal P$ applied to the obstruction of $m$ at 30.
Indeed the obstruction on the next layer modulo first boundaries
is natural on the one-step images by
[the connecting argument](w.md#applying-the-operation-to-an-obstruction).
The bottom at 30 belongs to $\langle 3,16\rangle$ in $Y_{30}$.
The check gives $G=0$ on this plane. In the top $X_{30}$ only
8 and 16 contribute under $F$, with values $T_{29}[8]$ modulo
16 and $T_{29}[16]$ respectively. The obstruction must be a second
cycle since the connecting class lifts over the tail. The second
columns on these two output units are 2 and 0 respectively in
$S(194,31)$. Hence only $T_{29}[16]$ is possible.
If present, remove it by adding to $m$ a pinch on a degree-201
class starting at $Z_{27}[8]$ with obstruction $X_{30}[16]$ from the
[known incoming space](../44-doubling/through28.md#a-fourth-incoming-direction-at-30).
This leaves the bottom and (2) unchanged.
At the lower endpoint the same primary check gives support on
$U_{18}[8]$ from both copies at 19. The change by a
[connecting representative from 15](hmoore19.md#removing-the-top)
kills that symbol and preserves the absolute class.

## Reading the double

Let $t=\partial_{[29,33]}\widetilde b$ with zero symbol at 29.
Its initial symbol at 30 is determined after choosing a lift
through 29. A change on the single layer 29 has zero first
boundary and a change at 28 gives only a second image from
$U_{28}$, zero on bit 8 by the check. This proves independence
of the lift for that bit.

Compute $2t$ by extending $t$ over $P_{195}$ on $[29,32]$.
This is possible by (2). At 33 the top obstruction represents
$2t$ on $[29,33]$ with the given bottom. By the
[signed check](pdouble.hpp), on the two tests $T_{33}[2,4]$
the only nonzero columns are
$$
 \begin{array}{c|cc}
       &2&4\\\hline
 T_{30}[8]\ \text{on the bottom}&0&1\\
 U_{29}[1]\ \text{on the top}&1&1 .
 \end{array}
$$
The list of permitted inputs contains every lower input from 30
and every upper input from 29. The contributing inputs and the
tests are separate antichains, with only direct or empty intervals
across. The sum of the tests kills every top correction, including
all connecting changes from $[29,32]$. It takes value one on the
right-hand generator in (2), proving (1).

## Replay

    python3 -B math/75-h/pdouble.py

# A compatible Moore formula for the stable ninth source

Use the [signed stable hypotheses](../41-incoming37/stable.md) and
the single basis and window of [the lift from 24](moore.md).
Write $R,B,T,X$ for stable layers in stems $193,194,195,196$,
and $L[i,j]$ for the stable interval with both endpoints retained.
For instance $B_{24}[1]=S(194,24)[1]$. All coefficients are binary.
Put $z=T_{34}[3]$.

Let $M=S^{194}\cup_2 e^{195}$ and take a coextension
$f:S^{196}\to M$ of $\eta$. We will construct one Moore map
$m:M\to L[21,29]$ and a lift $F$ of its bottom to $L[21,32]$.
Use the same bottom identification throughout. Define

* $b$ as the bit 4 of the top obstruction at $B_{30}$, using $F$
  to lift the bottom through 30,
* $r$ as the bit 1 of the obstruction of $F$ at $R_{33}$.

Then the obstruction of a lift of $X_{25}[2]$ through 33 is
$$
                      \boxed{(b+r)z.}                         \tag{1}
$$
By the [page-nine result](v.md), this is independent of later
corrections. If $b+r=1$, the source survives to page nine and hits
$z$. If $b+r=0$, the symbol lifts through 34, whether or not it is
itself an earlier incoming image.

## The common initial data

Use the following inputs, with $K$ on the auxiliary cell of the
cone of $f$. In the table, $a,t,c,p,v$ are entries or sums of
entries in the same signed diagram.
$$
\begin{array}{ll}
 U=B_{24}[1],& V=B_{26}[2],\qquad W=B_{27}[1],\\
 C=T_{25}[2],& E=T_{25}[1],\qquad J=T_{21}[2],\qquad A=T_{23}[8],\\
 K=S(197,22)[1].&
\end{array}
$$

| Output | $U$ | $V$ | $W$ | $C$ | $E$ | $J$ | $A$ | $K$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $R_{29}[1]$ | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| $R_{29}[32]$ | $a$ | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| $B_{26}[4]$ | 0 | 0 | 0 | 0 | 0 | $p$ | 1 | 0 |
| $B_{27}[4]$ | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| $B_{28}[1]$ and $B_{28}[4]$ each | $t$ | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| $B_{28}[2]$ | $a$ | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| $B_{28}[8]$ | $a+c$ | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| $X_{24}[1]$ | 0 | 0 | 0 | 0 | 0 | $v$ | 0 | 1 |
| $X_{25}[2]$ | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| $X_{25}[4]$ | 0 | 0 | 0 | 0 | 0 | $p$ | 1 | 0 |
| $B_{30}[4]$ | $q_U$ | 0 | $q_W$ | $q_C$ | $q_E$ | 0 | 0 | 0 |

All unlisted outputs through 29 on $R$, through 28 on $B$ and
through 25 on $X$ vanish. The [checker](ninth_moore.hpp) verifies
that the inputs and reached outputs are separate antichains,
that no output precedes an input and that all intervals across
are direct or empty. The $B$ outputs use $Sq^1$ on the bottom
and the scalar on the top. The $X$ outputs use the second Milnor
coefficient of degree three on the bottom, $Sq^2$ on the top and
the scalar on $K$, by the [Moore cone rule](wlift.md).

Prescribe the coefficients
$$
                   1,\ a,\ 1,\ 1,\ t,\ c,\ cp,\ cv.
$$
The [upward closure construction](../60-incoming32/) gives the
Moore map through 28, with bottom lifting through 29. The same
prescription gives a null of its $f$ product through 24 with
remaining symbol exactly $X_{25}[2]$. Indeed work on the cone
through 24, then retain the Moore cells through 28, and finally
extend the bottom through 29. On the cone the auxiliary cell
imposes no condition on the two original cells. The two late
bottom inputs at 26 and 27 can therefore be prescribed unchanged.

## Extending the bottom and the null

Extend this bottom through 32. At each step use the fact that a
connecting class lifts on the entire remaining tail. All kernels
needed below follow from the second columns in increasing bit order.

| Source | Second columns |
|---|---|
| $R_{30}$ | $2,48,0,0$ |
| $R_{31}$ | $0,1,0,0,48,0$ |
| $R_{32}$ | $0,0,0,48,0$ |
| $R_{33}$ | $4,0,4,48$ |

At 30 the test on $S(192,33)[8]$ reads only bit 4. At 31 the
tests on $S(192,34)[2]$ and $S(192,35)[8]$ read bit 1 and the
sum of bits 1 and 8. At 32 the test on $S(192,36)[8]$ reads the
sum of bits 2 and 4. These are direct or empty intervals including
all later corrections, so the [projection rule](../42-two-obstructions/)
applies. The following corrections have the indicated second images,
exhausting the remaining possibilities.

| Output grade | Corrections on $B$ | Images on $R$ |
|---|---|---|
| 30 | $28[2]$ | 8 |
| 31 | $29[1],29[2]$ | $4,32$ |
| 32 | $30[2],30[16],30[128]$ | $1,6,16$ |
| 33 | $31[1]$ | 2 |

Use the last correction as well. This gives $F$ with obstruction
$r\cdot5$ at 33. All bottom changes start at 28. Any change there
is terminal for the original Moore map and can be made on its
bottom, keeping the earlier map.

To check compatibility, take the Moore map through 28 with this
new bottom and specify $F$ as bottom lift through 32. Its obstruction
from 29 through 32 now has a representative supported on the top
cell. Equivalently, null the restriction of the connecting class
to the bottom using $F$ and take the induced map from the quotient
cell. Thus the initial top obstruction at $B_{29}$ is in the kernel
of the second columns $4,32,0$. Remove its only possible bit 4 by
adding the top input $T_{27}[4]$ with second column 4. This changes
no bottom data. The null on the top consequently extends through
29, giving $m$ with the chosen lift $F$.

In the projection to $B_{30}[4]$ no bottom cell from 28 through
29 and no top cell from 26 through 29 precedes the output. Thus
neither this correction nor the intervening nulls change the direct
test. In the signed coordinates we obtain
$$
                      b=q_U+q_W+q_C+tq_E.                    \tag{2}
$$

To read $r$, write $r_U,r_V,r_W$ for the scalar entries from
$U,V,W$ to $R_{33}[1]$, using the unshifted pair entry for $U$.
There are no predecessors among bottom inputs from 28 through
32. The intervals from $V,W$ are direct or empty. From $U$ the
only middle cells are $R_{29}[2]$ and $R_{30}[4]$. The first
arrow to each is zero on $U$, and neither has a predecessor
among $V,W$. Both intermediate nulls are unique in this spherical
evaluation. The [compressed pair rule](../27-prime2-fifth/)
therefore has no section or carry contribution and gives
$$
                      r=r_U+a r_V+r_W.                       \tag{3}
$$
Here $F$ can be taken in the bottom upward closure of $U,V,W$
through 27. The antichain prescription ensures this by restricting
the initial map to the bottom, or by building the bottom first
and imposing the listed top nulls. All changes to the bottom
thereafter start at 28. Restricting to the predecessors of the
output thus preserves the chosen three inputs.

## Composing the obstruction

Let $D$ be the connecting map of $m$ on $L[30,34]$, with source
$\Sigma^{-1}M$. Its bottom has a representative supported on
$[33,34]$, using $F$, and starting with $r\cdot5$ at $R_{33}$.
On that short interval either bottom unit 1 or 4 admits a Moore
extension because its primary $Sq^1$ to grade 34 vanishes.
An arbitrary terminal bottom change also extends. Choose such a
Moore extension $D_0$ with this bottom. Its composite with the
desuspended $f$ is exactly $rz$ on $[33,34]$. The two degree-three
columns are 1 and 2, and every $Sq^2$ column from $B_{33}$ is zero.

Subtract $D_0$ from $D$, keeping the same identification of the
bottom from $F$. This difference factors through the top as a
class $y$ in stem 194 on $[30,34]$. Its initial bit 4 is $b$,
since the subtracted extension starts at 33. The product formula
of [the lift from 24](moore.md#normalizing-the-obstruction-in-degree-194)
applies to this $y$. Its proof needs only a lift on $[30,34]$.
It gives $\eta y=bz$ after adjoining grades 27 through 29.

Consequently the connecting class of $m f$ becomes $(b+r)z$ on
$[27,34]$. The difference on $[30,34]$ is a connecting image
from $[27,29]$. Change the product by the corresponding class
there and lift through 33 with obstruction $(b+r)z$ at 34.
The prescribed null through 24 is unchanged. Keeping it gives
the required class on $[25,33]$ and proves (1).

## Scope and replay

Run from the repository root with assertions enabled.

    python3 -B math/75-h/period.py
    python3 -B math/75-h/moore.py
    python3 -B math/75-h/ninth_moore.py

The last checker also verifies a limitation of this particular
signed calculation. The entry $r_U$ is a free scalar in the final
linear solve for the span-nine operations. All other entries in
(2) and (3) occur at strictly smaller spans. For fixed lower data,
varying this free variable and the corresponding dependent
span-nine entries preserves the equations of this solve. This
does not assert that either assignment is topologically realizable.
The equality $b=r$ is still open.

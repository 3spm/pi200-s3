# The filtration-23 term in the eta test at 20

Use the hypotheses of [the comparison through 22](c20tri.md),
[the shifted equality](shifteta.md), [the two initial nulls](c20shift.md)
and [the stabilization calculation through 27](sigma27.md).
Use inclusive intervals and original coordinates, with $U,V,W$
in the stable stems 196,197,198. Write $c$ for a five-sphere
class of degree 201 on $C[20,31]$ and
$$
               (\phi c)_{21}=6a+24b
$$
as in [the boundary bound](at20.md). Let $z$ be the
[partial lift](hnu21.md) from $S(193,19)[1]$ through 28.

After subtracting $b\nu z$, the stable image of $c$ can be
represented from grade 23 through 29. We will specify the changes
at the lower endpoint. Its initial symbol can be taken to be
$d\,U_{23}[4]$. Write $x$ for the bit at $U_{25}[2]$ on that
representative, in the diagram of [the eta test](eta25.md). Then
$$
             \boxed{x=(m+j)d+m b(1+\theta)}.                  \tag{1}
$$
Here $m$ is the fifth coefficient from $S(199,23)[2]$ in that
test, $j$ is the $Sq^2$ coefficient from $U_{23}[4]$ to
$V_{27}[1]$ in the **same** stable diagram, and $\theta$ is
the [primary comparison coefficient](c20shift.md#transferring-the-comparison).
There is no assertion of separate invariance of $x$ or $j$
under a change of signed coordinates.

In particular a five-sphere source for $Hv$ at 34 from 20 must
have one of the following three initial boundaries.
$$
\begin{array}{c|l}
 6&d=1,\qquad x=m+j\\
 24,30&x=(m+j)d+m(1+\theta).
\end{array}
$$
The boundary zero is excluded. The argument for boundary 6 works
regardless of the stable ninth differential.

## Boundary zero

For every such $c$, the shifted ordinary class $r$ on
$B[21,31]$ has zero page-two symbol at 21 by the
[half argument](c20stable.md#the-involution-associated-to-a-five-sphere-class).
If the boundary is zero, the initial five-sphere class is
$H t$ for $t\in Z_{21}=U(201,21)$ by
[algebraic EHP](../74-theory/lambda.md). Its image under the
shifted comparison is $Rt=0$. The two columns of $R$ here are
$1,0$ by [the primary calculation](c20shift.md). Thus $t$ belongs
to the line on unit 2. This is [a connecting class from 17](../60-incoming32/#remaining-possibilities-at-grades-21-through-23).
Its connecting representative extends over the whole tail from
21. Applying $H$ gives a representative of the prescribed initial
symbol from 20 extending through 34. Subtract it and lift off 20,
first removing a first boundary if necessary. This last change is
also connecting and extends over the tail. The obstruction at 34
is unchanged. Now apply [the exclusion from 21](hbeta.md).

## Keeping the initial discrepancy

Work first in the accelerated towers. A lift on ordinary intervals
is taken in the [image groups](../66-hidden19/#retaining-three-layers)
before changing towers. In particular in the application at 34
one can transfer the restriction of a source through 33, using
the image from $[20,33]$ on $[19,32]$. The symbol at 20 and
the test of the obstruction modulo incoming changes from the
later layers are preserved. Write
$$
              s_0=\sigma c-b\nu_{(1)}z .
$$
Use shifted composition through 29. The class $s_0$ has zero
page-two symbol at 20 by [the initial symbol calculation](c20cone.md).
Before moving the initial layers we have
$\eta_{(1)}s_0=\sigma r$ through 30, since the composite of
the two shifted stable letters is zero with both shifts retained.

Use $u,v'$ as in [the initial null calculation](c20shift.md)
to remove the first boundaries at 20 and 21, respectively.
This gives $s$ on $L[21,29]$ and $r'$ on $B[22,31]$.
On adjoining 21 to the shifted outputs the equality becomes
$$
             s\eta=\sigma r'+\partial w\quad\text{on } L[21,27],
             \qquad w=\lambda_1 u+\sigma v'.                 \tag{2}
$$
Here $\partial$ denotes connecting from layer 20 into the whole
tail starting at 21. Indeed, the changes in the two classes are
the connecting images of the single-layer homotopy elements
$u$ at 19 and $v'$ at 20. Applying the shifted stable map to
the first, and the unshifted stabilization to the second, gives
precisely the connecting image in (2). The shifted stable map
on $s$ with 21 adjoined is the right product on $[21,27]$.
The sum $w$ is a cocycle even though its two terms individually
need not be. Its projection on units $1,2,4,8$ is
$10 b(1+\theta)$. No vanishing of the connecting class on this
interval is presumed.

Both sides are now in $Q_L(21;22,27;28)$. The right side
uses the fact that $w$ has zero first differential. A first
boundary at 20 extends to a connecting class from 19, so gives
zero in (2). Equivalently connecting from the page-two symbol
of $w$ uses $Q_L(19;20,20;21)$ in the preceding degree.
All the terms therefore pass to ordinary image groups, where
$\sigma r'$ vanishes by [stabilization through 27](sigma27.md).

## Moving to 23

The restriction of $s$ to $L[18,22]$ vanishes by
[the comparison with the partial product](c20tri.md). Indeed
the change from $s_0$ was connecting from 19, and forgetting
the shift of the partial product gives ordinary stable composition.
Thus on $L[21,22]$ the class is connecting from some
$f\in\pi_{197}L[18,20]$. Subtract this connecting class through
29, and take a representative from 23. Remove the second image
8 by connecting from $V_{21}[4]$. This last change vanishes on
adjoining 21. The second and fourth tests in
[the source reduction](v.md#the-next-three-possible-sources)
leave just unit 4 at 23. Call the resulting representative $t$.
On $L[21,27]$ we have
$$
                       t\eta=\partial(w-f\eta).                \tag{3}
$$
Products commute with the relative connecting maps up to the
orientation sign. In (3) the product $f\eta$ lifts off 18 and
through 21. A choice after lifting off 18 defines a class in
$Q_L(18;19,20;21)$. A change lost on adjoining 18 gives a
connecting class from 18 that extends over the tail from 19,
so makes no change to its connecting image on $[21,27]$.
This explains why the lower gap for this change suffices.

In the signed diagram the product $f\eta$ on $[19,20]$ may
be taken with zero bits 1 and 8 at $W_{20}$. In fact no input
in $V_{18},V_{19}$ precedes either bit, and no input of
$W_{19}$ does either. Use the shifted right product on
$Q_L(17;18,19;20)$ and compute the restriction through 20
with the cone on $\eta$. The possible adjustment on passing
to the image with 18 adjoined is a second image from stem 199
at 18, which also misses both bits. The same zero incidence
from $W_{19}$ shows that adding $w$ just adds its bits here.
These checks are part of [the stable diagram](eta25.hpp).

## The four rows

Use the cone on $\eta$ on $[19,27]$ with bottom $t$ zero
before 23. On the auxiliary cell prescribe $w-f\eta$ through
20, with orientation as in (3). Such an extension exists by
(3). Indeed a prescribed null on the lower interval changes
the relative obstruction to a null on $[21,27]$ by exactly
its connecting image. One may use the chosen bottom
representative by homotopy extension.

Put $B=b(1+\theta)$ and write $C,D$ for the auxiliary bits
at $W_{21}[1,2]$. The auxiliary bits at $W_{20}[1,8]$ are
$0,B$. Allow **all** inputs in $W$ from 19, the bottom input
$d$ at 23 and all bottom corrections from 24. In the
[simultaneous projection](eta25.hpp) the equations are
$$
\begin{array}{c|l}
 V_{23}[1]&0=0\\
 V_{24}[2]&C+D=0\\
 V_{25}[4]&B+D+d=0\\
 V_{27}[1]&mC+jd+x=0.
\end{array}
$$
As in [the cone test](eta25.md#the-cone), the displayed
inputs have no predecessors among the allowed inputs or
tested outputs, and the intervals into the four tested outputs
are direct or absent. This gives (1).

If $b=d=0$, then $x=0$ and the
[removal through 25](eta25.md#removing-the-two-layers)
applies to $t$. Its restriction through 25 extends through 34
after adjoining 21. Since $b=0$, the same holds for $\sigma c$
after adjoining 18. A source for $Hv$ would therefore give a
source for $S(195,34)[3]$ from 26 or later, contrary to
[page-nine survival](v.md). This proves the assertion for
boundary 6.

## Replay

The additional rows are included in the following run.

    python3 -B math/75-h/eta25.py

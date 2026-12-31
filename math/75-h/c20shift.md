# Compatibility of the two initial nulls

Use [the primary five-sphere calculation](c20cone.md), [the bound
at 20](at20.md) and the [shifted products](shifteta.md). Write
$Z_s=U(201,s)$ and $Y_s=U(199,s)$, and $U_s,V_s,W_s$ for the
stable layers in stems $196,197,198$. All coordinates are the
original ones.

Let $c$ have degree 201 on the five-sphere, from 20 through 31.
Write
$$
               (\phi c)_{21}=6a+24b,\qquad
               q=S(193,19)[1].
$$
Assume that the class $r$ obtained by the shifted comparison from
$c$ has zero page-two symbol at 21. Take a lift $z$ of $q$.
On a first accelerated layer use the lambda descriptions of
[the EHP maps](../74-theory/lambda.md). Choose cocycles for
$c_{20}$ and $q$. There are cochains $u,v$ satisfying
$$
 du=\sigma c_{20}+b\lambda_3 q,\qquad dv=\lambda_1 c_{20}.
$$
Indeed the right sides are zero in cohomology. For the first use
the raw [initial symbol](c20cone.md) and $\nu q=18$. For the
second the correction in $Er=Dc-Ab$ has zero initial layer,
since $H_3D=0$ there by $\lambda_1\Lambda(5)\subseteq\Lambda(3)$.
Thus $r$ has symbol $\lambda_1 c_{20}$ on that layer, before
passing to cohomology. The comparison is injective after $E$
on the first layer.

Here $u$ has the degree of $V_{19}$ and $v$ that of $Z_{20}$.
The cochain
$$
                      w=\lambda_1 u+\sigma v
$$
is a cocycle in the degree of $W_{20}$, since $\lambda_1
\lambda_3=0$. Its class modulo $h_1 V_{19}+\sigma Z_{20}$
does not depend on the choices. Changing $c_{20}$ by a boundary
allows changes of $u,v$ whose two contributions cancel, and on
changing $q$ by a boundary the corresponding contribution uses
$\lambda_1\lambda_3=0$ again.

This is precisely the discrepancy in passing the shifted equality
to a later initial layer. Namely, move $\sigma c-b\nu_{(1)}z$
off 20 and $r$ off 21 by the indicated first boundaries. Compare
their shifted images on the interval starting at 22. On adjoining
the preceding single layer these images agree. The connecting
class giving the difference comes from applying the shifted maps
to the two initial nulls, hence is represented by $w$. A different
null on the original single layer changes the connecting source
by an image of $h_1 V_{19}$ or $\sigma Z_{20}$. A change from
a first boundary gives a source with zero connecting class. This
description follows by taking the boundary for the lower endpoint
in each tower and applying the layer maps. In particular it keeps
the possible change from a noncycle $u$ or $v$.

## Transferring the comparison

Use a diagram with six blocks. For the following table the columns
give the actual stem or degree and the actual filtration at a
common position $(n,s)$.

| Block | Resolution | Coordinates |
|---|---|---|
| $A$ | ordinary | $(n,s)$ |
| $B$ | ordinary | $(n+2,s)$ |
| $U$ | stable | $(n-2,s-2)$ |
| $X$ | ordinary | $(n+2,s-1)$ |
| $W$ | stable | $(n,s-2)$ |
| $Z$ | stable | $(n-6,s-2)$ |

The last block here is stable, distinct from the ordinary $Z_s$
above. Use the following arrows in the free lambda resolutions.
Each arrow of operation degree $d$ goes from $(n,s)$ to
$(n-1+d,s+1)$.
$$
\begin{array}{ll}
 A\to B:\ j=L_1, & B\to U:\ f=\sigma H,\\
 B\to X:\ \rho=L_1 H, & X\to W:\ \sigma,\\
 Z\to U:\ \nu=L_3, & U\to W:\ \eta=L_1 .
\end{array}
$$
Here $L_i$ denotes left insertion of $\lambda_i$ and $H$ removes
a leading $\lambda_2$. In the comparison range these are maps on
the free resolutions by the right-coefficient rule of
[the primary calculation](c20cone.md). The square of the sum of
these arrows with the six pure differentials is zero, by
$f j=\rho j=0$, $\sigma\rho=\eta f$ and $\eta\nu=0$.

Take chain comparisons $i,p$ to and from the lambda resolutions,
with $dS+Sd=1+ip$ on the latter. Denote the six transferred arrows
by $J,F,R,E,N,h$ in the same order as above. Include the five
further entries
$$
\begin{array}{ll}
 K:A\to U, & G:A\to X,\\
 T:B\to W, & P:Z\to W,\qquad M:A\to W .
\end{array}
$$
For each entry sum over paths between its endpoints, taking $i$
at the start, $S$ between successive arrows and $p$ at the end.
For example
$$
 T=p\sigma S\rho i+p\eta S f i,\qquad
 M=p\sigma S\rho S j i+p\eta S f S j i .
$$
Writing $\delta$ for the differential on comparisons, these satisfy
$$
\begin{array}{ll}
 \delta K=FJ, &\delta G=RJ,\\
 \delta T=ER+hF, &\delta P=hN,\\
 \delta M=EG+hK+TJ .
\end{array}
$$
This follows by inserting the contraction identity in each path.

On scalars take $y=6a+24b$ in $Y_{21}$. Every possible $c_{20}$
has a representative $H(S j i y+i t)$ for some $t$ in $Z_{21}$,
by the [cone comparison](c20cone.md). Thus
$$
                   Ky+Ft=bNq,\qquad Gy+Rt=0.
$$
Take $u=S(f(S j i y+i t)+b\nu i q)$ and
$v=S\rho(S j i y+i t)$. The contraction identity shows these
are choices for the two nulls. Therefore
$$
                    [w]=M y+Tt+bPq
                       \pmod {h V_{19}+E Z_{20}} .             \tag{1}
$$

## Stable arrows

For $h,N,P$ one can use the contractions of the stable primary
differential against
$$
                   \xi_1^2,\quad \xi_1^4,\quad
                   \xi_2^2+\xi_1^6
$$
respectively. Indeed the first two are primitive and the last
has reduced coproduct $\xi_1^2\otimes\xi_1^4$. Applying these
contractions to the pure square proves the equations. The first
two arrows lift the classes $h_1,h_2$ on the stable sphere and
are unique up to homotopy. After those choices a difference on
the third arrow is a cycle in stable stem five and filtration one,
which is zero in cohomology. This uses the global stable resolution
before restricting operations. Equivalently the homotopies can be
implemented by conjugation by triangular changes of basis on the
three stable blocks, allowing the other entries of the larger
diagram to change with them. In (1) the only resulting changes
are the displayed images.

## Gauge and scalar tests

A primary homotopy on a block from $C$ to $D$ has coefficients
from $(n,s)$ to $(n+d,s)$. Conjugation by the identity plus this
block changes the comparison by a primary coboundary. One can
do this first on the four primary comparisons $J,F,R,E$ and then
on $K,G,T,M$. In each case only longer paths can be affected.
On scalars, the change on $J$ also changes $t$ by its homotopy on
$y$. The two scalar equations before (1) and the value in (1)
modulo the indicated images are preserved by conjugation. Indeed
the vector with components $y,t,bq$ has differential supported
in $W$, and any new $X,U$ components contribute only the two
images. The scalar measurement
$$
       \theta=[1]\,T\big(U(198,21)[1]\big)
                      \quad\text{in } S(195,20)
$$
is invariant as well. The two primary columns on this input
are zero. The $h$ and $E$ images from $S(194,19)$ and
$U(198,20)$ both miss unit 1. These assertions are checked in
the same calculation.

The gauge elimination uses the coboundary matrix. For each
independent row choose the corresponding coefficient of a map
to be zero. For a supplied comparison this is done by eliminating
the homotopy variables, retaining the reduced expressions on
the other rows. For a free comparison impose those zero
coordinates directly. Only homotopies on the retained cells
are used, with all other entries set to zero, so these changes
can be made on the full resolutions. Binary polynomial equations
after this step are relaxed by treating different monomials
independently.

The local scalar outputs are
$$
\begin{array}{c|ccc}
 &K&G&M\text{ on units }1,2,4,8\\ \hline
 y=6&0&0&0\\
 y=24&18&0&10(1+\theta)
\end{array} .
$$
The same test also gives $K(20)=0$ and $G(20)$ in the line on
unit 1. Here $20$ in parentheses denotes the input mask. The
projection of $G(20)$ modulo unit 1 is independent of the gauge
since $J(20)=0$ and the image of $R$ on $Z_{21}$ is the unit 1
line. In fact $R$ on $Z_{21}$ has columns $1,0$. Thus for
$y=6a+24b$ the parameter $t$ may be taken in the span of unit 2 in this gauge. The corresponding $T$ column
and the column $Pq$ both miss units $1,2,4,8$. The same holds
for $hV_{19}$ and $E Z_{20}$. Consequently the projection of
$[w]$ onto the first four coordinates is $10 b(1+\theta)$.


## Primary calibrations and replay

Use the [left and stable Hopf calibrations](c20cone.py) for $J,F$
and the [ordinary stabilization calibration](../74-theory/j34.md#primary-comparison-and-replay)
for $E$. For $R$ use the comparison in the
[Moore calculation](../57-moore/) on the ordinary block only,
with no gauge conditions there. Its initial scalar on
$U(6,2)$ is one, since $\lambda_2\lambda_1$ goes to
$\lambda_1^2$. These are the unique nonzero classes in their
bidegrees. The driver uses the test for excess at most $n-4$
at source degree $n$. This leaves a spare degree in both
ordinary resolutions for comparing right coefficients through
the desuspension. In particular the projection is valid on
the composite $L_1H$. At low degrees the test discards any
coefficient exceeding the excess bound. The bound is preserved
on passing to factors of a Milnor product, by the coproduct
formula for the $\xi_i$. At the locations used for the
homotopies no bound is active.

The [driver](c20shift.py) uses the four primary systems through
operation degree twelve. It keeps coefficients through degree
six at positions $193\le n\le202$, $19\le s\le25$ in the
common coordinates. For products of total degree $d$ it uses
$n>193$ and $n+d\le202$, ensuring all intervening positions are
present. Stable columns above 198 are from the additional
[Lin data](estables.py). Comparisons beyond the upper ends of
the calibrated systems are left free. The
[projection](c20shift.cpp) uses binary elimination and the
Boolean ring from the signed checks. A long product may be
represented using a separate variable for a factor. Such a
variable can always be given its actual value.

Run from the root with assertions enabled.

    python3 -B math/75-h/c20shift.py

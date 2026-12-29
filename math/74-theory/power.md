# The finite power comparison

Use the [accelerated fibre sequences](finite.md), the ordinary
comparison hypotheses in [§55](../55-joint21/power.md), and the
[filtered construction of $R$](../prime2-dec20/powerlift/).
In this note $H_m$ denotes the James–Hopf map from loops on
the $(m+1)$-sphere to loops on the $(2m+1)$-sphere. The map
denoted $H$ in the degree-200 calculations is $H_2$.

A comparison with a possible correction holds at **all** accelerated
stages. The correction vanishes in the
[obstruction quotient](../74-rank/relative.md) $D_{32,34}$.
We do not use the identity $eR=JR=2$ on arbitrary raw ordinary
relative intervals.

## A double suspension on the fibre

Use $s\ge0$ and the spaces
$$
 D=Q_{s+1}^2,\quad A=Q_s^3,\quad B=Q_{s+1}^3,\quad C=Q_s^5.
$$
Let $P$ be the fibre map in
$$
 \Omega^2 C\xrightarrow{P} D\xrightarrow{E}\Omega B
                        \xrightarrow{\Omega H_2}\Omega C .
$$
Here $P$ uses the identification of $D$ with the homotopy fibre by
the diagonal null in the [proof of (2)](finite.md#the-accelerated-stages).
Then on mapping groups out of sufficiently suspended finite sources
$$
              \boxed{E^2H_1 P=\pm 2.}                        \tag{1}
$$
Here $H_1:D\to A$ and $E^2:A\to\Omega^2 C$.
This also holds on taking homotopy fibres of projections between
cutoffs.

We prove the assertion with the two circle coordinates explicit.
For $a\in\Omega B$ use $\bar a$ for loop reversal. Write $r$ for
reflection on the suspension parameter $S^1$, so reversal is
precomposition by $r$. Let $f=r\wedge 1$ on $S^2=S^1\wedge S^1$.
There is a homotopy of natural transformations of the finite
towers
$$
                    \bar a\simeq (\Omega F(f)) a             \tag{2}
$$
whose restriction to $a=E g$, $g\in D$, is homotopic relative
endpoints to the constant homotopy. The two maps themselves agree
there by the definition of $E$.

For this extra assertion in the [sign proof](../74-outgoing/finite-hopf.md)
take the pinch of $S^2$ on its **first circle**. Use the mixed
splitting ordered so that the two unmixed terms give the identity
followed by the reflected map in the product. On a loop $a$ the
resulting null of the pointwise product $a\cdot \Omega F(f)a$
has the following steps.

1. On output letters replace the first circle by the two separate
   pinch projections, one on each of the two factors. This uses
   the reparametrizations from the identity of the circle to
   the projections collapsing the other half.
2. Introduce the mixed terms of the pinch followed by the signed
   fold, using the based nulls of the mixed brackets in the sign
   proof in reverse.
3. Contract the resulting map of the first circle which traverses
   the circle once in each direction.

On $a=Eg$ the first step is exactly the homotopy from pointwise
product of $a$ and $\bar a$ to concatenation by compressing their
parameters to the two halves. Indeed applying a circle map to the
first coordinate of all letters just changes the suspension
parameter. At the second step each parameter sends **every** letter
into the same copy, so all mixed projections are trivial and the
homotopies are constant. The last step is the usual backtracking
null of that concatenation. Thus this null agrees on $E$ with the
standard null of $a\cdot\bar a$, using the same parameter choices.
Compare the two nulls and translate by $a^{-1}$ in the pointwise
group of loops. This proves (2). All maps can be made on common
subdivisions of the parameter as in the
[weighted splitting](../prime2-dec20/powerlift/#filtered-doubling).
The nulls are based and the extension of a mixed null is constant
at the unit throughout.

For precision about the signs, use $S^1=\mathbb R\cup\{\infty\}$
and $r(u)=-u$. Write $b=\Omega H_2(a)$. Applying $\Omega H_2$
to (2) gives a path $\bar b\to(\Omega F(f\wedge f))b$.
On the two suspension coordinates of the four-sphere the map
$f\wedge f$ is rotation by $\pi$ on the compactified plane.
Use the path of rotations from $\pi$ to zero to complete the
path to $b$. Call the full path $c(a):\bar b\to b$.

In the homotopy fibre a point is $(a,\gamma)$ with
$\gamma:b\to *$ a path in $\Omega C$. It gives a loop in
$\Omega C$ by taking the reverse path of $\bar\gamma$, then
$c(a)$, then $\gamma$. Here $\bar\gamma$ means loop reversal
applied pointwise to $\gamma$. On the loop fibre $a=*$ this
construction gives twice the input on homotopy groups, since
the two reversals on the first term cancel.

On $g\in D$ the path $\gamma$ uses the diagonal
$u\mapsto(u,u)$ applied to $H_1g$ and its based null. More
precisely the parametrized homomorphism on a letter $x\wedge y$
is
$$
       x\wedge y\longmapsto (u\wedge x)\wedge(v\wedge y).
$$
For $u=v$ this is the naturality formula for $H_2(Eg)$.
Fill the diagonal by translating it to infinity along a normal
to the line in the compactified plane. This parametrizes one
closed hemisphere, with the added boundary point at infinity.
By (2) the only intervening homotopy in $c(Eg)$ is the rotation
homotopy. Apply those rotations to the entire filling. This
replaces the rotation followed by $\gamma$ by the filling
rotated by $\pi$, relative to its prescribed boundary. That
filling and the original one with reversed boundary cover the
two opposite hemispheres once. Thus the loop on $g$ is the
double suspension of $H_1g$, up to sign from interchanging the
sphere coordinates and choosing orientations. Equivalently, the
map of the parameter two-sphere in the displayed formula has
degree $\pm1$. To handle the middle interchange on the output
four-sphere, compose it with a reflection of one **parameter**
circle if necessary. The resulting degree-one map of the four-sphere
is homotopic to the identity. Reflection of a parameter is inversion
on the double loop in (1). These homotopies respect all cutoff maps, just
as for the diagonal null used to define $P$. This proves (1).

## A correction in the left product

Let $B'_j=G(BS^3)/\Gamma_{2^{j+1}}$ be the accelerated stages of
the loop group of the classifying space. Use the comparison
$c_j:Q_j^3\to\Omega B'_j$ obtained by freely extending the
adjoint of the bottom generator $S^3\to G(BS^3)$. Take the
homomorphism $q:C\to B'_{s+1}$ on letters representing $\eta_3$
in $\Gamma_2G(BS^3)$ as in the
[filtered construction](../prime2-dec20/powerlift/).
Then
$$
        \Omega^2 q\, E^2\simeq (\Omega c_{s+1})J_s,
         \qquad J_s=E\widetilde\eta .
$$
Both sides are free extensions on $S^2$ into twice looped
weight two. Their adjoints on letters both represent $\eta_3$.
The equality lifts to weight two since
$\pi_5(G(BS^3)/\Gamma_2)=\widetilde H_6(BS^3;\mathbb F_2)=0$.
The homotopy extends freely with the weight bound.
Put $U=H_1\widetilde\eta:A\to A$. This operation is the identity
on the homotopy of each accelerated layer, since the insertion and
deletion of $\lambda_1$ are inverse there. It is therefore an
equivalence at all stages.

Take $x\in\pi_j\Omega B$ in high degree. There exists
$t\in\pi_j A$ with
$$
     \boxed{J_s t=2x,\qquad (\Omega c_{s+1})_*J_s U t=eR x,}
                                                              \tag{3}
$$
where on the right $R=qH_2$ with the appropriate loops, and $e$
is precomposition by the suspended Hopf map. The comparison
$c_{s+1}$ has no filtration shift. The map $R$ has shift zero,
coming from $-1$ for $H_2$ and $+1$ for $q$.

Indeed let $y=\Omega H_2 x$. Since $2H_2=0$, extend $y$ to
$v$ over the mod-two Moore space on $S^j$. By the
[Moore lifting lemma](README.md#an-exact-kernel-identity)
applied to the connecting map as follows, $Pv$ is a pinch with top
$\widetilde\eta t$ and $J_s t=2x$ up to sign. We specify the
direct argument since no delooping of the Hopf map is assumed.
Regard $v$ after adjunction as a map to $\Omega^2 C$ on the
Moore space with bottom $S^{j-1}$. The homotopy fibre of
$P:\Omega^2C\to D$ is $\Omega^2 B$ with map $\Omega^2 H_2$.
In the lifting lemma use the lift of the bottom given by $x$.
The connecting homomorphism is $E$ up to sign. While $2E$ need
only vanish in the high degrees used here, this suffices by the
Hopf identification and $2J_s=0$.

By (1) and $2_{M}=i\eta p$ on the Moore parameter, we obtain
$$
                  p^* E^2 U t=p^*(e y) .
$$
The sign on $2v$ is immaterial since $2v=p^*(ey)$ is an
involution. The difference before the pinch is $2w$ for some
$w\in\pi_j\Omega^2 C$. By (1), $E^2 U \phi_s w=\pm2w$,
where $\widetilde\eta\phi_s=P$. Thus one can change $t$ by
$\pm\phi_s w$ so that $E^2 U t=e y$, preserving $J_s t$
by exactness. Postcompose by $q$ to prove (3). This avoids
requiring $2q=0$ at finite stages.

In (3) $t$ lifts through $s+1$. Indeed $2x$ lifts through $s+2$
since the obstruction to that single layer is killed by two.
The obstruction to lifting $t$ through $s+1$ maps under $J$ to
the obstruction of $2x$. On accelerated layers this map is
injective by left multiplication by $\lambda_1$. Thus $t$
has zero obstruction.

The proof also works for homotopy fibres of projections between
cutoffs in the accelerated tower using the corresponding single
layer at the upper endpoint for this last argument. For the
ordinary comparisons, the groups of doubles and the groups
$I_s=\operatorname{im}(\pi_* Q_{s+1}\to\pi_*Q_s)$ are the
[comparison-invariant ones](finite.md#what-passes-through-the-ordinary-comparisons).
In particular the right member of (3) is determined by $R$
on $I_s$, followed by the one-step right multiplication
$I_s\to I_{s+1}$. This last assertion follows directly from
the elementary layers. Any lift of a class of $I_s$ through
$s+1$ has $e$-product lifting through $s+2$ since it kills the
obstruction over one layer. Changes of lift through $s+1$
leave the product unchanged there for the same reason.

The map $c_j$ identifies the page-two coordinates. Indeed factor it
as the accelerated suspension $E$ into the loop of the four-sphere
tower followed by the loop of the map induced by the bottom
$S^4\to BS^3$. On page two the first map is algebraic suspension by
the layer formula of Curtis. The second is identified by naturality
of the [total filtration comparison](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/bockstein_20261214/R_comparison.md).
In the ordinary comparison the composite is the loop comparison
for $BS^3$ preceded by the adjoint $S^3\to\Omega BS^3$ of the
bottom class, an equivalence. Thus $c_j$ can itself be used for
the page-two isomorphism from the three-sphere comparison to the
one on the classifying space. This argument only identifies these
choices on page two.

## Removing the correction in an obstruction quotient

Use absolute degree $200$, $s=30$ and the
[relative notation](../74-rank/relative.md). Write $A_j(n)$ for
the group in absolute degree $n$ through layer $j$ in either
tower, and write $I_j(n)=\operatorname{im}(A_{j+1}(n)\to A_j(n))$.
Consider
$$
 \mathcal D= I_{31}(200)/
      \operatorname{im}(A_{34}(200)\to A_{31}(200))
              \subseteq D_{32,34}.
$$
This subgroup is invariant under the page-two comparisons since
both the numerator and denominator are stage images with at least
one step between their endpoints. For $x\in A_{31}(200)$ let
$x_0\in I_{30}(200)$ be its projection. Both $2x$ and $eR x_0$
lie in $I_{31}(200)$, and we claim
$$
                     \boxed{[2x]=[eR x_0]\quad\text{in }\mathcal D.}
                                                               \tag{4}
$$
For (4) we transport $R$ back along $c$ and use the induced
comparison on image groups. The leading operation is the same
as in the [Moore comparison](../57-moore/).

Here are two details about working with the endpoints. The
obstruction to lifting a class in $I_j$ to the stage through
$j+2$ has a canonical value in page two at $j+2$. Lift it
through $j+1$ and take the obstruction there. It is a first cycle
and a change of the intermediate lift adds a first boundary. In
particular this test commutes with the given zigzags. Also, when
a lift through $j+2$ exists, its obstruction at $j+3$ in page
two is well defined modulo the second image from $j+1$. These
facts follow by taking the connecting maps to the layers, or by
the same image argument on successive subgroups. Thus membership
in the denominator in $\mathcal D$ can be tested on these two
ordinary page-two coordinates, with the second ambiguity at 34
coming from $X_{32}$.

Use $t$ from (3) through 30, and lift it through 31. Its
obstruction $w$ on $T_{32}$ is in the kernel of the primary $J$.
Indeed $Jt=2x$ lifts through 33 since doubling the obstruction
of $x$ on $[32,33]$ gives zero. Here the only primary doubling
from $Y_{32}$ to $Y_{33}$ vanishes. Equivalently, the first
obstruction of $Jt$ in page two is $Jw$ and vanishes by the
[relative calculation](../74-rank/relative.md). For this use of
doubling one may first project $x$ to $I_{30}$, identify the
double through 31 by [the invariance of doubles](finite.md#what-passes-through-the-ordinary-comparisons),
and test membership in the image from 33 in the ordinary tower.

The [primary check](left.py) gives $w\in\langle 5,8\rangle$.
Both symbols can be realized by short obstructions from classes
$\sigma$ starting at $Y_{29}$ or later and defined through 31.
In fact $Y_{29}[1]$ has zero second column and third column 5
modulo the second images of $Y_{30}[4,8]$, which are 4 and 8.
The [signed check](power.hpp) uses direct scalar entries. The
third test has no carry since the individual second column is
zero. These realizations of the second-page obstruction apply
also to the accelerated sequence, by naturality on pages two
and three and adjustment by the earlier second images.
Choose their sum so that $t-\sigma$ lifts through 32.

On the accelerated stages $U-1$ kills the homotopy of each layer.
Thus $(U-1)(t-\sigma)$ lifts through 33. Indeed apply $U-1$
to a lift through 32 and to its obstruction on the next layer.
Consequently $J(U-1)(t-\sigma)$ lifts through 34. By the same
argument $(U-1)\sigma$ lifts through 32 and starts at 30.
Its obstruction on $T_{33}$ therefore has bit 4 zero. For the
last assertion the [signed check](power.hpp) finds no incoming
arrow at all on that coordinate from $Y_{30}$ or $Y_{31}$.
Equivalently, in the spectral sequence both the second and third
images from these sources miss that bit, so the same is true on
the accelerated side.

The primary $J$ takes bit 4 of $T_{33}$ to the bit-32 test at
$Y_{34}$, by [the primary check](left.py). Hence the obstruction
of $J(U-1)\sigma$ through 34 has this test zero. By the
[raw upper bound](../74-rank/relative.md#reading-the-two-ranks)
the rest of that obstruction is in the second image from $X_{32}$
and so is removable. Thus $J(U-1)t$ has zero class in
$\mathcal D$, proving (4).

## An incoming space in degree 198

Suppose the incoming image in $Y_{32}$ contains 6. By the
[relative calculation](../74-rank/relative.md) there is then
an $x\in A_{31}(200)$ with that obstruction, and $2x$ has
nonzero class in $\mathcal D$ supported on $Y_{34}$ with bit 32
set. Apply (4). Set $z=Rx_0\in I_{30}(199)$ and choose a lift
through 31. The obstruction of this lift at $T_{32}$ is
$R(Y_{32}[6])$ by the canonical page-two endpoint test.
The [primary equations](../60-targets15/upper.py) put it in
$\langle 8,16\rangle$. We will see that its bit 16 is zero.

The [signed check](power.hpp) gives the following direct
calculations of the right $\eta$ product on the connecting
class on $[32,34]$. There is no primary product into $Y_{33}$.
On $Y_{34}$ the bit 16 reads only bit 16 of $T_{32}$, and
the bit 32 reads only bit 4 of $T_{33}$. To apply these tests
first choose the constant auxiliary null on the initial layer
in the cone of $\eta$. There is no primary $Sq^2$ on these
inputs at $Y_{33}$, and changes by a scalar from the next layer
vanish by minimality. An auxiliary correction on $X_{32}$
changes neither test by the listed second images. The inputs
at $T_{32}$ have zero adjacent $Sq^1$ into $T_{33}$. Thus the
two direct tests use ordinary coordinates on the two input
layers with no ambiguity from a first connecting scalar or
the preceding choice of null.

Every raw cycle in $Y_{34}$ has bit 16 zero. Indeed the four
second images do and the remaining direction can be taken from
$X_{31}$ by the [third calculation](../52-middle/#the-next-possible-start).
The indicated scalar on bit 16 vanishes from both 31 and 32 by
the signed check, and the last $Sq^1$ on $Y_{33}$ is zero.
It follows that the obstruction of $z$ at $T_{32}$ has bit
16 zero. Remove the bit 8 by $Y_{30}[8]$. Its product has
zero bit 32 in the test above, taking the second image 8
with arbitrary next corrections from that short lift since
$Y_{30},Y_{31}$ have no arrow on $T_{33}[4]$.
The result lifts through 32 and its obstruction on $T_{33}$
has bit 4 set. Thus
$$
     A_{32}=1\quad\Longrightarrow\quad
     [4]\operatorname{im}\big(A_{32}(199)\xrightarrow{\delta}T_{33}\big)
                      \ne0.                                 \tag{5}
$$
Here $A_{32}$ on the left is the extra rank in the
[global projection](../74-global/). The $A_j(n)$ on the right
are the finite ordinary stages. This is a necessary rank
condition, with no claim that a particular source is hit or
that such an obstruction exists.

Run `python3 -B math/74-theory/left.py` and
`python3 -B math/74-theory/power.py` at the repository root.
The signed test uses the [input and last equations of §73](../73-doubles/end.py),
restricted to stems 185 through 209 and grades 20 through 36.
The primary strip has width 21. The later widths are
$17,16,13,11,9,7,5$.

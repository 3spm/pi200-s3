# Two incoming tests on the same lift through 29

Use the ordinary tower hypotheses of [§65](../65-incoming34/),
the through-36 test of [§73](../73-doubles/#coordinates-through-36)
and [the low-stage quotient](sat.md). In this note
$A_s(n)=\pi_n P_{\le s}$ uses inclusive endpoints. An unsubscripted
argument is suppressed in the two extra incoming ranks $A_{30},A_{32}$.
Let $x\in A_{29}(200)$ and let $y$ be its connecting class in
$\pi_{199}P[30,34]$, given with its lift over the tail. Define
$$
             l(x)=[1]y_{30},\qquad \xi(x)=[2]y_{32}.
$$
The second test is taken even when the first is nonzero. In the
signed coordinates of §65 no stem-199 or stem-200 cell at 30 or
31 precedes $Y_{32}[2]$. Thus projection onto its predecessors
has no earlier input or null ambiguity and defines an additive
coordinate. In fact the two tests satisfy
$$
 \boxed{\begin{aligned}
 \operatorname{rank}(l,\xi)&=A_{30}+A_{32},\\
 e y &= \xi(x) u \quad\text{after inclusion into }\pi_{200}P[24,34],\\
 \xi(F^{20}A_{29}(200))&=0 .
 \end{aligned}}
$$
Here $u$ on the relative interval is the **nonzero** class of the
terminal symbol $X_{34}[6]$, and $e$ is right multiplication by
$\eta$. In particular the second formula gives an intrinsic
description independent of the choice of signed coordinates.

## The two tests

The first symbol is in $\langle 3,16\rangle$ and 16 occurs from
$X_{28}[4]$. Thus $l$ has rank $A_{30}$. As in
[§65](../65-incoming34/#the-product-from-grade-23), remove 16
and use the lifts from $X_{29}[1],X_{27}[2],X_{27}[64]$ to clear
bits 8, 32 and 64 at 31. Each change has zero $\xi$ by
[the test from 23](../60-targets15/#reading-the-signed-rows).
The tests at $T_{33}[16]$ and $T_{34}[32]$ clear bits 4 and 16.
If $l=0$, the remaining symbol at 31 is zero by the
[through-36 test](../73-doubles/#coordinates-through-36) and
the equality of bits 1 and 2 on a leading raw cycle at 31.
One can therefore continue through 31 after these changes.
The test $\xi$ is unchanged, including under all choices of
extension through 31. Conversely every class through 31 restricts
to $\ker l$. The second kernel at $Y_{32}$ is
$\langle1,12,6\rangle$ with $1,12$ incoming from 29 and 30 by
[§52](../52-high/#a-boundary-at-32-forces-one-at-34). This gives
$\operatorname{rank}(\xi|_{\ker l})=A_{32}$.

For arbitrary $l$, stop after clearing 4 and 16 at 31. Apply the
[prescribed cone table](../65-incoming34/#nulling-the-product-through-grade-34)
with auxiliary $Z_{31}[4]$ given by the sum of bits 1 and 2 at
31. The null works through 33 and the terminal bit 2 at 34 is
precisely $\xi$. This use of the table makes no assumption that
$\xi$ vanishes. The symbol belongs to the second kernel because
the connecting class lifts over the tail. The other directions
$1,12$ are second images inside $[30,34]$. Undoing the changes
of $x$ makes no difference after adjoining layers 24 through 29,
since they start at 27 or later. The class of 6 is nonzero there
by the [exclusion of incoming sources from 24 on](../65-incoming34/).
Equivalently this is the connecting obstruction to lifting
$(ex)|_{23}$ through 34. Naturality uses a representative through
29 for the product, exactly as for the
[image groups](sat.md#removing-products).

## Which starts can contribute

At 20 the one symbol through 27 is connecting by
[§57](../57-moore/survival.md), so subtract it. At 21 the only
possible nonzero start is 18. The [null through 23](../64-eta21/#nulling-the-product-through-grade-23)
applies to the restriction of any such lift. Hence the second
formula forces $\xi=0$. At 22 use
[$E_7(X_{22})=0$](../44-doubling/through28.md), removing incoming
symbols by their connecting lifts. For all starts at 23 or later
use the test from 23 above.

It follows that the restriction of the right product to classes
through 29 lands, at the low cutoff 23, in
$K'=B_{23}(33)/B_{23}(34)$ in [the notation there](sat.md).
Its rank in $K'$ is precisely $\operatorname{rank}\xi$, so
$$
            A_{32}\le\operatorname{rank}\xi\le i_{34}.
$$
In particular $\xi\ne0$ forces $i_{34}=1$ even if $A_{32}=0$.
In this last case $l=\xi\ne0$ and no start at 20 or later can
use the extra rank at 30. If $l$ is nonzero on starts at 20
or later, then $A_{32}=\operatorname{rank}\xi$.

By [the calculation at 28](../../A_28.md) and the
[exclusion at 29](../../H.md#h-a29), every symbol at $X_{19}$
has a lift through 29. Indeed the lifts through 27 of §57 can
be corrected at 28 and 29 using only the known images from 22
or later. Thus $\xi$ gives a well-defined linear functional
on those symbols, even on a direction which fails at 30.


## The product of the first unit at 19

Suppose $x$ starts on $X_{19}[1]$ and lifts through 29. Then
$$
           (ex)|_{23}=Z_{23}[32]\quad\text{on }[19,23],
           \qquad \xi(x)=0 .
$$
Here $Z,W$ denote stems 201, 202. The second assertion follows
from the first by [the lift through 34](chi_zero.md) and the
intrinsic test above. The other units $2,4,8$ are incoming at 19
by [§72](../72-incoming19/) and so contribute zero as well.
Only unit 16 can contribute at 19.

Use the **same diagram** as for the lift through 34, in particular
$X_{21}[16]$ denotes the old mask 18. We use a separate
[check of the low columns](xi19.hpp) in this diagram.
Allow every correction in $X$ after 19. First use the tests
$$
        Y_{23}[1],\ Y_{24}[4],\ Y_{25}[8],\
        Y_{25}[2],\ Y_{27}[4].
$$
Writing $x_{s,m}$ for the coefficient on unit $m$ at $s$, the
first three read $x_{20,2}+x_{21,2}$, $x_{21,2}+x_{22,2}$ and
$x_{22,2}$. These coefficients are zero. With these zeros the
remaining tests read $x_{20,1}$ and $x_{20,1}+x_{20,4}$, so
$x_{20,1}=x_{20,4}=0$.

Put $r=x_{20,8}$, $a=x_{21,4}$, $c=x_{21,16}$, $d=x_{21,8}$
and $w=x_{22,8}$. The tests on $Y_{24}[8,16]$ now give
$x_{21,1}=1+a$ and $x_{21,32}=a+r$. Make these substitutions.
The following common tests have no other terms.

| Sum of output coordinates | Value |
|---|---|
| $Y_{25}[1]+Y_{27}[2]$ | $a+d$ |
| $Y_{27}[1]+Y_{28}[16]$ | $1+a+c+w$ |
| $Y_{27}[1]+Y_{26}[16]$ | $1+a$ |

Thus $a=d=1$ and $w=c$. In each block the contributing inputs
and the reached outputs separately form antichains, with only
empty or direct intervals across. Of the inputs at 20 through 22,
only $X_{22}[4]$ can have a predecessor among the prescribed
units, and that input is unused. The
[common projection](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
therefore gives the same coordinates throughout.

On the cone of $\eta$ with prescribed bottom $x$ take top inputs
$$
         W_{19}[2]+(1+c)W_{19}[16]+(1+r)W_{20}[1].
$$
Check the entire top obstruction through 23 as in
[§64](../64-eta21/#nulling-the-product-through-grade-23).
Every remaining bottom input through 22 is included. No contributing
input has a predecessor in the allowed list. Again the reached outputs
are incomparable and the cross intervals direct or empty. The two
unused inputs $X_{22}[1,4]$ have zero columns. In all four cases
the sum of the scalar columns on top and the $Sq^2$ columns on
the bottom is zero through 22 and exactly 32 at 23, as claimed.


## Stable detection of the second test

Write $L$ for the stable tower and $T_s=S(195,s)$ for its stem 195.
Let $x'$ be the normalization of $x$ used above, retaining $l$
and clearing all removable bits at 30 and 31. There is a necessary
and sufficient stable obstruction test
$$
  \boxed{\partial_{[29,33]}(\eta\,\sigma H_2 x'|_{28})
          = \xi(x)\,[T_{33}[4]]\quad\text{on } L[29,33].}
$$
In this formula take the product first through 28, using
$\sigma H_2 x'$ through 27 with a lift through 28. The right side
is detected by bit sum 6 after any removals through 32. In particular
if $\sigma H_2 x'$ through 27 is represented from grade 24 with
a lift through 28, then $\xi(x)=0$ by
[the stable right product calculation](a32early.md#the-product-from-24).

Here are the endpoint details. Use a lift of $x'$ on the accelerated
tower through 29, fixed through 28 by the comparison. Its obstruction
at 30 on page two is the specified symbol. Its connecting class on
$[30,34]$ is defined over the entire tail. Apply right multiplication
and the shifted $H_2$ to this connecting class. To control the
lower endpoint, first use
$Q(29;30,35;36)$ in
[the relative comparison](../66-hidden19/#retaining-three-layers).

Right multiplication takes this group into
$Q(30;31,36;37)$, so its image on $[30,34]$ is the product
computed above **before** undoing the normalizations. In particular
a change by a connecting class from the single layer 29 is killed
there, since the right product of a single elementary layer is
zero. The image on $[30,34]$ is $\xi(x)u$. Applying $\sigma H_2$
decreases all endpoints by one. This uses the representative
$u$ lifting over the tail, and gives the stated symbol modulo 16
by [the stable comparison](../74-theory/stable34.md).
Equivalently, work throughout on the accelerated tower and
restrict to the indicated intervals there. Naturality of the
connecting map with respect to the shifted $H_2$ and stabilization,
and its commutation up to sign with right composition, identify
this class with the indicated obstruction. The sign is immaterial.
These assertions use the comparison on the images with room at
**both** cutoffs, just as in the [test at 29](a29source.md#sufficient-condition-on-the-moore-image).
The second image 16 from 31 is internal to $[29,33]$, and the
nonvanishing on this interval follows from the [two stable tests](../74-theory/stable34.md#the-target-through-page-four).

The primes can be dropped. Each correction of $x$ starts at
grade 27 or later. Its stabilized Hopf image through 27 is
represented from 26 with a lift through 28 by the same comparison.
Its right product through 28 is therefore zero.

### One more layer in the stabilized power comparison

In the construction of [the finite operation](adjhopf.md#the-correction-disappears-on-stabilization)
use the same notation $I=[i,j]$, $I-k=[i-k,j-k]$ and
$b,b',A,D$. On accelerated relative groups the stabilized equality
can be read through **$I-1$**. Indeed $b=b'$ on $I-2$ by that
calculation, so $Ab=Ab'$ on $I-1$, since $A$ has shift one.
The composite
$$
                       A F(\eta_3\wedge\eta_3)
$$
is zero after sufficiently many suspensions **with the shift of
$A$ retained**. To check this, put the $N$ suspension parameters
on the output letters, as in the cited argument. The restriction
to the generating sphere with parameters is a based map
$$
                 S^{8+N}\longrightarrow
                    \Gamma_2 F(S^{3+N}).
$$
Its ordinary class is the suspension of the composite of
$\nu_4$ with the suspension of $\eta_3\wedge\eta_3$, and hence is
zero for large $N$ by stable stem five. The inclusion from weight
two is injective in this degree by the
[weight estimate](../74-rank/correction.md#weights-and-free-extensions),
since $\lceil(8+N)/(3+N)\rceil=2$ for large $N$. Thus the based
null exists already in weight two. Extend that null freely on
letters with the same parameters. At each parameter and at each
point of the null this doubles weights. The null therefore passes
to the shifted quotients compatibly, including relative stages.

It follows that $\sigma Ab=0$ on $I-1$. In $E r=D z-Ab$
one may now forget just the shift of $D$ to get
$\sigma r=\eta\sigma z$ on $I-1$. On $I-1$ the comparison
already identifies $c r=qz$, as proved in the
[return along $c$](adjhopf.md#returning-along-the-comparison).
For $z=H_2x$ at the absolute cutoff $j=29$ in particular,
$$
      (\sigma R x)|_{28}=(\eta\,\sigma H_2 x)|_{28}.
$$
Both sides are images of lifts through 29. On the right this is
the one-step lifting property of multiplication by $\eta$, and
on the left the lift is $\sigma r$. The equality therefore
transfers to ordinary one-step images. We have the alternative
test
$$
             \partial_{[29,33]}((\sigma R x)|_{28})
                =\xi(x)[T_{33}[4]] .
$$
The lower endpoint matters here. The right side would always
vanish upon adjoining layer 28 because of the
[fifth differential](../74-theory/stable34.md).

## Replay

Use the common signed diagram specified in [the calculation of
$\chi$](chi_zero.md#replay), and the separate calculation in
[the stable product test](a32early.md#replay).

    python3 -B math/75-h/chi_zero.py
    python3 -B math/75-h/a32early.py

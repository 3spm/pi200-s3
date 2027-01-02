# From 19 to 18 by ordinary connecting classes

Use the hypotheses, comparison on positive-gap images and notation
of [the two ranks](dr.md), [the lower endpoints](dr17.md) and
[the calculation at 19](rankcs.md). Take the Moore lift
$\widehat R=\widehat q H$ of [the factorization](q27.md), so $t=0$.
In $C=C_{24}$ use the basis
$$
             W=\langle\pi w,z_*,\pi u,\pi g\rangle,\qquad
             z_*=\widehat Rw,\quad \pi g=\pi v .
$$
Here $g=v+2a_4$ on the interval with 29 adjoined. We will use
the following action on ordinary lifts, with values in $C$.
For every $x$ from $X[30,37]$,
$$
  \boxed{\qquad\pi x=a\pi w+l\pi u+m\pi v
       \quad\Longrightarrow\quad \widehat R x=a z_* .\qquad} \tag{1}
$$
These pinches exhaust the image by
[the full image from 30](joint24.md#the-full-image-from-30).

For $z\in Z[18,29]$ take the ordinary connecting image of its
restriction through 23 on $[24,35]$. Define $P$ by taking all
the corresponding **pinches** in coordinates $(a,l,m)$ as
above. Thus $P\subseteq\mathbb F_2^3$ and $a=A(z)$.
Set $P_0=\{(l,m):(0,l,m)\in P\}$, viewed as a subspace of $V$.
Then
$$
 \boxed{Q_{18}[2]=Q_{19}[2]+
 \left\langle
     a\pi w+l\pi u+m\pi v,\quad a z_*
       : (a,l,m)\in P\right\rangle.}                     \tag{2}
$$
Apart from the case $\alpha=0$, $\rho=\sigma=1$,
$$
                  \boxed{K_{18}=K_{19}+P_0.}                \tag{3}
$$
In particular a new relation with nonzero $v$ coordinate
when there was none at 19 requires, and is implied by,
an **ordinary** direction in $P_0$ with $m=1$. Equivalently,
one can test for a lift from 18 through 31 with $[5]=1$ on
its obstruction at 32. Indeed $a=0$ allows a lift through
31 retaining the initial symbol, by the corrections from
[19 onward](z19lift.md), and the test at 32 then reads the
$g$ coordinate by [the relative calculation](dr20.md).
The claim here is existential, allowing all such lifts.

In all cases $r_{18}=\dim K_{18}$ and $d_{18}-r_{18}$ is given
by [the gap calculation](dr17.md). These statements concern
lower endpoint 18, with no assumption on starts before it.

To see (3), if $\alpha=1$ subtract an ordinary incoming vector
with $a=1$ furnished from 22, whose two images in (2) already
belong to $Q_{19}[2]$. If $\alpha=\rho=0$ every $a$ is zero.
Otherwise $\alpha=0,\rho=1$ and $Q_{19}[2]/K_{19}$ has rank
$\sigma$. For $\sigma=0$ the two images of a vector with $a=1$
are independent modulo $V$. For $\sigma=1$ let
$z_*+b\in Q_{19}[2]$ with $b\in V$. This choice is possible
because $B$ vanishes at 19 for $\alpha=0$, and $z_*$ has
zero top bit 1 at 30 by $t=0$. Equivalently, subtract $z_*$
to clear the bottom and use the [top reading](dr.md#the-two-tests-at-30)
on the resulting pure pinch. In this exceptional case add the
vector $b$ to the right of (3). Its choice modulo $K_{19}$ is unique.

### Three ordinary starts suffice

Modulo $K_{19}$, $P_0$ needs only the following starting masks:
$$
                  Z_{18}[2],\qquad Z_{18}[9],\qquad Z_{18}[1].
$$
Omit the last if $\alpha=0$ and $\rho=1$. For each indicated mask
take one lift with $a=0$. These exist by [the parity calculation](z19lift.md#only-one-parity-at-18)
when $\alpha=0$. When $\alpha=1$, adjust $a$ by a source from
22. Any difference at fixed initial symbol and $a=0$ lies in
$K_{19}$ by exactness.

Indeed the [connecting removals](rankcs.md#three-incoming-halves)
supply units $16,64$, and $32$ modulo $12,16,64$. The
[lift of 12](sigcross.md) through 34 contributes zero after
pinch by the terminal calculation. Unit 128 is the double of
a lift of $Z_{17}[2]$ through 18 by the same incoming calculation.
Thus on $[19,35]$ its ordinary connecting class is a double.
Its pinch in $C$ belongs to $Q_{19}[2]$ by exactness, and if
$a=0$ it belongs to $K_{19}$. These masks together with $2,9,1$
span all eight initial units. When $\alpha=0$ and $\rho=1$
the omitted mask is the unique one in this basis with $a=1$.

## The Moore lift factors through pinch

On $Q(24;25,35;36)$ the value of $\widehat R$ in $C$ depends
only on the pinch. Indeed a difference in the kernel of pinch
on $[24,35]$ is $2x$ for some $x\in X[24,35]$. Apply shifted
doubling
$$
        Q(23;24,34;35)\longrightarrow Q(24;25,35;36)
$$
both to the sphere and to the Moore parameter. As in
[the shifted calculation](half21.md#reading-a-double-through-23),
the double kills a change on the last layer and a connecting
change from 23. It lifts off 24 and extends through 36
because single layers are elementary, also with a Moore
source. Therefore this operation transfers under the
comparisons. It commutes with $\widehat R$ by applying the
operation to the same lift on the accelerated interval.
Thus with tildes denoting lifts through 35,
$$
     \widehat R(2x)=2\widetilde{\widehat R x}
           =\pi e\widetilde{Rx}=\pi(2x)=0
                       \quad\text{on }[24,35].
$$
The middle identity is the Moore formula $2= i\eta p$.
The next one uses the [relative shifted power identity](half21.md#reading-a-double-through-23).
In particular this argument does not require $x$ through 36.

## Vanishing on $g$

Use $g$ through 38 by the [second images at 38](../51-tail/#targets-at-37-38-and-39),
changing the layer 36 if necessary. The terminal $v$ lifts
through 36, so the factorization gives $\widehat Rg=\widehat Rv$
in $C$. The latter is represented on layer 35 by the primary
comparison on $X_{35}[21]$, modulo first boundaries removable
on adjoining 34. This Moore class on layer 35 lifts through 37,
since its image in $C$ does by comparison on $g$. This uses
naturality of the obstruction with target $[36,37]$.

By the [primary test](rank18cs.py) the bottom at $Y_{35}$
reads one on bits 1 and 16, and the top at $X_{35}$ reads zero
on bit 1. The bottom bit 8 therefore vanishes, since the second
differential reads the sum of bits $1,8,16$. Subtract the
connecting images from the Moore lifts of $X_{33}[1,4,16]$
through 34 as needed. The [direct check](rank18cs.hpp) gives
bottom columns $23,2,4$ with top bit 1 always zero.
This leaves a pure pinch on layer 35, lifting through 37.
By the [two-layer obstruction](../74-theory/cuts.md#two-kinds-of-temporary-doubles)
the ordinary representative restricted modulo second images
is a combination of $v$ and $2a_3$. Indeed its obstruction is
a double, hence zero or $Y_{37}[128]$. Bit 1 rules out $v$,
and $2a_3$ dies after pinch. This proves $\widehat Rg=0$.

## Proof of the vanishing on $u$

Use the [lift](eta36.md) $y$ on $Y_{32}[6]$ through 36.
Its right $\eta$ product $ey$ lifts through 37 with initial
symbol $X_{34}[6]$ as in [the products at 31](dr.md#four-fixed-involutions).
We can arrange
$$
                       ey=u\quad\text{on }[33,35].
$$
Indeed the difference of the two lifts, after choosing the null
through 34, comes from $[35,37]$. On adjoining 33 only the possible
unit $X_{35}[32]$ remains at 35 by the terminal calculation.
The [short signed test](rank18cs.hpp) lifts $Y_{33}[32]$ through
36 with no corrections. Its product on $[33,35]$ is precisely
this unit by [the secondary column](eta36.md#the-lifts-in-1).
Add that lift to $y$ if necessary.

On $[32,36]$ the comparison $R(ey)=2y$ follows by shifted doubling,
as in [the relative product argument](half21.md#reading-a-double-through-23).
Use $Q(31;32,35;36)$ then $Q(32;33,36;37)$, so this equality
does not require $y$ through 37. Since $u$ and $ey$ agree
on $[33,35]$, their difference through 37 there comes from
$[36,37]$. By naturality its $R$ image through 36 is terminal,
with bit 8 zero by [the primary row](rank18cs.py).
Use $Q(32;33,36;37)$ also for this comparison.

After adjoining 31, $2y$ vanishes through 35 by the
[relative Moore extension](dr.md). Equivalently choose the
Moore extension with bottom $y$ and a null through 35 on
$[31,35]$. Its top at 31 has even parity by the $Y_{33}[8]$
test there. This applies also after the change on $Y_{33}[32]$.
By [the shared Moore test](../74-rank/shared.md#a-common-representative-of-the-last-double),
the resulting terminal symbol of $2y$ at 36 has bit 16 zero.
It belongs to the second kernel. Indeed $2y$ extends through
38 because the double on $\pi_{198} B[37,38]$ is zero by the
$Sq^1$ check on $T_{37}$. Keep the chosen null through 35
on taking this lift by exactness. The [second kernel at 36](../52-high/#targets-through-grade-36)
therefore gives bit 8 zero as well.

It follows that $Ru$ on $[31,36]$ is represented at 36 with
bit 8 zero. This time the class has a long lift, so this
symbol is a raw cycle. By the same raw bound at 36 it can be
cleared by $X_{33},X_{34}$. Consequently $Ru$ on $[34,36]$
is the connecting image of some $f\in X[31,33]$.

The class $f$ has a Moore extension on $P_{200}$ through 33.
Indeed the only possible top entries through 33 are on
$X_{33}[32,64]$, cleared by $Z_{31}[4,8]$. The same joint
projection reads the two entries of the connecting image at 34
as
$$
          [32]Y_{34}=[2]X_{34}=[1]f_{31}.
$$
The [signed check](rank18cs.hpp) includes all bottom and auxiliary
changes, verifies minimality of the contributing inputs,
incomparability of the reached outputs and direct or empty intervals
across. Hence these choices are valid for the given $f$.
The two readings on $\widehat Ru$ are both one by
[the primary comparison](rank18cs.py). There is no first
ambiguity on either reading by the same signed test.
Subtract the connecting image of the Moore extension on $[34,37]$.
It vanishes on adjoining 31, kills the bottom through 36, and
kills bit 2 of the top at 34.

The result through 36 is a pure pinch $\pi x$. This $x$ lifts
through 37 because its obstruction has trivial pinch there
and pinch is injective on one elementary layer. Since the
second kernel at 34 with bit 2 zero consists of second images
from 32, remove that symbol. The remaining symbol at 35
vanishes after pinch by the terminal calculation. This proves $\widehat Ru=0$, completing (1).

## Proof of the image formula

By [the relative description](dr17.md#restrictions-of-the-connecting-image),
an element of $Q_{18}[2]$ is given by a Moore map on $[18,29]$
with $\xi i^*=0$. The bottom symbol lies in
$\langle1,8,16\rangle$ at 18. The lifts of $Z_{18}[1,4,8]$
through 29 have primary $R$ images $17,24,16$ spanning this
space. Subtract $\widehat Rz$ for a combination $z$ of these
lifts as in [the lower endpoint argument](dr17.md#through-19-and-18).
This operation preserves $\xi i^*=0$. Lift the remaining bottom
off 18 and take its [relative Moore extension from 19](h30B.md#removing-starts-from-18-on).
The difference on $[18,29]$ is a pure pinch from $Z[18,29]$.
Thus, modulo $Q_{19}[2]$, only pinches and $\widehat R$ images
of ordinary connecting classes occur, and all are allowed.

Here $\widehat R$ commutes with taking these connecting classes.
Use the image from 18 through 28 of lifts through 29, adjoining
17, and the image from 30 through 35 of lifts through 36,
adjoining 24, as in [the connecting comparison](h30xi.md#passing-the-obstruction-through-coevaluation).
Changes coming from 17 extend over the entire tail and a change
at 29 cannot affect the restriction through 23.

By (1) the two contributions for each $z$ are precisely those
in (2), proving the formula.

Run `python3 -B math/75-h/rank18cs.py` at the root.

# A restriction on the five-sphere sources in filtration 25

Use the hypotheses and coordinates of the [terminal test](v.md)
and [finite EHP comparison](../74-theory/finite.md). Write
$T,Y,X,Z$ for the ordinary three-sphere layers in degrees
$198,199,200,201$, $C(n,s)$ for the five-sphere second page in
absolute degree $n$, and $\sigma$ for stabilization.

Suppose $c\in C(201,25)$ lifts through layer 30. Then
$$
   \boxed{\sigma c=0\pmod{\text{incoming images in } S(196,25)}.}
                                                               \tag{1}
$$
Consequently the five-sphere symbol $H v\in C(200,34)$ of
$v=X_{35}[21]$ cannot be hit through the ninth differential.
In particular the terminal pinch is nonzero on the larger interval
$P[26,35]$. The argument does not evaluate the ninth differential
on arbitrary stable classes.

## Two relative observations

Work on the accelerated tower, suppressing the adjunctions.
The sequence $A\to B\to C$ denotes the fibre sequence with
$A,B$ the three-sphere towers and arrows $J,H$. Index both ends
by their usual layer and shift the middle one up by one. Thus at
a cutoff $j$ the sequence is
$$
             A_{\le j}\longrightarrow B_{\le j+1}
                       \longrightarrow C_{\le j}.
$$
The same convention applies to intervals. On the homotopy of
individual layers we have a short exact sequence. The boundary
$\phi$ on page two is the connecting map for the corresponding
first complexes. In particular
$$
 C(201,25)\xrightarrow{\phi}Y_{26}\xrightarrow J X_{27}
$$
is exact, and $\ker\phi$ is the image under $H$ of $Z_{26}$.

On a class lifting through an interval $[s,t]$, take the fibre
boundary on the interval and lift off layer $s$. This is possible
because that boundary vanishes on layer homotopy. The next symbol
modulo first boundaries is $\phi$, by the
[two-layer description](../74-theory/j34.md).
The same description commutes with $d_2$. Indeed, for a first
cycle lifted through $s+1$, take its obstruction on the tail
starting at $s+2$. Its fibre boundary lifts off $s+2$, so the
boundary of the original lift extends through $s+2$. The
obstruction at $s+3$ reads $\phi$ on the original obstruction.
Changing the earlier lifts adds only first boundaries. This is
also the filtered boundary argument applied to the square of
cutoff and fibre maps. Right composition by $\eta$ commutes with
all these comparisons in its shifted filtration.

We use the same square in the other direction. Take $x$ in degree
200 on $A$ through 24, and let $b$ in degree 201 on $B$ through
27 agree with $Jx$ through 25. The equality and the canonical null
of $HJ$ give $H b$ a null through 24. Retain this null to get
$$
              z\in\pi_{201} C[25,26].
$$
Its boundary in $\pi_{199} A[25,26]$ is, up to sign, the
obstruction of $x$ to lifting through 26. To see this, represent
the global fibre by pairs consisting of a point on $B$ and a
path trivializing its image on $C$. The extension of the first
coordinate is $b$. Extending the path from the smaller cutoff
is precisely the problem represented by $z$. Its boundary
therefore measures the stated obstruction. In particular if
$x$ already lifts through 25, $\phi[z_{25}]$ is its obstruction symbol
at 26. In this formulation $x$ need not
represent a nonzero absolute class. When working absolutely a
choice of lift of the obstruction off 25 is needed, and changing
that choice adds a first boundary.

## The first test on the adjacent input

The symbol $y=\phi c$ lifts through 30. The
[grade-26 tests](../49-targets/ranks.hpp) use at most layer 30
and bound the space of such symbols by three dimensions. The
[second and third images](../57-moore/survival.md) already give
three, so
$$
                y\in\langle4,16,32\rangle\subset Y_{26}.
$$
In fact $16$ itself has a preimage $c_{16}$ lifting through 27
with zero stabilization. Choose $\beta\in C(200,24)$ with
$\phi\beta=T_{25}[32]$, using $J T_{25}[32]=0$. Put
$c_{16}=\eta\beta$, where $\eta$ denotes right composition.
The primary product on this unit is $Y_{26}[16]$. Its $d_2$
vanishes by the following calculation. The second column on
$T_{25}[32]$ is zero, hence $d_2\beta$ is $H$ of a class on
$Y_{27}$. All primary right products on $Y_{27}$ land in
$\langle X_{28}[8]\rangle$, and this unit is $J Y_{27}[4]$.
It follows that $d_2 c_{16}=0$. Every column of the primary
stable product $S(195,24)\eta$ vanishes by the
[signed calculation](hopf.hpp).

Represent $y$ by a connecting class. Take a linear combination
$x$ of the lifts of $X_{23}[1], X_{23}[8]$ through 25 and a
correction on $X_{24}[2]$. Their obstructions at 26 are $4,32$
modulo $16$, and $16$ respectively. Choose the coefficients to
give $y$ exactly. In the next argument retain $x$ on the
relative interval $[23,25]$ and write $y'$ for its obstruction
on the tail from 26.

On the primary page $J X_{23}[8]=0$ and $J X_{23}[1]$ is zero or
$Z_{24}[8]$. The latter possibility is excluded by $d_3$.
Indeed $J$ kills $Y_{26}[4,16]$, whereas the third column of
$Z_{24}[8]$ has bit 1 on $X_{27}$ and every second image misses
it. Thus $Jx$ begins at 25 after a first boundary has been
removed. Such a removal uses a connecting class from 23, which
extends over the tail and does not change the next obstruction.

Let $p$ denote this symbol at 25. We claim
$$
                       p\in\langle5,8,32\rangle.               \tag{2}
$$
Its second column at 27 is zero by $Jy=0$, so $p$ is in the
span of $1,4,8,32$. Its third column at 28, modulo the second
images from 26, has bit 1 equal to the sum of bits 1 and 4 of
$p$. But on $B[27,28]$ this obstruction is $J y'$ by naturality.
To bound the latter, lift $c$ through 27 and apply the fibre
boundary on $[25,27]$. It starts at 26 and its $J$ image vanishes
on $B[26,28]$. It agrees with $y'$ at 26 modulo first boundaries.
After removing such a boundary, the remaining difference at 27
can only change the last symbol by $J Y_{27}$, which has bit 1
zero. A class supported at 28 which vanishes on $B[26,28]$ is an
incoming class through page two. These images from $Z_{26}$
are spanned by 2. This proves (2), including the effect of
choosing the lift off the initial layer.

In particular $J X_{24}[2]=Z_{25}[8]$. The primary calculation
allows an extra bit 4, and (2) applied to $x=X_{24}[2]$ with
$c_{16}$ rules it out. Only the lift through 27 was used for (2).

## Correcting the obstruction at 28

In the accelerated interval $B[25,27]$ one can use a lift
$b_8$ of $Z_{25}[8]$ to change the obstruction at $X_{28}$
by exactly 8 on the second page. Its stabilized Hopf image
through 25 vanishes already on the interval $S[24,25]$.
Here is the argument keeping track of the terminal correction.

Choose $q$ on $A[24,25]$ leading on $X_{24}[2]$. Then $Jq$ on
$B[25,26]$ has obstruction at 27 given by $JY_{26}[16]$, zero
on the second page. A change at 26 removes the first boundary,
giving $b_8$ through 27. Its third column is 8 modulo the second
image spanned by 2. If needed, add a lift of $Z_{26}[1]$ through
27 to remove 2. Any remaining first boundary is adjustable at 27.

This choice agrees with $Jq$ through 25. Use the second relative
observation above with $q|_{24}$. The resulting class on
$C[25,26]$ has symbol mapping by $\phi$ to $Y_{26}[16]$, so it
differs from $c_{16}$ on that page by $H Z_{26}$. Both have
zero stabilization by the preceding test and the
[primary comparison](hopf.py). The possible first boundary at
25 vanishes on $S[24,25]$. This argument allows a change at 26
which need not itself be a first cycle.

## Reading the stabilized preimage

The [right product from 23](../60-incoming32/#an-eta-product-from-grade-23)
gives a class $b_5$ through 27 on $Z_{25}$ with bits 1 and 4
both one. It starts at 25, and its second column vanishes.
The same calculation supplies a connecting class $b_{32}$
with symbol 32. Modify $x$ by $X_{24}[2]$ if required, and
modify $c$ by the same multiple of $c_{16}$. Then the resulting
symbol (2) agrees with a combination $b$ of $b_5,b_{32}$.
Its absolute class agrees with $Jx$ through 25. Indeed all
first boundaries used to match the representatives become
zero in that group.

Use the second relative observation with this $b$ and the
restriction of $x$ through 24. We obtain $z$ on $C[25,26]$ with
$\phi[z_{25}]$ the modified $y$. Thus $[z_{25}]$ differs from
the modified $c$ by $H Z_{26}$, whose stabilization is zero
by the primary comparison.

The absolute class of $\sigma H b_{32}$ is zero. For $b_5$ use
$\sigma H b_5=\eta\,\sigma H x_5$, with $x_5$ the lift of
$X_{23}[12]$ in the cited calculation. We detail the interval
used to remove the initial layer of this product. The
[primary comparison](hopf.py) gives
$$
       \sigma H X_{23}[12]=0,\qquad
       \sigma H Z_{25}[5]=\sigma H Z_{25}[32]=0.
$$
It also vanishes on $Z_{25}[8]$ since this is $J X_{24}[2]$.

Use the [relative image groups](../66-hidden19/#retaining-three-layers)
$Q(21;22,24;25)$ and $Q(22;23,25;26)$ on the stable sphere.
The first contains $\sigma H x_5$ and the second contains its
right product by $\eta$. In the first group choose a representative
starting at 23 by the vanishing on $X_{23}[12]$. Its product
starts at 24 with at most bit 4, the only primary right column
from $S(195,23)$. But in the second group the same class is
$\sigma H b_5$, whose symbol at 24 is zero by the three
vanishings on $Z_{25}$. The only incoming images at 24 from
22 or later are second images in $\langle1,2,16\rangle$ by the
[sphere columns](v.hpp). Hence bit 4 also vanishes before
taking the quotient.

In the minimal stable tower use the constant auxiliary null on
the cone of $\eta$ at the initial layer. Every interval from
$S(195,23)$ and $S(195,24)$ to $S(196,25)[2]$ is direct or
empty, and every corresponding $Sq^2$ entry vanishes in the
[signed test](hopf.hpp). The preceding primary obstruction
has just been shown to vanish. Thus the product admits a
representative at 25 with bit 2 zero. In more detail the cone
calculation keeps the given bottom lift, with zero auxiliary
input at 23. A change on the auxiliary cell at 24 has zero
first scalar, and every correction to the bottom at 24 is
included in the test. Passing to absolute groups can add an
earlier incoming symbol at 25. This is why the conclusion in
(1) is taken modulo the incoming images.

Consequently the test on $\sigma c$ is zero modulo incoming
images. For a lift through 30, the only direction that could
remain in $S(196,25)$ modulo incoming images is bit 2, by
[the stable source reduction](v.md). Hence (1) follows.
A ninth incoming on $H v$ would have this kind of source,
contradicting the nonzero stabilized image through page eight.
The same relative argument as in [the terminal test](v.md),
using $H$ before stabilization, now applies one layer farther
down, to $P[26,35]$.

## Replay

Run `python3 -B math/75-h/hopf.py` at the repository root. The
test uses the ordinary chart of §44, the left product and
stabilized Hopf comparison equations of §74, and a short signed
stable interval. The third column from $X_{23}[8]$ uses the
[additional signed check in §44](../44-doubling/through28.md).

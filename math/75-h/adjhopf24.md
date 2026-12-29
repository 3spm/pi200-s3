# Stabilization of a partial lift from degree 199

Write $S(k,s)$ for the stable sphere second page, $Y,X,Z$ for
the ordinary three-sphere layers in degrees 199 to 201 and $C$
for the five-sphere group. Use the [finite EHP hypotheses](../74-theory/finite.md),
[the early right product table](../74-theory/r21.md#the-early-columns-and-the-right-product)
and the hypotheses of [the stable terminal test](v.md).

Take a degree-199 class $y$ starting at layer 21 and defined
through 29. Its stabilization in stem 196 vanishes on $[19,24]$.
Consequently if a class $x$ in degree 200 through 28 has obstruction
$Y_{29}[4]$ and $Rx$ vanishes through 19, then a differential
$$
              d_9 S(196,25)[2]=S(195,34)[3]
$$
is necessary. This is a statement about a sphere differential.
The [five-sphere test](hopf.md) concerns a source starting at 25
before stabilization.

## A lift through the fibre

First $Jy$ vanishes on $[20,25]$. Indeed the primary $J$ on
$Y_{21}$ is zero, so choose a representative starting at $X_{23}$.
It lifts through 26, hence has symbol in $\langle2,12,16\rangle$
by [the two scalar tests at 26](../54-grade23/#what-has-to-be-ruled-out).
The early right product table gives $ey=0$ on $[20,25]$.
This uses only the tests through 27 on the bottom and the
prescription of auxiliary inputs from grade 20 cancelling the
product through 25. The last equation $d=a+c$ of that calculation
is unnecessary.

By naturality in the suspended parameter, $eJy=Jey$ on $[21,25]$.
One can use [the relative image groups](../66-hidden19/#retaining-three-layers)
throughout. For $ey$ take the product from $Q(19;21,24;25)$ to
$Q(20;22,25;26)$ and then apply $J$. Switching the order agrees
on the retained interval by associativity, as in
[the late comparison](../74-theory/a29.md#retaining-the-correction).
The product $eJy$ has zero primary column into $Z_{24}$. With
zero auxiliary input at 23 its two tests at $Z_{25}[1,4]$ both
read bit 4 of the symbol at $X_{23}$. A different null from
layer 21 cannot give the pair $(1,1)$ by
[the six projections of §54](../54-grade23/#the-two-coordinates-at-25)
with all earlier inputs zero. Hence the coefficient on 12 is zero.

The remaining units $2,16$ are third images from $Z_{20}$.
Remove them, then remove grades 24 and 25 by
[the page check of §44](../44-doubling/#identifying-the-page).
Only sources at 20 or later are needed. Indeed the two pages are
exhausted by the fourth and fifth differentials, respectively,
and $Jy$ lifts through 30. This proves the relative vanishing.

Use finite EHP on the three-sphere interval $[20,25]$ in the
middle and on $[19,24]$ on either side. It supplies
$$
                 c\in C(201,[19,24]),\qquad \phi c=y.
$$
The vanishing just proved transfers on the image of lifts from
$[22,30]$ into $[20,25]$. Take the representative of $y$ in
the accelerated tower starting at 21. On restricting $c$ through
20 the primary $\phi$ of its symbol at 19 is zero, since the
given lift $y$ is zero on $[19,20]$. By
[algebraic EHP](v23.md#the-connecting-symbol) this symbol comes
from $H Z_{20}$. The primary stabilization of $H Z_{20}$ is
contained in $\langle16,64\rangle$ in $S(196,19)$.

By the [finite power formula](../74-theory/power.md),
$2\sigma c=\pm\sigma U y$ where $U=H_1\widetilde\eta$.
We have $\sigma U y=\pm\sigma y$ on $[19,24]$. Indeed
[the correction formula](../74-rank/correction.md#the-three-colours-in-the-hopf-insertion)
gives $U=1+\epsilon B_2 H_2$ where the stabilized letter of
$B_2$ acts by $\eta^2$. By
[the finite stabilization comparison](adjhopf.md) on $[21,29]$,
$\eta^2\sigma H_2 y=\eta\sigma R y=2\sigma y$ after restriction.
The last identity is the shifted power formula on the image
groups. Since $4y=0$, either choice of $\epsilon$ gives the claim.

## The stable double

We now have
$$
                   \sigma y=2w\quad\text{on }[19,24],
           \qquad w_{19}\in\langle16,64\rangle .
$$
Here $w$ comes from $\pm\sigma c$. To transfer this statement
one may retain $w$ only through 23, as an image from 24,
and take a lift through 24 in the minimal tower. Doubling kills
the last layer and the result lifts one step farther. At the
lower end one may enlarge the interval to start at 18 when
transferring $w$ and recover a representative from 19, since
a connecting change from 18 doubles to zero. The initial
symbol at 19 is unchanged in page two. Thus the
[relative doubling comparison](v.md#stable-image-and-the-relative-comparison)
applies.

The early right product table excludes bit 1 at $Y_{21}$ and
the primary stabilization on the other units is zero. Choose a null
of $2w$ through 21 on $[19,21]$. Use the mod-two Moore source
with bottom in stem 196 and auxiliary inputs in stem 197.
Write $w_{s,j}$ and $u_{s,j}$ for the bottom and top coordinates.
The [signed check](adjhopf24.hpp) gives the following successive
projections.

| Output in the stable sphere | Value |
|---|---|
| Stem 196 at $21[4]$, $21[16]$ | $w_{20,1}$, $w_{20,8}$ |
| Stem 195 at $24[2]$ | $w_{21,1}$ |
| Stem 196 at $22[1]$ | $0$ |
| Stem 196 at $22[4]$, $24[4]$ | $w_{20,16}+w_{21,4}+u_{19,16}$ on each |
| Stem 196 at $23[4]$ | $0$ |

The first row uses $w_{19}\in\langle16,64\rangle$. After the
first row vanishes, the second uses the ordinary bottom, which
lifts through 24. After it too vanishes, the last three rows
are one projection on the Moore source. For each projection
all contributing inputs are incomparable and the outputs are
incomparable. Every interval across is direct or empty. This
uses the [common projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
with the given bottom. In particular the last test at 24 is
valid when the null has been continued through 23.

The symbol of $2w$ at 22 thus misses bit 1. Remove 2 and 8
by the second images from $S(197,20)$. To remove 4 use the direct
third column of $S(197,19)[16]$, which is 6 with zero preceding
column. This extends the null through 22. At 23 the test on bit 4
vanishes. The [source reduction](v.md#the-next-three-possible-sources)
removes every other allowed unit since $\sigma y$ lifts through
27. Extend the null through 23. The value at $24[4]$ must now
be zero because $22[4]$ is zero for this same null. Again the
other possible units are second images by the cited source
reduction. This proves the assertion through 24.

## Application to the prefix

For a proposed source $x$ of $Y_{29}[4]$, $Rx$ admits a lift
through 29 as in [the prefix proof](adjhopf.md#an-additional-direction-in-the-early-image-of-r).
If it vanishes through 19, saturation removes the whole symbol
at 20 by [the early calculation](adj199.md#the-image-under-the-right-hopf-product).
Hence its stabilization vanishes through 24 by the result above.
Its stable connecting class on $[26,34]$ has the terminal symbol
$S(195,34)[3]$ by [the relative obstruction](adjhopf.md#the-relative-obstruction-at-29).
This forces a ninth source at filtration 25, since on adjoining
that layer the connecting class becomes zero. The possible symbol
is exactly 2 modulo earlier images by the stable source reduction.

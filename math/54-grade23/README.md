# The last possible double or extra boundary at 23

With the [ordinary grade model](../../data/baseline_787/transfer/jumps.py),
the [signed and finite-source hypotheses](../45-no15/) and the same
comparison and convergence assumptions as in [§51](../51-tail/), we get
$$
                         \boxed{c_{23}+i_{23}=0.}
$$
In particular no double starts at 23. The full incoming image there
consists of the two third boundaries already counted. This removes
18 of the [119 pairs](../53-joint/), leaving **101**.

Write $T,Y,X,Z,W,V$ for the layers in stems $198,\ldots,203$,
respectively. Brackets on inputs specify binary masks, added by XOR.
On outputs they denote dot products with the indicated masks. Thus
$[3]$ on an output is the sum of the coefficients on bits 1 and 2.

## What has to be ruled out

The [scalar tests](x23.hpp) on $Y_{26}[4,32]$ read the two functionals
$[1]$ and $[12]$ on $X_{23}$. There are no later corrections to either
test. The five-dimensional input therefore has raw final cycles in
$\langle 2,16,12\rangle$. The second image from $Z_{21}$ is zero.
The third columns of $Z_{20}[1]$ and $Z_{20}[8]$ give 2 and 16.
These two columns are already charged in the grade model.

As in [the raw inverse-image argument](../34-doubling/#which-symbols-pass-a-test),
take an actual $x$ with $2x$ zero through 22 and fix a representative
of $2x$ on the tail from 23. The null through 22 specifies this
representative. This includes the case $x=0$ with a possibly nontrivial
choice of null, accounting for every incoming boundary. It suffices to
exclude a representative with bit **4** at 23.

Use the [normalization at 12](../39-nu/#extending-a-normalized-half)
to take $x$ starting at 13. The actual involution with symbol 3 removes
that direction at 12. The other direction, when present, doubles to 68
at 14. Write $P=S^{200}\cup_2 e^{201}$. The chosen null is an extension
$m$ of $x$ over $P$ through 22. Its bottom restriction can be fixed
throughout. There is no possible earlier top input below 12. By the
[actual lift of the first top unit](../prime2-dec20/low/) we may
subtract its pinch to leave only 0 or $Z_{12}[2]$ on top at 12.
This preserves the prescribed obstruction.

Let $C:S^{202}\to P$ be a coextension of $\eta$, so its pinch is
$\eta:S^{202}\to S^{201}$. Such a coextension exists since $2\eta=0$.
We study $w=mC$. The following two computations of its obstruction at
25 will be incompatible if bit 4 is present.

## The obstruction forced by the double

Relative to grades 23 through 25 the obstruction of $m$ is the pinch
of the chosen representative of $2x$, up to sign. This is the
[Moore extension argument](../52-first/#passing-to-an-actual-double)
with the three grades taken as one fiber. The bottom is prescribed
on all three grades, and the remaining problem is to extend its
degree-two null. After precomposition by $C$ the obstruction is
therefore the $\eta$ product of that representative.

The primary $\eta$ columns from $X_{23}$ to $Z_{24}$ are all zero,
so $w$ can be extended through 24. For this choice of extension the
obstruction at $Z_{25}$ on bits $(1,4)$ is
$$
                             (1,1)\,[4]x',
$$
where $x'$ denotes the prescribed symbol of $2x$ at 23.
Indeed [the last tests in the checker](end23.hpp) read the direct
$Sq^2$ coefficients on the cone of $\eta$. There are no intervening
cells. Choose zero auxiliary input in stem 202 at 23. Neither an
$X_{24}$ correction nor a stem-202 correction at 24 reaches the two
tests. This constructs one extension with precisely the required
obstruction, which is all we need.

## The low coordinates of the coextension

In the cone of $C$ the successive operations are $Sq^1$ and $Sq^2$.
From the bottom to the last cell $Sq^2 Sq^1$ is nonzero and
$Sq^3=Sq^1 Sq^2$ vanishes. As in [§15](../15-prime2-comparison/),
this reads the $\xi_2$ coefficient, index 1 in operation degree three.
The inputs in stems 201 and 203 use $Sq^2$ and the scalar, respectively.
The latter inputs specify choices of null.

Use the [early check](universal.hpp) and choose zero initial
stem-203 coordinate. Composition is zero on the single layer.
The separate tests on every $W_{13},W_{14}$ cell vanish, so choose
a single null through 14. At $W_{15}$ the first four bits vanish.
Each list below has sum zero on every allowed input.
$$
\begin{gathered}
 X_{16}[4],\ X_{16}[8],\ W_{15}[64],\\
 Y_{17}[2],\ X_{16}[4],\ X_{17}[2],\
 W_{15}[32],\ W_{16}[1],\ W_{16}[8],\\
 Y_{17}[2],\ W_{15}[16],\ W_{16}[1],\ W_{17}[3],\\
 W_{17}[4].
\end{gathered}
$$
For each list the outputs are incomparable, as are the contributing
inputs of the three possible stems, with the restriction at 12.
Every interval across is empty or direct. Use the
[common projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
on their downward closures. Obstructions in stems 199 and 200 vanish
since $m$ lifts. On each indicated $W$ coordinate there is no earlier
stem-202 predecessor from grade 15 on. Thus the null through 14
suffices to read all these coordinates, including the ones above
the leading grade. The projections are additive for classes with that
null, viewed in the relative interval from 15.

Write $w_{s,j}$ for the resulting coordinate on bit $j$. We have
$$
\begin{aligned}
 w_{15}&\in\langle16,32\rangle,\\
 w_{16,8}&=w_{15,32}+w_{16,1},\\
 w_{17,1}+w_{17,2}&=w_{15,16}+w_{16,1},\qquad w_{17,4}=0 .
\end{aligned} \tag{1}
$$

## Removing the early symbols

We can subtract any relative $W$ lift through 25 without changing
the prescribed obstruction at 25. Here are the five lifts we use.
The [two $\eta$ products](eta.md) give the first row. The
[three $\nu$ products and connecting class](lifts.md) give the rest.
The order of the columns matters because an entire grade is cleared
before reading the next unrestricted symbol.

| Source | $W_{15}$ | $W_{16}[1]$ | $W_{16}[8]$ | $W_{17}[3]$ | $W_{17}[4]$ |
|---|---:|---:|---:|---:|---:|
| Two $\eta$ products starting at $X_{12}[2]$ | 16 | 0 | 0 | 1 | 0 |
| $\nu$ from $Y_{14}[32]$ | 32 | 0 | 1 | 0 | 0 |
| Boundary from $V_{12}[2]$ | 0 | 1 | $\tau$ | $\tau$ | 0 |
| $\nu$ from $Y_{15}[20]$ | 0 | 0 | 1 | 1 | 0 |
| $\nu$ from $Y_{15}[1]$ | 0 | 0 | 0 | 0 | 0 |

Use the first two rows to clear $W_{15}$. By (1) the bit at 1 and
the bit at 8 of $W_{16}$ now both equal $W_{17}[3]$. Use the third row
to clear bit 1. The remaining bit at 8 still equals $W_{17}[3]$ for
either value of $\tau$. Use the fourth row to clear both. The second
differential to $Z_{18}[64]$ reads $[7]$ on $W_{16}$, so in this
four-dimensional layer the remaining symbol is 0 or 6. The last row
has precisely symbol 6 and removes it.

By exactness we now have a lift starting at 17, with equal bits 1 and
2 there and bit 4 zero. These are its literal bits since no earlier
$W$ corrections from 15 occur in their projections. The
[scalar test](end23.hpp) at $Z_{21}[2]$ reads only $W_{17}[1]$.
The initial symbol thus belongs to $\langle8,16,32\rangle$.

## The two coordinates at 25

For this normalized lift through 24 use the six outputs
$$
             Z_{22}[2,4],\quad Z_{23}[2,32],\quad Z_{25}[1,4].
$$
Take all stem-202 predecessors after 17 and the allowed ones at 17.
The [checker](end23.hpp) again verifies both antichains and direct
or empty intervals. Hence a single set of corrections $h_{s,j}$
works on all six outputs. The first four rows must vanish.

The tests on $Z_{22}[4]$ and $Z_{23}[2]$ give $h_{19,2}=h_{18,1}=0$.
On the remaining units write
$$
\begin{aligned}
 A&=h_{18,4}+h_{18,8}+h_{18,16}+h_{20,1},\\
 L&=A+h_{18,32}+h_{19,1},\qquad N=A+h_{19,16}.
\end{aligned}
$$
The other tests at 22 and 23 give $L=N=0$. The pair at 25 reads
$$
                  \alpha L+\beta N+(q,1+q)h_{19,1},
$$
for two binary columns $\alpha,\beta$ and a scalar $q$. Indeed the
checker subtracts the two columns from $W_{18}[32]$ and $W_{19}[16]$
with coefficients $L,N$. The sole remaining column has coordinate
sum one. This rules out $(1,1)$ and proves the claimed exclusion
of bit 4 at $X_{23}$.

## Reproduction

Run `python3 -B math/54-grade23/replay.py` from the repository root.
The [driver](replay.py) also accepts `--window early` or `--window late`.
It runs the following two signed calculations in sequence. The late
run also performs the [joint test at 21](../55-joint21/).

| Window | Stems | Grades | Primary columns | Arrows | Maximum span |
|---|---|---|---:|---:|---:|
| [Early](early.hpp) | 182–212 | 9–22 | 1,432 | 37,014 | 7 |
| [Late](late.hpp) | 185–209 | 11–28 | 1,796 | 30,594 | 10 |

Use the [finite stable replacement](../23-prime2-compression/compression.md#stable-layers)
on grades 9 through 28 with $D_s=235-(s-9)$ and final cutoff 216.
The early run uses [the inputs of §45](../45-no15/). The late run
restricts the same files together with [the grade-28 files](../44-doubling/through28.md),
checking agreement on their overlap. The first file supplies the
arrows from grade 17 to 18. Primary products are checked through
degree 21 in the late run. The secondary equations go through degree
20 and the configured widths at spans 2 through 10 are
$18,16,14,12,10,8,6,4,2$. Only scalars are needed at span 10. Use the [longer signed equations](../42-two-obstructions/#longer-signed-equations).
All the low $W$ projections are taken in the early run. The only
two-grade boundary coordinates needed in both runs are identified
[explicitly](eta.md#compatibility-of-the-two-projections).

The [integer certificates](../../data/duals_grade23.json) now give
$a+b\ge21$, $b\le7$ and $a\ge b+8$, among the bounds checked by
`python3 -B data/bounds_current.py`.

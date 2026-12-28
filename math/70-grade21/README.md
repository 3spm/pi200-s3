# Two vanishing ninth differentials

Use the signed tower, finite-source, Moore comparison and convergence
hypotheses of [§60](../60-targets15/) and [§65](../65-incoming34/).
Write $Y,X,Z$ for the ordinary layers of stems 199, 200 and 201.
We obtain
$$
 d_9\big|_{X_{21}}=0\ \text{in }Y_{30},\qquad
 d_9\big|_{Z_{23}}=0\ \text{in }X_{32}.
$$
In particular the raw symbol $X_{21}[18]$ lifts over the entire tail
and $z_{21}=3$. The symbol may still be a boundary. Any additional
boundary at $X_{32}$ must have source in grade **22 or earlier**.
The loss at 23 equals a sixth differential in stem 189 and also
an eighth differential into grade 30. In particular
$$
                  i_{30}\ge 1+z_{23},\qquad c_{30}+z_{23}\le1 .
$$
These restrictions alone do not change the projected list of pairs.

## A three-cell comparison

A bracket on an input is a binary mask. For individual cells in the
signed order let $D(x,y)$ denote the direct scalar entry, with zero
for an empty interval. The following value is in the common
coordinates of this computation.
$$
                  v=D(X_{25}[1],Y_{29}[8])=1.
$$
There is already an incoming second image on 8. We need the value
before taking the quotient by that image.

Take $K$ obtained from $S^{195}$ by attaching cells of dimensions
196 and 197 along $2$ and $\eta$ on the bottom sphere. Its two
positive Steenrod entries are $Sq^1$ and $Sq^2$ from the bottom.
As in the [three-cell comparison](../60-products15/), apply the
[normalized filtered map](../57-moore/) with parameter $K$.
The target source is the smash of the desuspension of $K$ with
the two-cell Moore spectrum in degrees 0 and 1. Number its cells by
$2j+k$, where $j=0,1,2$ is the cell of $K$ and $k=0,1$ is the new
Moore cell. The degrees are $194,195,195,196,196,197$.

Use bottom inputs $U(195,26)[24]$ and $U(195,27)[20]$. In their
upward closure all obstruction cells through grade 29, together
with bits 1 and 8 on the bottom at grade 30, form an antichain.
The two input masks are supported on an antichain. All intervals
across are direct or empty. The [stage check](stage.hpp) verifies
zero sums on every one of the indicated outputs, using $1,Sq^1,Sq^2$
on the three components. The [direct lift argument](../60-incoming32/#direct-columns-and-partial-lifts)
therefore gives a lift through 29 with these two bottom bits of its
connecting class zero at 30.

The [primary comparison](comparison70.py) gives the following image
of the initial symbol at 26, in cell order.
$$
                         (8,50,42,4,4,0).
$$
Use as test at 30 the sum of bits 1 and 2 on both cells 3 and 4.
The pullback is bit 1 on the bottom plus an unspecified multiple
of bit 8 there. Its other two components vanish. The check uses
the degree-two block of the comparison and the same normalization
$t$ as [§58](../58-grade15/). It retains the full family of primary
solutions. The sixth coordinate at 26 is immaterial since neither
tested cell is at or above its dimension.

On the image side allow **all** corrections after 26. In the
projection to the tested outputs, all input predecessors form an
antichain, and the intervals across are direct or empty. Cartan gives
$Sq^2$ from cell 0 to each tested cell. These two columns cancel.
Cells 1 and 2 reach cell 3 by $Sq^1$, cells 3 and 4 each have their
scalar column, and cell 5 has no contribution. The resulting sum
on the initial symbol is $1+v$. Every correction has zero sum.
This calculation is made before adding the new equation to the
signed solver. Naturality on the lift through 29 forces $1+v=0$.

## The common projection at 26 and 30

Replace unit 16 at $X_{21}$ by the old mask 18, unit 4 at $X_{23}$
by 12, and unit 4 at $Y_{28}$ by 6. The labels below use the new
coordinates. Take a lift of $X_{21}[16]$ through 29, available
by [§64](../64-eta21/). As there, the first two tests $Y_{24}[4]$
and $Y_{25}[1]$ force the coefficients of $X_{22}[2]$ and
$X_{22}[1]$ to vanish in that order. The grade-22 inputs have
no predecessor among the allowed initial units.

The [joint check](check.hpp) leaves the following rows, including
every later correction. The two outputs are incomparable, the
input predecessors form an antichain and each interval across
is direct or empty. Thus the [same coordinates](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
apply to both rows.

| Output | $X_{21}[16]$ | $X_{22}[8]$ | $X_{23}[4]$ | $X_{23}[8]$ |
|---|---:|---:|---:|---:|
| $Y_{26}[32]$ | 0 | 1 | 0 | 1 |
| $Y_{30}[1]$ | 0 | $\alpha+\beta$ | $\alpha$ | $\beta$ |

Consequently the last bit is a multiple of $\alpha$. On a lift
starting at $X_{23}[4]$ through 29, the same table reads exactly
$\alpha$. Such a lift exists by [§60](../60-incoming32/#an-eta-product-from-grade-23).
Adding it when needed clears the last bit for the lift from 21.
The raw space at 30 is $\langle 3,16\rangle$ and 16 is a second
image. This proves the first vanishing. The
[exhaustion of all higher targets](../65-incoming34/) gives the
assertion about the tail.

Only the old mask 12 remains at 23 modulo incoming symbols, and
30 is its only possible remaining target. The table, with the
first three grades omitted, also shows that corrections starting
after 23 miss bit 1 at 30 if they lift through 29. Hence
$$
                           z_{23}=\alpha.
$$
In stem 189 take inputs $U(189,23)[1]$ and $U(189,24)[2]$. The only
obstruction cells in stem 188 in their upward closure through 29
are bits 4 and 16 at 29. Their columns are $(\alpha,1)$ and $(0,1)$
on these bits. Both antichains and all intervals are checked.
Every correction starting after 23 misses bit 4. Consequently
$\alpha$ is also bit 4 of $d_6$ on $U(189,23)[1]$ and this
differential vanishes exactly when $\alpha=0$.

## The incoming test at 32

By [§60](../60-incoming32/) it remains to check $Z_{23}[32]$.
Put $\theta=D(Z_{23}[32],X_{30}[64])$. Take the five inputs
$$
 Z_{23}[32],\quad Z_{26}[2],\quad Z_{27}[4],\quad
 \theta Z_{28}[8],\quad Z_{29}[1].
$$
Their supports are incomparable. In their upward closure take
every obstruction cell in stem 200 through 31 and both bits 1 and 4
at 32. The reached cells form an antichain with direct or empty
intervals from the inputs. The checker verifies zero sums on
all these rows. In particular bit 64 at 30 is canceled by the
fourth input and the first input contributes $1+\theta$ to bit 4
at 32, canceled by the last two inputs. Thus a lift through 31
has zero final test $[5]$ at 32. This test detects the quotient
by the earlier images, proving the second vanishing.

## The same coefficient at the incoming test at 30

The raw symbol $Z_{22}[2]$ lifts through 29. There are no successors
in stem 200 through 25. At 26 the three third images span
$\langle1,4,8\rangle$, and bit 2 is zero on every correction to our
input by the table below. Thus the obstruction can be removed at 26.

At 27 the second and third images contain $32,8,1,4$, and at 28
they contain $2,1,8$, by [§60](../60-incoming32/#direct-columns-and-partial-lifts).
At 27 the second column on 16 is nonzero and the fourth columns
on 2 and 64 are independent modulo earlier images by the
[three images at 31](../65-incoming34/#the-product-from-grade-23).
These account for all seven dimensions. At 28 the second column
on 4 accounts for the remaining dimension. At 29 the one class
left on page four supports a [nonzero seventh differential](../60-stable29/).
Thus every obstruction at these three grades can be cleared by
corrections starting strictly after 22. In particular the incoming
images used to clear 29 are the earlier ones on 8 and 16.

Project to the following four tests with the single allowed unit
at 22 and every correction starting at 23. In the same
[signed check](check.hpp) the inputs reaching these tests form an
antichain, the tests do too, and the intervals across are empty or
direct. With $\delta$ unspecified the only possible columns are

| Output | $Z_{22}[2]$ | $Z_{23}[4]$ | $Z_{23}[16]$ |
|---|---:|---:|---:|
| $X_{26}[2]$ | 0 | 0 | 0 |
| $X_{26}[4]$ | 1 | 1 | 0 |
| $X_{26}[8]$ | 0 | 0 | 1 |
| $X_{30}[1]$ | 0 | $\alpha$ | $\delta$ |

The two nonzero tests at 26 force the corrections on 4 and 16 to
be 1 and 0 respectively. Hence every such lift gives exactly
$\alpha$ on bit 1 at 30. This also shows that no lift starting
strictly later can contribute to that bit. The
[other four incoming directions](../56-reserve/) at 30 are
$4,16,32,64$. The only remaining possibility modulo these is 3.
Thus a nonzero $\alpha$ supplies an independent incoming direction
at 30. Since $i_{30}+c_{30}\le2$ and $z_{23}=\alpha$, the claimed
inequalities follow. In particular $b=5$ requires $\alpha=0$ once
[grade 19 is excluded](../72-incoming19/).

## Replay

    python3 -B math/70-grade21/replay.py

The [driver](replay.py) reuses the comparison inputs through grade 37
from [§60](../60-targets15/upper.py). It checks 2,703 primary
columns with 76,062 arrows in stems 173 through 214 and grades 20
through 33. The ordinary chart includes 1,232 second and 904 third
columns, with targets through 31. The primary degree limit is 27.
The secondary gauge uses degree 24. Retained widths start at 22
and decrease by two to 6, with only scalars retained at the last
stage. Use the [stable replacement](../23-prime2-compression/compression.md#stable-layers)
with the same margins as [§69](../69-incoming/) shifted to
the new grades. Boolean reductions are those of [§67](../67-chi/).
The optional arguments **--archive ARCHIVE** and **--from-dg DIR**
reconstruct the comparison input, ordinary columns and extended
primary columns as in §69.

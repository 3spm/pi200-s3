# Incoming arrows to grade 34 and the last target from grade 21

Use the ordinary, signed, finite-source and convergence hypotheses
of [§60](../60-incoming32/), with the same naturality of right
composition by $\eta$. Write $T,Y,X,Z,W$ for stems 198 through 202
and use the binary masks of that section. We obtain
$$
 \boxed{\quad d_r\colon Z_{34-r}\longrightarrow X_{34}
                  \ \text{is zero for }4\le r\le10.\quad}
$$
In particular the additional incoming rank $i_{34}$ would require
a source in grade at most 23. The additional rank $A_{32}$ of
[§60](../60-targets15/#a-rank-shared-by-29-and-31) would require
a source in grades **13 through 19**. The only remaining target
from either $X_{21}$ or $X_{23}$ is $Y_{30}$, so
$$
                   z_{21}-3+z_{23}\le A_{30}\le1 .
$$

## Sources through page eight and on page ten

By [§52](../52-high/#a-boundary-at-32-forces-one-at-34) the second
kernel at $X_{34}$ is $\langle1,12,6\rangle$ and its raw incoming
space through page three is $\langle1,12\rangle$. Thus bit 2 detects
every possible further image.

For a lift starting in $Z_{27}$ through 33, the only possible
initial unit is 2 by [the third columns](../60-incoming32/#direct-columns-and-partial-lifts).
Use all later corrections. The [checker](check.hpp) projects to
the four outputs below. The input predecessors in stem 201 form an
antichain, as do the outputs, and all intervals across are direct
or empty. The [common projection](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
therefore reads the following rows on one set of coordinates.

| Output | Inputs with potentially nonzero entry |
|---|---|
| $X_{30}[64]$ | $Z_{28}[8]$ with coefficient one |
| $X_{31}[2]$ | $Z_{29}[1]$ with coefficient one |
| $X_{32}[1]$ | $Z_{30}[1]$ with coefficient one |
| $X_{34}[2]$ | Only the three preceding inputs |

The first three rows force the last to vanish. This covers all
sources from grade 27 onwards. Also $E_4(Z_{26})=0$ and
$E_7(Z_{24})=0$ by [§60](../60-incoming32/).

## The product from grade 23

By [§60](../60-incoming32/#an-eta-product-from-grade-23), the raw
symbols in $Z_{25}$ lifting through 28 lie in $\langle5,32\rangle$.
The unit 32 is a connecting class and lifts over the tail. Take the
lift $x$ of $X_{23}[12]$ through 29 constructed there. The product
$x\eta$ admits a representative starting at 25 with both bits 1
and 4 set. We will continue this product through 34, allowing
changes to $x$ starting at 27. This leaves the chosen product
through 25 unchanged.

Let $y$ denote the connecting class of $x$ on grades 30 through 34,
in stem 199. It extends through the tail. The raw space at $Y_{30}$
is $\langle3,16\rangle$ by
[§60](../60-targets15/#a-rank-shared-by-29-and-31), using the
rank bound through 33 and the two known lifts. Change $x$ by
$X_{28}[4]$ if needed to clear bit 16. Then use the partial lifts
of $X_{29}[1],X_{27}[2],X_{27}[64]$ through 30, restricted to 29.
Their connecting symbols at 31 are
$$
                           8,\quad 32+\epsilon8,\quad80+\delta8 .
$$
These images are also checked here. The two allowed units at
$Y_{30}$ and all units at $Y_{31}$ form an antichain. Thus the
coordinates at 31 are available with the initial units fixed, and
we can clear bits 8, 32 and 64. The obstruction at $T_{33}[16]$
reads bit 4 at 31, so this bit vanishes. After its removal,
$T_{34}[32]$ reads the sum of bits 16 and 64 at 31. Thus bit 16
also vanishes. Each test allows all later corrections, with
incomparable input predecessors and direct or empty intervals.
Only bits 1 and 2 at each of grades 30 and 31 remain.

We need one coordinate of $y$ at grade 32. No cell in stem 199 or
200 in grades 30 and 31 precedes $Y_{32}[2]$. In the projection
to its predecessors from grade 30, there is consequently neither
a lower input nor an ambiguity from a choice of null. The bit of
the connecting class is given by the ordinary connecting test on
$x$, even when $y$ starts before 32. Indeed, project simultaneously
to the predecessors of
$$
                Y_{26}[16,32],\quad Y_{28}[8],\quad Y_{32}[2]
$$
from grade 23. All earlier outputs vanish for the modified $x$.
The [zero test of §60](../60-targets15/#reading-the-signed-rows),
replayed in this calculation, gives zero on the final coordinate
for every such assignment of the inputs. Thus $y$ has bit 2 zero
at grade 32.

## Nulling the product through grade 34

Use the cone $S^{199}\cup_\eta e^{201}$ with prescribed bottom $y$.
Choose the auxiliary top input $Z_{31}[4]$ with coefficient the
sum of bits 1 and 2 of $y$ at 31, taking the other auxiliary inputs
zero. Here are all the nonzero entries of the obstruction through
33 and on the one tested coordinate at 34.

| Output | Inputs with coefficient one |
|---|---|
| $X_{33}[32]$ | $Y_{31}[1],Y_{31}[2],Z_{31}[4]$ |
| $X_{34}[2]$ | $Y_{32}[2]$ |

The bottom entries use $Sq^2$ and the auxiliary entry uses the
scalar. As in [§61](../61-unit32/#a-chosen-null-through-17),
project separately to each output, with all possible bottom
corrections at grades 32 and 33. The contributing predecessors
are incomparable with direct or empty intervals to the output.
The inputs through 31 form an antichain and none precedes a
bottom coordinate at 32. The table therefore gives a null
through 33 with terminal bit 2 zero.

Since $y$ extends over the tail, the terminal representative
of $y\eta$ at 34 is in the second kernel. With bit 2 zero it is
a second boundary from $Z_{32}$ and already vanishes in the
interval from 30 through 34. Naturality now gives zero obstruction
to continuing the chosen representative of $x\eta$ through 34.
Its initial symbol at 25 is 5 or 37 by the raw bound. Together
with 32 this gives lifts through 34 of both remaining directions
at 25, proving the assertion for page nine.

## Restriction on sources for the rank at 32

Suppose $X_{21}$ contributes a nonzero eleventh image at $Y_{32}$.
Its initial symbol must be 18 by [§64](../64-eta21/). Take a
partial lift through 31. The [second and third images](../52-high/#a-boundary-at-32-forces-one-at-34)
from grades 30 and 29 span $\langle12,1\rangle$, so we can
arrange the literal obstruction 6. By the same calculation in §52,
the product of its connecting class on grades 32 through 34 with
$\eta$ has a representative supported at $X_{34}[6]$.

On the source the [null through 23](../64-eta21/#nulling-the-product-through-grade-23)
gives a representative of the product starting at $Z_{24}$.
This applies to the restriction of our lift through 28 and is
unchanged by the modifications at grades 29 and 30. By naturality
the terminal representative at 34 is therefore zero on grades
24 through 34. Exactness would make 6 an incoming symbol from
grade 24 or later. This contradicts the result just proved.

Starting at 23 or later is already excluded by
[§60](../60-targets15/#the-possible-targets-from-23).
Use also the [exhaustion at 20](../57-moore/survival.md) and
[vanishing of $E_7(X_{22})$](../44-doubling/through28.md).
This leaves exactly the stated source range for $A_{32}$.
Finally the remaining symbol at 21 lifts through 29 by §64,
[§62](../62-lambda/) excludes grade 31, and
[§60](../60-stable29/) uses the last rank at 36. All other
targets above 30 have been exhausted in
[the target count](../60-targets15/#the-possible-targets-from-23).
At 21 five losses through 27 include two original charges,
leaving $z_{21}-3$ further losses. These and $z_{23}$ thus use
distinct ranks at 30, where only one remains.

## Replay

    python3 -B math/65-incoming34/replay.py

The [driver](replay.py) uses the joint window and ordinary chart
of [§60](../60-targets15/replay.py), without additional equations.
The 1,763 primary columns and 22,786 arrows cover stems 185 through
209 and grades 20 through 34. The primary degree limit is 21 and
the widths are $19,18,16,14,12,10,8,6,4,2$.

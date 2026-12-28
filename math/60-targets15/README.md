# The six remaining targets after grade 27

Use the [grade model](../../data/baseline_787/transfer/jumps.py),
the ordinary, signed and Moore comparisons of [§57](../57-moore/)
and the high-cut hypotheses of [§51](../51-tail/). Write
$T_s,Y_s,X_s$ for the layers of stems 198, 199 and 200. A raw
cycle through grade $t$ is an initial symbol admitting a lift
through that grade. It may be a boundary. Brackets on inputs specify
binary masks, and a mask on an output specifies a dot product.

The [seven-dimensional third kernel](../58-grade15/) at $X_{15}$
has a subspace of dimension at least **six** lifting through grade 28.
If $i_{32}=0$ the same subspace lifts through 29. We give further
rank bounds below. They do not locate a surviving vector with bit 1.

We also obtain the following differential and restrictions on sources.

* $[8]d_5 X_{17}[64]=1$ at $Y_{22}$.
* The subspace $\langle68,8,32\rangle$ at $X_{14}$ lifts through 27.
  Every third cycle at $X_{18}$ lifts through 28.
* Beyond the three images at $Y_{28}$ from grades 22, 24 and 25,
  a further image must come from grade 19 with bit 16 set, or
  from grade at most 17.
* The only remaining possible targets from $X_{23}$ are
  $Y_{30}$ and $Y_{36}$. If $z_{29}=1$, only $Y_{30}$ remains.

## Saturation through grade 27

By [the count through 27](../57-moore/survival.md), all available
ranks at $Y_{19},Y_{20},Y_{22},\ldots,Y_{27}$ are attained.
For $Y_{19}$ this uses the incoming bound from grades at least 13.
At $Y_{21}$ the image from grades at least 15 is contained
in the line on 20 by §57.
The [third image from 18](../23-prime2-compression/) already uses
this rank. Thus the fourth differential on $X_{17}[64]$ is zero.
It is a third cycle, and the [fifth obstruction](../27-prime2-fifth/#the-obstruction-tables)
reads one at the indicated coordinate. This proves the first claim,
including nonvanishing on page five.

At $Y_{18}$ the third image from 15 and the
[fifth image from 13](../45-no15/) exhaust the
[bound of two](../49-targets/#grades-15-through-19).
In the [third kernel at 14](../55-joint21/#classes-for-the-normalization)
take just the symbols in $\langle68,8,32\rangle$. They lift through
20 by the preceding counts. Apply the three ordinary vanishing sums
of [§59](../59-mask68/#the-two-additional-columns) to this subspace.
No subtraction of lifts of 67 and 56 is needed, so no incoming-rank
assumption is needed either. This leaves only the line of 20 at 21,
already hit. The remaining counts give lifts through 27.

## Reading the signed rows

The [tests](tests.hpp) use the
[common projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
In each row of the next table take the downward closure of the
selected outputs, starting in the indicated grade. Retain **every**
input one stem higher in that closure. The outputs form an antichain,
as do the inputs. Every interval between them is direct or empty.
Thus one set of binary input coordinates suffices for all the outputs.
For every assignment of those coordinates the checker finds either
a preceding test equal to one or the last test equal to zero,
after signed reduction. A lift to the grade before the last test
therefore has zero final coordinate. Starting later is allowed by
taking earlier inputs zero.

| Start | Preceding tests | Zero coordinate |
|---|---|---|
| 21 | $T_{25}[1,2,4,16],T_{26}[16],T_{27}[2]$ | $T_{28}[4]$ and separately $T_{28}[8]$ |
| 23 | $Y_{26}[32]$ | $Y_{29}[4]$ |
| 23 | $Y_{26}[4,16,32],Y_{27}[16]$ | $Y_{31}[1]$ |
| 23 | $Y_{26}[16,32],Y_{28}[8]$ | $Y_{32}[2]$ |
| 32 | none | $T_{36}[8]$ |

Here a list of bits gives separate tests. For instance in the
second row the two entries on $X_{23}[4]$ and $X_{23}[8]$ in the
last coordinate agree. The preceding test forces their input
coordinates to agree as well.

For the following images the [joint window](joint.hpp) checks that
no earlier stem-199 cell occurs above the input and that all
intervals to the final grade in that stem are direct or empty.
A lift in the upward closure exists and gives the displayed
connecting symbol, as in [§44](../44-doubling/through28.md#a-fourth-incoming-direction-at-30).

| Target | Sources and their masks | Incoming symbols |
|---|---|---|
| $Y_{28}$ | $X_{25}[2],X_{24}[16]$ | $1,8$ |
| $Y_{29}$ | $X_{27}[16]$ | $8$ |
| $Y_{30}$ | $X_{28}[4]$ | $16$ |
| $Y_{31}$ | $X_{29}[1],X_{27}[2],X_{27}[64]$ | $8,32+\epsilon 8,80+\delta 8$ |

An incoming symbol has a connecting lift over the tail. At a fixed
target, the incoming space through a given page includes all earlier
images, with the new rank measured modulo them.

## Why grade 18 lifts one step farther

Use the [primary comparison](upper.py) $R$ of [§57](../57-moore/)
after restriction to the bottom cell. This is a morphism from
page two on, lowering the stem by one with unchanged grade.
In particular a raw symbol lifting through a given grade has image
lifting that far. If it is hit on an earlier page, use the connecting
lift. Otherwise apply naturality on each page and cancel any earlier
boundaries by changing later corrections.

The first test at $T_{28}$ extends down to starting grade 20.
Indeed at $Y_{20}$ the [raw bound of two](../49-targets/#grades-20-through-37)
already holds for symbols lifting through 22. Both dimensions have
incoming representatives by [§57](../57-moore/survival.md). Thus
there is no outgoing rank there after 22.

The comparison satisfies
$$
             [4]R|_{Y_{28}}=[2],\qquad [8]R|_{Y_{28}}=[4].
$$
An incoming boundary at $Y_{28}$ from grade at least 20 maps into
the corresponding boundary space at $T_{28}$. Thus it lies in
$\langle1,8,16\rangle$. This space is already attained by the
first two images in the table and the [sixth image from 22](../44-doubling/through28.md).
In particular every further arrival has nonzero projection to the
two tested coordinates. Only **one** further rank is possible by the
[raw bound of four](../49-targets/#grades-20-through-37).

At $X_{19}$ all symbols lift through 27 by §57. Modulo the two
[third boundaries](../34-doubling/#which-symbols-pass-a-test)
the symbols are generated by $1,8,16$. Their $R$ images are
$8,0,23+\epsilon 8$, respectively. Since $Y_{19}[8]$ is the
[third image from 16](../31-prime2-degree73/), only the last
direction can contribute to the two tests at $T_{28}$.

Suppose there is no further arrival from 19. The image of the
last direction then lifts through 28. The [early check](early.hpp)
bounds the raw cycles in $Y_{19}$ through 23 by two. It excludes
the subspace on $1,2,4$ by the [same method as §49](../49-targets/#grades-20-through-37)
using $T_{21}[4]$, $T_{22}[2]$ and $T_{23}[4,8]$.
Both dimensions now have representatives lifting through 28,
so the test at $T_{28}$ extends down to starting grade 19.
The [third cycles](../23-prime2-compression/) at $X_{18}$ are
spanned by $1,8,16$, each with zero $R$. Their tenth images can
only map to earlier boundaries at $T_{28}$ and therefore cannot
use the remaining rank at $Y_{28}$. If there was a further arrival
from 19 the rank was already used. Either way all three directions
at 18 lift through 28.

## The possible targets from 23

The [third calculation](../54-grade23/#what-has-to-be-ruled-out)
leaves $X_{23}[12]$ modulo the two incoming directions.
Every such third cycle lifts through 27 by §57. Grade 28 was
settled above. The other tests starting at 23 exclude all further
arrivals at $Y_{29},Y_{31},Y_{32}$ from that grade.

* At 29 the incoming space is contained in $\langle4,8\rangle$
  by [§52](../52-middle/#passing-to-the-grade-model).
  Bit 4 vanishes and 8 is already hit.
* At 31 the [high check](high.hpp) gives equality of bits 1 and 2
  for every raw cycle by the test at $T_{34}[2]$ with no later
  contributions. A cycle with bit 1 zero lies in a space of
  dimension five before imposing the other outgoing tests.
  This space contains the two-plane on 4 and 16 excluded in
  [§49](../49-targets/#grades-20-through-37). At most three
  dimensions remain, all attained by the table.
* At 32 the second kernel is $\langle1,12,6\rangle$ with
  $\langle1,12\rangle$ already hit by [§52](../52-high/#a-boundary-at-32-forces-one-at-34).
  Bit 2 detects the quotient.

At $Y_{33}$ the second and third images 8 and 2 exhaust the raw
bound of two by [§52](../52-middle/#the-next-possible-start).
The [higher tests](../52-high/#targets-through-grade-36) exhaust
$Y_{34},Y_{35}$ and leave just one rank at $Y_{36}$. The
[tail argument](../51-tail/) rules out every later target.
Thus $z_{23}=1$ requires a seventh differential to 30 or a
thirteenth differential to 36. Also $z_{32}=0$ already follows
from $a_{32}+c_{32}+i_{32}\ge1$ in [§44](../44-doubling/#other-primary-images-and-incoming-ranks)
and the grade allowance of one.

## A rank shared by 29 and 31

For $t=28,29,30,31,32,36$ write $A_t$ for the additional incoming
rank at $Y_t$ from grades at least 13, above the respective
counts $3,1,1,3,2,3$. Each $A_t$ is zero or one.
Let $\lambda$ be the coefficient on 3 in
$d_3X_{33}[2]=4+\lambda 3$ modulo 64 at $Y_{36}$ as in
[§52](../52-high/#targets-through-grade-36). We get
$$
                 A_{31}+\lambda\le1,\qquad
                 A_{29}+z_{29}\le1+\lambda .
$$

Indeed every second cycle at $Y_{31}$ has bit 4 zero by the
[ordinary columns](../44-doubling/ordinary28.txt). In the
[high window](high.hpp) the direct scalar on $T_{36}[8]$ from
$Y_{31}[1]$ equals the direct scalar on $Y_{36}[1]$ from
$X_{33}[2]$, which reads $\lambda$. All other units at $Y_{31}$
except possibly 4 have zero entry on that test. The later inputs
also contribute zero. These intervals are direct or empty so
projection to this single output works with every correction.
Consequently $\lambda=1$ prevents any additional arrival at
$Y_{31}$ by the bit-1 test above.

Suppose $z_{29}=1$. By [§52](../52-middle/) and the exhausted
targets this means $d_7 X_{29}[4]$ uses the last rank at
$Y_{36}$. In particular $A_{36}=1$. Every representative has
bit 16 set. By the comparison
$$
          [8]R|_{Y_{36}}=[16],\qquad
          R X_{29}[4]=Y_{29}[4+\epsilon 8].
$$
If $A_{29}=1$, the latter symbol is a boundary, so it lifts over
the tail. Naturality would force the tested image in $T_{36}$
to be an earlier boundary, with source in grade at least 30.

There is no such earlier image if $\lambda=0$. Indeed, at $Y_{30}$
the bound of two already holds through 33 by [§49](../49-targets/ranks.hpp).
The unit 16 is hit, and 3 has a lift over the tail since
$R X_{30}[3]=Y_{30}[3]$ and $X_{30}[3]$ lifts by
[the two remaining units](../52-middle/#the-next-possible-start)
and [the pinch argument](../52-high/#a-stable-pinch-excludes-the-sixth-differential).
At $Y_{31}$ the test reads zero when $\lambda=0$, and from
grades at least 32 the last row of the table applies. This proves
the second inequality. In particular
$$
                         A_{29}+A_{31}+z_{29}\le2 .
$$

The same argument restricts when $X_{23}$ can use grade 36.
If it does, $z_{29}=0$, so $X_{29}[4]$ lifts over the tail.
Thus $Y_{29}[4]$ does too by $R$ and the boundary 8. These
exhaust the two raw dimensions through 32 by §49.
If $A_{28}=1$ the four raw dimensions through 33 at $Y_{28}$
are also exhausted. At $Y_{24},\ldots,Y_{27}$ every raw bound in
§49 is attained and uses tests through at most 31.
When $\lambda=0$ there is then no earlier boundary with bit 8
in $T_{36}$ from $Y_s$ with $s\ge24$. This contradicts naturality,
since $R X_{23}[12]=0$. Hence
$$
           z_{23}+A_{28}+A_{31}\le 2+A_{30}.
$$
Indeed if $z_{23}=1$ and $A_{30}=0$, the loss at 23 must be at
36, forcing $A_{28}=0$ or $\lambda=1$.

## Ranks on the grade-15 kernel

Let $K_t$ denote the subspace of the third kernel at $X_{15}$
lifting through grade $t$. The [count through 27](../57-moore/survival.md)
gives $\dim K_{27}=7$. For each $t$ from 28 through 36 at most one
rank can be lost, and this is possible only for the six grades
indexing $A_t$. The [product tests](../52-middle/) and
[the corresponding argument at 32](../52-high/#a-boundary-at-32-forces-one-at-34)
give $A_{29}\le i_{32}$ and $A_{32}\le i_{34}$. Therefore
$$
                 \dim K_{28}\ge6,\qquad
                 \dim K_{29}\ge6-i_{32}.
$$
If $z_{29}=1$, then $\dim K_{30}\ge5-i_{32}+z_{23}$ since
a loss at 23 uses the remaining rank at 30.

Put
$$
 D=(z_{16}-1)+(z_{17}-2)+(z_{18}-1)+z_{19}
                 +(z_{21}-3)+z_{23}+z_{29}.
$$
These are additional losses from sources strictly above 15, after
their ranks through 27 and the original ledger charges have been
removed. Indeed at 16, 17, 18, 19, 21 the numbers through 27 are
$1,2,2,0,5$ by §57, with $0,0,1,0,2$ already charged.
At 23 the two original losses occur by 26, and at 29 the second
and third losses have already been charged at 31 and 32.
Every loss in $D$ uses one of the six additional ranks. Thus
$$
 7-\dim K_\infty+D\ \le\ \sum_t A_t
       \ \le\ \min(4+i_{32}+i_{34},\,5+i_{34}-z_{29}).
$$
Here $K_\infty=K_{36}$ by [§51](../51-tail/). This counts raw
symbols including incoming boundaries. In the case $b=i_{32}=0$,
[§52](../52-middle/) forces $z_{29}=1$, hence
$\dim K_\infty\ge4+z_{23}-i_{34}$. The [grade-15 doubling test](../58-grade15/)
requires survival outside the hyperplane of bit 1 zero to force
$b>0$ when $i_{18}=0$. The rank bounds leave that issue open.

For the full ledger we also have
$$
\begin{aligned}
 \sum_{s=15}^{35}z_s &\le \min(18+i_{32}+i_{34},19+i_{34}-z_{29}),\\
 \sum_{s=13}^{35}z_s+z_{29} &\le 23+i_{34},\\
 \sum_{s=13}^{35}z_s+z_{29}+c_{21} &\le21+i_{34}+i_{18}+i_{19}.
\end{aligned}
$$
For the first line count at most two ranks at 17 and 18 combined
from these sources. The bounds at 19 through 27 total 19. At 28
through 36 they total 23 before the six additional ranks. At most
four ranks occur above 36. Subtract the
[34 original charges on these sources](../49-targets/replay.py).
For the second line deduct at least $z_{29}$ at the pair 29, 31
and at least $1-i_{34}$ at 32 from the
[bound of 24](../51-tail/#consequences). For the third line
additionally deduct $3-r$ for the incoming rank $r$ at 21, using
[§59](../59-mask68/) for $r+c_{21}$.

One more reservation follows from the source restriction at 29.
The [primary test](../56-reserve/) requires $c_{29}+i_{29}-1$
additional ranks at $Y_{29}$. These are separate from all sixteen
[reservations through 28](../57-moore/first.md) and from $z_{23}$.
Hence
$$
                 c_{29}+i_{29}+z_{23}
                        \le \sum_{s=12}^{27}z_s-15 .
$$

## Replay

    python3 -B math/60-targets15/replay.py
    python3 -B math/60-targets15/upper.py

The first command accepts `--window early`, `--window joint` or
`--window high`. The [driver](replay.py) takes the primary inputs of
[§44](../44-doubling/through28.md) and [§49](../49-targets/), checking
agreement on their common interior. It uses the ordinary chart
from §44 without specializing any free coefficient. The comparison
uses the [§57 program](../57-moore/compare.cc) with the same operation
width 12, extending its input by [6,278 rows](upper.res.gz) in
grades 22 through 37. The optional `--archive ARCHIVE` in the second
command checks the compact input against `full21.res`. The overlap with
the signed primary columns is checked in either case.

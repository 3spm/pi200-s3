# Two more losses through grade 27

Assume the same ordinary chart, tower, comparison and convergence
hypotheses as in the [filtration-37 proof](../41-incoming37/).
Use $X_s=U(200,s)$, $Y_s=U(199,s)$, $Z_s=U(201,s)$ and the
[original grade allowances](../../data/baseline_787/transfer/jumps.py).
An input mask denotes a vector, an output mask the linear functional
given by binary dot product.

The two symbols **$X_{20}[4]$ and $X_{21}[8]$ both lift through 25
and both fail by 27**. This gives $z_{20}\ge3$ and $z_{21}\ge2$.
The argument also sharpens the joint constraint on doubles by two.
It takes the [406-pair calculation](../41-incoming37/#numerical-result)
to **365 pairs**. The last section of this proof gives a weaker
369-pair result using only primary input for the new signed calculation.

## Testing the two lifts

Write $u_i$ for the coordinate on bit $i$ in a correction at $X_{21}$
and $v_i$ for the corresponding coordinate at $X_{22}$. The following
are necessary vanishing conditions on a lift through 27. They hold for
a *single* choice of corrections for each input. The letters
$A,B,C,q,r$ denote binary coefficients in the signed calculation.
Only the value $r=0$ needs determination. Put $d=u_2+u_{16}$.

| Input | Test | Value |
|---|---|---|
| $X_{21}[8]$ | $Y_{24}[4]$ | $v_2$ |
| | $Y_{25}[1]$ | $v_1+v_2$ |
| | $Y_{27}[2]$ | $1+v_1+qv_2$ |
| $X_{20}[4]$ | $Y_{23}[1]$ | $d$ |
| | $Y_{24}[4]$ | $d+v_2$ |
| | $Y_{24}[8]$ | $u_1+u_4+d$ |
| | $Y_{27}[4]$ | $1+A(u_1+u_4)+Bd+Cv_2+r(u_{16}+u_{32}+v_8)$ |
| $X_{22}[8]$ | $Y_{27}[4]$ | $r$ |

For the first input the first two tests force $v_1=v_2=0$. The
last test is then one. For the second input the first three tests
force $d=v_2=u_1+u_4=0$. With $r=0$ the last test is again one.
[The checker](check.hpp) verifies every coefficient in these rows.
In particular $r$ is the direct entry from $X_{22}[8]$ to $Y_{27}[4]$,
computed in the **same** diagram as the other tests.

### Why the tests apply to a lift

In the relative tower starting with the input grade take $S$ to
consist of the indicated input cell and **all** stem-200 cells in
the higher grades through 22. Let $T$ consist of the tested cells
in that block of the table. In each block the checker verifies that
$S$ and $T$ are antichains, each interval from $S$ to $T$ is direct
or empty, and no stem-200 cell after grade 22 reaches any tested cell.
The checks include chains between nonadjacent grades.

Use the [relative diagram of ideals](../41-incoming37/#why-both-tests-use-the-same-correction).
Project a putative lift to the downward closure of $T$. In its
complement of the upward closure of $S$, choose a null, beginning with
the zero coordinates of the input. It extends since after the input
grade all the discarded factors have zero $\pi_{200}$. Restricting
this one relative lift to the input antichain gives the indicated
symbol together with $u,v$ as applicable. The intersection of the
two closures has only the two layers of endpoints, possibly omitting
unused coordinates. Naturality of the connecting maps gives the
displayed matrix of direct entries. There is no middle track or
carry in this evaluation.

For each of the three single input cells, the checker also verifies
that no cell of stem 199 through grade 25 lies above it. Thus in the
upward closure the lift can be built to that cutoff, since every
obstruction group on the intervening factors is zero. Map this relative
lift into the tower. This proves the asserted early survival before
dividing by incoming boundaries.

## Counting dimensions only once

The [plane at grade 20](../28-prime2-mask9/) has no nonzero member
lifting through 25. The new input 4 does lift that far, so the
codimension of raw final cycles increases by at least one. In
filtration 21 the second and third differentials already remove three
dimensions, [one beyond the original allowance](../prime2-dec20/twentyone.md).
The new input 8 lifts through 25, so its loss is additional. An input
which fails on the tail cannot be an incoming boundary, since a
connecting representative extends along the entire tail.

Use $T$ now for the left side of the
[eleven-reservation inequality](../38-prime2-counts.md#an-eleventh-reserved-outgoing-rank).
Two changes apply to its proof.

1. At grade 21 the third kernel has dimension three. The primary
   comparison followed by bit 2 at $Y_{21}$ is nonzero on it
   [as proved previously](../34-doubling/#adding-the-primary-test-in-filtration-21).
   Its two-dimensional kernel contains 8. The final cycles omit 8,
   so their intersection with this kernel has dimension at most one.
   With a further boundary erasing the test one can allow two.
   This decreases the old allowance on $c_{21}+i_{21}$ by one in
   either case.
2. The two new dimensions have targets in grades 26 or 27. The joint
   inequality uses no test at $Y_{26}$. At $Y_{27}$ it uses only a
   one-dimensional hidden test on the remaining direction of $X_{26}$.
   The two new dimensions together can therefore invalidate at most
   one test. This reserves one more outgoing rank. If the two images
   have the same target grade they are counted on their respective
   pages, each modulo all earlier boundaries.

Consequently $T\le\sum_{s=12}^{27}z_s-4$. Neither change touches the
paired estimate at 18 and 19. Applying the
[extension over the cone of $\nu$](../39-nu/#charging-the-two-tests-together)
gives
$$
 T+c_{15}+c_{18}+i_{18}\le
       \sum_{s=12}^{27}z_s+I_{12}+I_{13}-2 .
$$

## Longer signed equations

Use the [finite stable replacement](../23-prime2-compression/compression.md#stable-layers)
on grades 13 through 31 with $D_s=235-(s-13)$, $T^{32}=0$.
The smallest truncation degree is 217. Both windows below lie in
the interior of the primary basis changes and cancellations.

Here are details of the extension of the
[five-grade](../25-prime2-filtration24/) and
[six-grade](../27-prime2-fifth/) rules. The span of a pair of cells
is the difference of grades. Height is longest chain length in strict
comparisons, without multiplying the entries. Work upwards in span,
leaving longer comparisons in place until they are considered.

* At span $g$, retain all intervals having a chain of length two.
  With no such chain the entry is direct. One may omit it if proved
  zero, including by negative operation degree. To see this in the
  common diagram, adjoin a cell $x$ to the diagram on later grades as
  in the [construction on ideals](../23-prime2-compression/compression.md#a-common-diagram-of-subquotients).
  In the largest ideal missing $x$, extend the prescribed null of its
  attaching map along the omitted cells one grade at a time. For a
  newly omitted $y$, every predecessor above $x$ which would intervene
  is absent, by the chain condition. Projecting to the predecessors of
  $y$ identifies the obstruction to extending this null with the
  direct connecting operation to $y$ in precisely the previous zero
  coordinates. Its vanishing permits the extension. The new cells
  of one grade are a product of factors, so the choices can be made
  simultaneously and restricted to all smaller ideals. No earlier
  comparison changes. This proves the induction on both the span
  and the largest ideal.
* With height at most two, compress the middle antichain as before.
  At height one the result is independent of placement. At height
  two write $F_g^{(p)}$ for the pair entry with input shifted by $p$.
  On an interval of span $g+1$ with no chain of length four, group
  intermediate cells with successors first and those with predecessors
  second. These prescriptions are disjoint. Isolated middle cells can
  occupy either group, keeping the first and last intervening grades
  first and last. Every two-step term has at least one direct factor.
  In the notation $F_1=\delta$, the signed four-level identity is
  $$
   \sum_{a+b=g+1} F_b^{(p+a-1)} F_a^{(p)}
      = \sum_z \mathcal A\left(b_{yz},\sum_w b_{zw}b_{wx}\right).
  $$
  The letters $b_{ji}$ on the right are binary lifts on three-step
  chains $x<w<z<y$, all of whose steps are direct. In particular the
  correction is independent of placement. The section is taken on
  the *sum* for each last arrow, including weight-two carries and
  the $Y$-components. The two terms with a primary factor give the
  linear coboundary of $F_g$. For $p>0$ subtract the unshifted equation
  to solve for the placement difference. Direct entries have difference
  zero. These are still four-level identities, irrespective of $g$.
* The [loop normalization](../25-prime2-filtration24/#simultaneous-choices)
  at span $g$ uses loops $K$ of degree $n_y-n_x$ at span $g-1$.
  At placement zero these are changes of comparison on direct entries
  and changes of the null on omitted direct zeroes, before extending
  those nulls to the next grade. The changes of zero coordinates
  are shared among placements. Pasting at either end changes the
  new entries by $\delta K+K\delta$, since the complementary span is
  exactly one. This also describes a changed zero coordinate on the
  input or output side of the ideal construction by restriction to
  the adjacent remaining layer. For a shifted difference take loops
  only on retained direct arrows in that placement. These changes
  require a two-step path, hence leave direct entries unchanged.
  They do not affect shorter spans. No loop on a nondirect interval
  is used. The solver sets only independent output coordinates of this
  linear action to zero, in strictly positive operation degrees.
* The primary width is 21. In the larger window the secondary equations
  go through degree 20, the secondary entries through 18, and the
  equations at spans 4 through 8 through degrees $17,15,13,11,9$.
  The smaller window lowers each of these bounds by two. An effective
  step lowers stem by at most one, using at least two grades to do so.
  In a row across $g+1$ grades the margin $\lfloor g/2\rfloor$ at
  either end thus includes every intervening cell that can contribute,
  including in the height tests. In a two-step product the degrees sum
  to the row degree. In a three-step correction they sum to one more,
  with at most one step of span $g-1$ and then two positive primary
  degrees. This explains the retained widths and why large omitted
  primary entries cannot occur in a relevant chain. Unknown direct
  entries beyond a retained width are left possible.
* The [Boolean elimination](../33-secondary/linear.hpp) may replace a
  long sum by a fresh variable inside a product. Equal sums are checked
  in full before sharing a label. Assigning each such variable its
  defining sum recovers the actual equation. Leaving out these
  definitions can only weaken the resulting constraints. Free chart
  coefficients in the second and third systems are separate, with an
  independent earlier-boundary coefficient per direction per third
  column and the [scalar carry correction](../33-secondary/) in place.

## Replay and the primary-only bound

Run from the repository root with standard Python 3.11 or later and
a C++20 compiler.

    python3 -B math/42-two-obstructions/replay.py
    python3 -B math/42-two-obstructions/replay.py --primary-only
    python3 -B data/bounds_current.py

The [driver](replay.py) reads a compressed slice of the primary
resolution. Its default checks 1,698 columns and 29,670 primary arrows
on stems 186 through 211, grades 15 through 29. The first grade of
the ordinary chart is 16. The extra primary layer at 15 is used in
[the later test at 22](../47-nu22/). This window uses
[932 ordinary second and 729 third columns](ordinary.txt) without
specializing free parameters. Use **--archive ARCHIVE** to regenerate
these with [chart.py](chart.py) from the extracted
[archive/pre-simplify](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify)
tree. Use **--from-dg DIR** to compare the primary input against compact
resolution files or **--recompute ARCHIVE** to rebuild both inputs.

The primary-only replay checks 1,545 columns and 23,605 arrows on
stems 188 through 211, grades 15 through 29. It proves the displayed
tests leaving $r$ free. If $r=1$ then $X_{22}[8]$ fails by 27.
It lifts through 25, independently of the known third loss on 1.
The incoming line 4 is a boundary and thus lifts along the whole
tail. Hence $z_{22}\ge1$ in this case. In both branches
$z_{20}+z_{22}\ge3$, and both counting improvements hold.

The [first integer certificates](../../data/duals_grade27.json)
give $a+b\le40$, $a+2b\le41$, $a+3b\le53$, $3b-a\le37$ and
separately $b\le14$. There are 369 pairs. Adding $z_{20}\ge3$ gives
[the stronger certificates](../../data/duals_third_at20.json),
with $a+3b\le52$ and $3b-a\le36$, leaving 365 pairs.

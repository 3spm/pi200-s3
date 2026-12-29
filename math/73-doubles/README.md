# The last possible doubles of high-filtration halves

Write $A_n=\pi_n(S^3)_{(2)}$, $G=A_{200}$, and $T,Y,X,Z$ for the
ordinary layers in stems 198 through 201. Use the chart, finite-source,
signed comparison and convergence hypotheses in [§51](../51-tail/),
[§52](../52-middle/), [§60](../60-targets15/) and [§66](../66-hidden19/).
Use $R=qH$, $e$ for right composition by $\eta$, $Jx=\eta_3 Ex$ and
$D=e-J$ as in [the operation identities](../prime2-dec20/identities/operations.md).
In particular $eR=JR=2$ and $DR=0$ on the actual groups.

The new restrictions on **halves** are
$$
 2F^{24}G=0,\qquad R F^{20}G\subset F^{28} A_{199},\qquad
 2F^{20}G\subset F^{32}G,\qquad
 Rx\in F^{29} A_{199}\ \Longrightarrow\ 2x\in F^{34}G.
$$
There is also an explicit test through 32 on $F^{20}G$ below.
These are restrictions on where a nonzero double can occur.
They do not prove existence of such a double.

## Candidate list

Following the [grade model](../../data/baseline_787/transfer/jumps.py),
$c_t$ counts independent leading symbols at grade $t$ of elements of
$2G$. The input of the doubling map is called a half. A raw cycle
may represent zero after passage to the absolute tower. All masks
in the following table are **representatives**, in the original
basis. The last column lists the possible starting grades of halves
after the exclusions below. It is an upper bound. Each target has capacity one.

| Target | Mask | Possible starting grades |
|---|---:|---|
| $X_{18}$ | 8 | 13, 14, 15 |
| $X_{21}$ | 18 | 13, 14, 15 |
| $X_{30}$ | 3 | 13, 14, 15, 16, 17, 18, 19 |
| $X_{32}$ | 1 | 13, 14, 15, 16, 17, 18, 19, 21, 23 |
| $X_{34}$ | 6 | 13, 14, 15, 16, 17, 18, 19, 21, 23 |

For exhaustiveness start with [§58](../58-open-doubles/).
[§60](../60-stable29/) removes 29 by the outgoing seventh
differential and [§72](../72-incoming19/) removes 19 by an
incoming direction. [§70](../70-grade21/) leaves 18 at grade 21,
possibly itself hit. For the other representatives see
[§48](../48-grade18/), [§52 middle](../52-middle/) and
[§52 high](../52-high/). The high involution is split by
[§51](../51-tail/). Since $4G=0$, $b=\sum_t c_t$.

For the starting grades, remove the [involution at 12](../57-moore/first.md).
Use $2F^{16}G\subset F^{30}G$ from [§60](../60-grade18/).
The allowance of four at 20 is exhausted by
[three outgoing](../42-two-obstructions/) and
[one incoming](../20-prime2-degree177/). Grade 22 is exhausted by
[§44](../44-doubling/through28.md). The same section accounts for
both allowances at 26. Grades 24 and 25 are zero by
[the page check](../44-doubling/#identifying-the-page).
Grades 27 and 28 have zero allowance and 29 has just been removed.
Thus $F^{24}G=F^{30}G$, which doubles to zero by [§52](../52-middle/).

At 21 the only possible class is represented by 18. Its primary
$R$ image is 20 at $Y_{21}$, the third boundary from 18.
All raw cycles at $Y_{22},\ldots,Y_{27}$ are incoming by
[§57](../57-moore/survival.md). Hence $R F^{20}G\subset F^{28}A_{199}$.
Here and below a boundary can be subtracted using its connecting
representative. In particular this argument works even if the
grade-21 class itself is hit.

## The test for every lift from 28

For $y\in F^{28} A_{199}$ normalize the symbol at 28 by the
[three incoming directions](../60-targets15/#reading-the-signed-rows)
$1,8,16$. The remaining symbol belongs to $\langle2,4\rangle$.
It cannot be 6 by [the excluded plane at 28](../49-targets/).
Use the two binary coordinates
$$
   a=[6]y_{28},\qquad q=[4]y_{29}
$$
in this representative. Brackets on tests mean binary dot product.
The coordinate at 29 is a projection on the interval starting at 28,
even when $a=1$, since the two possible starting units do not precede
that cell.

Use the cone of $\eta$ with bottom in degree 199. Keep the specified
bottom lift. Start the auxiliary degree-201 input at 27 and choose
$$
           a Z_{27}[8],\qquad q Z_{28}[8],\qquad a Z_{29}[1].
$$
The [joint calculation](high.hpp) gives the following complete list
of nonzero obstruction columns through 31 and on the tested bits
1 and 4 at 32. The entries in the body are masks.

| Input | $X_{30}$ | $X_{31}$ | $X_{32}$ restricted to 1,4 |
|---|---:|---:|---:|
| $Y_{28}[2]$ | 16 | 0 | 0 |
| $Y_{28}[4]$ | 16 | 0 | 0 |
| $Y_{29}[4]$ | 64 | 0 | 0 |
| $Z_{27}[8]$ | 16 | 6 | 0 |
| $Z_{28}[8]$ | 64 | 0 | 4 |
| $Z_{29}[1]$ | 0 | 6 | 4 |

The computation permits every bottom correction in grades 29 to 31.
It uses $Sq^2$ from the bottom and scalars from the auxiliary cell.
For the [common projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift),
restrict to the upward closure of the allowed inputs. The prescribed
bottom belongs to that closure by exactness, since there are no
other bottom inputs in the complementary down-set. No prescribed
auxiliary cell has an input predecessor. The contributing inputs
are incomparable, as are the reached outputs. Every interval between
the two sets is direct or empty. Thus each of these outputs has
only input cells as strict predecessors within the closure. One
can prescribe the displayed auxiliary inputs, extend over the
zero obstructions through 31, and extend over the remaining cells
there, which have zero obstruction group for the auxiliary lift.
This is the same construction as [§60](../60-incoming32/#direct-columns-and-partial-lifts)
with the bottom map fixed.

The first two columns cancel. Consequently $ey$ is zero through 31
absolutely, and its symbol at 32 in this choice of null satisfies
$$
                       [5](ey)_{32}=a+q.                     \tag{1}
$$
In particular $2F^{20}G\subset F^{32}G$. By [§52](../52-middle/)
the second kernel at 32 is supported on $1,4,8,64,256$ and the
boundaries through page three span $13,8,64,256$. Therefore the
absolute test is $a+q$ if $i_{32}=0$ and is zero otherwise.
The same zero result through 32 holds for $e$ of any partial lift
starting at 30 through 33. Indeed (1) uses no higher input, and
the product lifts through 34 so that the second kernel applies.

## Comparing left and right composition

We prove a separate assertion. If $y\in F^{29}A_{199}$ and
$i_{32}=0$, then
$$
              [5](Dy)_{32}=[4]y_{29},\qquad Dy\in F^{32}G.     \tag{2}
$$
By [§52](../52-middle/#passing-to-the-grade-model), $y_{29}$ is
supported on 4 and 8. Remove 8 by the boundary from $X_{27}[16]$.
When $[4]y_{29}=1$, (1) and (2) give distinct right and left
products modulo $F^{33}G$. This is impossible on $\operatorname{im}R$.

### Coordinates through 36

For a lift starting at $Y_{29}$ on the two allowed units,
the [end calculation](end.hpp) gives successive tests as follows.

| Obstruction bit | Value after preceding tests vanish |
|---|---|
| $T_{32}[4]$ | $[4]y_{30}$ |
| $T_{32}[8]$ | $[8]y_{30}$ |
| $T_{33}[2]$ | $[3]y_{30}$ |
| $T_{33}[16]$ | $[4]y_{31}$ |
| $T_{36}[8]$ | $[4]y_{29}+[1]y_{31}$ |

For each row the check includes all remaining inputs below that
output, with direct or empty intervals and incomparable contributing
inputs. In particular the two coordinates eliminated at grade 30
and the bit eliminated at 31 have no predecessors among the earlier
allowed inputs. The last test uses $\lambda=1$ from [§62](../62-lambda/).
No input of stem 198, 199 or 200 in grades 28 through 30 precedes
$Y_{31}[1]$. Its projection is additive on these relative classes
and can be read also before the last obstruction is tested.

### A partial class in stem 198

Choose $t$ with the two inputs $T_{28}[1],T_{30}[8]$. The only
nonzero scalar columns through 32 in stem 197 are both 16 at grade
32. The same check verifies incomparability and direct intervals
for the two inputs and the reached outputs. Hence $t$ exists
through 32. We do not require it to survive farther.
The primary symbol of $et$ is $Y_{29}[4]$. Its coordinate on
$Y_{31}[1]$ vanishes by the predecessor check, taking the null
on the initial layer in the cone of $\eta$.

For left composition use suspension followed by
[filtered postcomposition](../62-lambda/postcomposition.md) with
$\eta_3$. This raises filtration by one. Its primary map is
the Yoneda product with $h_1$ after the two algebraic suspensions
in that formula. The [primary calculation](left.cc) gives
$$
                         (Jt)_{29}=4+\epsilon 8.
$$
Both $et$ and $Jt$ lift through 33. For right composition this is
the single-layer obstruction argument of [§66](../66-hidden19/).
For left composition use the shifted map of towers in §62.
After forgetting the shifts, both constructions give ordinary
composition at stage 32. In particular $J(et)=e(Jt)$ there,
by naturality of suspension and associativity. This uses only
$t$ through 32. An extra choice at 33 cannot change the
absolute result through 32. Now $Dt$ can be moved to grade 30
after removing the boundary 8. By the partial-lift version of (1),
$$
                       D(et)=e(Dt)=0
                    \quad\text{absolutely through 32}.
$$

### Finishing the comparison

Subtract $([4]y_{29})et$ to start at 30, keeping a lift through 33.
The first four rows of the table apply to the remainder. The
symbol at 30 is in $\langle3,16\rangle$. Remove 16 by the boundary
from $X_{28}[4]$ and 3 by $R$ of a lift of $X_{30}[3]$, available
by [§52](../52-high/#a-stable-pinch-excludes-the-sixth-differential)
and [§51](../51-tail/). Both have zero $D$ absolutely. For the latter
use $DR=0$ on the actual group. These subtractions have zero bit 1
at 31 by the last test on the two full lifts starting at 30.
The remainder now starts at 31 with bit 1 equal to $[4]y_{29}$
and bit 4 zero.

The columns of $J$ on the remaining units $1,2,8,16,32,64$ at
$Y_{31}$ are $4,8,0,64,0,0$, respectively. Those of $e$ are
zero except for 256 on 64. Thus $[5]$ of their difference is
exactly bit 1. This proves (2). It follows for $y=Rx\in F^{29}$
that $2x$ vanishes through 32 whether or not $i_{32}=0$.
There is no surviving grade 33 by [§52](../52-high/).

In particular a double of a half from grade 20 or later can first
appear at 32 only when $i_{32}=0$ and $(a,q)=(1,0)$. Conversely
these values on an actual such half give a nonzero double.
If $Rx$ starts at 30 one may subtract the same two classes at 30
without changing $eRx$, since $2F^{30}G=0$. All raw cycles at
$Y_{31}$ are accounted for by [§60](../60-targets15/) and
[§62](../62-lambda/). On reaching $Y_{32}$ remove 1 and 12 by
the known boundaries. The remaining unit 6 maps under $e$ to the
nonzero test at $X_{34}$ before additional incoming boundaries,
by [§52](../52-high/#a-boundary-at-32-forces-one-at-34).
In this case the absolute double is nonzero exactly when this
unit is present and $i_{34}=0$. The split high involution contributes
no double.

## An earlier conditional exclusion

For this section denote the bit of the fourth differential
$$
         [2]d_4\bigl(U(164,11)[4]\bigr)\quad\text{in }U(163,15)
$$
by $d$. The following relation ties the first two possible targets
to that particular calculation.
$$
   A_3=1+d,\qquad
   d=0\ \Longrightarrow\ i_{18}=1,\quad 2F^{14}G\subset F^{30}G. \tag{3}
$$
Here $A_j$ is the grade-18 row on the
[eight inputs of §60](../60-grade18/#the-incoming-ranks).
In particular, if $d=0$ a double at 21 must use bit 2 or 32 at
grade 13 after the allowed normalizations. The value of $d$ is
not determined by this equality.

### Two fourth columns

The [low check](low.hpp) verifies directly that the unit 4 at
$(164,11)$ has zero obstruction through 14 in its upward closure.
The only possible outputs through 15 are at 15. Bit 1 there is
already hit from $(164,13)[1]$. Every correction from grades
12 through 14 misses bit 2. This gives the specified test on page
four even if the source itself is hit.

On $Z_{14}[4]$ all obstructions through 18 vanish except possibly
bit 8 at 18. No earlier boundary meets this bit. In particular the
only intervening correction with a nonzero entry there is $Z_{15}[1]$,
and the earlier test $X_{17}[2]$ forces its coefficient to vanish.
In this one calculation the two reduced rows sum to the constant
one. The first row also equals the direct scalar from $(187,12)[1]$
to $(186,16)[1]$. This last scalar is a coordinate in a particular
signed system. The class at $(187,12)$ has earlier obstructions and
the raw scalar alone does not give its fourth differential. Similarly
the raw entry from $(187,11)[1]$ at the same output is $1+A_6$
in this calculation.

### Keeping the null through grade 21

Suppose $d=0$. Remove the normalizing classes of
[§66](../66-hidden19/sigma.md) and [§68](../68-rank21/) through 21.
This applies to an actual half in $F^{14}G$ and also to a half starting
at 13 whose grade-13 symbol belongs to $\langle1,4,16\rangle$.
The remaining bottom at 14 is $68\alpha+8\beta+32\gamma$.
As in [§60](../60-grade18/#choosing-a-null-of-the-double), start
with top $\beta Z_{14}[6]$ and $u_4Z_{15}[1]$. The grade-18
test of this null is $\Phi=\alpha+\beta+u_1$, and the simultaneous
expression for $\Psi$ is zero. Add $\Phi Z_{14}[4]$ to the initial
top. It changes the first test by $\Phi$, since $A_3=1$, and
does not change the second, since $B_3=0$. This uses the individual
zero on unit 4 in [the common check](../60-grade18/check.hpp).
There is no change to the ordinary bottom.

The modified top still extends through 17. The absolute restriction
at 18 and the now zero test extend it through 18. At 19 the vanishing
second test allows the pinches from $Z_{16}[1,16]$ to cancel the
remaining obstruction, then $Z_{17}[2]$ suffices at 20. The initial
top still lies in $\langle2,4\rangle$, so [§67](../67-chi/) applies
to this very choice. The obstruction at 21 has equal bits 16 and
32. As in [§68](../68-rank21/), its only possible surviving symbol
is zero. The absolute double therefore vanishes through 21. The
target list gives (3). This same conclusion holds when $i_{18}=0$
for a half with $\Phi=0$, without adding the extra top.

For reference the **exhaustive grade-18 incoming test** uses the
following columns, after removing the involution at grade 12 of
stem 201. The entries in each row are added. Here $\ell$ is bit 2
of the raw obstruction at $X_{17}$ from $Z_{12}[2]$.

| Column | Input | Test on bit 8 at grade 18 |
|---|---|---|
| 1 | $Z_{14}[1]$ | $A_1$ |
| 2 | $Z_{14}[2]$ | $A_2$ |
| 3 | $Z_{14}[4]$ | $1+d$ |
| 4 | $Z_{13}[1]+Z_{15}[1]$ | $A_4$ |
| 5 | $Z_{13}[2]$ | $A_5$ |
| 6 | $Z_{13}[4]$ | $A_6$ |
| 7 | $Z_{13}[8]+Z_{14}[8]+Z_{15}[1]$ | 0 modulo the first three columns |
| 8 | $Z_{12}[2]+Z_{14}[8]+(1+\ell)Z_{15}[1]$ | $A_8$ |

The rank of the row, taken in common coordinates, is $i_{18}$.
For column 7 take the lift with initial mask 40 of
[§72](../72-incoming19/). The extra unit 32 has zero test in
[§60](../60-grade18/#the-incoming-ranks). Changes starting at 14
are accounted for by the first three columns. In particular, when
those vanish the seventh column is zero independently of these
choices.
For halves starting at 15, the full third kernel is
$\langle65,2,4,8,16,32,256\rangle$. Its 64 masks with first
bit set all have representative $X_{18}[8]$ through 18, and the
other 64 have zero there by [§58](../58-grade15/). All lift through
27. When $i_{18}=0$ any actual lift from the first coset proves
$b>0$. The lift through 27 by itself is insufficient.

## Verification

Run the following from the repository root with assertions enabled.

    python3 -B math/73-doubles/high.py
    python3 -B math/73-doubles/left.py
    python3 -B math/73-doubles/end.py
    python3 -B math/73-doubles/low.py

The [first replay](high.py) uses the unmodified signed input and
widths of [§52 middle](../52-middle/replay.py). The [primary replay](left.py)
checks $RX_{21}[18]$, the right columns at 31, and left multiplication.
For the latter the unknowns are coefficients of a chain comparison
from the output resolution at grade $s$ to the double suspension of
the input resolution at $s-1$. The initial scalar is one on the
generator at $(4,1)$, corresponding to $Sq^2$. The chain equations
use all degrees through 12. On the target of the comparison apply
the instability bound **before** the double suspension. The checker
keeps the full set of solutions, testing each required scalar by
row reduction. It allows the unused bit 8 in the first calculation.

The [end replay](end.py) uses the first 2,703 columns and ordinary
charts of [§70](../70-grade21/), with 823 additional ordinary
columns at grades 34 through 36 and no basis changes. It checks
3,526 columns and 94,715 arrows in stems 173 through 214, grades
20 through 36. The full input can be compared with the compact
resolution by adding `--from-dg DIR`. The secondary width is 24,
the subsequent retained widths are 22, 20, 18, 16, 14 and 12.
The [additional equations](last-stage.hpp) impose the established
third column of §62 and use the Boolean reductions of §67.

The [low replay](low.py) restricts the input of [§71](../71-unit2/)
to stems 142 through 214 and grades 6 through 20, with no basis
changes. It uses the chart specializations and additional equations
of [§69](../69-incoming/), including its Moore projection checks.
It checks 2,448 columns and 89,554 arrows. The widths are 24, 22,
20, 18, 16 and 14. Only scalar entries are used at the final span
in each signed calculation.

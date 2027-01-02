# One ordinary direction measures the entire second row

Use the hypotheses of [the three rows](nend.md) and the
[relative sigma lift](sigcross.md). Use ordinary inclusive cutoffs
and $X,Z,W$ in degrees $200,201,202$. Put
$c=\xi(X_{19}[16])$ and $I=(\pi_{200}B_{29})[2]$. Then
$$
 \boxed{\xi(\pi_{200}B_{29})=\xi(I)=\langle c\rangle,
        \qquad S_{30}=1\iff B=0 .}                               \tag{1}
$$
The second assertion uses the top row on **all** absolute
Moore maps through 29, including pure pinches. In particular
the branch $B=T\ne0$ allowed by the
[endomorphism calculation](nend.md) is impossible. Equivalently
the first bit at 30 on the top can be read without imposing
*any* extension condition above 29 on the bottom. A nonzero
reading suffices for $S_{30}=0$.

The new low calculation removes a possible term on
$X_{13}[38]$ even for $i_{18}=1$. It gives a second way to
exclude the bit $d$ in [the earlier test](d38.md), now on
lifts through 29 with no assumption on their doubles.

## Controlling the top while removing the bottom

Let $E x=x\bar\eta$ on $P_{201}$, using an extension of $\eta$.
We can subtract a fixed lift $x_{68}$ of $X_{14}[68]$ with
$\xi=0$. Use the ordinary lift of $Z_{13}[32]$ through 29 and
its $R$ image starting at $X_{14}[68]$ in
[the ordinary normalizations](rank13cs.md#two-markers-for-the-ordinary-correction-at-19).
Its test is zero since $eR=2$ and doubles through 23 lift
through 34 by [the exponent argument](sat.md#the-exponent).
Here $e$ denotes precomposition by $\eta$.

First take a lift $x$ from 13 with symbol on units 4 and 16,
including all later starts. We also use separately the special
lift on 32 from [the first eta calculation](x32.md#choosing-the-lift-and-reading-the-degree-198-test).
Its construction and the degree-198 test there are independent
of the incoming rank. Subtract this lift first for a general
combination. All readings in this paragraph use the signed
placement of [the common comparison](compat.md).

On either input, use the prescribed eta null through 17 of
[the earlier reduction](erqk.md#two-tests-when-the-half-starts-at-14)
or [the calculation on 32](x32.md#the-eta-cone). Before using
any incoming rank at 18 those calculations give a relative
representative of $ex$ from 18 with initial mask $b\,12$ for
a bit $b$. Both tests at $Z_{19}[8,16]$ vanish with this choice.
For 32, retain the two extra bottom inputs $Z_{18}[4,8]$ in the
final $\nu$ test there. Their columns on
$$
 U(204,18)[1]+U(204,22)[2]+U(204,22)[16]+X_{23}[16]
$$
sum to zero by the [extended check](xicollapse.py). Thus the
argument applies with the same null through 17 even when $b=1$.

For these inputs we claim that after allowing subtraction of $x_{68}$ we can
simultaneously represent $E x$ on $[17,25]$ with pure top at
17, whose $W_{17}$ coordinates satisfy
$$
                    [1]+[2]=0,\qquad [4]=0.                       \tag{2}
$$
The bottom is taken with the preceding null. To check this,
use the cone of $\bar\eta$ for the same extension, as in
[the right Moore calculation](j27.md#the-right-moore-extension).
The degree-three coefficient on $X$ sums the two Milnor entries.
The $W$ auxiliaries used for the bottom contribute by $Sq^1$
on top. Add the top auxiliary $U(203,12)[2]$ with the same
coefficient as $W_{13}[1]$.

For the first list of inputs, $X_{14}[64],X_{14}[2],X_{15}[128]$
are absent by the three early ordinary tests. The top through
15 is zero except for $W_{15}[16]$, which reads $X_{14}[4]$
(the old mask 68). The special input on 32 uses
$X_{13}[32],X_{15}[64],W_{12}[4],W_{13}[2]$, as well as the
same corrections from the earlier reduction. Its top through
15 is again supported just on $W_{15}[16]$. In particular the
two contributions on $W_{15}[8]$ cancel. Subtract the entire
calculation for $x_{68}$ if necessary to clear $W_{15}[16]$.
All statements about the bottom above are preserved with the
sum of the chosen nulls, allowing $b$ to change.

On both lists the two bits 1 and 8 at $W_{16}$ vanish and the
two tests in (2) vanish. Indeed on the first list the only
terms on $W_{16}[1,8]$ and $W_{17}[2]$ are the equal contributions
of $W_{13}[1]$ and $U(203,12)[2]$. The four special inputs for
32 add zero on each of these tests, using the sum at 17.
These are direct projections with the same bottom null. The
auxiliaries $W_{15}[1],W_{16}[2]$ used to clear bottom bits at
18 miss the tests. Equivalently one can add their connecting
changes after reading the tests. There are no $W$ predecessors
from grades 15 and 16 on the indicated later readings. The
[checker](xicollapse.hpp) verifies these projections with all
allowed corrections.

With the top cleared through 15, its symbol through 16 is now
0 or 6. Indeed the bottom is null through 17, and the map extends
through 18. For this last assertion about the pure pinch, restrict the
bottom through 18 to a map supported on 18 using its specified
null through 17. It extends over the Moore source on that one
layer. Subtracting such an extension preserves the chosen top
through 17 and makes the map a pinch through 18. Thus the
second column at $Z_{18}[64]$ on the top
reads zero on $[7]$ as in [the early removal](../54-grade23/#removing-the-early-symbols).
Subtract a pure pinch from the $\nu$ product on $Y_{15}[1]$
of [the same removal](../54-grade23/lifts.md) if needed. This
lift through 25 with initial $W_{16}[6]$ preserves (2), as
checked in the present placement. The null on the bottom through
17 was retained throughout. In terms of the fibre sequence
defining the Moore mapping space, over this null the restriction
through 17 is a pure pinch, with sphere value given by the top
calculation. Nulling that sphere through 16 gives (2) on the
interval starting at 17. This proves the claim.

## Keeping the individual first coordinate for 38

Now let $x$ start on $X_{13}[38]$. Use the null of
[the two readings](q38.md) through 17. We have $\gamma=0$
by [the short extension](g38.md) and $\delta=1$ by
[the two cone comparison](qd38.md). Consequently the readings
on the bottom $z=ex$ are
$$
 z_{18}=b\,12+d\,128,\qquad z_{19,8}=0,\qquad z_{19,16}=d.       \tag{3}
$$
Indeed keep the common bit $b$ without imposing $i_{18}=0$.
The two equal entries at 18 and the equation for $d+z_{19,16}$
in [the same projection](q38low.hpp) are unchanged. Include
$Z_{18}[4,8]$ in the final $\nu$ test there. As for 32 their
total contribution vanishes, with all other entries as before.
The two bits at 19 are linear on the two-layer interval from
18 in the indicated splitting. With the common bottom null
chosen, they involve no assumption about a lift of a raw
symbol at 19.

On $E x$ use again the top auxiliary $U(203,12)[2]$ with
coefficient that of $W_{13}[1]$. The three initial units
$X_{13}[2,4,32]$ have the following summed contributions.
All earlier top outputs are zero.
$$
 \begin{array}{c|cc|cc|ccc}
 &\multicolumn{2}{c|}{W_{15}}&\multicolumn{2}{c|}{W_{16}}
                       &\multicolumn{3}{c}{W_{17}}\\
 &8&16&1&8&1&2&4\\ \hline
 \text{initial triple}&1&1&0&0&0&\gamma+\delta&0
 \end{array}
$$
There are no other entries at 15. This is the direct
[extension check](xd38.hpp) in the prescribed null. The
later changes are as in the first list above, with the
individual first entry zero at 17. In particular subtracting
the calculation on $x_{68}$ can null the contribution due to
$X_{14}[4]$.

Use a lift through 29 of $X_{13}[6]$, which exists by the
[initial basis](b30.md#normalizing-the-bottom), and take
its $R$ image on $Q(12;13,28;29)$. The primary column gives
$Y_{13}[4]$. Thus there is a relative lift $y$ on $[13,29]$
in degree 199 with this symbol. In degree 198 write $T_s$
for the cells. The scalar tests $T_{17}[16],T_{17}[4]$
exclude $Y_{14}[1,2]$ in order. Then $T_{20}[1]$ excludes
$Y_{16}[1]$. Subtract the two degree-199 lifts on
$Y_{14}[32]$ and $Y_{15}[20]$ from
[the three products](../54-grade23/lifts.md) as necessary to
clear $Y_{14}[32]$ and $Y_{15}[4]$, respectively. These
operations can be made through 24. The later test on $Y_{16}[1]$
still holds. The projections on the active $Y$ inputs have
no earlier input predecessors, so the two specified bits can
be cleared in this order.

Take the pure pinch of $y\nu$, defined through 25. Its readings
in the displayed table are $1,1,0,0,0,1,0$, with all other
top outputs through 15 zero. Indeed before the last two
subtractions the contributions from $Y_{14}[32]$ are
$W_{15}[32],W_{17}[1]$ and from $Y_{15}[4]$ are
$W_{16}[8],W_{17}[2]$. No other terms remain except those
from $Y_{13}[4]$. All auxiliaries of degree 203 from 13
are allowed. Subtract this pure pinch. Remove $W_{16}[6]$
as above if needed. The $\nu$ product from $Y_{15}[1]$
has **both** its entries on 1 and 2 at 17 equal to zero
in this projection. Thus (2) holds, and in fact
$$
                     [1]W_{17}=0                                \tag{4}
$$
for this choice on 38. Only equal entries were needed for
the separate calculation on 32.

## Subtracting the sigma product with its Moore lift

Take the degree-194 lift $a$ on $[17,25]$ of
[the sigma calculation](sigcross.md), with $a\eta=0$ on this
interval by [the global eta null](eta-global.md). It has
$2a=0$ on $[17,25]$. Indeed use $Re=2$ from
$Q(16;17,24;25)$ to $Q(17;18,25;26)$, where the shifted
product is already zero after adjoining 17. Extend $a$ over
the Moore source and apply $\sigma$ on a separate parameter.
The resulting Moore map has zero restriction on layer 17
since precomposition by $\sigma$ kills both cohomology classes
of the Moore parameter on a GEM. Its bottom is $a\sigma$,
lifting through 34 with restriction through 25 unchanged.

Its symbol from 18 is 12, and the two tests at 19 on 8 and
16 are zero. For the latter assertion transfer $a$ by its
initial symbol and its actual eta null only. In the low diagram
the eta tests at $U(195,19)[8,16]$ read the two bits 1 and 2
of $U(194,18)$, so these vanish. The $\sigma$ tests at
$Z_{19}[8,16]$ read the first of these and their sum.
The eta auxiliary is used only for the eta tests. The
$W_{17}$ choices of the sigma null miss both coordinates.

Subtract $b$ times this Moore map. For 38 we first have to
eliminate the possible term on 128.

### Comparing two markings via a double

Use the relative sphere lift $z_0$ of $Z_{17}[2]$ through
19 in [the exchange calculation](v20.md#constructing-the-second-comparison).
Both windows in the [checker](xd38.hpp) identify the same
class $m$ on $[18,19]$ by taking $2z_0$ with zero Moore
auxiliary on 17. Its only nonzero entry is $Z_{18}[128]$.
Indeed the $Sq^1$ column has this entry and no term on 19,
all later bottom changes miss 19, and all scalar columns
from $W_{17}$ to $Z_{19}$ are zero. Thus the class lifted
off 17 is independent of the null there as well as of the
choice of $z_0$.

This class lifts through 26. The connecting class of $z_0$
on $[20,26]$ is $x_0$ in [the exchange](v20.md). Its double
is zero there by (2) of that proof, since $Z_{19}[8]$ lifts
through 26 by [the ordinary calculation](z19lift.md).
Hence $2z_0$ lifts, and the same connecting obstruction
applies to $m$ by naturality.

Let $z'$ be the bottom after the sigma subtraction, lifted off
17 using its prescribed null. It lifts through 26 retaining
its restriction through 25. Indeed the original product does
so, the sphere sigma product does too, and the changes of null
are connecting changes. Through 19 we can therefore write
$$
                        z'=d m+j(t)
$$
where $j$ includes the last layer. The class $t$ lifts through
26 by the same connecting argument. It is unique since first
boundaries on this minimal interval vanish. Thus
$t\in\langle6,8,16\rangle$ in the original coordinates by
[the test through 26](z19lift.md#through-29). By (3) its
bit 8 is zero and bit 16 is $d$, since the change from units
2 and 16 to masks 6 and 20 preserves both readings. This
description, using $m$ and a terminal class, transports to
the late window without identifying any free signed entries.

For the given Moore map through 25 with this bottom,
include the ordinary extension of its bottom through 26.
In the late diagram with the original $Z_{19}$ coordinates
the [three direct tests](xd38.hpp) read as follows for some $k$.
$$
 \begin{array}{c|l}
 Z_{21}[2]&w_{17,1}+z'_{20,16}\\
 X_{23}[2]& z'_{20,1}+z'_{20,4}\\
 X_{26}[2]& t_2+t_4+t_{16}+z'_{20,16}
                   +k(z'_{20,1}+z'_{20,4}).
 \end{array}
$$
Here $t_j$ is bit $j$ of $t$. There are no missing terms
from $Z_{18}[128]$. All three readings use the same inputs
since their contributing predecessors are minimal and the
reached outputs form an antichain. A choice of Moore extension
on the last layer of the bottom is unnecessary for the last
row, which tests the sphere alone. The first row uses the
prescribed top through 17. Its bit is intrinsic on the first
layer of $[17,25]$, where the bottom is zero. Adding the first
and last rows and $k$ times the middle one now gives
$$
                      0=w_{17,1}+d=d
$$
by (4). This excludes 128.

For every one of the lists, the bottom now starts at 19,
with both tests zero. The restriction through 23 lifts absolutely
through 33 by [the intrinsic formula](xi.md) and the sigma lift.
The chosen low null can therefore be used to represent that
extension from 19. Its raw symbol is zero or 6 by
[the raw restriction](z19lift.md). Remove 6 by $E$ on a lift of
$X_{17}[1]$ as in [the product at 17](a28x17.md). This leaves
the initial top unchanged, since $\bar\eta$ kills single-layer
inputs. Its contribution to $\xi$ is a multiple of $c$ by
[the reduction on 6](erqk.md), using the absolute involution of
this lift. At 20 subtract $E$ on a lift of $X_{19}[16]$ for
the sole possible initial symbol 32 as in
[the prefix argument](sat.md#restricting-farther-to-grade-19).

## A relative double excludes the unit at 22

At 21 and 22 use the [ordinary connecting corrections](../60-incoming32/#remaining-possibilities-at-grades-21-through-23)
from $W_{17}[1],W_{20}[1],W_{19}[2,16]$. They are internal to
the interval from 17. Change the bottom null so it starts at
22 with symbol 0 or 2. Such changes preserve (2) since changing
a bottom null by a sphere lift changes the top by its double,
zero on a single layer. The bottom on $[22,25]$ still lifts
through 26. All the bottom products used for this step do so,
and a change of null contributes a connecting class over the
tail. Equivalently its obstruction is that of its image on the
interval from 17 by naturality.

Suppose the symbol is 2. The scalar obstruction on $X_{26}[4]$
forces bit 4 of $Z_{23}$ to be one. The two $Sq^1$ projections
then show that the double on $[22,25]$ can be represented from
25 with **both** bits 1 and 4 set. Indeed with zero Moore
auxiliaries there is no earlier output and each bit reads
exactly $[4]Z_{23}$. This is the [upper check](xicollapse.hpp).

On $[17,25]$ the given Moore map is a null of this same double
with the lower choice (2). Comparing the two nulls through 24
gives a class in degree 202 on $[17,24]$ with (2) and with
obstruction bits $(1,1)$ at $Z_{25}[1,4]$. This is the
homotopy fibre description of the difference of nulls, retaining
the prescribed bottom throughout. The test $Z_{21}[2]$ forces
$[1]W_{17}=0$, so (2) leaves only $8,16,32$. The
[two final readings of §54](../54-grade23/#the-two-coordinates-at-25)
exclude $(1,1)$ on precisely this list. This contradiction
rules out unit 2.

The remaining bottom through 23 extends through 34 by
[the calculation from 23](chi_zero.md) and
[the relative count](sat.md#the-relative-count). All products
removed except the two multiples of $c$ also lift through 34
on their prefixes through 23. This puts the second test in $\langle c\rangle$ for every input on the lists
by the intrinsic product formula. Remove the two actual
involutions at 12 and 13 by
[the initial basis](b30.md#normalizing-the-bottom). The three lists now
cover all classes through 29 by subtraction. This argument did
not require that those classes themselves be involutions.
The lift from $X_{19}[16]$ belongs to $I$ by
[the finite involution test](h30invol.md), so the first equality
in (1) follows in both directions.

## The three rows

If $B=T\ne0$, it vanishes on pure pinches, so the ordinary
incoming test at 30 vanishes. Then $B$ vanishes on all Moore
extensions of lifts from 19 by [the late test](h30B.md).
This gives $c=0$, contrary to $T\ne0$ by the first part of (1).
Apply [the endomorphism criterion](nend.md) to conclude (1).

In particular $m_0=3$ exactly for $S_{30}=0$ and $c=1$.
For $S_{30}=0$ one has $m_0=2+c$. For $S_{30}=1$ it is
the rank of $(P,T)$ alone. In all cases
$$
              A_{32}\le c\le i_{34},\qquad
              S_{18}=1\ \Longrightarrow\ A_{30}=S_{30}=1 .
$$
Indeed the two ranks of $(D,\xi)$ on all bottoms and on
involutions are $A_{30}+A_{32}$ and $A_{30}+A_{32}-S_{18}$
by [the quotient calculation](quotient23.md). Both project to a
line of rank $c$ on the second factor. A loss of one requires
$A_{30}=1$ and is impossible if the restricted image contains
$(1,0)$, as it does for $S_{30}=0$ by
[the involutive source](h30xi.md). The two bounds on $c$
follow from [the two tests](xi.md).

Run `python3 -B math/75-h/xicollapse.py` at the repository root.
The early window uses the same placement as the eta calculation.
The late one reads relative obstructions on the new interval.

Run `python3 -B math/75-h/xicount.py` for the enumeration.
It tests all nested subspaces of the two-dimensional space of
$(D,\xi)$ for all bottoms and their involutions, with the two
given ranks and common projection on the second factor.
The 105 rows of the earlier checkpoint lose precisely the six
with $S_{18}=1$ violating the implication above. The 99 remaining
rows give 96 signatures and all 20 pairs. The conditional counts
use distinct pairs within each cell.

| $S_{30}$ | $c$ | Rows | Pairs |
|---|---|---:|---:|
| 0 | 0 | 27 | 9 |
| 0 | 1 | 9 | 5 |
| 1 | 0 | 45 | 13 |
| 1 | 1 | 24 | 8 |

The same pair may occur in several cells. These are projections
of necessary conditions. The calculation does not prove
realizability of a remaining row.

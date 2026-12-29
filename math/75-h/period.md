# The stable eta product at the terminal test

Write $L[i,j]$ for the stable sphere tower on grades $i$ through
$j$ inclusive. We use the signed comparison hypotheses of
[§41](../41-incoming37/stable.md), with the same Lin coordinates.
Let $z$ denote the terminal image of $S(195,34)[3]$. This is the
[stable test for the pinch of $v$](v.md).

There is an exact product formula. Take any class $y$ on $[30,34]$
in stem 194 whose initial symbol is $a\cdot1+b\cdot68$ in $S(194,30)$,
where $a,b\in\mathbb F_2$. Then
$$
         \boxed{\eta y=b z\qquad\text{on }[28,34].}             \tag{1}
$$
Every such symbol admits a lift. The same conclusion holds on
enlarging further to $[27,34]$ if the symbol differs by a sum of
second and third incoming images. Indeed connecting classes on
$[30,34]$ from $[27,29]$ realize these changes and become zero on
adjoining that interval. The image of $z$ on $[27,34]$ is nonzero
by [the stable test](v.md). The formula on $[28,34]$ for the
specific symbol $69$ is independent of chart differentials.

Consequently if a class with $b=1$ maps to zero under $\eta$ at the
absolute cutoff 34, $z$ must be an absolute incoming image. Conversely
if its product is nonzero there, the pinch of $v$ is nonzero and
$h\ge1$ by [the rank formulas](../74-theory/cuts.md). This leaves
the absolute product open.

## Simultaneous cone lifts

Use the cone of $\eta$ with bottom degree 194 and top degree 196.
Prescribe bottom inputs in stem 194 and auxiliary top inputs in
stem 196. The two obstruction stems are 193 and 195. On an interval
of height one the bottom and top scalar entries and the cross
$Sq^2$ entry compute these obstructions. In each of the simultaneous
tests below the prescribed cells are incomparable. In their upward
closure through 34, every cell of either obstruction stem strictly
above an input has height one from each input it is above. These
obstruction cells are incomparable and none precedes another input.
The [signed check](period.hpp) verifies all these assertions, including
zero entries.

Thus one can prescribe the input symbols together and work in their
upward closure. The obstructions in that closure add as displayed
since every interval being evaluated is direct or empty. This is the
[same lifting argument](../60-targets15/#reading-the-signed-rows)
on both cells. If only a terminal top obstruction remains, the bottom
restriction exists through 34 and its $\eta$ product is represented by
this top obstruction. Indeed the top data through 33 give a null of
the attaching composite through 33. Its discrepancy on extending
the bottom to 34 represents the composite on the full interval, by
the cofiber sequence. A top input never imposes a bottom value.

First work on $[29,34]$. Let $\alpha$ be the scalar on
$S(195,33)[2]\to S(194,36)[1]$. Use either or both of the following
prescriptions. Each entry gives a mask in the indicated stem.

| Prescription | Bottom 30 | Bottom 31 | Top 29 | Top 30 |
|---|---:|---:|---:|---:|
| $P$ | 68 | 0 | 4 | 1 |
| $Q$ | 1 | 4 | 1 | 0 |

Use $A,C,D,E,U,V$ for the obstruction coordinates in the following
table. All other coordinates vanish for both prescriptions and for
each of the four corrections. The table gives the corrections,
with $\rho$ a common undetermined coefficient.

| Output | Bottom 31 unit 1 | Bottom 32 unit 1 | Top 31 unit 1 | Top 31 unit 2 |
|---|---:|---:|---:|---:|
| $A=S(193,33)[2]$ | 1 | 0 | 0 | 0 |
| $C=S(193,34)[4]$ | $\rho$ | 1 | 0 | 0 |
| $D=S(195,33)[8]$ | 0 | 0 | 1 | 0 |
| $E=S(195,33)[16]$ | 0 | 0 | 0 | 1 |
| $U=S(195,34)[1]$ | 0 | 0 | 0 | 0 |
| $V=S(195,34)[2]$ | $\rho$ | 1 | 0 | 1 |

The signed relations give
$$
 U(P)=(V+C+E)(P)=\alpha,\qquad
 U(Q)=(V+C+E)(Q)=1+\alpha .
$$
Eliminate $A,C,D,E$ in that order. This gives terminal top values
$\alpha z$ and $(1+\alpha)z$. In particular $P+Q$ gives $z$
without determining $\alpha$.

The same check detects $z$ on $[29,34]$ directly. Among all stem-196
inputs there, only $S(196,29)[4]$ and $S(196,29)[1]$ can contribute
to $U$. Their coefficients are forced to vanish by the tests on
$S(195,31)[2]$ and $S(195,33)[2]$, respectively. The intervals
to all three tests are direct or empty, so the
[joint test rule](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
applies.

## Removing all later bottom changes

The map
$$
       \eta:\pi_{194}L[31,34]\longrightarrow\pi_{195}L[28,34]
$$
vanishes. To see this, the bottom unit 1 at 31 has nonzero second
column $A$, and the bottom unit 1 at 32 has nonzero second column
$C$. Both facts are in the correction table. It therefore suffices
to produce individual lifts at 31 of units $2,4,8$, then at 32 of
unit 2, then at 33 of all units, each having zero product after
adjoining the earlier grades. Subtracting these successively leaves
a terminal bottom class whose product vanishes on the elementary
layer.

* For unit 2 at 31 add bottom unit 1 at 32 and top unit 2 at 31.
  All obstructions vanish.
* For unit 4 at 31 take top units $16$ at 28, $4,8$ at 29 and
  $1$ at 31. The only possible nonzero coordinates are $E,V$,
  and their coefficients coincide. Remove both by top unit 2
  at 31. This correction uses the same fifth arrival as
  [the stable pinch at 33](../74-theory/stable34.md).
* For the other listed units all obstructions vanish with no
  auxiliary inputs.

These are separate cone lifts using the same direct interval checks.
Thus the product formula for the chosen prescriptions holds for
every lift after adjoining grade 28.

## Identifying the third scalar

The signed rows give zero second column on $S(195,33)[2]$ and
no third entry outside bit 1 of $S(194,36)$. Its third differential
is nonzero by a short product identification in the
[stable staircase](../32-prime2-dec26-cut37-lemmas/verify_cut37.py).
Indeed multiplication by $g\in S(20,4)$ starting at $S(115,17)$
has the following successive matrices, listing columns as masks.

| Input | Columns |
|---|---|
| $S(115,17)$ | $1,0$ |
| $S(135,21)$ | $1,0,2,0$ |
| $S(155,25)$ | $2,4,8,16$ |
| $S(175,29)$ | $1,2,8,16,0$ |

Thus the image of $g^4$ is the line on unit 2. The chart records
the four successive products on labels
$2530,4518,7079,10368,14825$ and a nonzero third differential
from 14825 to 15234. This gives $\alpha=1$ without identifying
unrelated basis entries. It proves (1).

Run `python3 -B math/75-h/period.py`. The [replay](period.py)
uses the stable primary resolution on stems 151 through 198 and
grades 23 through 37, primary limit 21 and widths
$16,15,13,11,9,7,5$.

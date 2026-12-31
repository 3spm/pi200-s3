# Two relative eta tests for the ninth source

Use the Lin stable tower $L$ with inclusive cutoffs. Write
$U_s,V_s,W_s,A_s$ for the stable second pages in stems 196,
197, 198, 199. The coordinates here are the original ones on
all four stems.

* Every lift of $U_{25}[2]$ through 27 has **nonzero** right
  $\eta$ product on $L[21,27]$. This includes the restriction of
  [the lift through 33](ninth_four.md).
* Suppose $t$ on $L[24,29]$ is of degree 196. If $t\eta=0$ on
  $L[21,27]$, its restriction through 25 extends on $L[21,34]$.
  Thus any source from 24 through 33 with obstruction
  $S(195,34)[3]$ must have nonzero product on $L[21,27]$, by
  [page-nine survival](v.md) on $[26,34]$.
* In the second assertion a vanishing test on $L[19,27]$ suffices
  **unless** $d_5 A_{23}[2]=W_{28}[4]$. There is a common
  coefficient $m$ for the two questions. In particular no
  assumption on the value of the ninth differential is needed.

## The cone

Use $C=S^{196}\cup_\eta e^{198}$ in the [signed diagram](eta25.hpp).
For a product null on $[19,27]$ extend over $C$ with the given
bottom representative, zero before 24. Such a representative can
be kept fixed by homotopy extension. Denote the bits on
$W_{20}[1,8]$ by $a,b$, those on $W_{21}[1,2]$ by $c,d$,
and the bit on $U_{25}[2]$ by $x$. The top tests are
$$
\begin{array}{c|l}
V_{23}[1]&a\\
V_{24}[2]&r a+c+d\\
V_{25}[4]&s a+b+d\\
V_{27}[1]&k a+m c+x .
\end{array}
$$
Here $r,s,k,m$ are local signed entries. The terms from the
bottom use $Sq^2$, those from the top use scalars. Use the
[joint projection rule](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
All intervals across are direct or empty, with the contributing
inputs and tested outputs forming separate antichains. No
allowed input or tested output precedes any of the five inputs
shown. The list permits all top corrections from 19. In particular
the argument does not restrict the choice of null of the product.

It follows that $a=0,\ b=c=d$ and $x=mb$. Thus $x=0$ if the
null is available from 21. This proves the first assertion.

An earlier attempted argument for setting $m=0$ used label 12885
at $(198,20)$. This does **not** work. Level 9000 supplies a lift
but does not exclude an incoming image, as already noted in
[§36](../36-survivors/#interpretation-and-replay).
In fact the second incoming columns from $(199,18)$ are 48 and
32, and all primary $h_1,h_0$ products from $V_{19},W_{19}$
land in their span. In particular the chart expression
$h_1^2x_{196,18}+h_0^2h_4 x_{183,17,2}$ cannot supply $b=1$.
A pure top lift from 20 has zero bits 1 and 4 and equal bits
2 and 8 by the direct tests on $V_{23}[1],V_{24}[8],V_{22}[16]$.
A lift through 27 with bit 8 set would force $m=0$ by the table.

## Removing the two layers

Suppose the cone test gives $x=0$. At 24 remove the second
images $1,2,16$. The second kernel leaves at most 4, which
we subtract by [the corrected eta lift](moore.md). This lift
restricts through 25 to a product on an input from 21,
with the null through 23 prescribed in that construction.

For clarity the zero on $U_{25}[2]$ persists in this same diagram.
There is no path to that cell from stems 195,197 starting at 20
or stem 196 starting at 22. This checks the product, the null
used to move it up, and the connecting changes from 22 and 23.
Equivalently project to the downward closure of the cell. The
indicated corrections restrict to zero there, and $x$ is just
the value on a single terminal layer. No comparison between
individual signed entries in two different calculations is used.

The difference still lifts through 29. At 25 remove the second
image 8. The second kernel modulo this image has units 2 and 4,
and the fourth test at $S(195,29)[4]$ rules out 4 by the
[source reduction](v.md#the-next-three-possible-sources). Bit 2
is already zero. Thus through 25, after adjoining grade 21,
the only class subtracted that need not vanish is the restriction
of a class extending through 34.

## The common fifth test

The unit $A_{23}[2]$ has an upward-closure lift through 27.
There is no reached obstruction cell through that grade. At
28 its entire obstruction is $m W_{28}[4]$. Here the scalar
from $A_{23}[2]$ is equal, after the signed reduction, to the
scalar from $W_{21}[1]$ to $V_{27}[1]$ above.

Moreover $W_{28}[4]$ is nonzero on $[24,28]$. Indeed for every
input in $A_{24},\ldots,A_{27}$ the scalar into that bit
vanishes on a direct or empty interval. Thus it is nonzero on
page five, since it also lifts through 31 as in the product
calculation below. If $m=1$, this is a genuine nonzero fifth
differential. If $m=0$, the symbol remains nonzero even on
$[22,28]$. To see this, allow all inputs in $A$ from 22.
The second test on $W_{24}[8]$ reads only bit 1 at $A_{22}$,
so that bit must be zero. All remaining entries into $W_{28}[4]$
are direct or empty with zero scalars. Consequently
$$
      W_{28}[4]=0\text{ on }[22,28]\quad\Longleftrightarrow\quad
      m=1.
$$

## Two right products

For a degree-196 lift $t$ on $[24,28]$ with initial symbol
zero or 4, we have
$$
                    t\eta^2=x W_{28}[4]\quad\text{on }[24,28].
$$
For the first product, through 27 the only reached outputs in
stem 197 are as follows.
$$
\begin{array}{c|l}
U_{24}[4]&V_{25}[16]\\
U_{25}[4]&V_{26}[8]\\
U_{25}[2]&V_{27}[9]\\
U_{26}[2]&V_{27}[32]\\
U_{26}[4]&V_{27}[16].
\end{array}
$$
These are the direct $Sq^2$ entries. Use the upward closure
of the allowed bottom inputs for $t$. A representative there
exists since outside this closure the initial value is zero and
there are no later stem-196 cells. The product remains supported
there. For the bit $V_{27}[1]$, project to its downward closure
inside this subdiagram. Only $U_{25}[2]$ precedes that bit among
the bottom inputs, on a direct interval. Thus its product
coefficient is $x$, read using the cone on $\eta$ with zero
auxiliary input. No other reached bit precedes it.

Take the second product, now keeping the upward closure of
the reached stem-197 cells. Indeed the product through 28
can be represented there, including all stem-197 cells at 28.
In the complement there are no stem-197 cells in the first
closure. The only reached output through 28 in stem 198 is
$W_{28}[4]$, with just the primary $Sq^2$ from $V_{27}[1]$.
This proves the formula. Applying it to the known lift of
$U_{25}[2]$ through 33 gives a lift of the symbol $W_{28}[4]$
through 33. To retain the initial layer, lift off grades
24 through 27 using the same null as in the product calculation.

In particular for an input starting at 24, lifting through 29
and giving the terminal obstruction from its prefix through 25,
the square product is nonzero on $[24,28]$ after the second
images at 24 are removed. The argument at 25 then forces $x=1$.
In using the test after adjoining earlier layers one must still
account for the connecting changes. We have not shown that the
square product survives absolutely.

## Replay

    python3 -B math/75-h/eta25.py

The [driver](eta25.py) uses the [stable window](estables.py)
enlarged to stems 165 through 205 and grades 16 through 36,
widths 19 down to 8 in steps of one, with the
[unshifted placement](ninth_symmetry.py). The primary matrix
into grade 17 is supplied by the same resolution. The chart
supplies the additional dimensions at 16. No staircase
constraints on the signed entries are used.

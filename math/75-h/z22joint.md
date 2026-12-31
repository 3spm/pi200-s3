# A simultaneous test at 30 and 34 on the unit at 22

Use the ordinary signed tower, the [common placement](../../A_28.md#a28translation)
and the hypotheses of [the height-two formula](h2.md). Let
$X,Z,W$ denote degrees 200, 201, 202, and $P[i,j]$ the interval
including both endpoints. All symbols use the coordinates of
[the upper calculation](h30sigma.py). In particular the three
basis changes at $X_{21},X_{23},Y_{28}$ do not change any of the
symbols below.

Write $z=Z_{22}[2]$, $a=X_{30}[1]$, $y=X_{34}[2]$,
and $\alpha=z_{23}$ as in [§70](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30).
When $\alpha=0$, define $\beta$ by the calculation below. Then
$$
\begin{aligned}
 z\text{ lifts on }P[22,34]&\iff \alpha=0\text{ and }\beta=0,\\
 \alpha=0&\Longrightarrow [2]\partial_{34}\widetilde z=\beta
     \quad\text{for every lift through 33}.
\end{aligned}
$$
In particular $\alpha=1$ implies $i_{30}-1=1$ and
$\alpha=0,\ \beta=1$ implies $i_{34}=1$. These are sufficient
tests for the corresponding incoming ranks. A zero does not rule
out earlier sources.

## The recurrence

For any of the unit inputs $i$ and tests $t$ below use $D(i,t)$ for
the unshifted scalar entry of an interval of height one or two and
zero on an empty interval. Between equal stems use the $Sq^1$
entry. Put
$$
 M(i,t)=D(i,t)+[i=z]\sum_{u\in C}D(u,t),\qquad
 C=\{X_{27}[16],X_{28}[4],X_{31}[1]\}.
$$
Begin with coefficient $x_z=1$ and every other coefficient zero.
For each row assign $x_i=\sum_j M(j,t)x_j$ using the test $t$
at the left and the coordinate $i$ at the right. Read the rows
in the displayed order.

| Test $t$ | Coordinate $i$ |
|---|---|
| $X_{26}[1]$ | $Z_{23}[1]$ |
| $X_{26}[4]$ | $Z_{23}[4]$ |
| $X_{26}[8]$ | $Z_{23}[16]$ |
| $X_{27}[1]$ | $Z_{24}[4]$ |
| $X_{27}[4]$ | $Z_{24}[2]$ |
| $X_{27}[8]$ | $Z_{25}[16]$ |
| $X_{27}[32]$ | $Z_{25}[2]$ |
| $X_{28}[1]$ | $Z_{25}[1]$ |
| $X_{28}[8]$ | $Z_{25}[8]$ |
| $X_{28}[2]$ | $Z_{26}[1]$ |
| $X_{30}[4]$ | $Z_{23}[8]$ |
| $X_{29}[8]$ | $Z_{27}[1]$ |
| $X_{29}[16]$ | $Z_{26}[2]$ |
| $X_{30}[16]$ | $Z_{27}[8]$ |
| $X_{30}[64]$ | $Z_{28}[8]$ |
| $X_{31}[2]$ | $Z_{29}[1]$ |
| $X_{32}[1]$ | $Z_{30}[1]$ |

The readings on $a,y$ are $\sum_j M(j,a)x_j=\alpha$ and
$\sum_j M(j,y)x_j=\beta$, the latter used only for $\alpha=0$.
The recurrence is a formula in actual signed entries. It does not
require the vector constructed with all free variables zero to
give a lift on the full tower.

## Verification

By §70 the initial symbol extends through 29, and at 30 the
test on $a$ is $\alpha$ with every correction allowed. If it
vanishes there is a lift through 33 by
[the construction of the low symbol](r23half.md#the-low-symbol),
which also uses [the exclusion at 32](from20.md). Take such a
lift. The obstruction at 34 is removable exactly when the bit
on $y$ is zero, since the other possible directions are the
second images $1,12$ by [§65](../65-incoming34/).

Take the table of tests together with $a,y$, temporarily
deleting $X_{26}[8]$ and $X_{27}[32]$. The remaining tests are
incomparable. Include $z$ and all possible later inputs through 33.
Every interval to a test has height at most two. Besides the
degree-201 middle cells, which supply free changes of extension,
the middle cells are exactly
$$
 C\cup\{X_{26}[8],X_{27}[32],X_{29}[4]\}.
$$
The two deleted rows are therefore available as scalar equations
on the initial antichain. The first three equations give
$x_{Z_{23}[1]}=x_{Z_{23}[16]}=0$ and $x_{Z_{23}[4]}=x_z$.
On each member of $C$ the two surviving contributions are
from $z$ and $Z_{23}[4]$, each with coefficient one. The carry
is $x_z$. There is no carry at $X_{26}[8]$ or $X_{29}[4]$ and
every $Sq^1$ entry from $X_{27}[32]$ into the tests vanishes.
Thus the [spherical evaluation](h2.md) gives exactly $M$ on
this system. In particular the projected lift satisfies all 17
equations simultaneously.

Each indicated coordinate has entry one in its own row and zero
in all previous rows. Besides $z$ and these coordinates the only
inputs reaching the projection are
$$
 Z_{23}[2,32],\quad Z_{24}[1,8],\quad Z_{25}[4,32],\quad Z_{27}[4].
$$
A list inside brackets here denotes separate units.
The bit on $Z_{23}[2]$ can be cleared using a connecting class.
Indeed take $W_{18}[1]+W_{19}[16]+kW_{20}[1]$ with
$k=D(W_{18}[1],Z_{22}[2])$. The three inputs are incomparable.
In their upward closure the degree-201 outputs through 23
form an antichain with only direct intervals across. The sum
vanishes through 22, and at 23 it has bit 2 one, with other
possible bits 8 and 32. This gives the stated connecting class
on $[23,34]$ by the [direct lifting argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
Subtracting it leaves the obstruction at 34 unchanged.

For each of the other six free positions, set $x_z=0$, set that
position to one and all other free positions to zero. The same
17 assignments give final reading zero at $y$ in each case.
The [checker](z22joint.hpp) verifies these six identities by
expanding the signed pivots, sums and products in the binary
Boolean ring using the [arithmetic at 13](a28value13.hpp).
Thus the reading for the original lift is the recurrence above.
This comparison takes place entirely in the projected equations.

## Integer consequence and replay

A failure to lift $z$ through 34 would give
$(i_{30}-1)+i_{34}\ge1$. After the [double calculation](erjoint.md) this
would leave 78 of the 120 witnesses, with 16 distinct pairs,
excluding $(25,4),(27,3),(28,3),(30,2),(32,1),(33,0)$.
The calculation leaves the value of the test open.

Run `python3 -B math/75-h/z22joint.py` from the repository root.
The signed data, widths through gap 16 and margins are those of
[the upper comparison](h30sigma.py). No free coordinate is
transferred across windows.

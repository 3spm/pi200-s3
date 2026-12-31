# Removing filtration 23 from the five-sphere comparison

Use the hypotheses and notation of
[the three-block comparison](c20tri.md) and
[the eta constraint](c20eta.md). Use original coordinates.
If $c$ has degree 201 on $C[20,31]$ and $(\phi c)_{21}=6a+24b$,
then for the [partial stable lift](hnu21.md) $z$ from
$S(193,19)[1]$ one has
$$
             \boxed{\sigma c=b\nu z\quad\text{on } L[18,23].}
$$
Consequently a five-sphere source for $Hv$ at 34 from 20
must have **boundary 24 or 30**. In particular it must have
raw stable symbol $S(196,20)[18]$.

## One more layer

Use exactly the marked diagram $N\to R\to\Omega^2 L$ of
[the three-block argument](c20tri.md#three-blocks).
We use $R_s$ below for stable stem 193 at grade $s$, distinct
from the middle tower $R$. Write $D_s$ for stable stem 192,
$U_s,V_s$ for stems 196,197 and $T_s,Y_s,X_s,Z_s$ for the
ordinary three-sphere layers in degrees 198 through 201.
In the marked diagram the physical positions are
$$
      (n,s),\quad (n-2,s+1),\quad(n+2,s+4)
$$
for ordinary layer $(n,s)$ in the first block, ordinary layer
$(n,s)$ in the second, and stable layer $(n,s)$ in the last.

Take the degree-199 class $w$ on $R$ constructed
[by keeping the null](c20tri.md#entering-the-diagram).
On the first layer at physical 21 its first symbol is $6a+24b$
on $Y_{21}$ and its second component is zero. The connecting
operation with the split initial null computes $\sigma c$
up to orientation through stable grade 25, with 18 adjoined.

As in [the product comparison](c20tri.md#comparing-with-a-product)
use $S^{195}\cup_\nu e^{199}$. Prescribe $w$ on top and $bz$
on the bottom in the stable fibre. The obstruction in the
stable summand on top represents the difference. This difference
is zero on $L[18,22]$ by the short calculation. Thus we can
make the comparison through physical grade 26. To spell out
the lower cutoff, use the split null at physical 21. This
gives the image starting on the stable interval from 18,
and the bottom starts at physical 23. A null on $[18,22]$
is exactly a continuation of the comparison through physical 26
with this choice at 21. A null at 22 in physical coordinates
need not be prescribed. Equivalently, each incoming change used
in the short calculation has a preimage in the stable top block
at grade 18 or later. Use it to adjust the partial comparison.

Test the next obstruction at $U_{23}[4]$, physical grade 27.
Any change of the null through 22 is allowed. In particular we
do not identify a chosen second coordinate from the short
calculation with a signed coordinate in the longer diagram.
The top input projects to the prescribed class $w$ through 27
and the bottom to a lift of the prescribed stable input through
at least physical 27.

## The simultaneous projection

Write $y_i$ for the coefficient at $Y_{22}[i]$, $t_i$ at
$Z_{21}[i]$, $v_i$ at $Z_{22}[i]$, and $r_i$ for the bottom
input at $R_{20}[i]$. The following are the six preliminary
obstructions. They must vanish since the projected inputs lift.
Stars may denote different coefficients.
$$
\begin{array}{c|l}
 X_{23}[4]&y_1\\
 T_{26}[16]&y_4\\
 T_{25}[1]&a+*y_1+y_2+y_4\\
 X_{24}[4]&t_1\\
 X_{24}[1]&a+b+*y_1+v_1\\
 D_{23}[1]&r_1
\end{array}
$$
Thus $y_1=y_4=t_1=r_1=0$, $y_2=a$ and $v_1=a+b$.

Write $f$ for the scalar from $Y_{21}[2]$ to $U_{23}[4]$.
The final obstruction on this unit is
$$
     f(a+b)+*y_1+y_2+*y_4+*t_1+(1+f)v_1+b+r_1
                = f(a+b)+a+(1+f)(a+b)+b=0.
$$
Here the bottom contributes $b+r_1$ by its $Sq^4$ entries.
The value of $f$ is immaterial. In particular the coefficient
$1+f$ is evaluated in exactly the same diagram as $f$.

The [column checks](c20term.hpp) allow all top inputs in the
two ordinary blocks from physical grade 22, and all the stable
top inputs from physical 21. On the bottom allow every correction
from $R_{20}$ on. Together with the prescribed initial coordinates
these include all possible inputs through physical 26. In the
projection to the predecessors of the seven tested cells, the
inputs form an antichain, as do the outputs, and each interval
across is direct or absent. No allowed input or tested output
precedes a contributing input. The preliminary tests on the
ordinary blocks only use the top cell, and the test on stable
stem 192 only the bottom. Thus the
[joint projection rule](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
applies, using the two-cell parameter for the last test.

This gives a representative of the difference on $L[18,23]$
supported at 23 with bit 4 zero. It extends through 29 since
the difference does. Indeed its changes from a chosen lift off
22 are connecting from $[18,22]$ and extend over the whole
tail. The [second and fourth tests](v.md#the-next-three-possible-sources)
kill units 2 and 1 after removing the second image 8.
This proves the displayed equality. Reversing orientation of
$b\nu z$ gives the same conclusion. One may take a negative
bottom input in the test, since it has the same initial symbol
and the corrections are arbitrary.

## Consequences

The stable difference in [the eta constraint](c20eta.md)
can now be taken to start at 24, so $d=0$ there. More explicitly,
when lifting the difference off 23 use the equality just proved
on $[18,23]$. Its restriction to $[21,23]$ is therefore
connecting from $[18,20]$ and the same four rows apply.
Thus in the diagram of that constraint
$$
                    x=mb(1+\theta).
$$
In particular $b=0$ would make the entire prefix through 25
extend through 34, contrary to [page-nine survival](v.md)
for a source hitting $Hv$. Hence $b=1$ in that application.
This gives the two asserted boundaries and the
[raw stable symbol](c20cone.md). Neither the stable ninth
differential nor the obstruction of the partial $\nu$ product
at the upper end has been evaluated by this argument.

## The signed diagram

Run the following with assertions enabled.

    python3 -B math/75-h/c20term.py

Use the same replacement, marking and [common placement](../../A_28.md#a28translation)
as in the shorter calculation. The physical window is 186 through
204 and 20 through 31, with primary degree bound 21 and subsequent
widths $16,15,13,11,9,7,5,3,1$. There are 941, 941 and 1002 cells
in the three blocks. We describe the extra constraints in the
[driver](c20term.py).

First solve the pure secondary systems on the ordinary window
183 through 211 and 13 through 34 and the stable window 165 through
205 and 16 through 36, both with secondary width 19. The
[ordinary input](c20tri.py) only prescribes fixed second columns.
For the [stable input](eta25.py) no second columns are supplied.
Take the gauges of these systems on the full windows. Each
homotopy change there is a permitted pure change of the corresponding
block, extended by zero elsewhere. The two ordinary blocks use
the same ordinary tower, with a translation and suspension.
They can use the same choices of pure entries. Equivalently one
takes the pure diagrams first and uses the marked replacement
relative to the pure blocks. The pure primary and pure secondary
restrictions are unaffected by changes on strictly mixed blocks.
Keep every free variable of these pure secondary solutions, sharing
it on restriction. No higher pure entries are prescribed in this
way.

For the mixed secondary entries between adjacent blocks use the
primary comparisons of [the primary cone calculation](c20cone.md)
through operation degree 11 where available. The comparison systems
use bound 12 and supply all the free coefficients. Only the export
range is enlarged. Changes of these comparisons by homotopies
on the retained cells are allowed in the full primary systems by
extending the homotopies by zero. Their normalization can thus
be used along with the supplied equations. The across-both-blocks
entry in gap two is zero by the marked construction. The driver
then solves the ordinary signed equations with no further input
in gaps three and above. The assertions check the stated formulas
on every remaining choice, without selecting values of the free
variables.

# A stable representative through 22 for the source from 20

Use the [finite EHP comparison](../74-theory/finite.md), the
[marked mixed hypotheses](mixed_scalar.md) and the stable
[signed calculation](v.md). Write $A,B$ for the two three-sphere
towers, $C$ for the five-sphere and $L$ for the stable sphere.
Write $Y_s=U(199,s)$, $X_s=U(200,s)$ and
$U_s=S(196,s)$, $V_s=S(197,s)$ in the original coordinates.

Let $c$ have degree 201 on $C[20,30]$. Take
$z$ in stable stem 193 on $L[19,24]$ starting with unit 1
at 19. Then
$$
             \sigma c=0\quad\text{or}\quad
             \sigma c=\nu z\qquad\text{on }L[18,22].
$$
Only the indicated short lift of $z$ is needed. This comparison
works for any such lift. The proof keeps the stable nulls in the
same signed coordinates on both sides.

## Three blocks

With $F=\sigma H$, define
$$
\begin{aligned}
 M_j&=\operatorname{fib}(B_{j-1}\xrightarrow{F}L_{j-4}),\\
 R_j&=\operatorname{fib}(A_j\xrightarrow{J}\Omega B_{j-1}),\\
 N_j&=\operatorname{fib}(A_j\longrightarrow\Omega M_j).
\end{aligned}
$$
Here $L$ in the diagrams includes five suspensions, all operations
are adjointed as needed, and the maps include the cutoff
projections. The last arrow uses the filtered null of $HJ$ from
finite EHP, followed by stabilization. Thus $N_j$ is the fibre of
$R_j\to\Omega^2L_{j-4}$ given by that null. We use the same
sequences on relative intervals.

Use the physical degree and filtration of $N$ for the calculation.
Its three blocks are
$$
\begin{array}{c|c}
\text{cell}&\text{position}\\ \hline
 A(n,s)&(n,s)\\
 B(n,s)&(n-2,s+1)\\
 S(k,t)&(k+2,t+4).
\end{array}
$$
Each displayed comparison between adjacent blocks factors through
two earlier cutoffs. The first matrix is therefore block diagonal.
At gap two the adjacent mixed blocks are the primary comparisons
$J,F$. This holds on operations as well as scalars. Indeed on the
three-layer interval the comparison uses just the map from the
initial to the terminal layer, and its change under a splitting
of the adjacent layers is a primary coboundary. This is the same
mixed matrix as in the [left product calculation](vleft.md).
The entry from the first to the third block can be taken to be
zero throughout gap two. Before the ordinary comparisons, restrict
to the three layers starting at $s$. The null for $HJ$ on $A_s$
lands in $C_s$, relative to the preceding cutoff, so projects to
the constant null on $L_{s-2}$.

These statements persist in the [marked replacement](mixed_scalar.md#the-diagonal-primary-matrix)
with both final blocks and the final block marked. The split
primary changes and consecutive scalar cancellations are pure in
each block. A term traversing both comparisons needs a jump of
two for each. Even when an intermediate scalar pair is contracted
it still has gap at least three. Equivalently the gap-two
correction transferred by cancelling a first pair uses just one
gap-two entry and pure primary maps on the two sides. Thus the
zero across both blocks can be retained. Normalize gap-two
coordinates separately on the two adjacent mixed blocks,
allowing no change across both at this step. All later changes
are triangular. The [common placement comparison](../../A_28.md#a28translation)
applies with these markings.

## Entering the diagram

Represent the boundary of $c$ by $y$ in $A[20,30]$ with its
specified null of $J y$ in $B[21,31]$. In the fibre comparison
$A\simeq\operatorname{fib}(B\to C)$ this is the pair consisting
of the basepoint and $c$ as a loop. Hence the specified null,
combined with the null of $HJ$, recovers $c$ up to sign. Lift
$y$ off 20 using the null at 20 furnished by surjectivity of $H$
on layers. The induced change of the null of $Jy$ is still
supported from $B_{21}$ onward. This gives a degree-199 class
$w$ on $R[21,30]$ with zero $B$ symbol at physical grade 21.
Under the connecting comparison its image on
$L[17,26]$ is the restriction of $\sigma c$ up to sign. This
description is just the [relative connecting square](hopf.md#two-relative-observations)
keeping the null before applying the cutoff projections.

Put $D_j=\Omega^2L_{j-4}$. The connecting operation induced by
$N\to R\to D$ retains two extra layers at its lower end. In the
[image notation](../66-hidden19/#retaining-three-layers) it is
$$
 Q_R(20;21,29;30)\longrightarrow Q_D(22;23,29;30),
$$
with target on the stable interval $[18,25]$. Here are details.
Take a representative on $R[21,30]$ and null its image at the
first layer by the split lift to $N$ there with zero stable
coordinate. This gives an image on $D[22,30]$. The lift at the
first layer determines the null up to the image from homotopy one
degree higher of that $R$ layer, which is zero in $D$ since the
layer sequence splits. The null extends through physical grade
22. Indeed on two layers the comparison across to $D$ is zero
with the indicated splitting, so the primary obstruction is
diagonal. This produces a representative from 23.

A change supported at 30 does not affect the image through 29.
For a change by a boundary from $R$ at 20, lift its source to
$N$ at 20 with zero stable component and take the connecting
class on $N[21,30]$. Its initial symbol has zero stable component
by the diagonal first matrix. Thus this change already has a null
over the whole interval matching the prescribed initial null.
These two kinds of change suffice by the long exact sequences.
This proves the stated operation. The construction is natural
for the marked interval comparisons with the same split layers.
In the consecutive-pair cancellations the first-layer symbols
pass to their classes modulo first boundaries separately on
each block. In particular the zero stable choice stays zero.
At accelerated cutoffs the null is precisely the one from
factoring through two earlier cutoffs. Applied to $w$ the
operation therefore gives $\sigma c$ through stable grade 25,
with lower endpoint 18.

Pass to the minimal tower on the image from 30 through 29,
adjoining grade 20 at the lower end. The first symbols at 21 are preserved, since
the only changes there are first boundaries. Thus they are
$Y_{21}[y_{21}]$ in the first block and zero in the second.
Here $y_{21}$ misses unit 1 by [the early rows](../74-theory/r21.md#the-early-columns-and-the-right-product).

## Comparing with a product

Use the two-cell parameter $P=S^{195}\cup_\nu e^{199}$ in the
finite stable replacement. Prescribe $w$ in $R$ on the top cell
and a stable input $b z$ in the fibre $\Omega^3 L$ on the bottom,
where $b$ will be zero or one. A lift into $N$ of these data is
a null of the difference between the two corresponding elements
of $\pi_{199}\Omega^2L$. Indeed the cofibre description of $P$
identifies the attaching condition with precomposition by $\nu$
on the bottom class. Choose orientations accordingly.

Through physical grade 23 take the top input zero in the stable
block. These choices are free at grades 21 and 22, as the
primary matrices are diagonal. At 23 the stable obstruction from
the ordinary inputs is zero by the gap-two description and
the missing initial $B$ component. The choice at 23 is again
free. At each of these steps one chooses a lift over the
prescribed restriction of $w$, using the split terminal layer.
The bottom starts only at 23, with stable input
$q=S(193,19)[1]$ if $b=1$. It has no attaching obstruction there
since the individual layers are elementary.

Write
$$
 D=[Sq^4](q,U_{21}[4]),\qquad
 E=[Sq^4](q,U_{21}[16])
$$
for the first Milnor coefficients of the unshifted gap-two
entries of the stable block. They are taken in this same
diagram. There is no need to evaluate either bit.

## Joint projection

The [primary calculation](c20tri.py) calibrates one operation
in the first mixed block. Let $l_i$ denote the coefficient dual
to $\xi_2$ on the primary $J$ comparison from $Y_{21}[i]$
to the unit 1 in $B(203,22)$, and let $k$ denote the $Sq^2$
coefficient from $X_{21}[2]$ to this same unit. Then
$$
                    l_2=k,\qquad l_4=l_8=l_{16}=0.
$$
The driver verifies these linear identities on all solutions
of the primary comparison equations through operation degree
twelve. The [signed check](c20tri.hpp) also verifies directly
that the three zero coefficients have zero gauge rows, and
that $l_2$ and $k$ have equal gauge rows. Thus the identities
hold in the normalized mixed block. Here the chosen gauge
gives $k=0$.

Write $C_i$ for the direct scalar from $Y_{21}[i]$ to $U_{20}[2]$,
and $r$ for the scalar coordinate on the input $Y_{22}[1]$.
The following table gives the obstructions on the top cell
through physical grades 24 and 25. The second column applies
to $i=2,4,8,16$. The last column is the contribution from one
copy of $q$ on the bottom cell. A star denotes an unused value.

| Output | $Y_{21}[i]$ | $Y_{22}[1]$ | $q$ |
|---|---:|---:|---:|
| $B(200,23)[4]$ | 0 | 1 | 0 |
| $U_{20}[2]$ | $C_i$ | 0 | 1 |
| $U_{20}[16]$ | $C_i$ | 0 | 1 |
| $U_{21}[4]$ | $D C_i$ | 0 | $D$ |
| $U_{21}[16]$ | $E C_i$ | $*$ | $E$ |

The tested top inputs are an antichain, as are the five outputs.
All intervals between them are direct or absent. The checker
also tests every possible top input in the two ordinary blocks
from physical grade 22 on, and in the stable block at grade 24.
No additional input precedes any tested output. The other
stable outputs at 20 and the output $U_{21}[1]$ have no such
predecessor, including from the prescribed inputs. These are
joint tests by the [projection argument](../42-two-obstructions/).
In verifying the scalar formulas expand each label by its pivot
if present, then by its defining sum or product when available,
retaining independent variables otherwise. The equations are
Boolean polynomial identities after dropping terms containing
one of the calibrated zeros $l_i$.

On the bottom, the primary $\nu$ product of $q$ is exactly
$U_{20}[18]$, and all primary $\nu$ products on corrections
in stable stem 193 at 20 vanish. At $U_{21}[1]$ there is no
path from $q$. The projection to $U_{21}[4]$ is direct.
For $U_{21}[16]$ the only intermediate is $U_{20}[8]$ and
the path uses $Sq(1,1)$ followed by $Sq^1$. The
[cone evaluation](hnu21.md) gives exactly the first Milnor
coefficient $E$ on this interval. In detail, write $b'=Sq^1$,
$c'=Sq^3$, $p=Sq(1,1)=c'b'$ and use binary lifts.
The bottom class on $P$ has zero $b'$ product. Null $p$ on
it via the section of $c'b'-p$ and a null of that $b'$ product.
The pair section for $b'c'$ followed on the right by $b'$
then contributes zero. By right-linearity the remaining change
is $\mathcal A(b',c'b'-p)$, of Milnor mask 2, hence zero on
the two-cell parameter. There is no scalar carry through the
intermediate, since the other inputs have no incidence there.

As $w$ lifts, the first row gives $r=0$. Take
$b=\sum_i C_i[i]y_{21}$. The whole obstruction at 20 vanishes,
so lift through physical grade 24. At 21 only the units 2 and
8 can occur, by the last two rows and the absence at unit 1.
This is the obstruction to extending the comparison and therefore
represents the remaining stable difference. It is removed by
the [stable corrections](c20stable.md#removing-the-stable-symbols)
from $V_{18}[2]$ and $V_{19}[8]$. The same calculation removes
every remaining symbol at 22 after adjoining grade 18. This
proves the assertion. The sign is immaterial. Indeed the symbol
$U_{20}[18]$ has zero primary double by the [stable double test](adjhopf24.md#the-stable-double),
so $2\nu z$ can be taken from 22 and the same last corrections
kill it on $[18,22]$.

## Identifying the coefficient

If $c$ is defined through 31, write $(\phi c)_{21}=6a+24b'$
as in the [primary computation](c20cone.md). Then the bit $b$
in the comparison equals $b'$. Indeed the primary stable symbol
at 20 is $18b'$, and the product $\nu z$ has symbol 18. Both
are taken from layer 20. On adjoining grades 18 and 19 only a
second image from $V_{18}$ can change this symbol, modulo first
boundaries. The checker verifies that $U_{20}[2]$ has no
predecessor in $V_{18}$. Thus $b=b'$.

## Replay

Run from the root with assertions enabled.

    python3 -B math/75-h/c20tri.py

This uses the common primary data in [c20cone.py](c20cone.py)
and the stable primary columns of [estables.py](estables.py).
The signed window uses physical degrees 189 to 204 and grades
21 to 27. It has 404 cells in the first block, 424 in the second,
494 in the third, and widths $14,13,11,9$ with primary bound 21.
Unspecified mixed second scalars are left free. The stable
second scalars need no supplied chart.

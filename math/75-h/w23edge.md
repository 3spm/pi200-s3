# The seventh differential from degree 202 at 23

Use the signed ordinary tower and filtered $R$ comparison as in
[the case of a half at 23](r23half.md), with the hypotheses there.
Let $X,Z,W,V$ be the three-sphere layers in degrees $200,201,202,203$.
All intervals include their endpoints. In the original coordinates,
$$
              \boxed{d_7(W_{23}[2])=Z_{30}[4]\ne 0.}
$$
The differential is taken modulo the earlier images at 30. In
particular the source is nonzero on page seven. This gives a way to
move a right product in degree 201 up by one more layer. The proof
will also give an obstruction to moving it past 31.

## An intrinsic test at 31

Take a class $z$ in degree 201 on $B[31,37]$ with initial symbol
$Z_{31}[2]$. Its right product with $\eta$ through 34 is supported
at 34 on $B[31,34]$. Denote bit 256 there by $t(z)$.
We claim
$$
 t(z)=0\ \Longrightarrow\
 Rz\ne0\quad\text{through 34 after adjoining down to 23}.       \tag{1}
$$
Here we retain $z$ in $Q(30;31,36;37)$, using the
[positive-gap image groups](../66-hidden19/#retaining-three-layers).
For $R$ use $qH$ followed by transport along the zero-shift comparison
to the classifying space on those groups. Its zero-shift target in
(1) retains the image on $B[23,34]$ of a lift from $B[31,35]$.

First use the [ordinary diagram](h30sigma.md) with the cone of
$\eta$. The bottom tests $X_{34}[1,4]$ give $Z_{32}[1,16]$
respectively, so these bits vanish. On the cone use auxiliary
$V_{31}[1]$. The only output through 33 from this unit or
$Z_{31}[2]$ is $W_{33}[4]$ from each. No remaining correction
contributes there. On $W_{34}[256]$ the only contribution with this
choice of auxiliary is bit 1 at $Z_{33}$. With arbitrary auxiliary
inputs from 31 on, the test $W_{33}[1]$ excludes $V_{31}[4]$,
the only additional possible contribution. This proves the
description and well-definedness. More explicitly, two terminal
representatives differ by a connecting class from $[31,33]$ in
degree 203, and these same auxiliary rows with zero bottom give
zero on bit 256 for every such class.

The product and its bit transfer to any other signed diagram of
the same marked objects. Indeed the shifted right product uses
$Q(30;31,33;34)\to Q(31;32,34;35)$. The assertion that it has
a specified terminal symbol is equality with the image of that
symbol in the latter group. The ordinary representative of a
terminal product through 34 extends through 35 from 34 since the
ordinary tower is minimal. Thus we may transport the assertion
before reading the bit. Equivalently the two auxiliary rows just
given may be repeated in the other diagram, as in the check below.

Suppose the $R$ image vanishes on $B[23,34]$. Use the marked
fibre of the map given by projection down two steps followed by
$R$, as in [the marked calculation](mixed_scalar.md), transporting
the target by the comparison above. The two blocks are ordinary
with the second placed two layers later, with no degree change
in the fibre since $R$ lowers degree by one. Write a star for the
second block, using its **ordinary** grade in subscripts.
The connecting operation on images takes
$$
             Q(30;31,36;37)\longrightarrow Q(28;29,34;35).
$$
It computes $R$ after adjoining down to 28. This follows by taking
fibres of the projection and of the marked map in the two orders,
as in [the marked endpoint](hbeta.md). A connecting change from
30 is invisible after adjoining 28, and the specified lift through
37 supplies the extra top layer. The zero-shift comparison in the
second block preserves these images, by the same page-two
isomorphism as in [the finite calculation](../74-rank/correction.md).
One can take the input class on the quotient in this diagram
before performing any auxiliary choices. A change from the
single layer 30 lifts over the tail and is killed in the test
on the shifted right product. Its first symbol at 31 is zero.

The resulting class on $B[29,34]$ vanishes through 31 there. This
uses the zero primary column of $R$ on the initial unit, with the
two layers of delay in the marked diagram. This representative
must already vanish on $B[29,34]$ itself. In fact if it vanishes
on adjoining 23 through 28, the symbol at 32 is incoming from
23 or later. The [restriction on sources at 32](from20.md) gives
test $[5]=0$, so all such symbols can be removed by the second
and third images from 29 or later. The same holds for all symbols
at 33 by [the incoming calculation](../74-theory/a29.md#retaining-the-correction).
At 34 the [eleventh differential vanishes](chi_zero.md), and
the two earlier directions $1,12$ are already images from 32.
All these changes are connecting inside the interval starting
at 29. This proves the vanishing needed to lift over the marked
fibre through physical layer 36.

In the marked diagram the same bottom rows exclude the two units
at $Z_{32}$. The test $t(z)=0$ gives zero on $Z_{33}[1]$ by
the same two cone rows at $W_{33}[1],W_{34}[256]$. Now read
the following rows of the proposed marked lift.
$$
\begin{array}{c|l}
 X_{34}[1],X_{34}[4]& Z_{32}[1],Z_{32}[16]\ \text{respectively}\\
 X^*_{31}[2],X^*_{32}[1]&Z^*_{29}[1],Z^*_{30}[1]\ \text{respectively}\\
 X^*_{34}[2]&[2]Z_{31}
\end{array}
$$
The last row uses the preceding four zeros and the zero at
$Z_{33}[1]$. It is one, a contradiction. In the two projections
the common contributing input at $Z_{33}[1]$ has no input
predecessor, including from the auxiliary cells in either
calculation. These are therefore readings on the same prescribed
bottom. This proves (1).

## Producing the seventh cycle

Use the ordinary diagram above and write $M$ for a direct
scalar. Put $a=W_{23}[2]$, $l=M(a,Z_{28}[1])$.
In the upward closure use
$$
       a,\quad (1+l)W_{24}[2],\quad W_{26}[2],\quad
       c W_{27}[1],\quad W_{27}[2].
$$
The only reached obstruction cells through 29 are at 27, 28, 29.
For the first three inputs the columns on $Z_{27}[2]$ are
$1+l,1,0$, and the masks at 28 are $2+l,1,3$. At 29 they have
bit 16 equal to $0,0,1$ and bit sum $[6]$ equal to $1,0,1$.
No other bits outside $2,4,16$ occur. The last two inputs
have columns 6 and 16 only at 29. Thus $c$ can be chosen to give
a lift through 29. The inputs and reached obstruction cells
separately form antichains with direct or empty intervals
across. This is the [upward closure construction](../52-middle/#two-products-with-the-same-leading-symbol).

For any lift with this first symbol write $d$ for the sum of
bits $1,2,4$ at $W_{24}$ and $e,f,g$ for bits $1,1,2$
at $W_{25},W_{26},W_{26}$ respectively. The following are joint
tests on the connecting class in degree 201, with all later
corrections allowed.
$$
\begin{array}{c|l}
 Z_{27}[2]& 1+l+d\\
 Z_{28}[2], Z_{28}[4]&1+g,\ e\\
 Z_{30}[4]&u+v d+e\\
 Z_{30}[16]&w(1+g)+f\\
 Z_{31}[2]&1+f
\end{array}
$$
Here $u=M(a,Z_{30}[4])$, $v=M(W_{24}[2],Z_{30}[4])$,
$w=M(W_{26}[2],Z_{30}[16])$. The common projections in this
proof use the [prescribed lift argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
The inputs reaching a test have no input predecessor, the
reached tests are incomparable and every interval across is
direct or empty. The table applies also when the first symbol is
zero, with its contributions deleted.

A connecting symbol at 30 is a raw cycle. The three second
tests $X_{32}[1,8,64]$ in order exclude bits $1,2,8$ respectively.
At 30 the unit 16 can be removed by $W_{26}[1]$ without earlier
effect. Suppose the unit 4 were absent. We would then have a
lift through 30, hence $f=0$, and the connecting symbol at 31
would have bit 2 set. The second tests on $X_{33}[32,64]$
exclude bits 4 and 8. Remove 1 and 16 by $W_{28}[1],W_{29}[1]$
respectively. This leaves exactly $Z_{31}[2]$.

Let $z$ be this connecting class, extended over the tail.
In the ordinary diagram no degree-202 cell from 24 on or the
initial $a$ precedes $Z_{33}[1]$. In the upward closure defining
the connecting representative we can therefore take this input
to be zero. In detail, null the projection off the upward closure
of these permitted source cells, using the prescribed initial
symbol and the absence of other degree-202 inputs in the
complement. Take the connecting map inside the closure. The
choice of a null through 30 has already been incorporated in the
degree-202 lift, and the two last corrections are among the
permitted inputs. Thus $t(z)=0$. But $z$ vanishes on adjoining
23 through 30 by construction. Hence $Rz$ vanishes on $B[23,34]$
by naturality on the image $Q(23;24,34;35)$, contradicting (1).

Consequently $u+(1+l)v=1$. With zero initial input the same
rows force bit 4 at 30 to vanish, excluding every earlier
incoming image on this test. This proves the asserted nonzero
differential.

## Consequence for right products

Every degree-201 lift from grade 26 through 37 has, after adjoining
23 through 25, a representative starting at 31. Indeed use the
[removals through grade 29](h30r26.md). The remaining possible
unit $Z_{29}[8]$ is excluded by the simultaneous rows
$X_{32}[1]$ and $X_{33}[8]$, which read $[1]Z_{30}$ and
$[1]Z_{30}+[8]Z_{29}$ respectively. The two remaining possibilities
at 30 have just been removed. Only $Z_{31}[2]$ can remain at
31, modulo the two corrections used above. For example this
applies to $ex$ for a degree-200 class $x$ extending over the
tail when the product has been moved off 25. The last condition
is necessary in this application. The test at 31 does not give
an unconditional pair reduction.

## Reproduction

Run `python3 -B math/75-h/w23edge.py` from the repository root.
The arguments `sphere` and `mixed` select the individual checks.
The ordinary check uses [the common upper diagram](h30sigma.py).
The marked one uses the primary comparison in
[the coevaluation test](h30B.py), ordinary units in both blocks,
physical grades 26 through 36 and stems 187 through 204, primary
degree 21 and subsequent widths $15,13,11,9,7,5$. It uses the
[common placement](../../A_28.md#a28translation) and the
[triangular equations](mixed_scalar.md) with the pure second
columns in the retained range.

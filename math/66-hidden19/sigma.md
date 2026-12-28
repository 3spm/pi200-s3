# Removing the obstruction starting at 18

Use the hypotheses and notation of the [three-layer comparison](README.md)
and the [low stable products](../prime2-dec20/degrees/hopf/hopf.md).
Write $U(n,s)$ for an ordinary layer and abbreviate the layers in
stems 184, 185, 186, 191, 192, 193 by $J,L,N,H,A,B$ respectively.
Thus $B_s\sigma$ has target $X_{s+1}$ on primary symbols.

Suppose $z$ starts in $Z_s$ for $s=13,14$ and lifts through **17**.
Then **$F(z)$ has a Moore lift through 21**.
In particular all four normalizations of
[§60](../60-grade18/#sharing-a-rank-with-the-two-later-doubles)
are available through 21, for all values of $i_{18},i_{19}$.

Take $x$ to be the connecting representative starting at 18 in
$Q(16;18,21;22;S^{200})$. Apply the natural obstruction map of
the [three-layer argument](README.md#retaining-three-layers) with
one more output layer, thus with source $Q(s-1;s,16;17;S^{201})$.
We have to show that the transferred $F(x)$ is zero in
$Q(16;18,21;22;P_{199})$.

## An ordinary comparison class

The symbol of $x$ at 18 is zero or 8 by the
[absolute restriction](../48-grade18/). To account for 8 we use
a partial lift $v$ with symbol $N_{16}[5]$ through grade 22.
We will also use a partial lift $v'$ of $N_{17}[1]$ that far.

Here is the [signed lift check](initial.hpp). The six units
$N_{16}[1],N_{16}[4],N_{17}[1],N_{17}[8],N_{18}[8],N_{20}[1]$
are incomparable. In their upward closure the obstruction cells
through 22 are an antichain with only direct intervals from these
inputs. The possibly nonzero rows for either initial choice have
this form.

| Output | Initial choice | $N_{17}[8]$ | $N_{18}[8]$ | $N_{20}[1]$ |
|---|---:|---:|---:|---:|
| $L_{21}[16]$ | $a$ | 1 | 0 | 0 |
| $L_{22}[2]$ | $a$ | 1 | 0 | 0 |
| $L_{22}[4]$ | $b$ | arbitrary | 1 | 0 |
| $L_{22}[8]$ | $c$ | arbitrary | arbitrary | 1 |

Choose the three corrections successively down the table and
use the upward closure construction. Either $v$ or $v+v'$ may
now be used. The [normalized comparison](replay.py) has
$$
              F(N_{16}[5])=0,\qquad F(N_{17}[1])=(33,108).
$$
Use $Q(14;16,19;22;-)$, which allows the image of $v$ to be
represented starting at 17 through 22. By adding $v'$ if needed
we can set bit 1 in its bottom $L_{17}$ to zero. Indeed choose
a representative for the image of $v'$ starting at 17 with the
specified initial pair, adjusting by connecting classes as in
[the Moore product calculation](README.md#the-two-moore-products).

Write $w$ for the resulting Moore image. Its lower symbol at 17
belongs to $\langle2,32\rangle$. The second columns to $J_{19}$
on units 4 and 16 read 2 and 6 on mask 6, with all others zero.
The top test $L_{20}[2]$ then reads unit 8 alone. These three
tests use only direct intervals on separate antichains, with no
contribution from other initial or correction cells.

## Shifting twice by $\sigma$

The shift argument for $\eta$ applies to $\sigma$ by replacing
the suspension by seven suspensions and using $Sq^8$ on the
cone. On the Moore source the cross term to the opposite corner
is the coefficient dual to $\xi_1^9$ by Cartan. At grade 23
the columns of this shift vanish on all of $J_{23},L_{23}$.
Thus the products $v\sigma,w\sigma$ lift through 24. In detail,
they lift through 23 by the single shift, and the obstruction
of the original representative at 23 gives their next obstruction
via the primary shift. This follows by taking the connecting
class through 24 and lifting the product off 23. A change at 23
only adds a first boundary. In particular $u=v\sigma^2$ lifts
through 25. Its symbol is $X_{18}[8]$ by the two columns
$N_{16}[5]\mapsto B_{17}[1]\mapsto X_{18}[8]$.

In $Q(16;18,21;22;P_{199})$ the class $F(u)$ is $(w\sigma)\sigma$.
The initial pair of $w\sigma$ at 18 is $(0,\epsilon B_{18}[1])$.
In fact the $A_{18}$ and cross columns on $L_{17}[2,32]$ vanish,
and $\sigma$ takes $N_{17}$ into the line $B_{18}[1]$.

We can restrict the corrections at 19 in $w\sigma$ further.
Write $a_j,b_j$ for the input bits in $A_{19},B_{19}$, respectively.
The [signed tests](sigma.hpp) give the following necessary conditions.
Here each row uses those above it.

| Output | Value |
|---|---|
| $H_{21}[2]$ | $a_1$ |
| $H_{22}[1]$ | $a_2$ |
| $A_{20}[8]$ | $a_8$ |
| $A_{21}[4]$ | $b_1+b_2$ |
| $A_{24}[1]$ | $a_4$ |

For the last row the columns from the first two top units coincide.
The relevant inputs and outputs are separate antichains with direct
or empty intervals. In particular every possible later correction
was allowed. We are left with bottom $\langle16,32\rangle$ and
top $\langle3,4,8,16\rangle$ at 19.

## Two values on the cone of $\sigma$

We need the effect of the middle cells in two-step intervals.
Use the [pair convention of §23](../23-prime2-compression/compression.md)
including its additive right-linear section and the
[extended order of §42](../42-two-obstructions/#longer-signed-equations).
Number Milnor operations in each degree starting at index 0 and
write $[j]$ for a **mask** of those indices in the next table.
Each of the following composites is zero in the Steenrod algebra,
as checked by multiplying the indicated operations.
The first and last columns of operations are read in time order.

| Type | First degree and mask | Last degree and mask |
|---|---|---|
| $a$ | 4, $[2]$ | 5, $[2]$ |
| $b$ | 6, $[2]$ | 3, $[3]$ |
| $c$ | 5, $[2]$ | 4, $[2]$ |
| $d$ | 6, $[2]$ | 3, $[2]$ |

Use the same lower-case letters for the resulting four bits.
Each is the evaluation of that path on the bottom of the
$\sigma$ cone with its **section** null for the composite and zero
residual pair entry. To spell out the convention, apply the first
operation to the lower generator, choose a null, and apply the
second operation to the null. Compare this with the section null
applied to the generator. The difference lives in top cohomology,
since the sum of the degrees is 9. The first operation is zero on
the generator and its null is unique up to homotopy, since the
intervening degrees and their predecessors are strictly between the
two cohomology degrees. Thus each bit depends only on the two
displayed operations. All bottom-to-top evaluations involving
the same two operations use their suspensions in the stable
comparison.

For a column with several such paths these bits **add**. Indeed the
middle null can be taken componentwise. Each lifted product is
already in the kernel of reduction, so the section of their sum
is the sum of the individual sections. This is exactly where
the separate zero composites are used. The residual pair term
then adds its coefficient of $Sq^8$. For a row with several
inputs one can use the same calculation on the input summands.
All the first operations vanish on the indicated generators,
and the middle has unique nulls, so the obstruction on the fiber
of the first matrix is additive with no extra choice of a null
of a sum. Equivalently one can add the individual lifts in the
compressed diagram. A direct interval uses just the column of the
corresponding operation.

For the ordinary product on $A_{19}[16]$, the [three middle
paths](sigma.hpp) to grade 21 give $a$ at $Y_{21}[4]$ and $b$
at each of $Y_{21}[8],Y_{21}[16]$. On $A_{19}[32]$ there are
just the latter two paths. All residual entries vanish and there
is no earlier output. Corrections at $A_{20}$ add only a multiple
of $Y_{21}[20]$. We calibrate the path contributions using these
same columns.

* Unit 16 is hit by the second column of $B_{17}[4]$. Take a
  connecting lift to the tail and compose by $\sigma$. Its
  symbol in grade 20 is zero, so the product starting at 21 lifts
  through 26. The [test $[30]$](../55-joint21/#cost-of-three-incoming-directions)
  gives $a=0$.
* Unit 32 has a Moore lift through 26 with zero initial top.
  In the [calibration window](calibrate.hpp) no later cell in
  stems 191 or 192 through 26 lies above it. Consequently the
  upward closure gives the required lift. The initial pair of
  its $\sigma$ product at 20 is zero, including the cross term.
  Thus we have a Moore lift through 27 starting at 21 with bottom
  $24b+\epsilon'20$.

For clarity, bottom 24 or 12 is impossible in this last assertion.
Use the [two blocks of §55](../55-joint21/power.md#two-evaluations-of-one-correction).
The [joint check](check.hpp) replays those rows and also verifies
equal $T_{27}[2]$ entries from $Y_{21}[8]$ and $Y_{21}[16]$.
In the notation of those blocks, replacing bottom 10 by 24
(or by $24+20$) sets the input bit 2 to zero and leaves bit 8
equal to one. In the first three ordinary rows $a,b,d$ of §55
are now all zero. The fourth row gives $t=0$ by the new equality
and equality on bits 4 and 16. In the first three top rows
$e,f,w$ of §55 are zero, while the fourth gives $t=1$
from the single bit 8. Thus the path value $b$ is zero too.

## The second shift

Compute $(w\sigma)\sigma$ in $[16,21]$. Extend $w\sigma$ over the
$\sigma$ cone smashed with the Moore factor, with cells of dimensions
192, 193, 200 and 201. Use zero on the added cells except for a top
null on $Z_{16}[1]$ with coefficient $\epsilon$.

Here are details on the projections. At grade 18 keep only $B_{18}[1]$
and choose zero on the other cells. In the given lift take a single
null off the upward closure of this unit and all later input cells,
as in [the proof for $\eta$](README.md#the-two-moore-products).
Unit 1 has no successor in $A,B$ at grade 19, so this fixes
coordinates there. Use the same null in the five tests above and
remove the vanishing cells of $A_{19}$. Continue through grade 20
with all $A,B$ cells allowed. For the two projections to follow,
use the resulting single choice of grade-20 inputs, in particular
the same $e$ at $A_{20}[1]$.

For the lower output, restrict to the bottom cell of the Moore
factor. For the upper output, use all the retained inputs. In each
case [the checker](sigma.hpp) takes *every* output of the relevant
stem through grade 21 and verifies that the active outputs, the
intervening cells and the inputs form three separate antichains.
The only middle stems are 195 through 198, so their nulls exist
and are unique up to homotopy on this cone. The paths in the upper
projection only arise from $B$ and so come from the ordinary cone
by pinching the Moore factor. Inputs of stem 192 going to $X$ have
only direct or empty intervals. Hence the path calculation above
applies to both projections. After the common input choices these
projections compute the two components of the same obstruction in
each layer. Indeed restriction to the bottom commutes with taking
the lower obstruction. To calculate the upper one we can discard
irrelevant lower outputs since no such output intervenes in its
intervals. There are no further obstructions for the added cells
except these two stems.

The lower obstruction is zero before 21 and $20e$ there by the
two calibrations. Here are **all** nonzero direct or residual
entries in the upper calculation.

| Input | $X_{19}$ | $X_{21}$ |
|---|---:|---:|
| $B_{18}[1]$ | 2 | 0 |
| $B_{19}[1],B_{19}[2]$ each | 0 | 8 |
| $A_{20}[1]$ | 0 | 32 |
| $Z_{16}[1]$ | 2 | 0 |

The last row uses the [third image](../31-prime2-degree73/).
The first two rows use $Sq^8$, the third the Cartan entry.
For the middle paths the nonzero counts in order $(a,b,c,d)$ are

| Input | Output bits at $X_{21}$, each | Counts |
|---|---|---|
| $B_{18}[1]$ | 2, 16 | $(1,0,3,1)$ |
| $B_{18}[1]$ | 8 | $(0,0,0,2)$ |
| $B_{18}[1]$ | 32 | $(1,1,3,3)$ |
| $B_{19}[1],B_{19}[2],B_{19}[4]$ each | 32 | $(1,0,0,0)$ |

As $b_1=b_2$ and $a=b=0$, the chosen top null kills the only
obstruction before 21. This gives a representative of $F(u)$
starting at 21 with pair
$$
                  (20e,\ 32e+50k),\qquad k=\epsilon(c+d).
$$
The pair $(20,32)$ is already a
[Moore boundary](README.md#the-two-moore-products).
Only the possible pure top $50k$ remains.

## Returning to the incoming class

Subtract $u$ from $x$ if its initial symbol is 8. Write $\omega$
for the resulting lift starting at 19 through 25. We claim that its
symbol belongs to $\langle2,4,8\rangle$, although $\omega$ need no
longer be incoming.

Use $V_{20}=U(203,20)$. The primary $\nu$ product of this symbol
maps in $[16,20]$ to $x\nu$, since $u\nu$ is zero there by
$\sigma\nu=0$ and $v$ was defined through grade 22. In $[16,20]$,
$x\nu$ is the connecting image of $(z\nu)|_{15}$ from grades
$s,\ldots,15$. Indeed $x$ was obtained by connecting at 18, and
forgetting the grades 16 and 17 of the source gives this same class
by naturality of connecting maps. By
[equation (1) of §44](../44-doubling/sigma12.md) the restriction
of $z\nu$ through 14 lifts through 20, working from grade 12.
Subtract that extension through 15. This exhibits the class in
$[16,20]$ as a connecting image from grade 15 alone, so its image
in $[15,20]$ is zero.

Consequently the primary product in $V_{20}$ is incoming from
grades 15 through 19. The [tests of §44](../44-doubling/nu20.md#charging-all-three-tests)
kill bits 4 and 16 there. The primary columns of $\nu$ at
$X_{19}$ are $4,0,0,0,24$, proving the claim.

Now apply the [ordinary decomposition](README.md#two-ordinary-products)
and the [two product vanishings](README.md#the-two-moore-products)
to $\omega$. Map from $Q(16;19,21;22;-)$ to $Q(16;18,21;22;-)$.
Only $F$ of a symbol at 21 remains from this term. For some
coefficients $d_j$ the resulting representative of $F(x)$ therefore
has pair
$$
        (20d_2+26d_4+16d_{32},\quad32d_2+12d_4+32d_{32}+50k).
$$
It lifts through 27 by the
[connecting argument](README.md#the-possible-residual-symbol).
The ordinary and Moore tests used there force $d_4=d_{32}=0$.
Subtract the boundary $(20,32)d_2$. A Moore lift of $(0,50)$
through 24 is impossible. Indeed the upper test at $Y_{24}[16]$
reads one on each of $X_{21}[2],X_{21}[16],X_{21}[32]$,
and zero on every correction in $Y,X$ at 22 or 23. These are
direct columns in the [same late window](sigma.hpp). Their sum
is one. Thus $k=0$ and $F(x)$ vanishes as required.

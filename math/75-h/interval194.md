# One right product on six ordinary layers

Use the ordinary three-sphere tower with the hypotheses of
[the five short tests](z23short.md), the [common placement](../../A_28.md#a28translation)
and the [right action](../60-products15/). The intervals below include
both endpoints. Put $D=B[23,28]$, $E=B[27,28]$ and let $j:E\to D$
adjoin the earlier layers. Write $V_s,B_s,T_s$ for the units in
degrees 193, 194, 195 at layer $s$. Take **any** lift
$e\in\pi_{193}E$ of $V_{27}[8]$. Consider the bit
$$
    q=\dim\langle j_*(e\eta)\rangle\quad\text{in }\pi_{194}D.
$$
Then, for $\alpha=z_{23}$ from [the incoming calculation at 30](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30),
$$
 \boxed{q=1-\alpha,\qquad \pi_{194}D\cong(\mathbb Z/2)^{15+q}.}
$$
Thus **vanishing** of this product, equivalently order 32768,
implies $i_{30}=2$ and leaves at most **12 of 20** pairs.
If the product survives, the order is 65536 and this test alone
excludes no pair. This is a new way to evaluate an existing
obstruction. Its numerical value is open.

## A single column without intermediate corrections

A particularly short equivalent test uses the *same* right factor
$\nu$ as the [new test at 31](w18line.md#testing-all-directions-with-a-single-right-product).
Let $x$ be any lift of $U(192,29)[1]$ to $B[29,30]$. Then
$$
  \boxed{\quad x\nu=0\text{ on }B[25,30]
    \iff q=0
    \iff [4]\partial_{30}(U(196,25)[3])=1.\quad}
$$
The bracket on the right reads the bit with mask 4 on a lift
through 29. It has the same value for every lift. Here are the
full instructions for that column.

1. The degree-196 layer at 25 has three units. The
   [second columns](../70-grade21/ordinary.txt) to 27 are
   $10,10,2$. The kernel consists of zero and mask 3.
2. Prescribe the two units making up 3, with later inputs zero
   through 29 in the upward closure of [the signed calculation](z23short.md).
   The paired column vanishes through 29. At 30 take the
   degree-195 obstruction and read bit 4. By the same calculation
   this bit is $\alpha$. If desired, add $U(196,28)[1]$ to change
   the whole obstruction from $3\mathbin{\mathrm{XOR}}(14\alpha)$ to $14\alpha$.
   This adjustment is unnecessary for reading bit 4.
3. The primary $Sq^4$ column on $x$ gives exactly mask 14 at
   $U(195,30)$. The two-layer lift exists and changing its
   last coordinate has zero product with $\nu$. Thus the product
   dies on adjoining 25 if and only if 14 is a connecting image.
   For $\alpha=1$ step 2 supplies that image. For $\alpha=0$
   no lift with leading mask 3 hits bit 4. Neither can a lift
   with zero leading mask, since adding it to a lift on 3
   would change that bit. This exhausts the kernel from step 1.

The primary column and kernel checks are in the short replay
`python3 -B math/75-h/interval194.py --count-only`.
Use `--nu-column MASK` for a supplied obstruction of the degree-196
line at 30. The program reports only its conditional consequence.
The earlier [fifth obstruction](z23short.md) supplies the column
to evaluate. The relative product gives another way to detect it.

## The calculation in degree 194

On the two layers of $E$ every unit at 27 lifts, since the first
scalar differential is zero. Changing a lift there adds a class
from a single Eilenberg–Mac Lane layer. Such a change has zero
product with any positive-stem sphere element. The primary cone
calculation, using $Sq^2$ for $\eta$ and $Sq^8$ for $\sigma$,
has just the following nonzero columns to $B_{28}$.

| Unit at 27 | Right factor | Result at 28 |
|---|---|---|
| $V_{27}[8]$ | $\eta$ | 2 |
| $V_{27}[16]$ | $\eta$ | 4 |
| $U(187,27)[8]$ | $\sigma$ | 6 |

In particular $e\eta$ is nonzero on $E$. The question is what
happens on adjoining layers 23 through 26.

By exactness we need the image of
$$
  \partial:\pi_{195}B[23,27]\to\pi_{194}B[28,28].
$$
Use the ordinary diagram of [the short tests](z23short.md).
First the test $B_{25}[8]$ forces the coefficient on $T_{23}[1]$
to vanish. Denote the bits on $T_{23}[2],T_{23}[4],T_{24}[4],T_{24}[8]$
by $t_2,t_4,u_4,u_8$. The only remaining output masks through 28,
modulo bit 4 at 28, are

| Layer | Mask over $\mathbb F_2$ |
|---|---|
| 26 | $2(t_2+t_4)+8u_8$ |
| 27 | $(t_4+u_4)+6(t_2+t_4)+16u_8$ |
| 28 | $(t_2+u_4)+2\alpha t_2$ |

Here addition of masks means XOR. The independent correction
$T_{25}[2]$ has sole output $B_{28}[4]$. The entry at $B_{28}[2]$
is identified with $\alpha$ by the simultaneous ordinary tests,
without transferring a free variable between two diagrams.

To reach 28, $u_8=0$ and $t_2=t_4=u_4$. Thus bit 1 at 28 is zero.
Equivalently the three essential rows $B_{26}[2],B_{27}[1],B_{28}[2]$
on $t_2,t_4,u_4$ have matrix
$$
  \begin{pmatrix}1&1&0\\0&1&1\\\alpha&0&0\end{pmatrix}.
$$
The **only column still needed** is the last obstruction of
$T_{23}[6]$ corrected by $T_{24}[4]$. Read bit 2 and ignore bit 4.
The full image of $\partial$ is $\langle4,2\alpha\rangle$.
This proves the formula for $q$. It also proves that the two
product maps from $\pi_{193}E$ and $\pi_{187}E$ have the same
image after applying $j_*$.

For these computations and the next one, the
[checker](interval194.hpp) includes all possible input changes.
For both adjacent pairs of degrees the active inputs and reached
outputs are separate antichains. Every interval between them
is direct or empty. No active input has another input predecessor.
Thus the [projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
gives the necessary readings with the same corrections throughout.
Conversely the vanishing prescriptions on the active inputs can
be lifted in their upward closure. A unit reaching no obstruction
cell can be lifted by itself. In particular the computed image
is attained, including all corrections on the terminal layer.

## Group order and extensions

The raw sizes of the degree-194 layers are $4,3,6,4,5,3$.
The tests $V_{25}[8],V_{26}[8]$ exclude respectively
$B_{23}[1],B_{24}[4]$. Write $x,y,z$ for the coefficients
at $B_{23}[2],B_{23}[4],B_{23}[8]$ and $p,r$ for the coefficients
at $B_{25}[1],B_{25}[2]$. The remaining readings at $V_{28}[2]$
and $V_{28}[8]$ are
$$
             x+z+r,\qquad z+p+r .
$$
Thus $p=x$, $r=x+z$. In particular these two units at 25 are
unavailable as *initial* units. For each starting layer use the
exact sequence of that layer and the later tail, and then the
sequence adjoining the earlier layers. An incoming class from the
earlier layers automatically extends over the tail, by taking its
connecting class over the full interval. Thus one subtracts its
initial image from the liftable symbols at that layer. The pivot
calculation above gives the following dimensions.

| Layer | 23 | 24 | 25 | 26 | 27 | 28 |
|---|---:|---:|---:|---:|---:|---:|
| Initial symbols lifting through 28 | 3 | 2 | 4 | 4 | 5 | 3 |
| Incoming images | 0 | 0 | 1 | 2 | 1 | $1+\alpha$ |
| Graded quotient | 3 | 2 | 3 | 2 | 4 | $2-\alpha$ |

To check for hidden doubles, extend representatives across
$S^{194}\cup_2 e^{195}$. For each allowed initial unit take it
alone on the bottom, adding the following inputs when indicated.

| Initial unit | Extra bottom inputs | Top inputs before final correction |
|---|---|---|
| $B_{23}[2]$ | $B_{25}[1],B_{25}[2]$ | $T_{23}[4],T_{24}[8]$ |
| $B_{23}[4]$ | none | $T_{24}[4]$ |
| $B_{23}[8]$ | $B_{25}[2]$ | $T_{24}[8]$ |

For the first and third rows and for $B_{27}[8]$ the sole
remaining possible output is top bit 4 at 28. Clear it with
$T_{25}[2]$ times that bit. All other allowed units have no
remaining output. Each prescription is checked in its upward
closure using the scalar and $Sq^1$ readings as for the
[specified Moore extensions](top194.md). No top input has a
path to a bottom unit through the initial layer, even in the
case of the earlier correction for $B_{27}[8]$. Hence the bottom
has the advertised leading symbol. The bottom classes have order
at most two and span every graded quotient. They generate the
finite group, proving the exponent assertion.

## Verification and remaining input

Run `python3 -B math/75-h/interval194.py` at the repository root.
It replays the signed checks for the ordinary and Moore tests
in one diagram, then checks the adjacent matrices and the
21 prescriptions. Use `--count-only` for the rank arithmetic
and conditional pair counts. The [joint table](top194.md#combining-with-the-degree-202-test)
also uses the right product with $\nu$ testing the degree-202 lifts.

For a supplied obstruction mask the command
`python3 -B math/75-h/interval194.py --column MASK`
reports the conditional consequence. Use the actual mask from
the corrected $T_{23}[6]$ line, in the three unit coordinates of
$B_{28}$. Masks 2 and 6 give the smaller order. Masks 0 and 4
give the larger order. The function `line_from_full_image` also
accepts generators of the whole connecting image. A sample of the
image missing one direction cannot certify the larger order.

The numerical value of the fifth attachment is still needed.
One can compute the actual relative boundary on
the indicated line using [the column procedure](../77-decision/#computing-a-column)
with a compatible transfer to the minimal tower. Alternatively one
can compute the **order** in that same minimal interval, dispensing
with a choice of individual masks. Untransferred raw totalization
layers need not give this order. The size of the last matrix alone
says little about the cost of obtaining its unknown entry.

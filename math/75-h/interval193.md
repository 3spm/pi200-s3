# A common order and product test in degree 193

Use the same ordinary tower, signed comparison and right action as
[the calculation in degree 194](interval194.md), with inclusive
endpoints. Write $W,V,B,T$ for degree $192,193,194,195$ units,
respectively. A subscript is a layer and the number in brackets is a
binary mask. Put $D=\pi_{193} B[23,29]$ and $P=\pi_{193} B[27,30]$.
Here $B[i,j]$ denotes a tower interval, distinct from the notation
$B_s$ for its degree-194 units. For $\alpha=z_{23}$ as identified by
[the degree-196 fifth obstruction](z23short.md), we obtain
$$
 D\cong(\mathbb Z/2)^{12+\alpha}\oplus(\mathbb Z/4)^{4-\alpha}.
$$
Let $y\in P$ have bit $u$ at $V_{27}[8]$. Both values of $u$ occur.
The following maps on $P$ use restriction to the specified last
layer and inclusion into the indicated earlier start.

| Map | Target | Representative at the last layer |
|---|---|---|
| $2y$ | $D$ | $V_{29}[22u]$ |
| $y\eta$ | $\pi_{194}B[23,28]$ | $B_{28}[2u]$ |
| $y\eta^2$ | $\pi_{195}B[25,30]$ | $T_{30}[14u]$ |

All three maps have rank $1-\alpha$ and the same kernel.
For $u=1$ the image of $y$ in $D$ has order exactly **two** if
$\alpha=1$ and exactly **four** if $\alpha=0$. Before adjoining
layer 23 it has order four in either case. Thus a single order drop
would imply $i_{30}=2$ by [§70](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30)
and leave at most 12 of the 20 pairs. This is a test of the same bit.
It does not evaluate it.

## A direct matrix with all inputs included

The [checker](interval193.hpp) uses one signed placement, including
the [five tests](z23short.md). Consider all $V$ and $B$ units on
23 through 29 as inputs, and all $W$ and $V$ units on the same
interval as obstruction cells. The reached outputs form an antichain,
the inputs reaching them form an antichain with no input predecessors,
and every interval between the two is direct or empty. There is no
path from $B$ to $W$. Apply the
[projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
also to the two-cell Moore source. On its bottom use the scalar
matrix $V\to W$, and on its top use the sum of the $Sq^1$ matrix
$V\to V$ and the scalar matrix $B\to V$.

Here are details justifying the group calculation with these
matrices. Let $A$ consist of the 14 active $V$ cells, those with
a path to another $V$ or to a $W$. Projection to their downward
closure reads their coordinates unambiguously, since the strict
predecessors have no degree 193 or 194 units. Every ordinary
prescription on $A$ vanishing on the scalar tests is attained.
In its upward closure the direct tests give all obstructions,
and the other layers can be filled by the lifting argument.
For a Moore lift, a choice of top inputs can be included in the
same construction. No such input reaches $A$. In particular,
vanishing of both sets of tests is necessary and sufficient for
*some* class with those active coordinates to have order dividing two.

For the kernel of projection to $A$, remove that downward closure.
The remaining degree-193 units are inactive and lift individually,
also over the Moore source, since none reaches a $W$ or $V$.
Their images generate the kernel by the exact sequence and induction
on the layers. Thus the whole kernel is killed by two. It follows
that doubling depends only on the active coordinates and $4D=0$.
This avoids assigning a preferred system of additive coordinates
to homotopy classes.

## Ordinary rank and incoming images

Use the following letters for the active coefficients.

| Layer | Masks in order | Coefficients |
|---|---|---|
| 23 | 2 | $k$ |
| 24 | 1, 4, 8, 16, 32 | $a,b,c,d,t$ |
| 25 | 1, 2, 4 | $f,g,l$ |
| 26 | 1, 4, 16 | $p,v,w$ |
| 27 | 8 | $u$ |
| 28 | 1 | $z$ |

First $W_{28}[4]$ forces $t=0$. With $L=k+a+d+g$, the remaining
possibly nonzero scalar readings, in the same coordinates, are

| Layer | Bits | Readings |
|---|---|---|
| 27 | 2 | $a+b+\mu(f+g)+l$ |
| 28 | 8, 32, 64 | $v+w,L+w,L+v$ |
| 29 | 2, 4, 8, 16 | $a+\mu g+p,b+c+(1+\mu)f+\mu g,c+f+g,\lambda(v+w)$ |

The two unspecified entries $\mu,\lambda$ are immaterial. We get
$$
 c=f+g,\quad b=g+\mu c,\quad l=a+g,\quad
 p=a+\mu g,\quad v=w=L.
$$
The rank loss is seven. In terms of initial symbols, one dimension
is lost at 24, three at 25 and three at 26. For example at 24 one
must have $t=0$, and $b,c$ are both free since $g$ may be chosen
later. To count precisely, at 25 with earlier inputs zero we have
$c=b=0$, so $g=f=l=0$.

For incoming images the column on $B_{23}[1]$ is the unique
one reaching $V_{25}[8]$ and $V_{26}[2]$. The column on $B_{24}[4]$
is the unique one reaching $V_{26}[8]$. In the remaining columns
the only possible outputs are at layers 28 and 29. Addition of
masks in the following table is XOR.

| Input | At 28 | At 29 |
|---|---:|---:|
| $B_{25}[1]$ | 8 | 16 |
| $B_{25}[2]$ or $B_{23}[8]$ | 10 | 19 |
| $B_{23}[2]$ | 2 | $3+22\alpha$ |

The rank is $4+\alpha$ including the two earlier columns.
In particular the whole terminal incoming space at 29 is
$\langle22\alpha\rangle$, and from start 24 it is zero.
Each rank is computed successively on the kernel of the preceding
tests. In the exact sequence at each layer, the incoming images
extend over the tail by taking the connecting class on that tail.
Consequently the log order is the number of layer units less the
losses to outgoing and incoming tests,
$$
  (2+6+4+5+5+4+5)-7-(4+\alpha)=20-\alpha.
$$

## Doubling

After $t=0$, the $Sq^1$ column on the bottom has output $8c$ at 25,
zero at 26 and 27, then
$$
 \begin{array}{c|l}
 28 & 8(k+g+v+w)+2(a+w) \\
 29 & (k+g)+2(k+g+d+u)+4(d+u)+16z .
 \end{array}
$$
The bit $8c$ cannot be cleared for $c=1$, since using $B_{23}[1]$
would leave bit 2 at 26. The other early pivot is forced zero as
well. Use $B_{25}[1]$ with coefficient $d$ and $B_{25}[2]$ with
coefficient $k+d+g$ to clear 28. Subtracting their columns leaves
at 29
$$
                  5d+6u+16(z+k+g)
                  \pmod{\langle22\alpha\rangle}.
$$
The parameters $c,d,u,z+k+g$ are independent. The last three
masks are independent before the quotient and $22=6+16$.
The codimension of the prescriptions admitting a Moore extension
is $4-\alpha$. This is $\dim(2D)$. Together with the log order and
the exponent bound this gives the stated isomorphism.

## The common input

For a lift in $P$, through 29 there are no scalar tests. At 30
the only possibly nonzero readings are bit 2 from $V_{27}[1]$,
bit 16 from $V_{27}[16]$ and mask 12 times $u+z$. Thus $z=u$,
and $V_{27}[8]$ together with $V_{28}[1]$ lifts through 30.
Over $[27,29]$ its double, or that of any lift with $u=1$,
is the terminal class 22 by the two $Sq^1$ columns above. The
cone obstruction at the last layer with a null on the preceding
layers represents the doubled class after inclusion, by exactness.
Bit $u$ is still read on $D$, so the class itself never vanishes
when $u=1$.

For the first $\eta$ product through 29 use the cone with $Sq^2$.
The only outputs at 28 are 2 and 4 from $V_{27}[8]$ and
$V_{27}[16]$, respectively. The latter input has already been
forced zero. The only outputs at 29 are 8 from each of
$V_{27}[1,2,4]$, 16 from $V_{28}[1]$ and 32 from $V_{28}[2]$.
Here a comma-separated list denotes separate units. These are
direct readings, with zero top inputs. They give a lift of the
product starting at 28, with bit 2 at 28 equal to $u$ and bit 16
at 29 equal to $z$. A change of the null on 27 cannot alter these
two bits, as no $T_{27}$ unit reaches either. The product extends
through 30 since $y$ does. One can choose its representative
starting at 28 through 30 by exactness, since the product on
a single layer vanishes.

On $[28,30]$ the only nonzero second $Sq^2$ columns are mask 6
from $B_{28}[2]$ and mask 8 from $B_{29}[16]$, both at 30.
The last coordinate of the first product has no influence.
This gives $14u$ as claimed. In these cone readings the active
inputs are incomparable and the reached outputs are direct.
The terminal images for the first and second products are
computed in [the adjacent calculation](interval194.md). Together
with the image at 29 above, they give the stated common kernel.

## Further entries and replay

In this same placement, let $D_r$ indicate the direct $Sq^r$
coefficient with $D_0$ the scalar. The checker also gives
$$
\begin{aligned}
 D_4(U(184,23)[1],U(187,30)[8])&=1+\alpha,\\
 D_4(U(185,23)[1],U(188,29)[4])&=\alpha,\\
 D_0(U(188,20)[2],U(187,27)[8])&=\alpha,\\
 D_1(U(187,20)[64],U(187,27)[8])
 +D_1(U(187,21)[4],U(187,27)[8])&=\alpha.
\end{aligned}
$$
These equalities concern entries in the indicated placement.
Using one as the value of a product on a longer interval requires
checking the intervening obstructions and changes of lift.

Run `python3 -B math/75-h/interval193.py` for the joint signed check.
Use `--count-only` for the finite rank arithmetic with both values of
each unspecified bit and the conditional enumeration.

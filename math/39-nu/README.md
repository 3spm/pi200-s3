# Testing doubles over the cone of $\nu$

Assume the ordinary chart, filtered comparison and convergence hypotheses
of the [seven tests](../34-doubling/) and the [grade-13 calculation](../33-secondary/).
We use the actual power identity $eR=2$ as in the
[calculation at grade 21](../26-prime2-jump21/), where $e$ is right
composition with $\eta$. Write
$$
 Y_s=U(199,s),\quad X_s=U(200,s),\quad Z_s=U(201,s),\quad
 V_s=U(203,s),\quad D_s=U(204,s).
$$
Use the [grade model](../../data/baseline_787/transfer/jumps.py).
Let $T$ denote the **left side** of the
[inequality with eleven reserved ranks](../38-prime2-counts.md#an-eleventh-reserved-outgoing-rank).
In particular $T$ includes $c_{19}+i_{19}$.

## Two tests in the same layer

Use $[j,k]$ for the fiber of the tower through grade $k$ over the tower
through $j-1$. The following two coordinates of $V_{20}$ vanish on
**every** incoming boundary in $[15,20]$,
$$
                      [1],\qquad [4].                              \tag{1}
$$
Here brackets on a functional mean binary dot product. Brackets following
a chart group specify a vector in the chart basis.

To prove (1), compute with the same signed equations as at
[grade 13](../33-secondary/#signed-relations-used-in-the-computation).
From $D_{15},\ldots,D_{18}$ all second columns are zero. On the five units
of $D_{15}$ the third columns in $V_{18}$ are
$$
     8(p_{1011}+p_{1012}),\quad 4,\quad 0,\quad 0,\quad 0 .
$$
The sum of parameters is one by the
[degree-73 comparison](../31-prime2-degree73/). There is no second
indeterminacy at $V_{18}$. A lift through 19 must therefore start at 15
on $\langle 4,8,16\rangle$, possibly with zero symbol.

For either tested output in $V_{20}$ the scalar pair entries below
vanish individually. The displacement $p$ places the input $p$ grades
earlier in the comparison.

| Input | Units | Displacements |
|---|---|---|
| $D_{15}$ | $4,8,16$ | 0 |
| $D_{16}$ | all | 0, 1 |
| $D_{17}$ | all | 0, 1, 2 |
| $D_{18}$ | all | 0, 1, 2, 3 |

Here are details allowing the table to be used on an arbitrary partial
lift. In the downward closure of one tested output, retain the allowed
inputs in grade 15. Through grade 18 adjoin each successive stem-204 cell
incomparable with the retained inputs. This produces an antichain. Null
the projection away from its upward closure, extending the chosen null
one grade at a time. At 15 the omitted coordinates are prescribed zero.
In each later grade all possible new nonzero $\pi_{204}$ factors are
retained or already in the upward closure. In grade 19 there is no
adjacent primary arrow lowering stem.

Each input-output interval has height at most two. The middle cells
are consequently incomparable. An effective middle cell must be in
stem 203 or 204, by nonnegative operation degree on both sides.
In stem 203 the incoming scalar vanishes and the null on the sphere is
unique. In stem 204 the outgoing scalar vanishes and arbitrary nulls
contribute zero. These scalar entries are direct and agree in every
placement. Thus the signed two-null rule has zero section and carry
terms, as in the [grade-13 tests](../33-secondary/#the-obstruction-tests).
This also checks the third columns used above. The table proves (1).

## Extending a normalized half

Suppose $2x\in F^{18}\pi_{200}(S^3)_{(2)}$. Normalize $x$ as in the
[jump test at 15](../prime2-dec20/jump15.md). Subtract the actual
involution with symbol 3 at grade 12 if needed. The other direction,
when present, doubles to 68 in grade 14. It cannot occur here.
The actual involution with symbol 1 at grade 13 removes that bit.
Thus $x$ starts at 13 with symbol $u$ satisfying $[1]u=0$.

Put $\beta=Rx$. Since $\eta\nu=0$, choose an extension
$$
 \bar\eta:C=S^{200}\cup_\nu e^{204}\longrightarrow S^{199}
$$
of $\eta$. The map $\beta\bar\eta$ restricts to $2x$ in the absolute
tower. It starts at 14. If $[2]u=0$ it starts at **15**.

Indeed the $R$ columns on $X_{13}$ are $13,4,0,0,0,16$, so with
$[2]u=0$ the symbol of $\beta$ is 0 or 16. The map $\bar\eta$ is
cohomologically zero. The primary connecting map on its cone uses
$Sq^2$ to reach the first new cell. The top evaluation in degree six
is 1 on $Sq^4 Sq^2$ and zero on $Sq^5 Sq^1$ and $Sq^6$. This follows
from the $\eta$ and $\nu$ attachments and
$Sq^2 Sq^4=Sq^6+Sq^5 Sq^1$. The three admissible words in the order
$Sq^6,Sq^5 Sq^1,Sq^4 Sq^2$ have Milnor masks $1,2,7$, giving the
selector 4. Thus on $Y_{13}$ the bottom columns are zero and the top
columns are $0,2,32,32,0$. Both vanish on 16. This is the same
connecting-map rule for finite sources as in the
[Moore calculation](../prime2-dec20/lift201.md#the-obstruction-at-the-first-moore-space).
We use the power identity in the absolute group only.

## The obstruction to matching a relative lift

Consider a representative $a$ of $2x$ in the tail starting at $t$.
Use one of the following raw leading symbols, allowing the class itself
to vanish in the absolute group.
$$
             (t,a_t)=(18,16)\quad\text{or}\quad (19,1).              \tag{2}
$$
Suppose $[2]u=0$. Then $a$ and the bottom restriction of the extension
above **cannot agree in $[14,19]$**.

For otherwise, arrange agreement through 20. The difference at the last
layer is represented by a grade-20 class on the bottom sphere. It extends
over $C$ on this layer because $\nu$ is cohomologically zero. Correct
the extension by such a layer class. This preserves its start at 15.

Through $t-1$ the extension now comes from a top class on $S^{204}$.
The top class can be taken to start at 15 since its grade-14 pinch is
zero and pinch is injective on a layer. Its obstruction to extension
through 20 in $\pi_{203}[t,20]$ is $a\nu$ up to sign. To see the
compatibility with the chosen representative $a$, write a map on $C$
as a bottom map and a null of its composite with $\nu$. Use the null
of the bottom through $t-1$ specified by the lift $a$ in the fiber,
transported along the agreement through 20. Comparing its composite
with $\nu$ to the given null produces the top class through $t-1$.
The connecting map compares these same two paths in the fiber, giving
$a\nu$. In particular $a\nu$ maps to zero in $[15,20]$.

For $t=19$ the primary $\nu$ product gives mask 4 in $V_{20}$. For
$t=18$ the primary product is literally zero and the first hidden
product gives 3 modulo the primary changes $\langle4,24\rangle$.
In detail, the primary columns at 18 and 19 are respectively
$0,1,1,0,0$ and $4,0,0,0,24$. In the $\nu$-cofiber chart with top
degree 204 the pure bottom 16 at 18 has second column 3 on top.
The second ambiguity from $D_{18}$ vanishes. This applies the
[two-layer comparison](../21-prime2-line20.md#the-comparison-spanning-v_19)
with $\nu$. In each case the product has a grade-20 representative
detected by (1), contradicting its vanishing in $[15,20]$.

## When the jump to 15 occurs

For a normalized **actual** symbol $u$ in $X_{13}$ we have
$$
                  [2]u=0\quad\Longrightarrow\quad [8]u=0.           \tag{3}
$$
To see this, assume the two bits have values 0 and 1 respectively.
In addition to $X_{13}[8]$ allow any combination of $4,16,32$.
All these inputs are incomparable with every $X_{14}$ unit. For each
additional input both scalar entries to $Y_{16}[256]$ and $Y_{18}[16]$
vanish, with the same middle-cell checks as before. The two tests of
[the obstruction at 13](../33-secondary/#the-obstruction-tests)
therefore still read $A=1+v_1+v_4+v_{64}$ and $1+qA$ for the same
grade-14 corrections $v$. They cannot both vanish. This proves (3).

On the subspace of normalized actual symbols the coefficient of a
double at 15 is the linear functional
$\ell(u)=p_{1158}[2]u+p_{1155}[8]u$. Its rank is $c_{15}$ by the
[jump formula](../prime2-dec20/jump15.md). By (3) it vanishes on the
kernel of $[2]$. It follows that if $c_{15}=1$, then $\ell=[2]$ on this
subspace. In this case **every** normalized half of a double starting
at 18 or later satisfies $[2]u=0$.

## Charging the two tests together

Write $r=0$ if the incoming space in $Y_{19}$ is the known line 8 and
$r=1$ if it is larger. Then
$$
       c_{18}+i_{18}\le3,\qquad c_{19}+i_{19}\le4+r .
$$
These count the dimensions of the raw inverse images of the doubles
in the final cycles, including the incoming boundaries, as in the
[seven tests](../34-doubling/#which-symbols-pass-a-test). No incoming
directions at 18 or 19 were prepaid in the original grade allowances.
At 18 the second kernel has basis $1,2,8,16$ and the third test removes
2 by [compression](../23-prime2-compression/). At 19 the primary $R$
columns are $8,8,0,0,23$. With $r=0$ use the kernel modulo 8. With $r=1$
use the whole five-dimensional space.

Equality in the first bound provides a raw representative as in (2)
at 18. Equality in the second provides such a representative at 19,
since even the kernel modulo 8 contains 1. For each equality take the
half and the representative independently. A change by an incoming
boundary lifts by a connecting class along the whole tail, so the
representative can have exactly the specified symbol.

The kernel $K$ of projection from $\pi_{200}[14,19]$ to the absolute
tower through 19 has
$$
                         \log_2|K|\le I_{12}+I_{13}.
$$
Indeed it is the connecting image of $\pi_{201}$ through 13. In the
filtration of this image each nonzero associated grade is accounted
for by differentials from omitted sources, modulo the incoming images
within the interval. This follows by lifting through the preceding
grade whenever the connecting class vanishes there. The only source
grades below 14 are 12 and 13. The second columns at 12 vanish by the
[lift of 1](../prime2-dec20/lift201.md) and the
[calculation on 2](../prime2-dec20/protect.md). Those at 13 are zero
as well. All the higher outgoing ranks from these sources count in
$I_{12}+I_{13}$. This estimate counts the kernel once across both
grades, including cancellations that move to a higher grade.

We claim
$$
           c_{15}+c_{18}+i_{18}+c_{19}+i_{19}
                    \le 6+r+I_{12}+I_{13}.                         \tag{4}
$$

* If $c_{15}=0$, the only possible violation requires both equalities
  and $K=0$. If either normalized half has $[2]u=0$ we immediately
  contradict the obstruction in (2), since both representatives of
  its double agree in the interval. Otherwise add the halves and
  the representatives. The result has $[2]u=0$ and retains the mask
  16 at 18, again impossible.
* If $c_{15}=1$, each equality gives a half with $[2]u=0$. The difference
  between the relative representative and the bottom of its extension
  through 19 is a **nonzero** element of $K$ by (2). Thus one equality
  costs at least one dimension. If both hold, the two differences
  cannot add to zero. Indeed summing the extensions still gives an
  extension starting at 15, and the summed representative still has
  mask 16 at 18. The same obstruction forbids agreement. Hence in this
  case $|K|\ge4$ and both dimensions are charged. These alternatives
  give (4).

Substitute (4) for the previous allowance $4+r$ in the
[joint count](../38-prime2-counts.md). Its charge for $r$ is unchanged.
The result is
$$
 \boxed{\quad T+c_{15}+c_{18}+i_{18}
        \le \sum_{s=12}^{27}z_s+I_{12}+I_{13}.\quad}
$$
Also record $I_{17}\ge1$ from the
[third differential](../20-prime2-degree177/) on $Z_{17}[2]$ with
value $X_{20}[8]$. This is the source of the already counted loss
$i_{20}\ge1$.

## Replay and exact projection

Run the following from the repository root with the extracted
[archive](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify).

    python3 -B math/39-nu/check.py ARCHIVE
    python3 -B data/bounds_current.py

The first command checks the [ordinary entries](check.py) and the
[additional signed tests](check.hpp). It also repeats the tests from
grade 13. It uses the same window and equations as that calculation
with the degree bounds for the signed rows increased from $15,11,6$
to $16,13,10$. The stored operation degrees are $15,12,9$, leaving
room for the extra degree in each relation and the two degrees in
the preceding products. The replay omits one endpoint pair at span
five and five at span six. Omitted pairs contribute no equations.
The geometric inputs, including the two previously proved parameter
relations, enter as stated above.

Without the extra grade-37 split this test [reduces 435 pairs to 430](../40-checkpoint.md).
With that split the second command checks the [conditional certificates](../../data/duals_nu.json)
and the previous [412-pair stage](../../data/duals_five_late.json).
The bounds are
$$
      a+b\le43,\qquad a+2b\le44,\qquad a+3b\le56,\qquad 3b-a\le38.
$$
Thus $6b\le94$, giving $b\le15$. The six removed pairs are
$(18,13),(15,14),(16,14),(12,15),(13,15),(10,16)$, leaving **406**.

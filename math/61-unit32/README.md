# A required double or loss from the unit 32 at grade 13

Use the [grade model](../../data/baseline_787/transfer/jumps.py),
the ordinary, signed and finite-source hypotheses of [§54](../54-grade23/)
and the [double Moore comparison](../60-grade18/). Put
$G=\pi_{200}(S^3)_{(2)}$, and use $Y,X,Z,W,V$ for the layers in
stems 199 through 203. A mask on an input denotes a binary vector.
On an output it denotes a dot product. Set
$$
 L=(z_{13}-1)+(z_{14}-1)+(i_{19}-2)+c_{19}.
$$
We obtain
$$
 \boxed{L+(z_{15}-1)\ge1,\qquad
 L+i_{18}+c_{18}-m_{15,18}\ge1.}
 \tag{1}
$$
In particular, if $z_{13}=z_{14}=z_{15}=1$ and $i_{19}=2$,
then $c_{19}=1$. This conclusion allows either value of $i_{18}$.

The [integer certificates](../../data/duals_unit32.json) give $a+b\le33$.
This removes $(34,0)$ and $(33,1)$ from the preceding
[64 pairs](../../data/duals_grade18_19.json).

## Prescribing the first two grades

All terms on the left of (1) are nonnegative, grouping
$c_{18}-m_{15,18}$ together. Suppose $L=0$. In particular
$z_{13}=z_{14}=1$. At 13 the [known loss](../45-no15/) detects
$[8]+p_{1158}[2]$ and accounts for the entire outgoing rank.
Thus $X_{13}[32]$ has an actual lift. Here and below we count raw
symbols. Earlier boundaries also have lifts by the connecting map.
At 14 the [third kernel](../55-joint21/#classes-for-the-normalization)
has dimension five. The second loss was charged in the original
ledger, so $z_{14}=1$ means every third cycle has an actual lift.

We can take the grade-14 correction of our lift $x$ to be zero.
Indeed there is an ordinary lift through 17 with just the prescribed
inputs
$$
                      X_{13}[32],\qquad X_{15}[64].
$$
In their upward closure the only possible obstruction is $Y_{17}[8]$,
with scalar one from each input. The [signed check](check.hpp)
verifies the direct entries, including zeros, and verifies that
there is no arrow from the first input to any $X_{14}$ or $X_{15}$
cell. Thus the two inputs can be prescribed together. The
[upward closure argument](../44-doubling/through28.md) gives the lift.
Comparing through 17 with an actual lift leaves a difference starting
at 14 on a third cycle. Subtract its actual lift to get the desired
$x$. We retain this choice of relative representative through 14.

## A chosen null through 17

Write $u_j$ for the coordinates of the bottom at $X_{15}$. On the
prescribed bottom the ordinary obstruction at $Y_{17}[8]$ is
$1+u_1+u_{64}$, so $u_1+u_{64}=1$. Extend over the Moore source
$P=S^{200}\cup_2 e^{201}$, starting with zero top at 13, then
$Z_{14}[8]$ at 14 and $(1+u_4)Z_{15}[1]$ at 15.
This extends through 17 with the prescribed bottom. Here are all
nonzero entries on the top through that grade, allowing every later
correction. Each row lists the entire column of a unit input.

| Input | Output at $X_{17}$ |
|---|---:|
| $X_{13}[32]$ | 4 |
| $Z_{14}[8]$ | 78 |
| $X_{15}[1]$, $X_{15}[64]$ | 64 each |
| $X_{15}[4]$, $Z_{15}[1]$ | 10 each |

The sum is zero with the given coefficients. As in
[§60](../60-grade18/#choosing-a-null-of-the-double), the bottom
extends by assumption and the table reads each obstruction to
continuing the null of the double.

We use the [common projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
on each output separately. After fixing the listed initial
coordinates, the checker keeps all possible corrections in the input
stems. Every interval from a retained input to the output is direct or
empty. Thus the contributing inputs in its downward closure form an
antichain. The grade-15 coordinates used in the sums are common ones.
The two earlier nonzero inputs have no successors on $X_{15}$ or
$Z_{15}[1]$. In particular the top has the indicated free choice at
15. The same projection applies in the next calculation, with one
additional input stem for choices of null.

## Why this extension cannot go through 20

Suppose $m$ is a Moore lift through 20 with the prescribed initial
coordinates. Let $C:S^{202}\to P$ be a coextension of $\eta$ as in
[§54](../54-grade23/#the-low-coordinates-of-the-coextension).
Then $w=mC$ lifts through 21. Indeed the connecting obstruction
of $m$ at a single layer becomes zero under $C$, which is trivial on
reduced mod-two cohomology.

Use zero initial auxiliary coordinates in stem 203 through 14.
The obstruction to this null at $W_{14}$ vanishes. Thus $w$
can be read from 15. The entries from the bottom to $W$ use the
$\xi_2$ coefficient in degree three. Those from the Moore top use
$Sq^2$ and the auxiliary inputs use scalars. The signed check gives
$$
 w_{15}=32,\qquad w_{16,1}=0,\qquad w_{16,8}=1,\qquad w_{17,1}=0.
$$
Here $w_{s,j}$ denotes the coefficient on bit $j$. The only
contribution to $W_{15}$ is 32 from $Z_{14}[8]$. At $W_{16}[8]$
the contributions are $u_4$ and $1+u_4$. On the two zero tests
each contribution vanishes. There are no earlier $W$ predecessors
from grade 15 on for any of the higher tests, so these projections
are additive on the relative interval starting at 15.

Use the [two $\nu$ products of §54](../54-grade23/lifts.md)
with inputs
$$
 Y_{14}[32]+Y_{15}[4]+Y_{16}[64]+\delta Y_{16}[8],
 \qquad Y_{15}[1]+Y_{16}[96].
$$
The checker reruns their construction through 20 in the present
signed calculation. This suffices since the products lift through 21.
For the first input take the null of the product through grade 14
with zero auxiliary coordinate there. Corrections in stem 203
at 15 and 16 have zero entry on the test $W_{17}[1]$, as does
the term with $\delta$. The new calculation reads the **individual**
bit 1 on both products. Put $h=Sq^1(W_{13}[1],W_{15}[32])$.

| Product | $W_{15}$ | $W_{16}[1]$ | $W_{16}[8]$ | $W_{17}[1]$ |
|---|---:|---:|---:|---:|
| First | 32 | 0 | 1 | $1+h$ |
| Second | 0 | 0 | 0 | $h$ |

In this calculation $h=0$. Indeed the [double Moore test at
191](../60-grade18/#four-additional-double-moore-tests) applies
with unchanged primary comparison. For clarity, the input with
bottom $U(191,14)[1]$ has no earlier obstruction through 16.
On its normalized image $(1,7,6,0)$ test bit 4 of the top at
$U(191,17)$. The contribution from $U(190,14)[1]$ by $Sq^2$
plus that from $U(191,14)[1]$ by $Sq^1$ equals $h$ in this
signed gauge. The other middle units give zero and there is no
later correction. Naturality gives zero since the primary comparison
of every possible output has zero on this test.

Subtract the first product to clear grade 15 and bits 1 and 8
at grade 16. The second test on $Z_{18}[64]$ reads $[7]$ on
$W_{16}$, leaving 0 or 6. The second product has symbol 6 at 16,
so it removes the remaining symbol if necessary. The resulting
relative lift starts at 17 with bit 1 equal to **one**. But the
scalar obstruction at $Z_{21}[2]$ reads exactly this bit with no
other contributing inputs from 17 onwards. This contradicts the
lift through 21.

## Deducing the two losses

Recall $i_{19}=2$, $c_{19}=0$ by $L=0$. We show in each case of
equality to zero in (1) that our chosen null could be continued
through 20, giving the contradiction above.

* Suppose $z_{15}=1$. By the [third kernel at 15](../58-grade15/)
  every third cycle there lifts to an actual class. In particular
  take a class with symbol 65. It admits a Moore extension through
  17 starting at 15 with zero top and obstruction 8 at $X_{18}$,
  by the [grade-15 test](../58-grade15/#reading-the-double).
  The obstruction for our chosen null of $2x$ at 18 belongs to
  $\langle8\rangle$ by the [absolute test](../48-grade18/).
  If it is 8, add the extension just constructed, also changing
  the prescribed actual bottom by that class. This leaves the
  initial choices of top unchanged and adds 65 to $u$, preserving
  both $u_1+u_{64}$ and $u_4$. Thus we can continue through 18
  even when $i_{18}=1$.
* Suppose $i_{18}=0$ and $c_{18}=m_{15,18}$. The latter equality
  means all grade-18 doubles can be realized by halves starting
  at 15, by the definition of the jumps. Add such an actual half
  if necessary to make $2x$ zero through 18. This preserves the
  prescription through 14. Choose the null through 17 for the
  resulting $x$ as above. Its next obstruction must vanish since
  it represents zero and $i_{18}=0$.

In both cases $2x$ is now zero through 18. Since $c_{19}=c_{20}=0$,
it vanishes through 20. At 19 the obstruction lies in
$\langle2,4\rangle$, canceled by the pinches of
$Z_{16}[1], Z_{16}[16]$. At 20 the only possible symbol is 8,
canceled by the pinch of $Z_{17}[2]$, as in
[§55](../55-joint21/#applying-the-same-normalization-to-a-half).
These changes preserve every prescribed coordinate through 15.
Thus a Moore lift through 20 would exist in either case.
This proves (1).

## Verification

    python3 -B math/61-unit32/replay.py
    python3 -B data/bounds_current.py

The [first command](replay.py) uses the ordinary inputs, primary
degree limit 27 and finite window of [§45](../45-no15/), with
secondary width 22 and retained widths $21,19,17,15,13$ for
spans two through six. It uses the longer signed equations of
[§42](../42-two-obstructions/#longer-signed-equations) without
specializing any chart variable.

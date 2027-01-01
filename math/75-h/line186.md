# An order test on three layers for the same fifth differential

Use the ordinary tower and hypotheses of [the five short tests](z23short.md).
Write $V_s=U(186,s)$ and $B_s=U(187,s)$, with binary masks. Take **any**
lift of $V_{26}[1]$ through 28, giving $x\in\pi_{186}B[26,28]$.
Include this interval into one starting at $s\le26$ and write $x_s$
for the result. Both endpoints of each interval are included. Then
$$
 \operatorname{ord}(x_s)=4\quad(21\le s\le26),\qquad
 \operatorname{ord}(x_{20})=4-2\alpha,\qquad \alpha=z_{23}.
$$
The order drops at 20 exactly when the ordinary fifth obstruction on
$U(196,25)[3]$ has bit 4 nonzero. By
[the incoming test at 30](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30)
that drop would leave at most **12 pairs**. Its occurrence is open.

## The short lift

There is no degree-185 obstruction above $V_{26}[1]$ through 28.
On the cone of 2 the only possible obstruction is the terminal
$Sq^1$ column $V_{28}[38]$. There is no $Sq^1$ column from layer 27
to 28, and a change on the last layer doubles to zero.
Thus the double of every lift is represented by 38 there.
No incoming column on $[20,26]$ reaches $V_{26}[1]$, so $x_{20}$
itself is nonzero.

Each of $B_{22}[2]$ and $B_{22}[8]$ lifts through 27. Their terminal
columns at 28 are exactly 4 and 32, respectively. Hence for starts
20 and 21 only the bit 2 in $38=2+4+32$ matters.

## Every incoming class

Use a single projection as in [the simultaneous tests](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
For all inputs in degree 187 from 20 through 28 take outputs
$V_{23}[1,2,4,8]$, $V_{24}[2]$, $V_{28}[2]$ and $V_{29}[8]$.
A comma-separated list denotes individual units.
The active inputs have no input predecessors, both sets are
antichains and every interval across them is empty or direct.
Omit the final test for a lift through 27.

Let $b_j$ denote the coefficient on $B_{20}[j]$ and $c$ that on
$B_{21}[4]$. Bit 2 at 24 forces $b_1=0$. Bits 1 and 2 at 23
then give $b_4+b_{64}+c=b_{64}+c=0$. Bit 4 at 23 gives
$b_{16}=b_{32}$, and bit 8 consequently gives $b_8=0$.
The two late rows have equal entries on units 16 and 32
within each row. On $B_{20}[64]+B_{21}[4]$ each reads $\alpha$ in
[this very diagram](line186.hpp). Thus
$$
   [2]\partial_{28}=\alpha b_{64},\qquad
   [8]\partial_{29}=\alpha b_{64}
$$
whenever the corresponding preceding layers have been lifted.
In particular there is no incoming bit 2 at 28 for any start
after 20. The test at 29 always vanishes on lifts through 28,
even when $\alpha$ is unspecified.

## Attaining the line

Start with $B_{20}[64]+B_{21}[4]$. Ignore only the terminal unit
$V_{28}[32]$ for now. The following are the possible nonzero outputs
on this sum and the corrections, where each of $a,b,c'$ is a bit
whose value is immaterial.

| Input | At 26 | At 27 | At 28, ignoring 32 |
|---|---|---|---|
| Initial sum | $6a$ | $2a+4b$ | $2\alpha+4c'$ |
| $B_{24}[1]$ | 6 | 2 | 0 |
| $B_{25}[4]$ | 0 | 4 | 0 |
| $B_{22}[2]$ | 0 | 0 | 4 |

Prescribe the three additional columns with coefficients $a,b,c'$.
The inputs and reached outputs are separate antichains in the
indicated projection, with direct or empty intervals between them.
Their upward closure therefore supplies a lift through 27 with the
given obstruction modulo bit 32. Clear that bit, if necessary, with
the independent lift on $B_{22}[8]$. This realizes the sole terminal
mask $2\alpha$. The incoming space contains 38 exactly when
$\alpha=1$. This proves the order formula by exactness and the
exponent of a single layer.

As a consistency check the primary $Sq^8$ column from $V_{28}[2]$
is $U(193,29)[22]$, the terminal mask in
[the degree-193 order calculation](interval193.md).
This identifies a column. It does not presume that a relative
class from layer 20 starts at 23 after multiplication.

Run `python3 -B math/75-h/interval193.py` from the repository root.
It verifies the signed calculations together, including both
late rows and the five earlier tests. The option `--count-only`
replays the arithmetic and conditional pair counts.

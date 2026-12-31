# A free first correction in the Moore test for the double at 21

Use the [finite double criterion](c21test.md) and the
[connecting calculation](x38.md). The tower endpoints are inclusive.
Write $J,L,C$ for degrees 184, 185, 186 and $X$ for degree 200.
The input $P_{185}$ has bottom in degree 185. The letter $L$ on an
output denotes the obstruction on its **top** cell.

## Coordinates

Use the [signed diagram for the lift at 14](../../A_28.md#a28T14)
with the single additional change of input $C_{14}[1]$ to the old
$C_{14}[3]$. Thus the old output $C_{14}[3]$ becomes coordinate 1.
The test in the stage equations that previously read two equal
coordinates on this output now reads the first and zero. The driver
[compat.py](compat.py) checks the inverse change on the entire
ordinary input, applies this transformation to that test and keeps
the other equations. Read all entries below in this **one** diagram.
No unspecified signed entry from the other diagram is used.

For a sum $U$ of inputs, let $D(U,y)$ sum the direct entries to $y$,
zero for an empty interval. These are the scalar on $C$ and the
$Sq^1$ coefficient on $L$. Define
$$
 z=C_{13}[4],\qquad U^*=U+D(U,L_{15}[16])z,\qquad
 A(U)=D(U^*,L_{16}[2]),\quad B(U)=D(U^*,L_{17}[1]).
$$
These are the inputs, with masks in a single bracket added as a vector.

| $i$ | $U_i$ |
|---:|---|
| 0 | $L_{12}[2]$ |
| 1 | $C_{12}[2]$ |
| 2 | $L_{14}[25]+C_{13}[4]$ |
| 3 | $L_{12}[4]$ |
| 4 | $L_{12}[8]$ |
| 5 | $L_{13}[2]$ |
| 6 | $L_{13}[1]+C_{13}[1]$ |
| 7 | $C_{12}[8]+C_{13}[4]+C_{13}[1]$ |
| 8 | $C_{12}[1]$ |
| 9 | $C_{11}[1]$ |

The first pivot is $A(U_7)=1$. Put $p=B(U_7)$ and
$t_i=B(U_i)+pA(U_i)$. The resulting necessary condition is
$$
 \boxed{\theta=1\quad\Longrightarrow\quad
 t_0=1,\qquad t_1=t_2=t_3=t_4=t_5=t_6=t_8=t_9=0.}
$$
Here $\theta$ is defined intrinsically by the absolute extension
criterion. This implication does not assume any independence of
the entries. In particular it supplies no probability estimate.
It implies $\theta=0$ if the two columns of tests $A,B$ on the
auxiliary inputs have rank two, including when the original
correction $C_{12}[2]$ misses the first obstruction.

## The simultaneous tests

First prescribe the five single bottom symbols at 12 and 13 with
no other bottom inputs through 14. For each, the only possible
outputs among $J$ through 18 and bit 8 at 19 are $J_{18}[32]$ and
$J_{19}[8]$, with equal direct entries. The same two entries on
$L_{16}[1]$ are both one, so the prescription can be met with
these tests zero. From here use the
[bottom lifting argument](x38.md#the-moore-input-through-18).
The tests on the next two layers of degree 183 leave just the
two columns 18 and 22 at 19 and the corrections through 21 start
at 15 or later. For $U_2$ use the
[mixed lift](../../A_28.md#a28cone15). Sums of these choices are
allowed in the abelian relative groups.

The [joint check](compat.hpp) gives the following facts.

* The only top test through 15 is $L_{15}[16]$, cleared by $z$.
  Only inputs 8 and 9 can require this preliminary change.
* At 16 only bits 2 and 8 can occur after it. The entries on
  $L_{16}[8]$ and $L_{18}[1]$ coincide. At 17 bits 2 and 8 vanish.
  The later bottom choices in layers 15 to 17 make no change to
  these tests or to bit 1 at 17.
* The input $C_{14}[2]$ clears bit 8 at 16 and has zero $A,B$.
  The input $C_{15}[4]$ has precisely bit 32 at 17 on the common
  projection, and zero through 16.

Indeed the prescribed inputs and the two top corrections form an
antichain. The possible successors in the two input stems through
15 are among $L_{15}[16],C_{14}[1],C_{15}[1,2,16]$. None precedes
the subsequent tests on all of $L_{16},L_{17}$ and bits 1 and 32
of $L_{18}$. For the latter tests include **all** bottom changes
in layers 15 to 17. The contributing inputs and reached outputs
are separately antichains with direct or empty intervals across.
This is the [common projection rule](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
It permits the same choices in the successive tests. A bottom
change on one layer always extends over the Moore source on that
layer, and unrestricted choices off the projection can be retained.

## From compatibility to an absolute involution

If $t_0=0$, start with $U_0^*$. If $t_0=1$ and some auxiliary
$t_i=1$, start with $U_0^*+U_i^*$. Add $U_7$ with the coefficient
needed to clear bit 2 at 16. By definition bit 1 at 17 now vanishes.
Clear bit 8 at 16 and bit 32 at 17 as above. Bits 4 and 16 at
17 vanish by their independent second images to $J_{19}$, since
the connecting element on the pinch extends through 19. This
constructs the Moore map through 17. Its test on bit 1 at 18 is zero.

The [last corrections at 18](x38.md#the-moore-input-through-18)
apply unchanged. In detail the bottom pair $L_{15}[4]+L_{16}[2]$
clears bit 32, with later changes on $L_{17}[8],L_{18}[16]$ to
retain a bottom through 21. The top changes $C_{15}[8],C_{16}[16],
C_{16}[2]$ have columns $2,6,8$. The remaining bit 16 vanishes
by the third column to $J_{21}$ with no second ambiguity. The
checker repeats these tests in these coordinates.

Thus the Moore map $v$ goes through 18 with its bottom through
21. In the [product](a29cone.md) $v\alpha$, the three bottom
symbols at 12 contribute $38,20,4$ at $X_{13}$, respectively.
Any top pinch from 12 or later first contributes at 14 or later.
A top pinch from 11 adds 4 at 13. To see this last statement,
through 12 split off the pinch with bottom zero from the input
in layer 12. The pinch contributes by $\sigma^2$, with successive
primary columns $1,4$ in degrees 193 and 200 as checked by the
driver. The two shifts give no term below 13 and any change in
that pinch at 12 has no effect at 13. Thus the leading symbol is
$38$ modulo $\langle4,16\rangle$.

Use the [terminal comparison](x38.md#detecting-the-last-symbol-by-the-primary-comparison)
and its [absolute correction](x38.md#the-full-group-through-21).
These steps only use the Moore lift through 18, its bottom through
21 and the fixed high-layer facts. They do not require $i_{18}=0$.
They give an absolute involution through 21 with this initial symbol.
Subtract the [two involutions](../68-rank21/) on 4 and 16 to obtain
38. The [finite existence test](c21test.md#a-finite-existence-test)
gives $\theta=0$, proving the implication.

The remaining configuration of the $t_i$ is open. It is a failure of
this construction only. No impossibility of a different extension
is asserted.

Run from the root with assertions enabled.

    python3 -B math/75-h/compat.py
    python3 -B math/75-h/c21count.py

# The finite double at 21 is determined by one signed entry

Use the [standing hypotheses](../74-global/) and the **same** signed
placement as [the incoming calculation](in21.md), including its basis
changes. Write $A_j$ for the ordinary degree-200 group through $j$
inclusive, $d=i_{18}$ and
$$
                 E=\dim\operatorname{im}(2A_{27}\longrightarrow A_{23}).
$$
Write $D(x,y)$ for the coefficient with index zero in the degree
of the operation on a direct interval, with zero for an empty interval.
In particular we use the scalar in degree zero and the $Sq^1$ entry
in degree one. Put
$$
 \theta=D(U(210,15)[1],U(210,19)[2])
        +D(U(205,14)[1],U(208,18)[1])\quad\text{in }\mathbb F_2.
$$
Then, identifying the bit with the integer zero or one,
$$
 \boxed{\theta=D(Z_{13}[2],X_{19}[4]),\qquad
        c_{21}\le\theta\le d,\qquad E=1-d+\theta.}                 \tag{1}
$$
Here $Y,X,Z$ have stems 199, 200 and 201. The single scalar is
read before making changes of lift. The [marked comparison](erjoint.md) now proves $\theta=0$.

## Keeping both bottom directions at 13

For $d=1$ take any $x\in A_{27}$. By the [finite splitting](../74-outgoing/finite20.md),
$2x|_{20}=0$. For $d=0$ it suffices for now to take the specific
[order-two lift on 38](x38.md) through 21, which also has this property.
Work with the restriction through 21. Every subtraction below preserves
the absolute double in $A_{21}$.

Remove the actual involution at 12 if needed. At 13 the symbols that
lift through 27 form the kernel of $[8]$, by the same finite splitting.
The chosen symbol 38 also belongs to this kernel. Subtract the
[three Moore lifts](../68-rank21/) on $1,4,16$ through 21 so that
the initial symbol becomes
$$
                     \lambda X_{13}[32]+\mu X_{13}[38].
$$
Thus $\mu$ reads the original bit 2 after the normalization at 12.
Use the same reference to remove the two Moore lifts at 14 on 67
and 56. In the [signed basis](../67-chi/replay.py) the new units
$1,16,4$ at 14 represent $67,56,68$ respectively. At 15 the new
unit 1 represents 65. Below we use new input coordinates and original
output tests, so that $X_{21}[48]$ is new coordinate 32.

The [joint check](c21test.hpp) verifies that none of the retained
inputs at 13 leads to a bottom unit at 14. The two ordinary tests
$Y_{16}[256]$ and $Y_{17}[2]$ read respectively the coefficient
on the new unit 64 at 14 and its sum with the coefficient on 2.
Both tests vanish. This leaves $4,8,32$ at 14, with all inputs
from 15 on still allowed.

Choose a Moore extension through 20 using the vanishing of the absolute
double, with this prescribed bottom through 21. As in the
[incoming calculation](in21.md), remove the actual lift on $Z_{12}[1]$.
Keep $Z_{12}[2]$ and all top inputs at 13 through 20. No such input
leads to a bottom cell through 15. The top obstruction at 21 represents
the original double. Its representative on the single layer is unique
since $i_{21}=0$. When the original class came from 27, its double
lifts off the layers through 20 and through 27, so this representative
lies on [the line on 18](../64-eta21/). This reasoning does not
require any of the subtracted Moore lifts to reach 27.

## A common projection

Use the following ten output coordinates. Define
$$
 B=X_{17}[2],\quad C=X_{17}[4],\qquad
 F=X_{19}[1]+X_{19}[8]+X_{21}[48]+Y_{19}[8]+Y_{21}[16].
$$
Take the seven individual coordinates in these expressions together
with $Y_{17}[8],Y_{18}[64],X_{16}[4]$. Contributing inputs and
reached outputs separately form antichains and all intervals across
are direct or empty. Thus the [common projection](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
reads all ten coordinates with the same choices. The two extra bottom
tests force the coefficients on $X_{15}[64]$ and $X_{15}[128]$ to
be $\lambda$ and zero. The extra top test forces $Z_{14}[16]$ absent.

Set $p=F(Z_{15}[1])$ and $q=F(Z_{13}[8])$. On all remaining top
inputs the identity $F+pB+qC=0$ is precisely the
[incoming calculation](in21.md), including the $X_{19}[1]$ term
on $Z_{12}[2]$. The two $Y$ terms have no top contributions. For
the remaining bottom inputs apply the following checks.

* $X_{15}[4]$ has the same triple $(B,C,F)$ as $Z_{15}[1]$.
  Every other free bottom unit has zero triple.
* To evaluate the $\lambda$ direction, add $Z_{14}[8]+Z_{15}[1]$
  to $X_{13}[32]+X_{15}[64]$. Both $B,C$ now vanish, as does
  $X_{19}[1]$. The four other terms of $F$ sum to zero by the
  [two readings of the same obstruction](early21.md#four-tests-for-the-moore-extension-on-32)
  in [the check on 32](check32.hpp). This uses the identity of
  the readings only. No separate extension on 32 is assumed here.
* On $X_{13}[38]$ the tests $B,C$ vanish. The remaining $F$ is
  $\theta$ by the certificate below.

Only the terminal test can be nonzero on the chosen extension.
Consequently the dot product with 48 of the double at 21 is
$\mu\theta$. For $d=0$ the involution on 38 gives $\mu=1$ and
zero double, proving $\theta=0$. In this case $E=1$ by the
[early double theorem](early21.md). For $d=1$, mask 38 lifts through
27 and $[48]$ detects the line on 18. Thus the rank through 21 is
exactly $\theta$. The [finite double exclusions](../74-rank/joint.md#finite-doubles-through-27)
leave no more directions through 23. Every actual double restricts
from a double through 27, proving (1).

## A finite existence test

Equivalently, $\theta=0$ if and only if there is a bottom with
symbol $X_{13}[38]$ admitting an **absolute** Moore extension through
21. Indeed any such extension gives $\mu=1$ and zero terminal test
by the same projection, without using a lift through 27. Conversely
for $d=0$ use the existing involution on 38. For $d=1$ take any lift
of 38 through 27 and restrict it through 21. Its double vanishes by
(1) if $\theta=0$. Thus an existence proof can stop at 21 and can
allow all top corrections, including one at 12.

## Boolean certificate and limitation

In the [common replay](c21test.py) the reduced expression for
$F(X_{13}[38])$ has 2,175 labels. Add the two labels 217346 and
219285 and the seven zero relations obtained by adding each label
below to its defining sum or product.

    275410 275411 322814 461351 479451 568732 747618

As in [the incoming proof](in21.md), reduce Boolean monomials to
sets, cancel duplicate terms and expand the largest active label,
using a pivot first and otherwise the definition. Each replacement
strictly lowers the expanded label. All terms cancel in 983 expansions.
For the scalar equality in (1) start with 217346, 219285 and 490457,
adding just the zero relation for 544572. All terms cancel in 15
expansions. The checker verifies the three direct intervals and the
labels of their entries.

The third image from $Z_{16}[16]$ is precisely $X_{19}[4]$, by
[the three top corrections](check32.hpp). Hence the scalar cannot
be read off the class modulo earlier images. Also, if $\theta=1$,
a finite half with $\mu=1$ exists but need not lift to the actual
group. An actual such half is necessary and sufficient for
$c_{21}=1$ in that case.

## Integer consequences

Use $E=c_{18}+c_{21}+u$ from the [integer projection](../74-rank/joint.md#integer-projection).
The [enumeration](c21count.py) partitions the 192 witnesses before the marked calculation.

| $\theta$ | Rows | Pairs | Pairs by $h=0,1,2,3$ | Excluded from the 26 |
|---|---:|---:|---|---|
| 0 | 120 | 22 | 9, 11, 8, 4 | $(24,3),(24,4),(25,2),(26,1)$ |
| 1 | 72 | 21 | 8, 10, 7, 3 | $(25,4),(28,3),(30,2),(32,1),(33,0)$ |

The [marked calculation](erjoint.md) excludes the second row, leaving 22 pairs.
Run from the repository root with assertions enabled.

    python3 -B math/75-h/c21test.py
    python3 -B math/75-h/c21count.py
    python3 -B math/75-h/count.py
    python3 -B math/75-h/w.py

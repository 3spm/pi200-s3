# The two coefficients of the ordinary input at 19

Keep the lift $x$ of $x_0=X_{19}[16]$ through 29 in
[the marked Moore calculation](pm21.md), and the resulting
$t$ in stem 195 on $L[18,28]$. Its image on $L[17,27]$ represents
$F x$ for $F=\sigma H$. Use the representatives $a,b$ of
[the two eta projections](a32eta20.md), with $\beta$ the bit 2
of $a$ at 21 in their diagram. Thus $\beta=D(a_{20},B_{28}[8])$
in that stable calculation.

Use instead the following **single mixed diagram** for the right
sides below. Here $X,Y$ have ordinary degrees $200,199$, and
$T,U$ have stable stems $195,196$ in the original Lin coordinates.
Write $D$ for the direct scalar, extended by addition over tests.
Write $x_{s,i}$ for an ordinary correction on unit $i$ at $X_s$ in
this same placement. In particular $X_{21}[16]$ is an original
unit, without any replacement by mask 18.

Let $A$ count the subtracted copies of $a$ and $B$ the subsequent
copies of $b$, modulo two, in [the residual reduction](residual23.md).
We obtain
$$
\begin{aligned}
 A={}&D(x_0,T_{19}[4]+T_{20}[1]+Y_{24}[4]+Y_{24}[16]+Y_{25}[8])
       +x_{20,8}+x_{21,32},\\
 B={}&D(x_0,T_{21}[1]),\\
 A\beta+B={}&D(x_0,T_{21}[2]+T_{21}[4]+Y_{24}[16])
       +x_{20,4}+x_{21,2}+x_{22,8}.
\end{aligned}                                                    \tag{1}
$$
The three readings hold simultaneously. The entry into $Y_{25}[8]$
from $x_0$ is empty, but the test serves to cancel a correction at
22. The second reading is also the coefficient of $Sq^4$ from the
ordinary unit $191[1]$ at 18 into the stable unit $S(190,20)[2]$.
These are equations in one signed diagram. A value of either bit
cannot be assigned merely by setting free labels to zero.

## The mixed tests

Use the [marked comparison](mixed_scalar.md) with the two extra
cutoffs. A stable cell $S(n,s)$ has physical degree $n+4$ and
grade $s+3$. Use its connecting comparison on physical grades
19 through 27. As in [the endpoint argument](pm21.md#projecting-the-marked-fibre),
the comparison from $Q(18;19,26;27)$ to $Q_L(16;17,24;25)$
agrees with the given $t$ through 24 after adjoining 16 and 17.
The fibre and the sphere input here are those of $F$, with no
Moore parameter. We use the equality with the double of the
stable half on $[18,24]$ as in the residual reduction. In particular
it is legitimate to use that reduction on the given $t$.

Form the three rows of tests in (1). The contributing ordinary
inputs are $x_0$ and corrections through 22. Include all higher
ordinary inputs through 24 in checking this bound. For the stable
auxiliaries include every $U_s$ from 16 to 20. The
[checker](input19.hpp) verifies separate antichains of contributing
inputs and tests, direct or empty intervals, and absence of arrows
into a contributing input from any other allowed input or test.
Apply [the common projection](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
On the ordinary outputs the obstruction is zero, since $x$ lifts.
On the stable outputs the obstruction is the connecting class.
The two blocks are computed together, so all corrections are
common. With initial input $x_0$ set aside, the three sums read
exactly the corrections displayed in (1), including zero on
**all** stable auxiliaries.

Here is more detail on using this calculation for the successive
changes of $t$. The only possible initial output through stable
19 from the ordinary inputs is $T_{19}[4]$. Through 19, the
auxiliaries from 16 can reach only $T_{18}[8]$. Thus after the
known zero on 18, a choice of null through 18 does not change the
three sums. In particular, to read them on the given representative
from 19 one can add the connecting class of any difference of
lower nulls. These differences are covered by the same stable
auxiliaries. The test at 19 and all three tests at 21 are
incomparable with the test at 20, and no other input on the
stable 20 layer precedes any of them. Hence these are additive
coordinates on the representatives supported from $T_{19}[4]$
on. Equivalently one can project to the predecessor closures of
the tests, setting unused lower coordinates to zero and allowing
the nulls to vary. The only possible stable changes of a sphere
null have degree 196 before the shift, as included above.

## Normalizing the image

First use precisely the connecting changes in
[the residual reduction](residual23.md#reducing-the-bottom-while-retaining-the-product-through-24).
They preserve the eta product even on adjoining only layer 18.

* Clear $T_{19}[4]$ by the connecting class from a lift with
  initial $U_{15}[16]$, represented there using $U_{16}[2]$ as
  well. In the mixed stable block allow **arbitrary** corrections
  from 16 on. The checker includes $U_{15}[16]$ in the stable
  test and gives zero on all three sums. Thus its value on
  $T_{20}[1]$ is precisely its value on $T_{19}[4]$, which is one
  for the given translate. No particular coefficient at 16 is
  identified between placements.
* The stable test at $B_{22}[4]$ excludes bit 2 at 20.
  Use the translate from $U_{16}[1]$ for bit 8, the incoming
  mask 36 from $U_{17}[1]$ and mask 32 from $U_{18}[4]$.
  Use the latter two to leave the part at 20 outside bit 16
  supported on **old mask 5**, with coefficient $A$. All these
  changes vanish on the three sums by the same computation.
* Remove unit 16 by [the partial multiple](a32nu.md). On the
  cone of $\nu$ its initial lower input is $S(192,19)[1]$.
  Its only symbol at 20 is $T_{20}[16]$. Neither this input,
  any corrections in stem 192 at 20, nor any top auxiliary in
  stem 196 at 19 or 20 contributes to the three tested bits at
  21. This uses the partial multiple only at its initial layers.

The first sum now reads $A$. The second and third read the bit 1
and the sum of bits 2 and 4 at 21 after these removals, before
subtracting $A a$. All the changes just made are on the stable
side. None changes an ordinary correction in (1).

## Agreement with the chosen $a$

Use the same stable minimal tower, with the same identifications
of its entire primary layers, as in the marked Moore calculation.
We verify that the change between the two signed placements has
zero scalar from $T_{20}[5]$ in the old basis to **each** of
$T_{21}[1,2,4]$. In this paragraph $T_{20}[5]$ always means the
specified class in old coordinates.

For a change of placement write $h$ for its one-step entries,
using the indicated primary identification. With $d$ the primary
matrix, on a span-two interval with no composable primary pair
in either diagram, the difference of the two direct operations
is the corresponding entry of
$$
                              d h+h d .
$$
Indeed compare the attaching maps through two steps, first
identifying the layers. Changing the lift on the first pair
contributes the composite with the outgoing primary operation.
Changing it on the second pair contributes its composite with the
incoming primary operation. With no composable primary pair
there is no track from a primary composite. This is the usual
change by a coboundary in the signed calculation. Only the
intermediate stems between the two endpoints can enter, since
the change has degree equal to the stem difference. This argument
also works on a sum of initial units when the direct intervals
are empty on each of those units.

The checker verifies the following empty span-two intervals and
all the relevant primary columns on both sides.

* From $T_{19}[2]$ to either $T_{21}[1]$ or $T_{21}[2]$ the
  only term is through $Sq^1$ into $T_{20}[4]$. Thus both
  corresponding scalars out of $T_{20}[4]$ vanish.
* From $S(193,19)[4]$ to these same targets, the incoming
  primary column at stem 195 is $Sq^3$ times old unit 1,
  which in the changed basis is the sum of the new units 1
  and 4. The only other possible term, for the second target,
  is through the outgoing $Sq^2$ on $S(194,20)[4]$ after a
  degree-one change. The operations $Sq^3$ and $Sq^2 Sq^1$
  are independent. This proves both scalar vanishings for
  $T_{20}[5]$.
* From $T_{20}[5]$ to $U_{22}[2]$ the outgoing $Sq^2$ from
  $T_{21}[4]$ reads just the last scalar. In the old basis
  the two initial units have identical $Sq^1$ entries to
  $T_{21}[16]$ which cancel.

Thus the normalized class has the same readings at 21 in the
eta projections. The class $a$ has bit 1 zero there and sum
of bits 2 and 4 equal to $\beta$. Subtract $A a$ and then
$b$ for bit 1, giving the second formula. The residual has sum
of bits 2 and 4 zero by
[the reduction from 21](residual23.md#from-the-residual-to-filtration-24).
Since $b$ has symbol 3, this proves the third formula. Replacing
$a$ by $a+b$ adds $A$ to the coefficient of $b$ and one to the
sum of bits 2 and 4 of $a$. The third reading is unchanged.

## Replay

The mixed calculation uses physical stems 183 through 202,
grades 17 through 30 and widths $17,16,14,12,10,8,6,4$.
Use the primary comparison of [the low test](mixed_low.py),
the ordinary second columns of §45 and the additional constant
second columns of §§44 and 70. Use one placement as in
[the unshifted calculation](ninth_symmetry.py). The stable
calculation uses the final placement of the eta projections.
After running those projections, run

    python3 -B math/75-h/input19.py

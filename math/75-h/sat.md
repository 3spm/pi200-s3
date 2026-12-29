# The two late incoming ranks on a common low stage

Use the [ordinary tower and endpoint hypotheses](../73-doubles/),
the [finite comparison](../74-theory/finite.md) and the
[global notation](../74-global/). In degree 201 write
$$
 B_s(t)=\operatorname{im}\big(\pi_{201}P_{\le t}
                    \longrightarrow \pi_{201}P_{\le s}\big)
 \qquad(t\ge s)
$$
using inclusive cutoffs. Put $p=i_{32}$, $q=i_{34}$, $j=i_{30}-1$.
Let $\epsilon$ be the seventh incoming rank from $Z_{23}$ at
$X_{30}$ and $\delta$ the eleventh from $Z_{23}$ at $X_{34}$.

The following groups are elementary. The entries are their dimensions.
$$
\boxed{
\begin{array}{c|ccc}
 & B_s(26)/B_s(34)&B_s(31)/B_s(34)&B_s(33)/B_s(34)\\\hline
 s=23 & j+\epsilon+p+q & p+q & q\\
 s=22 & j+p+q-\delta & p+q-\delta & q-\delta
\end{array} }
$$
In fact $B_s(26)=B_s(29)$ for both cutoffs.
Thus $p=q=1$ requires two independent classes already through 23,
even modulo doubles of **all** classes lifting through 26.
A single terminal source at 23 can account only for the second rank.
Even modulo [all doubles at 23](#quotienting-by-all-doubles-at-the-low-cutoff)
the rank is $p+q-\delta$. The same low calculation supplies a
[Moore extension through 34](#a-prescribed-moore-extension-from-grade-23)
with prescribed top through 25.

## The relative count

For a fixed $s$, the order lost from $B_s(t-1)$ to $B_s(t)$
is the order of the full incoming space at $X_t$ divided by the
order of the incoming space from grades strictly after $s$.
Indeed the difference between two lifts from a fixed low class
comes from $P[s+1,t-1]$, as in the [restriction argument](../74-rank/relative.md#orders-and-consequences).

For $s=23$ the images at 27, 28 and 29 are all accounted for by
the second and third columns from 24 or later. Through this range
the ranks are $4,3,2$ by [§70](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30).
The incoming space at 30 contains $16,32,64$ from 27 and 28
and 4 from 23 or later by [§44](../44-doubling/through28.md#a-fourth-incoming-direction-at-30).
The last of these contributes $\epsilon$ to the loss at $s=23$.
The only additional direction is 3, which requires a source at
22 or earlier by §70. At 31 only 6 is possible, supplied from 29
by [§52](../52-middle/#the-next-possible-start).
At 32 the four known dimensions are supplied from 29 and 30,
and the [ninth differential vanishes](../70-grade21/). At 33
[the calculation at 29](../74-theory/a29.md#retaining-the-correction)
exhausts the incoming space by sources at 29 and 31. At 34
the second images are $1,12$ and every additional direction needs
a source at 23 or earlier by [§65](../65-incoming34/).
The corresponding losses are $j+\epsilon,0,p,0,q$.
For $s=22$ only $\epsilon$ and $\delta$ drop out.

For the two losses from 23 itself one can use literal symbols
8 and 32 respectively. The [removal at 23](../60-incoming32/#remaining-possibilities-at-grades-21-through-23)
leaves only their span after the connecting symbol with bit 2.
The unit 32 lifts through 31 by [§70](../70-grade21/), through 32
by the same calculation and through 33 by the exhaustion just used.
If 8 lifts through 30 it is a boundary by the same removal argument.
Thus any eleventh differential can be tested on 32 alone.

## The exponent

Take $z\in B_{23}(26)$ and choose a lift through 29. The obstruction
at 30 can be changed by $16,32,64$ without changing $z$.
To remove 4 use the lift with symbol $Z_{23}[8]$ of §44.
This change can affect $z$ itself, but it preserves $2z$ since it
is terminal through 23. Write $x\in\pi_{200}P[30,34]$ for the
connecting class of the resulting lift. The connecting representative
extends over the tail and has symbol 0 or 3 at 30.

The [relative calculation in §52](../52-middle/#the-next-possible-start)
gives a lift of 3 with zero double through 34 on this interval.
After subtracting it the difference starts at 31, with symbol
0 or 6 by the tests through 34. The latter is removed by the
connecting class from $Z_{29}[1]$, changing only the chosen lift
through 29. At 32 the second kernel is supported on $1,4,8,64,256$.
Its double through 34 can have only the terminal coordinate 1,
which is a second image from $Z_{32}[1]$ inside the interval.
Corrections from 33 have zero primary double. These are exactly
the upward closure and column tests in §52. Hence the adjusted
$x$ doubles to zero *in the relative group*. Exactness lifts
$2z$ through 34. Projection gives the result at 22 as well.

## Removing products

Put $K=B_{23}(31)/B_{23}(34)$ and $K'=B_{23}(33)/B_{23}(34)$.
For products at this cutoff use $e,J$ on the one-step image through
22 as in [the finite matching calculation](../74-theory/matching.md#products-on-the-image-groups).
All classes below are restricted to that image before multiplication.

* If $A_{32}=1$, take $x_{32}$ through 31 with connecting
  symbol $Y_{32}[6]$. The class $ex_{32}$ spans $K'$ and
  $Jx_{32}$ is zero there.
* If $A_{29}=1$, take $x_{29}$ through 28 with connecting
  symbol $Y_{29}[4]$. Then $ex_{29}$ spans $K/K'$.
  If also $A_{30}=1$, one can choose $x_{29}$ so that
  $Jx_{29}$ spans $K'$. In particular these two products of
  the same low class form a basis of $K$.

Here $x_{29},x_{32}$ denote partial lifts in degree 200.
To justify the product assertions retain the connecting classes
on relative intervals. For a partial lift through $t-1$ use
$$
 Q_{199}(23;t,33;36)\longrightarrow Q_{200}(24;t+1,34;37)
 \qquad (t=29,32)
$$
in the [relative image notation](../66-hidden19/#retaining-three-layers).
The right side maps into $\pi_{200}P[24,34]$. The connecting
map into the latter identifies the obstruction of the product
through 23, modulo lifts through 34. For this identification
project the partial lift through 22 and use its given extension
up to $t-1$. The connecting class starts at $t$ and extends
over the whole tail. After multiplying, the product is defined
through $t$ and its connecting class starts at $t+1$. On the
accelerated tower this is naturality of the shifted map for $J$.
For $e$ lift off the initial obstruction layer using its vanishing
on a single layer. The choice of null is immaterial on enlarging
to the interval from 24. These are exactly the comparison-invariant
images in §66, so both calculations pass through page-two comparisons.
The relative symbols at 32 and 34 are nonzero in this interval
precisely when they are nonzero modulo the listed internal images
from 24 or later.

For $t=32$ use the [right calculation](../52-high/#a-boundary-at-32-forces-one-at-34)
and the [left calculation](../74-theory/j34.md#using-the-relative-interval).
The former leaves 6 modulo $1,12$ at 34. The latter already removes
the class on the interval starting at 31. Both calculations use
raw lifts over the tail. For $t=29$ the [right calculation](../52-middle/)
uses only corrections from 28 or later and gives the test $[5]=1$
at 32.

For the left product at 29 one must account for the subtraction
at 30 in the [comparison of the two products](../74-theory/a29.md#retaining-the-correction).
When $A_{30}=1$ both 3 and 16 are incoming symbols at 30.
Change $x_{29}$ by the restriction of a partial lift through 29
with the required connecting symbol at 30. This allows precisely
the normalization $y'-et$ starting at 31 in that proof, with
$y'$ still connecting. The subtracted lift has zero bit 1 at 31
by the [through-36 test](../73-doubles/#coordinates-through-36).
The rest of that proof now applies directly to $y'$. The correction
at 28 and all later removals take place above 23. The remaining
symbol through 34 is 6 modulo $1,12$, as claimed. This use of
$A_{30}$ avoids assuming that a class which vanishes on the
absolute tower already vanishes on the relative interval.

Consequently when $S_{30}=0$, so that $A_{30}=1$, after removing
the indicated product classes the remaining dimension of $K$ is
$$
                 p-A_{29}+q-\max(A_{29},A_{32}).
$$
After also removing the possible terminal source from 23 the
answer becomes $p-A_{29}+q-\max(A_{29},A_{32},\delta)$.
In particular, in the simultaneous case $A_{29}=A_{32}=1$ one
has $Jx_{29}=ex_{32}$ modulo the classes which lift through 34.
These equalities in finite quotients alone do not rule out the
simultaneous case.

## Restricting farther to grade 19

Let $K_s=B_s(31)/B_s(34)$, so $K=K_{23}$. The kernel of
$K\to K_{19}$ is generated by at most three classes.

* A right product $e x$ with $x$ initially $X_{19}[16]$.
* One class with symbol $Z_{22}[2]$, possible only if $z_{23}=0$.
* The terminal class with symbol $Z_{23}[32]$, of rank $\delta$.

In fact the first product belongs to $K$ without a condition on
the additional ranks. If $P$ is the span of that product in $K$,
then
$$
     \dim\ker(K/P\to K_{19})\le 1-z_{23}+\delta .
$$
When $A_{29}=A_{32}=1$ and $S_{30}=0$ the preceding calculation
already gives the whole kernel inside the span of $ex_{29},Jx_{29}$.

To see this, first lift $X_{19}[16]$ through 27 by
[the saturated count](../57-moore/survival.md). Normalize its
connecting symbol at 28 by removing $1,8,16$ using the partial
lifts from 25, 24 and 22 of [§60](../60-targets15/#reading-the-signed-rows)
and [§44](../44-doubling/through28.md). The resulting $x$ has
unchanged symbol at 19. Its right product starts at $Z_{20}[32]$
by the primary $Sq^2$ column, checked in the [driver](sat.py).
Its obstruction on $[28,31]$ is the right product of the connecting
class. The [two-column cancellation](../73-doubles/#the-test-for-every-lift-from-28)
kills this product using auxiliary inputs at 27, 28 and 29. In
particular a lift through 31 exists after changing the product
from 27 on. This preserves the product through 23.

Represent a class in the kernel by a lift through 31. After
subtracting a class lifting through 34 it starts at 20. At
$Z_{20}$ there are six units, and the third images into $X_{23}$
already have rank two by [§54](../54-grade23/#what-has-to-be-ruled-out).
Of the remaining four directions, three independent ones fail by
25 by [§35](../35-comparisons/#testing-an-entire-space-of-symbols).
Hence the raw space through 31 has dimension at most one, and
the product just constructed exhausts it. Subtract that lift as
necessary. At 21 the page-five group is zero and at 22 all but
the single unit 2 can be removed using connecting representatives,
by [§60](../60-incoming32/#remaining-possibilities-at-grades-21-through-23).
If $z_{23}=1$ this unit fails at 30 by [§70](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30).
Finally the kernel at 23 alone was counted above. Each removal
preserves the restriction class modulo lifts through 34, apart
from the explicitly listed generators.

### Independent restrictions in degree 200

Let $\rho$ be the rank of the ninth differential from $X_{19}$
into $Y_{28}$. In degree 200 form
$$
 C=\frac{\operatorname{im}(\pi_{200}P_{\le28}\to\pi_{200}P_{\le18})}
          {\operatorname{im}(\pi_{200}P_{\le33}\to\pi_{200}P_{\le18})}.
$$
Choose the partial classes $x_{29},x_{32}$ above whenever
$A_{29},A_{32}$ respectively are nonzero. Their restrictions
generate a subgroup of $C$ requiring at least
$$
           A_{29}+\max(0,A_{32}-\delta)-2+\rho+z_{23}
$$
generators. In particular, if $\rho=z_{23}=1$, any extra arrival
at $Y_{29}$ needs a source at 18 or earlier. Under the same
two conditions and $\delta=0$ this also holds for $Y_{32}$.
Both extra arrivals then require independent restrictions.

Indeed $ex_{29}$, when present, is nonzero in $K/K'$ and
$ex_{32}$, when present, spans $K'$. After projection to $K_{22}$
these products have joint rank $A_{29}+\max(0,A_{32}-\delta)$.
A relation among the restrictions in $C$ permits subtracting a
class through 33 so that the combination starts at 19. This
subtraction leaves the products unchanged in $K_{22}$ since the
product of the subtracted class lifts through 34.

The modified combination lifts through 28. If $\rho=1$ it has
zero bit 16 at 19 by the [two tests at 28](../60-targets15/#why-grade-18-lifts-one-step-farther).
Indeed every direction with that bit zero misses both tests,
and the only remaining obstruction is detected by those tests.
The sole primary right column from $X_{19}$ to $Z_{20}$ is on
bit 16. Thus the product starts at 21 when $\rho=1$, and at
least at 20 otherwise. By the preceding calculation all such
products in $K_{22}$ have joint rank at most
$(1-\rho)+(1-z_{23})$. This proves the bound by taking the
quotient by their span. Passage to binary relations is valid
since $2e=0$ at these cutoffs.

## A prescribed Moore extension from grade 23

Let $P_n=S^n\cup_2 e^{n+1}$ and take any raw lift $x$ of
$X_{26}[2]$ over the tail, initially supported on $[26,\infty)$.
Consider maps
$$
                     P_{200}\longrightarrow P[23,t]
$$
with prescribed bottom $x$. Such a map specifies a null of $2x$
on this interval. On $[23,25]$ the bottom is fixed at zero, so
the top there is a class of $\pi_{201}P[23,25]$.

**Extension lemma.** Suppose the map exists through $t=30$
with top symbol 40 at 23. Then there is a map through $t=34$
with the same bottom and the **same top through 25**.
In particular this applies to the top prescription $40,0,8$
of the [signed calculation](factor.md), in its own coordinates.
The extension through 34 may change the top from 26 onward.

### A low double with one unspecified coordinate

Let $z$ be any relative lift of $Z_{19}[2]$ through 25.
Such lifts exist by the [seventh differential](../44-doubling/#identifying-the-page).
In the ordinary group through 23 we have
$$
              2z|_{\le23}=Z_{23}[32+\lambda\,8],
              \qquad \lambda\in\mathbb F_2.                  \tag{1}
$$
We retain the two possible values to allow every choice of lift.

Work in the signed diagram of [§42](../42-two-obstructions/).
Read the two bits 2 and 16 of the ordinary obstruction at $X_{23}$
and the two bits 1 and 4 at $X_{25}$. The
[four rows of §44](../44-doubling/#a-common-set-of-corrections)
apply to a lift through 25 without using the fifth test at 26.
Writing $u_i$ for the correction at $Z_{20}[i]$, the first row
forces $u_1=u_4$. The second now gives $u_8=u_{16}$, and the sum
of the last two gives $u_8=0$.

Double the same lift through 23 using $P_{201}$ with auxiliary
inputs $W_{19}[16]$ and $W_{20}[1]$. The [joint check](sat.hpp)
keeps the four ordinary tests and all Moore obstructions through
23. The contributing inputs are incomparable, and so are the
reached outputs. The intervals across are direct or empty.
No auxiliary input is above another input. Thus the ordinary
constraints apply with the same $u_i$ on the Moore top. Explicitly,
restrict to the upward closure of all allowed inputs. The fixed
bottom can be taken there since the complementary factors of
stem 201 have prescribed value zero at 19 and none occur later.
Projecting to the predecessors of the listed tests now gives
the common coordinates, as in [the test with prescribed bottom](../73-doubles/#the-test-for-every-lift-from-28).
Use $Sq^1$ on the bottom and scalars on the top.
The input $Z_{19}[2]$ together with the two auxiliary units
has zero column sum through 22 and sum 32 modulo 8 at 23.
The columns on $u_1,u_4$ agree away from the last bit 8.
The only other possible contributions away from this bit come
from $u_8,u_{16}$, both forced zero. Therefore the Moore top
extends through 22 with terminal obstruction as in (1).

### A lift on the relative interval

Normalize the connecting symbol of $z$ at 26 to the literal
unit 2 by the three third images from $Z_{23}$. This changes
$z|_{\le23}$ at most by a terminal element, preserving (1).
Write $x_0$ for the resulting connecting class on $[26,34]$.
Then
$$
           2x_0=\partial Z_{23}[32+\lambda\,8]
                        \quad\text{on }[24,34],              \tag{2}
$$
where $\partial$ connects from the single layer 23.
Indeed restriction and connecting commute, and the absolute
connecting map from the tower through 23 agrees with this one
on the terminal subgroup.

Every raw lift $x$ as in the lemma has the same double on
$[24,34]$. The difference from $x_0$ starts at 27 and extends
over the tail. All its possible symbols at 27, 28 and 29 can
be removed by connecting classes from 24 or later, by the
[exhaustion above](#the-relative-count). These changes vanish on
$[24,34]$. At 30 the symbols $16,32,64$ are removable the same
way. The symbol 4 is supplied by the connecting class from 23
of §44, whose double vanishes in $[24,34]$ since this connecting
map has elementary domain. For a remaining symbol 0 or 3 the
[exponent argument](#the-exponent) gives zero double after a
correction from 29, again invisible in $[24,34]$.

Thus (2) holds with $x$ in place of $x_0$. It gives a Moore
extension through 34 with top symbol $32+\lambda\,8$ at 23.
Indeed a null of $2x$ on $[23,34]$ with prescribed loop on 23
exists exactly when the connecting class of that loop equals
$2x$ on $[24,34]$. This is the [relative null argument](../74-rank/shared.md#a-common-representative-of-the-last-double).
The loop has order dividing two, so either convention for the
connecting map gives the same criterion.

### Keeping the top through 25

Compare the resulting null through 30 with the prescribed one
of the lemma, holding the bottom fixed. Their difference is an
element $d\in\pi_{201}P[23,30]$ with symbol 0 or 8 at 23.
The restriction of $d$ through 25 lifts through 34.

* If the symbol is 8, its lift through 30 makes it an incoming
  boundary by [§60](../60-incoming32/#remaining-possibilities-at-grades-21-through-23).
  Remove its connecting representative, which lifts over the tail.
* At 24, $E_7(Z_{24})=0$ by [the same calculation](../60-incoming32/#the-last-direction-at-grade-24).
  Every symbol lifting through 30 is consequently a boundary
  and can be removed in the same way.
* At 25 the possible symbols are in $\langle5,32\rangle$.
  The [lift of the entire remaining space](../65-incoming34/#nulling-the-product-through-grade-34)
  extends through 34.

Adding the three lifts gives the required lift of the restriction
of $d$. Modify the null through 34 by this element. Its restriction
through 25 is now the prescribed null, proving the lemma. Moreover
(1) can be represented by the literal symbol 40 in the situation
of the lemma, since any difference of 8 is a connecting symbol.

## Quotienting by all doubles at the low cutoff

Write $A_s=\pi_{201}P_{\le s}$. For $s=22,23$ and
$26\le t\le34$ restriction induces an isomorphism
$$
 \boxed{\quad
 \frac{B_s(t)+2A_s+B_s(34)}{2A_s+B_s(34)}
      \ \xrightarrow{\ \cong\ }\
 \frac{B_{s-1}(t)}{B_{s-1}(34)} .
 \quad}                                                     \tag{3}
$$
In particular the two late incoming ranks give $p+q-\delta$
independent classes at 23 modulo **all** doubles and lifts through
34. This is also a rank on the Moore source by the cofiber
sequence for the pinch $P_{200}\to S^{201}$.

First, $2B_{22}(23)\subseteq B_{22}(34)$. To see it, choose a lift
through 23 and make it lift through 26 without altering its double
through 22. At 24 all possible incoming symbols are supplied by
$Z_{22}[1]$, $Z_{21}[1]$ and $Z_{20}[2]$ by the
[earlier images and fourth image](../25-prime2-filtration24/).
At 25 use the [two fifth images](../35-comparisons/), with
representatives starting at 20 in $\langle2,5,24\rangle$.
At 26 use the three third images from 23 and the lift of
$Z_{19}[2]$ through 25. For the latter use (1).
For the sources at 20 and later the needed doubling columns are
in the [same signed check](sat.hpp).

More explicitly, on a lift from grade 20 the top through 22
with no auxiliary inputs reads
$$
       Z_{21}\colon 2u_{16},\qquad
       Z_{22}\colon 24(u_1+u_4).
$$
These are masks. There is no contribution from 21.
For $u_{16}=1$ the auxiliary $W_{17}[1]$ clears $Z_{21}[2]$
and contributes only a multiple of 10 at 22, removable by
$W_{20}[1]$. This uses the common projection of the contributing
inputs to the reached outputs as in (1), extending the bottom
by zero below 20. All the stated corrections therefore preserve
the double through 22. The resulting lift through 26 and
[the exponent calculation](#the-exponent) prove the inclusion.

Also $2A_{22}$ restricts into $B_{21}(34)$. Indeed, to reach
$B_{22}(23)$ it suffices to clear the two incoming symbols at
$X_{23}$ using $Z_{20}[1]$ and $Z_{20}[8]$ by [§54](../54-grade23/).
Both have zero double through 21 by the same calculation.

Thus $2A_s$ always projects into $B_{s-1}(34)$ for the two
values of $s$. The induced map in (3) is onto by definition.
For injectivity subtract a lift through 34 to arrange a
representative starting at $s$. At 23 it is represented by
a combination of 8 and 32 after the [removal of bit 2](../60-incoming32/#remaining-possibilities-at-grades-21-through-23),
since it lifts through 26. Both are doubles. Indeed the same
direct check gives $2Z_{20}[2]=Z_{23}[8]$ through 23 on a lift
through that stage, and (1) gives 32 modulo 8. At 22 the only
possible symbol left is 2 by the same removal argument.
It too is a double. Use $Z_{20}[1]$ with top corrections
$W_{19}[16]$ and $W_{20}[1]$, giving $24+16+10=2$ by mask
addition. This proves (3).

For $t=31$ let $\kappa$ count the one possible dimension lost
on restricting from $K_{22}$ to $K_{21}$. Then
$\kappa\le1-z_{23}$ by [the earlier test](#restricting-farther-to-grade-19).
The rank measured by the pinch at 22 is $p+q-\delta-\kappa$.
The remaining kernel on projecting to $K_{19}$ is spanned
by the single right product from $X_{19}[16]$.

## Reproduction

Run the signed test with assertions enabled.

    python3 -B math/75-h/sat.py

The [driver](sat.py) uses the original ordinary data, widths and
signed hypotheses of [§42](../42-two-obstructions/replay.py).
It repeats the [ordinary test of §44](../44-doubling/late.hpp)
in the very same computation. The extension lemma uses no
compatibility of higher coordinates between this calculation and
the separate [test through 30](factor.md).

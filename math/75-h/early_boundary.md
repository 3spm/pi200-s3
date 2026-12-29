# The terminal left product and the early fibre boundary

Use the [finite sequence](../74-theory/finite.md), the
[finite cuts](../74-theory/cuts.md) and the hypotheses of the
[stable test](v.md). Write $A,B,C$ for the two three-sphere
towers and the five-sphere tower, with $J:A\to B$ of shift one
and $H:B\to C$ of shift minus one. Use the accelerated stages for
the exact sequences. Write $I_s$ for the image from stage $s+1$
through $s$ and $F^i$ for the kernel of restriction through $i-1$.
As usual $K=F^{35} I_{35}(200)$ is elementary of rank four and
$v=X_{35}[21]$. In degree 199 let
$$
 D_t=\operatorname{im}\big(\ker J_t\longrightarrow A_{\le21}\big),
 \qquad
 D_{33}^\circ=\operatorname{im}
 \big(\ker J_{33}\cap\operatorname{im}(A_{\le35}\to A_{\le33})
                 \longrightarrow A_{\le21}\big).
$$
Here $\ker J_t=\operatorname{im}\phi_t$ by the finite sequence.
Put $p=i_{32}$ and $q=i_{34}$ as in the [common low stage](sat.md),
where $\delta$ is the contribution to $q$ from grade 23.

## The relevant quotient

There is a natural isomorphism
$$
 \boxed{\frac{D_{33}^\circ}{D_{34}}\cong
 \frac{K\cap JI_{34}(199)}{K\cap J(F^{22}I_{34}(199))}.}       \tag{1}
$$
This quotient has dimension at most one. It is nonzero precisely
when $v$ is in the numerator but outside the denominator.

In fact $\ker J_{34}$ lifts through 35. Its obstruction on the
next layer maps to zero under $J$, which is injective on accelerated
layers. This gives $D_{34}\subseteq D_{33}^\circ$. For a preimage
$y\in I_{34}(199)$ of an element of $K$, the restriction of $y$
through 33 lies in $\ker J_{33}$. Its restriction through 21 is
therefore in $D_{33}^\circ$, and all of that subgroup is obtained
this way. Changing the preimage changes the restriction by an
element of $D_{34}$. Conversely any such change can be made,
by the one-step lift just proved. The restriction lies in $D_{34}$
exactly when the preimage can be taken in $F^{22}$. This proves (1).

The [terminal left columns](../74-theory/finite.md#rank-consequences-for-degree-200)
put $X_{35}[4],X_{35}[32]$ in the denominator. On the basis
$1,4,16,32$ of $K$ the stable images under $\sigma H$ at $S(195,34)$
are $1,0,2,0$, respectively, by the [primary check](early_boundary.py).
The two second columns out of $S(195,34)$ are both 8 by
[the stable test](v.md). A terminal class that vanishes absolutely
has a connecting representative, hence has zero second column.
Since $HJ=0$, the numerator is contained in
$\langle X_{35}[4],X_{35}[32],v\rangle$. This proves the dimension
and generator assertions.

The full quotient $D_{33}/D_{34}$ is elementary as well. In fact
every element of $\ker J_{33}$ lifts through 34 by injectivity on
accelerated layers. Twice that lift belongs to $\ker J_{34}$ since
$2J=0$. For the difference between the two quotients, the
obstruction to extending the lift through 35 is defined modulo
the second images from $Y_{33}$. The [one-step obstruction
rule](../74-theory/power.md#an-incoming-space-in-degree-198)
computes precisely the class in this quotient, including its
vanishing criterion for the existence of a lift through 35.
Its values on $\ker J_{33}$ are raw final cycles at $T_{35}$
modulo $\langle1,4\rangle$. By the [raw bound](eta36.md) these cycles
are contained in $\langle1,4,32\rangle$, giving
$\dim D_{33}/D_{33}^\circ\le 1$, hence
$\dim D_{33}/D_{34}\le 2$. This bound uses the rank on the
domain of the restriction to 21, so it requires no independence
of the obstruction from the choice of representative there.

In particular, if $v$ is a double through 35, its preimage exists by
[finite exactness](../74-theory/finite.md#what-passes-through-the-ordinary-comparisons).
The element in the left side of (1) can be computed from any
degree-201 class $c$ on $C$ through 33 with obstruction $Hv$ at
34. It is $(\phi c)|_{21}$ modulo $D_{34}$. Indeed use a
representative of $v$ on the terminal layer and a null of its
absolute Hopf image through 34. The pair gives $y$ in the fibre
with $Jy=v$. Restricting the null through 33 gives one such $c$,
with fibre boundary $y|_{33}$ up to sign. This is the
[relative connecting square](hopf.md#two-relative-observations).
All other choices differ by a class lifting through 34. A first
boundary in the obstruction can be absorbed by changing the
last layer of $c$.

There is also a formula using actual homotopy. Let $g_{32}$ denote
the actual component of $2a_4+v$ through 35, so
$$
         g_{32}=2a_4+v+\epsilon 2a_3,\qquad \epsilon\in\{0,1\}.
$$
This is the component in the image of $G/T$ in the
[cut calculation](../74-theory/cuts.md#the-rank-formulas).
If $v$ is a double through 35, $g_{32}$ is an actual double in
that image by the same calculation. For any actual $x$ with
$2x|_{35}=g_{32}$ the class of $v$ in (1) is
$$
                         (Rx)|_{21}\pmod{D_{34}}.              \tag{2}
$$
Indeed $JRx=2x$ on actual groups. The
[involution lift](../74-theory/square.md#a-lift-of-a-double-by-an-involution)
gives preimages under $J$ of $2a_4,2a_3$ starting at 29 and
33, respectively. Adjusting $Rx$ by these terms gives a preimage
of $v$ with the same restriction through 21. No equality $JR=2$
on arbitrary finite groups is used.

## Removing the incoming rank at 30

We claim
$$
          v\in J(F^{22} I_{34}(199))\quad\Longrightarrow\quad
                            p+q>\delta .                       \tag{3}
$$
Choose a preimage $y$ and lift it through 35. By
[prefix saturation](../74-rank/prefix.md#vanishing) all its
symbols through 27 can be removed. Thus take its representative
on $A[28,35]$ and form $a=Jy$ on $B[29,36]$. This agrees with
$v$ absolutely through 35. There is consequently a degree-201
class $z$ on $B$ through 28 with
$$
                  \partial z=a-v\quad\text{on } B[29,35].    \tag{4}
$$
We first show that $z|_{22}\in B_{22}(31)$ in the notation of
[the common low stage](sat.md). This means exactly that $a$
vanishes in $B[23,31]$.

* Work first with the image $Q(28;29,35;36)$ of
  [the relative comparison](../66-hidden19/#retaining-three-layers).
  Use an ordinary representative on $[29,36]$. Its symbol at
  29 lies in $\langle8,16\rangle$ by the
  [seventh differential](../60-stable29/) and the
  [page-four calculation](../52-middle/). Remove those symbols
  by the connecting classes from 26 and 27
  [used at 29](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30).
  They vanish in $B[24,35]$.
* The remaining symbol at 30 is a combination of $3,4,16,32,64$
  by the [third tests](../52-middle/#the-next-possible-start).
  Its primary $R$ image is zero in $A[24,30]$. Indeed $R=qH$
  after the classifying-space comparison and $HJ=0$ on the
  accelerated intervals. Apply this to $Q(24;29,30;36)$ and
  pass through the relative comparisons. The removals just made
  do not change this image. On the terminal symbol the image is
  $3$ modulo 16 for the input 3 and a multiple of 16 on all
  other inputs by [the primary tests](../56-reserve/).
  Bit 1 of $Y_{30}$ cannot occur in a boundary on $[24,30]$
  by [the common projection at 26 and 30](../70-grade21/#the-common-projection-at-26-and-30).
  Thus the coefficient of 3 is zero.
* Remove $4,16,32,64$ by the
  [four incoming classes](../44-doubling/through28.md#a-fourth-incoming-direction-at-30)
  starting at 23 or later. At 31 the remaining symbol is 0 or 6
  since the lift exists through 34. Remove 6 by the connecting
  class from $Z_{29}[1]$, as in [the same third tests](../52-middle/#the-next-possible-start).

All removals are invisible on $B[23,31]$, which is enough to
prove the assertion. The last comparison only uses the image
of $[29,36]$ in $[23,31]$. In particular no vanishing in an
ordinary relative group is inferred solely from vanishing in
an absolute group.

Now if $p+q=\delta$, then $B_{22}(31)=B_{22}(34)$.
Choose $z_0$ through 34 matching $z$ through 22. It may be taken
through 35 after changing the lift at 33. Indeed the absolute
incoming space at $X_{35}$ has dimension three, exhausted by
the second images $2,8,64$ from 33. This adjustment can also be
made directly by the positive-gap comparison of the restriction
images $B_{22}(34)=B_{22}(35)$.

Applying $\sigma H$ to (4) and restricting the obstruction problem
to the prefix through 25 gives
$$
     \partial\big((\sigma H z)|_{25}\big)=\sigma Hv
                         \quad\text{on }L[26,34],             \tag{5}
$$
where $L$ is the stable tower. Here $Ha=0$ on the indicated
relative interval, and the terminal class is independent of sign.
The right hand side is nonzero by [page-nine survival](v.md)
and zero through 33. On the other hand $z-z_0$ through 28 has
a representative on $B[23,28]$ and $\sigma H z_0$ extends through
34. Thus $(\sigma Hz)|_{25}$ lies in $D+E$ in the
[terminal obstruction argument](c24.md#the-terminal-obstruction).
Every such element lifting through 33 lifts through 34. This
contradicts (5) and proves (3).

## A criterion using only the incoming rank at 32

With the [late lifts](eta36.md), (3) strengthens to
$$
   \boxed{v\in J(F^{22}I_{34}(199))\quad\Longleftrightarrow\quad
                              p=1.}                             \tag{6}
$$
First suppose that the stable Hopf image of $u$ through 34 is
zero on $L[26,34]$. If $p=0$ then $B_{22}(31)=B_{22}(33)$, so we can match
$z$ by $z_0$ through 33. Its obstruction over $[34,35]$ extends
over the entire tail. At $X_{34}$ its symbol lies in
$\langle1,12,6\rangle$ by [the incoming bound](../65-incoming34/).
Remove the first two directions by second images from 32.
If needed subtract $u$ through 37. The remaining difference
starts at 35 and lifts through 37. Its symbol at 35 lies in the
kernel of the second column, spanned by $2,8,64,32$ by
[the cut calculation](../74-theory/cuts.md#two-kinds-of-temporary-doubles).
These all have zero stable Hopf column. For this calculation take
the image of $[34,37]$ in $[27,35]$, changing the lift by
connecting classes from 32, and then use $\sigma H$ to $[26,34]$.
Thus $\partial((\sigma H z_0)|_{25})=0$ on $L[26,34]$. The
same contradiction with (5) proves the forward implication.

For the stable vanishing take the [lift](eta36.md) of $Y_{32}[6]$
through 36. Its right product $e$ through 35 admits a lift over
37 by the one-step rule. The [right product calculation](../52-high/#a-boundary-at-32-forces-one-at-34)
gives $X_{34}[6]$ on lifting off layer 33. Its difference from
$u$ again starts at 35 and lifts through 37, hence has zero stable
Hopf column. But $\sigma H$ of this right product equals
$\eta\,\sigma H$ of the original lift by naturality.
It is zero by the [stable vanishing](period.md#removing-all-later-bottom-changes)
from $L[31,34]$ to $L[28,34]$, hence also to $L[26,34]$.
Use the image of $[31,34]$ in $[30,33]$ to evaluate the shifted
stable product. This uses neither a preferred representative
through 34 nor a comparison of unshifted raw groups.

For the converse take the [lift](eta36.md) of $Y_{29}[4]$ through
35 with bit 1 set at 31 in the coordinates of [§73](../73-doubles/),
whose left product lifts through 37. The
[left product calculation](../74-theory/a29.md#retaining-the-correction)
gives $Jy=u$ absolutely through 34. To justify this use of the
calculation, the lift of $y$ through 35 already covers the three
relative image groups there. The through-36 test on $y$ is used
to obtain bit 1 at 31, supplied here by the choice of lift.
The removal at 33 uses only the lift of $Jy$ through 36, since
the third columns detect the two remaining losses. The coherent
Moore argument uses $y$ only through 33. Finally the lift of $Jy$
through 37 makes its difference from $u$ through 35 a multiple
of $2a_3$ by the [cut calculation](../74-theory/cuts.md).
Consequently $u\in J(F^{29}I_{34}(199))$.

If $p=1$ there is no surviving grade 32 or 33 and $g_{32}$ is
supported on grade 34 through 35. That actual image has dimension
at most one and is spanned by $u$ modulo $2a_3$. The two temporary
doubles have left preimages from 29 or later, proving the converse.
In particular $F^{22}$ in (6) can equally be replaced by $F^{29}$.
Combining (1) and (6) with finite exactness gives
$$
  \boxed{D_{33}^\circ\ne D_{34}\quad\Longleftrightarrow\quad
       p=0\ \text{and}\ Hv=0\ \text{absolutely through 34}.}
$$

## Consequences for doubles

If $v$ is a double through 35 and $p=0$, (1) and (6)
show that $D_{33}^\circ/D_{34}$ has dimension one and that (2)
is its generator for every actual half of $g_{32}$. In particular
every such half starts at most at 19 by
[the prefix vanishing](../74-rank/prefix.md#vanishing).
A half starting at 22 or later even on the relative interval would
supply a preimage in $F^{22}I_{34}$ by the
[filtered involution lift](../74-theory/square.md#a-lift-of-a-double-by-an-involution).

An upper bound $D_{33}^\circ=D_{34}$ would consequently exclude
every row whose last two letters are $CC$ or $CI$. These rows
require $p=0$ and $v$ a double by the [pinch ranks](../74-theory/cuts.md).
The [rank replay](early_boundary.py) gives 36 pairs under this
condition, including 22 on the zero branch. It also checks the
intermediate count of 37 pairs obtained by excluding $CC$ alone.
No such upper bound on $D_{33}^\circ$ is assumed.

Run the following from the repository root.

    python3 -B math/75-h/early_boundary.py

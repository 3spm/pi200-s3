# A reduction of the right product through layer 23

Use the ordinary finite towers, positive-gap comparisons, standing
hypotheses of [the two tests](xi.md) and inclusive endpoints.
Let $B[a,b]$ denote the ordinary three-sphere interval. As in
[the finite quotient calculation](sat.md), let $B_s(t)$ be the
image through layer $s$ of absolute degree-201 classes through $t$.

Suppose a degree-201 class $y$ through 33 satisfies both conditions.

* Its restriction through 19 is the absolute image of zero or
  of the terminal symbol $Z_{19}[6]$.
* Its $R$ image through 23 is zero absolutely.

Then in $B_{23}(33)/B_{23}(34)$ one has
$$
             [y]=t[ex_{16}],qquad t\in\mathbb F_2,
$$
where $x_{16}$ is any degree-200 lift through 29 starting on
$X_{19}[16]$, and $e$ denotes right composition with $\eta$.
In particular, if $y$ agrees through 23 with $ex$ for $x$ through
29, then $\xi(x)=t\xi(x_{16})$. For the marked fibre application
a nonzero test therefore requires $\xi(x_{16})=1$.
The hypotheses only concern the indicated restrictions of $y$.

## Removing 6 and 32

By [the product on 6](z19six.md) there is an absolute class $w$
of degree 201 through 29 with $2w$ through 19 equal to the absolute
image of $Z_{19}[6]$. Its restriction to 23 has double in
$B_{23}(34)$ by [the exponent argument](sat.md#the-exponent).
Subtract a lift of this double through 34 as needed. This leaves the
$R$ image through 23 unchanged since $2R=0$ on the comparison
image [through 23](../74-rank/correction.md). In particular only
the double through 23 matters here. The chosen lift through 34
need not itself be twice another lift. By exactness the remainder
through 33 can be taken on $B[20,33]$.

The only possible initial symbol is $Z_{20}[32]$ by
[the tests from 20](sat.md#restricting-farther-to-grade-19).
The same calculation gives this symbol for $ex_{16}$, and
[the two tests](xi.md#which-starts-can-contribute) give
$ex_{16}|_{23}\in B_{23}(33)$. Choose such an extension.
Its $R$ image through 23 is $2x_{16}|_{23}=0$ by
[shifted doubling](../74-theory/matching.md#products-on-the-image-groups)
and [finite doubles through 27](../74-rank/joint.md#finite-doubles-through-27).
Indeed the double starts at 20 or later, so has no coordinate
at 18, and [the double at 21 vanishes](erjoint.md).
Subtract this extension with the indicated coefficient $t$.

## The remaining symbol at 22

The result is zero through 20 absolutely and has zero $R$ image
through 23. Choose it on $B[21,33]$. As in
[the reduction from 21](sat.md#restricting-farther-to-grade-19)
the only possible initial unit 2 is connecting from 17.
At 22 clear $10,4,16$ by connecting classes. These changes
preserve the absolute class. A remaining unit 2 at 22 is impossible
by [the low symbol calculation](r23half.md#the-low-symbol).
In fact its $R$ image through 23 has symbol $X_{23}[12]$ modulo
the two incoming units $2,16$. This argument uses only the
given extension through 33. If the coefficient $\alpha$ in that
calculation is one, the symbol has already failed through 30.

Thus the absolute remainder starts at 23. Its class belongs
to $B_{23}(34)$ by [the terminal calculation](chi_zero.md) and
[the relative count](sat.md#the-relative-count). This proves
the formula. The last assertion follows by taking the connecting
class of the product through 23 on $B[24,34]$ as in
[the intrinsic second test](xi.md). There the terminal symbol
$X_{34}[6]$ is nonzero.

## Two tests when the half starts at 14

Take a degree-200 class $x$ on $B[14,29]$ with $2x=0$ absolutely
through 23. By [the right product obstruction](xi.md) its right
product through 23 extends absolutely through 33. Write $y$ for
such an extension. Then $Ry$ through 23 is zero. We show that
$y$ through 18 can be represented by $b Z_{18}[12]$, and if
$b=0$ then $y$ through 19 has precisely the form required above.
In particular $b=0$ if $i_{18}=0$.

Work in the ordinary [common placement](compat.md) and write $M$
for the direct scalar or $Sq^2$ entry as appropriate. The
[checker](er18.hpp) uses X units from 14 onward. As in
[the test on 38](erinput.md), the scalar rows on
$Y_{16}[256],Y_{17}[2],Y_{18}[64]$ read, respectively,
$u,u+v,w$ with $u,v,w$ the coefficients on
$X_{14}[64],X_{14}[2],X_{15}[128]$. They are all minimal
and these three coefficients vanish. Drop these inputs.

Use the cone of $\eta$ on the prescribed bottom. The only possible
upper obstruction before grade 18 is $Z_{17}[4]$. Clear it by
$W_{14}[2]$. At 18 units 1 and 2 are absent, the entries on 4 and
8 agree, and the entry on 128 is the coefficient $d$ at $X_{17}[16]$.
Use $W_{13}[1]+r W_{14}[2]$ to clear 32, where
$r=M(W_{13}[1],Z_{17}[4])$. Then $W_{15}[1]$ clears 16
and $W_{16}[2]$ clears 64. These changes to the auxiliary on the
cone are connecting corrections after adjoining grade 13. They
preserve the restrictions just stated, including equality of 4 and 8.
They need not preserve the individual bit 4.

Put $A=Y_{17}[8]$, $C=Y_{20}[4]$, $H=Y_{19}[8]$, $J=Y_{21}[4]$,
$K=Y_{20}[1]$, $P=Z_{19}[8]$, $Q=Z_{19}[16]$. On all remaining
bottom inputs the simultaneous tests give
$$
 C+sA=d,\qquad H+J+P+r' A=d,\qquad K=Q,
$$
where $s=M(X_{15}[64],C)$ and $r'=M(X_{15}[64],H+J)$.
The bottom readings vanish. Hence $d=P=Q=0$. In these equations
$P,Q$ are the right-product readings with the four indicated choices
of auxiliary, all of which miss both cells. In detail, keep the five
bottom tests and the top tests through 17, on units $1,2,4,8,128$
at 18 and $8,16$ at 19. The contributing inputs and reached outputs
are separate antichains with only direct or empty intervals across.
The [common projection](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
therefore reads the given bottom even as the other units at 18
are corrected. The corrections use ordinary connecting classes on
the upper parameter and can be applied after reading the bit to
be cleared. All earlier upper obstructions are now zero when $b=0$.

With $b=0$ use this null on the actual extension $y$. The symbol
at 19 lifts through 33, so it lies in $\langle 6,8,16\rangle$ by
[the raw symbol calculation](z19lift.md). In the changed basis
of the checker the units 2 and 16 stand for 6 and 20 respectively.
The two zero tests therefore leave just the original mask 6.
Finally $R Z_{18}[12]=X_{18}[8]$ by
[the primary columns](h30sigma.md). Thus $Ry=0$ through 18
forces $b=0$ when $i_{18}=0$.

The same conclusion holds when $x$ starts at 13 with mask in
$\langle4,16\rangle$. In this case replace $C+sA$ by
$Y_{21}[16]+Y_{22}[16]$. This sum reads exactly $d$ on the
enlarged list. The two other identities and the upper tests
through 18 are unchanged, as checked on the same antichains.
In particular if $i_{18}=0$ and the double through 23 is zero,
only $\xi(x_{16})$ can contribute for all these starts.

## Two individual tests for all starts from 16

For any $x$ starting at 16 through 29 one has
$$
             \xi(x)\in\langle \xi(x_2),\xi(x_{16})\rangle,
$$
where $x_2$ is any fixed lift through 29 of $X_{17}[2]$.
No assumption on $i_{18}$ is needed. The lift exists by
[the initial symbols at 17](a28x16.md#result-of-the-reduction),
[the exclusion at 28](../../A_28.md) and
[the exclusion at 29](a29.md). The removals at those two
targets use only units after 17. The double of such a lift is
zero through 23 by [the vanishing through 21](a28x17.md)
and the finite double calculation above.

Indeed in the [same diagram](er18.hpp) the ordinary tests at
$Y_{19}[8],Y_{20}[4]$ force the two units $X_{16}[1],X_{17}[16]$
to be absent. With those omitted, the right product through 18
has just the following possible readings. At $Z_{18}[32]$ it
is the sum of the coordinates on $X_{17}[2,8,32]$, and at
$Z_{18}[64]$ it is the coordinate on $X_{17}[64]$. Thus subtracting
$x_2$ if needed clears the first reading, since the product on
its prescribed symbol is exactly $Z_{18}[32]$. These are additive
readings on the cone projection with zero auxiliary, including
all possible changes from 18. The second can be cleared by the
connecting class of $W_{16}[2]$ with no change to the first.
The two tests at 19 of the previous section still apply and
this last connecting change misses both. The right product of
the residual class thus starts at 19 on zero or 6. Its double
condition through 23 holds automatically for starts from 16
by [the involution calculation](h30invol.md).
Apply the reduction above to the residual class.

## One more input for starts at 15 with bit 1 zero

For $x$ through 29 starting at 15 with bit 1 zero, take a fixed
lift $x'$ through 29 of $X_{15}[2]$. Then
$$
      \xi(x)\in\langle \xi(x'),\xi(x_2),\xi(x_{16})\rangle .
$$
Indeed the [third kernel at 15](../58-grade15/) lifts through
27 and the same two exclusions supply $x'$ through 29. These
classes are involutions through 29 by [the finite test](h30invol.md).
Subtract $x'$ if necessary to clear bit 2 at 15.

In the ordinary diagram the remaining starting units are
$4,8,16,32,256$. Put $a=M(W_{14}[2],Z_{18}[4])$.
The test $Y_{19}[8]$ forces the coefficient $v$ on $X_{16}[1]$
to equal $1+a$ times the sum of the coefficients at $X_{15}[4,8]$.
As before $Y_{20}[4]$ excludes $X_{17}[16]$.
Use $vW_{14}[2]$ on the cone to clear $Z_{17}[4]$. Both upper
readings on units 4 and 8 at 18 are $av=0$. These identities
are [checked](er18.hpp) on direct intervals. Clear units 16 and 64
using $W_{15}[1],W_{16}[2]$. The remaining unit 32 can be cleared
by subtracting $x_2$ on the bottom if necessary. This uses just the
initial right product of $x_2$ and requires no formula for unit 32
on the given lift. The two zero tests at 19 still apply since the
changes to the auxiliary miss the tested units and the new bottom
satisfies all the same ordinary tests. Hence the first reduction
applies to this new bottom.

## Replay

Run `python3 -B math/75-h/er18.py` from the repository root.
The driver uses the ordinary placement of [the Moore tests](compat.md).

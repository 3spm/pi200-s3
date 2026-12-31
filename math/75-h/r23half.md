# No half from filtration 23

Use the hypotheses of [the comparison at 22](vleft.md),
[the finite power identity](../74-rank/correction.md) and
[the sixth differential on the five-sphere](hu27.md). Write $B$ and
$C$ for the three- and five-sphere towers, with both ends of an interval
included. Use the original three-sphere coordinates $Y,X,Z$ in degrees
199, 200 and 201. Write $G$ for the actual two-local three-sphere group
in degree 200. Then
$$
                         \boxed{2F^{23}G=0.}
$$
This strengthens [the candidate list](../73-doubles/#candidate-list).
Neither extra incoming rank at 32 or 34 is assumed to vanish.

We work with [positive gaps](../66-hidden19/#retaining-three-layers).
Write $q$ for the map out of the five-sphere in $R=qH$, transporting
the target of $R$ by the zero-shift comparison of
[the power calculation](../74-theory/power.md). Thus $q$ has shift
one and $H$ has shift minus one. We use
[the relative identities](../74-rank/correction.md)
$2q=0$ and $2R=0$ on the accelerated towers, and $HJ=0$ by
[finite EHP](../74-theory/finite.md). The letter $q$ in this proof
does not denote a rank.

## The low symbol

The only direction needed modulo $F^{24}$ is $X_{23}[12]$ by
[§70](../70-grade21/#the-common-projection-at-26-and-30).
It is called unit 4 after the change of basis there. If it lifts
over the tail, $\alpha=z_{23}=0$. Assume this from now on.
Take a degree-201 class $z$ starting at $Z_{22}[2]$ through 29 by
[the incoming test at 30](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30).
Its obstruction has bit 1 zero at 30. The four earlier images
$4,16,32,64$ from 23 or later clear it. At 31 the only possible
incoming symbol is 6, supplied from 29. At 32 the
[test from 20 onward](from20.md) gives $[5]=0$, so the second
and third images clear that obstruction. At 33 the earlier images
from 29 and 31 suffice. These are the same removals as in
[the relative count](sat.md#the-relative-count). Thus we have $z$
through 33 with the prescribed symbol.

We claim that $Rz$ through 32 starts at 23 absolutely, with
symbol 12 modulo the connecting directions $2,16$. For this use
the **second** input in [the left calculation](vleft.md),
$X_{20}[2]$. It gives $x$ through 24 such that $Jx$ starts at
22 with the same symbol as $z$ after the connecting changes
$10,4,16$. Its obstruction at 26 is $J$ on the obstruction of
$x$ at 25, with bit 4 one. Use those connecting changes on $z$.
They extend over the tail and do not change its absolute image.
As in the interval calculation there, $z-Jx$ on $B[23,25]$ has
bit 4 one on $Z_{23}$. Indeed the sole third column contributing
to that test at 26 is from this bit and the second image misses it.

These operations can be made on accelerated representatives.
Use $z$ through 32 as an image from 33, or through a larger
retained cutoff when available. For the comparison with $x$ it
suffices to retain $x$ through 23 as an image from 24. The
obstruction at 25 then has a well-defined page-two symbol. For
$z-Jx$ use the interval starting at 23 after choosing the low
agreement, exactly as in [the construction](vleft.md).
Apply $R$ before forgetting that interval. It kills $Jx$.
On $Z_{23}$ in increasing unit order its columns are
$$
                              1,0,12,0,8,16.
$$
Thus the bit 4 of $X_{23}$ is one. The class extends through 26,
so the raw symbol belongs to $\langle2,12,16\rangle$ by the
[third test](../54-grade23/#what-has-to-be-ruled-out).
The units 2 and 16 are connecting classes from 20. This proves
the claim.

## When the obstruction at 34 is removable

If $i_{34}=0$, continue $z$ through 34 after changes at 32,
using the second images $1,12$. It can then be continued through
36 after changes at 33 or later. Indeed the incoming spaces at
35 and 36 are exhausted by the second and third images, by
[the late cuts](../74-theory/cuts.md#two-kinds-of-temporary-doubles).
Now $Rz$ through 35 is an involution and lifts through 36,
by applying $R$ to the one-step image at 35. Through 34 this is
the projection of an actual class. This class is an involution
since the kernel of projection from $G$ is a split involution.
Its low symbol is the one just computed. Every other actual
class with the same low symbol differs by $F^{24}G$, whose
double is zero by [§73](../73-doubles/#candidate-list).

We give the argument through 32 for arbitrary $i_{34}$ next.
It is necessary to account for the temporary lift of $X_{29}[4]$
through 35, whose double can have a nonzero test at 32.

## A connecting correction from 28

Use the equality (1) of [the sixth differential](hu27.md).
It supplies $y'$ starting at $Y_{29}[4]$ and $z'$ on $B[28,29]$
starting at $Z_{28}[8]$. On the accelerated towers
$$
                   w=Jy'-\partial z' \quad\text{on } B[30,37]
$$
is supported at 34 with symbol 6 through that cutoff.
Here $Jy'$ uses its stated lift through 37. The following
argument needs the null of $H Jy'$ only through 35, where the
product uses $y'$ through 35.

The class $Hz'$ on $C[27,28]$ extends to a class $c$ on
$C[27,32]$. Indeed its obstruction on $[29,32]$ is the
restriction of $H\partial z'$, which is zero by the equality
through 34 and $HJ=0$. Consequently $Rz'$ extends to $qc$ on
$B[28,33]$, after the target comparison. The initial symbol at 28
is zero since $R Z_{28}[8]=0$ on page two. Remove any first
boundary by a connecting change from 27. Such a change has
zero double since its source layer is elementary. Thus the
result still has double zero by $2q=0$.

Use $Q(28;29,32;33)$ to pass this class starting at 29 to
ordinary coordinates. Its double on $[28,32]$ is zero.
The symbol at 29 belongs to $\langle4,8,16\rangle$, the
[raw third kernel](../60-stable29/#transfer-from-the-unstable-source).
The two latter directions are connecting classes from 27 and 26.
After adjoining these layers remove them. The double is still
zero there. A remaining unit 4 is impossible. Its double has
$[5]=1$ at 32 by [the calculation at 29](../52-middle/#removing-the-boundary-and-allowing-all-corrections),
and no connecting change from 26 or later can hit this test
by [§60](../60-incoming32/). Therefore the restriction of $qc$
through 29 extends over the tail on $[28,\infty)$ in the sense
needed here. More explicitly, its symbol at 29 after the change
from 27 is a sum of the two connecting directions. Use their
connecting lifts starting at 29, and restore the change from 27.
A first boundary at 29 is absorbed from 28. This gives the same
class on $[28,29]$ and works on the accelerated tower as well by
the page-two comparison. In particular
$$
               R\partial z'=0\quad\text{on }B[30,36].
$$
The cutoff 30 matters. Merely adjoining grade 29 here would
lose the seventh differential that we need to detect.

## A terminal correction

A degree-200 class $b$ on $B[35,37]$ with symbol 0 or
$X_{35}[32]$ has $Rb$ through 36 represented at 36 with bit
16 zero after adjoining layer 34. The scalar calculation follows
the [marked comparison](mixed_scalar.md) with $R$ in place of the
stabilized Hopf map. The primary column of $R$ on $X_{35}[32]$
is zero. All primary $R$ columns from $X_{36}$ miss $Y_{36}[16]$.
The second columns from $X_{34}$ miss it too by
[§52](../52-high/#targets-through-grade-36).

For details take the fibre of the comparison at stage $j$
from the ordinary block to the target block through $j-2$,
using the loop shifts for $R$. Both blocks keep the indicated
ordinary stem in the fibre, and the target block has its
filtrations increased by two. The mixed second scalars are the
primary $R$ columns. The [check](r23half.hpp) finds no nonzero
direct or indirect entry from $X_{35}[32]$ to the marked
$Y_{36}[16]$ at physical layer 38. The input lifts through 38 by
[the two fourth differentials](../51-tail/#the-two-fourth-differentials).
We may use this lift to read the mixed scalar. Indeed at fixed
initial symbol a different lift through 36 changes the result only
by the primary $R$ image from 36 and the ordinary second image
from 34. Equivalently apply [the scalar test](mixed_scalar.md#the-scalar-test)
at 35 in the marked fibre with shift two. The last primary is
diagonal and the mixed second column is zero, so there is no
mixed carry. This proves the assertion on the retained image.

## Testing at 36

Return to $z$ through 33. On the accelerated tower form its
connecting class
$$
                   a=\partial z\quad\text{on }B[34,37].
$$
At 34 the second kernel is $\langle 1,12,6\rangle$. Remove
$1,12$ by second images from 32. Thus for some
$\lambda\in\mathbf F_2$, the class $a-\lambda w$ on $B[30,37]$
is supported at 35. Its symbol there belongs to
$\langle 2,8,64,32\rangle$, again by
[the second kernels](../74-theory/cuts.md#two-kinds-of-temporary-doubles).
Remove $2,8,64$ by second images from 33. All these removals,
including any first boundaries from the preceding layer,
are invisible on $B[30,37]$. The remaining class is a $b$
as in the terminal calculation. Since $RJ=0$, the calculation
of $R\partial z'$ now gives
$$
          Ra=Rb\quad\text{on }B[30,36]
$$
after comparison. In particular this class is represented at 36
with bit 16 zero. Here one uses $Q(34;35,36;37)$ for the terminal
calculation and then includes layer 30. First boundaries and the
second images from 34 give zero in this last group.

Take an actual $x\in F^{23}G$ with the stated symbol at 23,
allowing the two connecting directions. Consider
$$
                           d=x-Rz
$$
through 32 as an image from 33. It vanishes absolutely through
23. A lift through 33 can be taken to start at 29, as follows.

* The pages at which grades 24, 25 and 26 vanish are at most
  5, 6 and 8, respectively, by
  [the seventh differential into grade 26](../44-doubling/#a-seventh-differential-into-grade-26).
  The cutoff 33 includes all the corresponding outgoing tests.
* At grade 27 the second column removes 16 and the fourth
  removes 2 and 64 in the sense that these columns preclude
  the directions in a lift. The units $1,4,8,32$ are earlier
  images. At 28 the second column precludes 4 and all other
  units are earlier images. These are the tests in
  [§70](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30).

At 29 remove the connecting symbols 8 and 16 as above. Suppose
the remaining symbol is 4. The connecting class of $d$ through
30 on $[31,37]$, included into $[30,36]$, is $-Ra$ by
naturality. More precisely this connecting map is defined on
the one-step image through 30 with values in
$Q(30;31,36;37)$. A choice of lift differing at layer 30 gives
zero change after including that layer. Apply the map to the
accelerated representatives before comparison. The $x$ term
lifts over the whole interval. Restricting $Rz$ from 33 to 30
includes its connecting class from $[34,37]$ as asserted.
The normalization of $d$ leaves its absolute image unchanged.

On the other hand $X_{29}[4]$ has a lift through 35 and its
seventh obstruction at 36 has **both** bits 8 and 16 set by
[§60](../60-stable29/#transfer-from-the-unstable-source) and
[the obstruction at 36](../74-theory/cuts.md#two-kinds-of-temporary-doubles).
This gives the same connecting class in $[30,36]$, since
the initial symbol at 29 is the same. Two terminal
representatives could differ only by an image from $[30,35]$.
The second and third images $64,7,128$ miss bit 16, and there
are no other incoming directions from that interval by
[§60](../60-stable29/#transfer-from-the-unstable-source).
This contradicts the terminal calculation.

Consequently $d$ through 32 is the image of a lift through
33 starting at 30. Its double vanishes through 32. Indeed
apply $2d=eRd$ there by
[the finite power identity](../74-rank/correction.md), with
$Rd$ starting at 30 as an image from 33. The last assertion
of [the test from 28](../73-doubles/#the-test-for-every-lift-from-28)
gives zero for this right product through 32. Together with
$2Rz=0$ this proves $2x=0$ through 32 without a hypothesis on
$i_{32}$. If $i_{34}=1$ the remaining possibility at 34 is
absent, and the split high involution cannot be a double by
[the candidate list](../73-doubles/#candidate-list).
The case $i_{34}=0$ was already settled. This proves the claim.

## Replay

From the repository root run

```
python3 -B math/75-h/r23half.py
```

The [driver](r23half.py) uses the same primary comparison
as [the low mixed calculation](mixed_low.py). For the third
scalar it takes stems 194 through 205 and physical layers
31 through 38, inserting the available ordinary second
columns from [§70](../70-grade21/ordinary.txt) separately
in each block and the mixed comparison columns. Unspecified
second entries are free. The primary basis is unchanged.
The [check](r23half.hpp) uses widths 12, 11 and 10
in the signed calculation.

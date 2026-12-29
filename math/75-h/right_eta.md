# Right products and the temporary class in grade 29

Use the hypotheses and notation of [the two right products](right.md)
and [the stable pinch comparison](right_pinch.md). Write $P[i,j]$
for the ordinary three-sphere tower on the indicated inclusive
interval and $L[i,j]$ for its stable sphere counterpart. Use $X,Z,W$
for the ordinary layers in degrees $200,201,202$, $e$ for the
right product with $\eta$, and $\chi=\sigma H$ for the stabilized
Hopf comparison. Set $A=\pi_{180}P_{\le28}$, let $A'$ be the
image from stage 29 and put $\theta_L=U(180,28)[2]$.

There is an additional test for a half of $\theta_L$,
$$
        \boxed{\theta_L\in2F^{22}A\quad\Longrightarrow\quad i_{32}=1.}
$$
In particular this test needs no condition on the scalar
$\lambda$ of the half. In the relative group one has
$$
         \boxed{\theta_L\notin 2Q(18;22,28;29;S^{180}).}
$$
In particular the relative symbol is nonzero even on $P[18,28]$.
We also construct a relative lift $\theta$ of $\theta_L$ through
32 for the [stable product test](gtheta.md).

## Detecting the temporary half

For a degree-200 class $a$ on $P[29,31]$ with initial symbol
$X_{29}[4]$, the product $ea$ on $P[25,31]$ cannot be represented
by a terminal symbol missing bit 2.

Indeed use the cone of $\eta$ with bottom $a$ enlarged to start at
25, allowing every auxiliary input in degree 202 from grade 25.
The [signed check](right_eta.hpp) gives the following complete
projection. All non-listed columns are zero. The asterisk is unused.

| Input | $Z_{28}[2]$ | $Z_{30}[16]$ | $Z_{31}[2]$ |
|---|---|---|---|
| $X_{29}[4]$ | 0 | 1 | 0 |
| $W_{26}[1]$ | 0 | 1 | 1 |
| $W_{26}[2]$ | 1 | * | 0 |

Here we use $Sq^2$ from the bottom and scalars from the auxiliary
inputs. As in [the prescribed-bottom calculation](../73-doubles/#the-test-for-every-lift-from-28),
project to the predecessors of the three outputs. After excluding the
zero initial coordinates the contributing inputs form an antichain,
as do the outputs, and all intervals across are direct or empty.
If the product is terminal, its null through 30 gives an auxiliary
lift through 30, with terminal obstruction equal to the prescribed
representative by the cofiber and cutoff exact sequences. The first
two tests force coefficient zero on the last input and one on the
middle input, giving the claim.

## A half from 22

By [the adjustment](right_pinch.md#adjustment-through-grade-29)
any half from $F^{22}A$ can be replaced by one in $F^{22}A'$.
Take $x\in F^{22}A'$ and choose its representative on $P[22,29]$
by exactness. We first show that $ex$ can be represented starting
at 27 on the interval from 22. On the bottom the following are
the only contributing inputs to the three tests shown, with all
bottom changes allowed from 22 onward.

| Input | $U(179,25)[2]$ | $U(179,27)[2]$ | $U(179,28)[2]$ |
|---|---|---|---|
| $U(180,22)[4]$ | 1 | 0 | 0 |
| $U(180,23)[4]$ | 0 | 1 | * |
| $U(180,23)[8]$ | 0 | 0 | 1 |

These direct tests force all three coordinates zero. Every
degree-181 output through 26 in the cone of $\eta$ is now outside
the upward closure of the allowed bottom inputs. Thus a top null
through 26 exists for the prescribed bottom, by taking auxiliary
coordinates zero in this closure. Retain it to represent $ex$
from 27.

Let $b=x\bar\kappa$ through 33, starting at 26. It can be changed
from grade 32 on to lift through 35. Indeed its connecting class
at 34 lies in $\langle1,4,8\rangle$ by the
[raw cycle and product bound](right_pinch.md#moving-the-stable-test-to-the-ordinary-tower).
It can be cleared by changes at 32, and every raw obstruction at 35
can be cleared from 33. Before these changes, the interchange in
[the finite product proof](right.md#lowering-the-sphere-cutoff-to-30)
gives
$$
             eb=(ex)\bar\kappa\quad\text{on }P[25,31].
$$
Use $Q(20;22,26;27)$ before both shifts. In particular this
calculation is unchanged by the corrections just made. The right
side has a representative at grade 31 missing bit 2, since the
$g$ columns out of $U(181,27)$ are $1,4,16$.

The primary $g$ columns at $U(180,22)$ are $1,0,0,0$. To remove
the initial grade of $b$ use the third differential of $Z_{23}[1]$
into $X_{26}$, equal to 1. This does not change $eb$ on
$P[25,31]$. In fact take a lift $z$ through 25 starting at that
unit of $Z_{23}$. Its product $ez$ starts at 25 since its
primary $h_1$ column is zero. The obstruction to extending $z$
over the tail is the connecting representative being subtracted.
Its $e$ product on $[26,31]$ is connecting from $[23,25]$, with
source $ez$, by naturality. Choosing a lift off 23 and 24
therefore makes the product connecting from grade 25, hence zero
on $[25,31]$.

Now the [removals from 24 onward](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30)
at grades 27 and 28 use only sources from 24 or later. Their
products lift off the initial layer, so these removals likewise
preserve $eb$ on $[25,31]$. At 29 the second and third images
remove 8 and 16, leaving only the possible unit 4. Its occurrence
would contradict the preceding terminal test. Thus $b$ through 31
has a representative from 30 lifting through 35. This statement
holds on $P[23,31]$ since all connecting changes used grades
23 or later. The corrections at 32 do not affect the double
through 32 since the last layer is elementary. The
[change-of-lift calculation](../52-middle/#removing-the-boundary-and-allowing-all-corrections)
gives a terminal representative of the double with test zero
for every such lift. The second kernel applies since this double
extends through 34, so it is removed from 29 and 30.
In particular $2b=0$ on $P[23,32]$.

The shifted product through 32 is additive on $A'$ by
[the one-layer rule](right_pinch.md). If $2x=\theta_L$ absolutely,
the product through 32 of $\theta_L$ is therefore zero. It has
test $[5]=1$ by [the primary columns](right.md), forcing $i_{32}=1$.

## The relative obstruction

Suppose instead that $x$ on $P[22,29]$ satisfies
$2x=\theta_L$ on $P[18,28]$. The difference on $P[22,28]$
comes from a connecting class of a degree-181 element $r$ on
$P[18,21]$. Apply the shifted $g$ product to the equality with
this connecting class, in
$$
 Q(19;22,28;29)\longrightarrow Q(23;26,32;33).
$$
The product of the connecting class is connecting from a lift
$r'$ on $P[22,25]$ with initial symbol $g r_{18}$. Indeed at
each step pull back $r$ along the suspended factor and lift off
its initial layer. Extend over one more layer by the null of
the pulled back obstruction. Taking the connecting lift is
equivalent to lifting the old connecting class off its own
first layer using that same null, by the
[shifted obstruction rule](right.md#filtration-shift-and-the-last-obstruction).
The lift off the initial layer of $r$ does not affect this
description by naturality of the connecting map. The choices
disappear in the indicated image groups.

The $g$ columns on $U(181,18)$ are $4,4,0$. The unit $Z_{22}[4]$
is a [connecting symbol](../60-incoming32/#remaining-possibilities-at-grades-21-through-23)
from grades 19 and 20. Subtract such a connecting representative
through 25 from $r'$ if required. This preserves its connecting
class into the remaining tail and moves $r'$ to grade 23.
The product of the original difference is therefore zero on
$P[23,32]$. But $2b=0$ there, and $\theta_L\bar\kappa$ at
$X_{32}[4]$ is nonzero there by
[the incoming calculation](../70-grade21/#the-incoming-test-at-32).
This contradiction proves relative nondivisibility.

## A lift with zero nu product

Take a lift $\theta$ on $P[28,32]$ of $\theta_L$. Such lifts
exist by [the sphere calculation](right.md#the-sphere-input-and-a-further-extension).
In fact for every such lift
$$
                       \theta\nu=0\quad\text{on }P[28,31].
$$
The scalar tests into $U(179,31)[4]$ and $U(179,32)[32]$ have
only two nonzero input columns, with all changes of lift allowed.

| Input | $U(179,31)[4]$ | $U(179,32)[32]$ |
|---|---|---|
| $U(180,29)[4]$ | 1 | * |
| $U(180,29)[32]$ | 0 | 1 |

All intervals from allowed inputs are direct or empty. In
particular neither of the two inputs has a predecessor among
the allowed inputs at 28. The asterisk is unused. Both input
coefficients must vanish.

Use the cone of $\nu$ with this prescribed bottom, omitting the
two excluded inputs. All intervals from the remaining bottom
inputs to $U(183,t)$ for $t\le31$ are direct or empty, with zero
$Sq^4$ coefficient, except possibly for the two units 2 and 8
at 31. This is the coefficient against the primitive $\xi_1^4$.
As in the [joint projection argument](../73-doubles/#the-test-for-every-lift-from-28)
we can set the contributing auxiliary inputs to zero and extend
the top null through 30. The terminal obstruction lies in
$\langle 2,8\rangle$. It vanishes on $[28,31]$ since the
[ordinary chart](../70-grade21/ordinary.txt) gives the third
column 2 modulo 8 from $U(184,28)[2]$ and the second column 8
from $U(184,29)[2]$. This also gives the zero shifted image in
$Q(28;29,31;32)$.

## The stable comparison

Let $p=\theta\bar\kappa$ on $P[32,36]$, using the shifted
product and any of its indicated extensions via the four steps.
Write $z=S(195,34)[3]$. Then for some $\alpha\in\mathbb F_2$
$$
        \boxed{\chi p=z+\alpha S(195,34)[1]
                         \quad\text{on }L[26,34].}               \tag{1}
$$
In particular $\chi p$ is nonzero, since $z$ is
[nonzero](v.md) there and has zero second differential, whereas
the other unit has nonzero second differential.

To see this, retain the relative interval $P[28,35]$ throughout
the following comparison. Write $a_4$ for the lift of $X_{29}[4]$
through 35, $v=X_{35}[21]$, and $u$ for the relative lift of
$X_{34}[6]$ through 37 used in [the early boundary calculation](early_boundary.md).
The connecting map $\partial$ to degrees $Y_{36},Y_{37}$ together
satisfies
$$
                 \partial(2a_4)=\partial v=Y_{37}[128]
$$
by [the two-layer calculation](../74-theory/cuts.md#two-kinds-of-temporary-doubles).
This is the same map on the relative interval by naturality.
The obstruction $\partial p$ lies at 37 and misses bit 128. Indeed
the [shifted obstruction calculation](right.md#filtration-shift-and-the-last-obstruction)
applied to $\theta$ gives the $g$ product of its obstruction at
$U(179,33)$. The columns are $1,2,4,16,32$. The first scalar
differential vanishes, so changing just the last layer at 36 has
no effect.

Now $d=p-2a_4-v$ extends through 36. Its projection through
32 is supported at 32 with test $[5]=0$. For $p$ the symbol
is 4. For $2a_4$ the [double calculation](../52-middle/#removing-the-boundary-and-allowing-all-corrections)
gives test one already on $[28,32]$, since the connecting class
used there is from $Z_{28}[8]$ and the remaining changes need
only grades from 29 on. Remove the symbol of $d$ by the
[second and third images](../52-middle/#passing-to-the-grade-model)
from 29 and 30 spanning $13,8,64,256$. These and all subsequent
connecting changes extend over the tail, preserving $\partial d$.

At 33 the second kernel is spanned by $2,8,32,64,128$. The
extension through 36 excludes $2,128$ by their independent third
images modulo the second images. The units $32,64$ are second
images, and the remaining bit 8 is removed by the
[fourth image from 29](../74-theory/a29.md#retaining-the-correction).
At 34 the second kernel is $\langle1,12,6\rangle$ with $1,12$
second images. Removing these and subtracting a multiple of $u$
gives the relative equality
$$
                    p=2a_4+v+cu+t,
$$
where $t$ is terminal at 35. Its second differential misses
bit 128. Modulo the second images $2,8,64$ from 33 the remaining
units $1,4,16,32$ have columns $20,4,144,0$ at 37, respectively.
Thus $t$ is represented by a combination of $1,4,32$.

All terms extend over 36 and are supported from 28, so the
equality passes to $Q(27;28,35;36)$ and the comparison applies.
The [finite sign calculation](v.md#stable-image-and-the-relative-comparison)
kills $2a_4$. The [stable vanishing for the lift from 34](early_boundary.md#a-criterion-using-only-the-incoming-rank-at-32)
kills $u$ on $L[26,34]$. The [terminal columns](early_boundary.md#the-relevant-quotient)
on $1,4,32$ are $1,0,0$ respectively, and $\chi v=z$.
This proves (1).

Run **python3 -B math/75-h/right_eta.py** in addition to the checks
in the linked notes. The [signed projections](right_eta.hpp)
use two windows in the ordinary chart, one around each product.

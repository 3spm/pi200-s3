# A single scalar on the degree-180 source

Use the [finite right products](right.md) and the [stable
comparison of §60](../60-stable29/) on the relative image groups
of [§66](../66-hidden19/#retaining-three-layers). For
$A=\pi_{180}P_{28}$ write $A'$ for the image from stage 29.
For $x\in A$ first choose $x'\in A'$ differing from $x$ by an
involution in $F^{26}A$, allowing zero. The adjustment below
proves existence. Write $y$ for the connecting lift starting at
$U(179,30)$ of a lift of $x'$ through 29.
Define
$$
 \lambda(x)=[5]y_{30},\qquad D=\ker(\lambda:A\to\mathbb F_2).
$$
The formula is independent of both choices, as proved below. In particular $D$ contains the group $D_L$
of the preceding note. In fact any raw final cycle $v$ at $U(179,30)$ satisfies
$$
           [16]v=0,\qquad [5]v=[32]v.
$$
So $\lambda(x)$ can be read on the single bit 32.

For $x\in D$ the shifted product $x'\bar\kappa$ through 32 agrees
**through 31** with an actual class in $G$. Its double through 32
is therefore an actual double. In particular, with $\theta_L$
represented by $U(180,28)[2]$,
$$
 \boxed{\begin{aligned}
 \theta_L\in2D&\ \Longrightarrow\ S_{32}=0,\quad h\le2,\\
 \theta_L\in2F^{20}D&\ \Longrightarrow\ i_{32}=1.
 \end{aligned}}
$$
Equivalently $S_{32}=1$ requires $\theta_L$ to generate a split
order-two summand of $D$, which has index at most two in $A$.
If $S_{32}=1$ and $\theta_L\in2A$, every half has $\lambda=1$
and every involution of $A$ has $\lambda=0$. In that case the
connecting lift after adjustment of every half has initial symbol in
$36+\langle2,8\rangle$. These conditions leave open the value
of the rank.

## Adjustment through grade 29

There is a splitting $A=A'\oplus E$ with $E\subset F^{26}A$
elementary of rank three. Indeed the obstruction at $U(179,29)$
is a raw final cycle. The $g$ columns are $1,2,4,8,32,0$ at
$Y_{33}$, where the [raw cycle space](../60-targets15/#the-possible-targets-from-23)
is $\langle 2,8\rangle$. Thus the obstruction belongs to
$\langle2,8,32\rangle$. By the [ordinary chart](../70-grade21/ordinary.txt)
the units $1,2$ at $U(180,27)$ have second columns $8,40$, and
unit 1 at $U(180,26)$ has zero second column and third column 2
modulo $8,40$. Take lifts in the relative interval through 28 of
these three symbols. They double to zero there. Indeed out of
each of these inputs all intervals into stem 180 through grade 28
are direct or empty, with zero $Sq^1$ coefficient in the
[signed check](right_eta.hpp). Use a null in the Moore extension
test with zero auxiliary input, as in the
[direct double argument](../74-theory/cuts.md#two-kinds-of-temporary-doubles).
For the lift from 26 the second obstruction on the bottom is
zero, and every change at 27 has zero primary double. These
three lifts give the asserted splitting by their independent
obstructions. The same argument works on any relative interval
starting at or before 26, and preserves twice the given class.

Changing the adjusted element $x'$ changes the lift through 29
by a class starting at 26. From degree-180 inputs in grades 26
to 29 all intervals to $U(179,30)[32]$ are direct or empty, with
zero scalar by the same check. Thus the bit 32 of its obstruction vanishes by the
upward closure argument. This also covers changes of the last
layer alone. By the raw bound below, $[5]$ equals this bit, so
$\lambda$ is well defined and additive. In fact it factors through
restriction to stage 25. In what follows use the adjusted half
whenever a lift through 29 is taken.

## The stable test in stem 174

Use $S(n,s)$ for the stable sphere layer in Lin coordinates. Then
$$
       d_4 S(174,29)[1]=d_4 S(174,29)[4]=S(173,33)[8].
$$
Indeed, in the [signed calculation](right_stable.hpp) every
scalar interval from either input to stem 173 through grade 33 is
direct or empty. All entries are zero except possibly the fourth
entries on 4 and 8. For input 4 these two entries coincide respectively with
the second entries on 1 and 4 from $S(193,33)[1]$ to $S(192,35)$.
Those values are zero and one by the
[known second column](../60-stable29/#the-stable-source-one-stem-lower).
Thus a lift in the upward closure gives exactly 8.

For input 1 the fourth column differs from the corresponding
column of $S(172,31)[4]$ by precisely 8. This latter input has
only direct or empty scalar intervals through 35 and vanishing
columns before 35. Its fourth column must be zero since the
whole raw cycle space at $S(171,35)$ vanishes. Indeed the chart
has three independent second arrows from 10754, 10755 and 10756
to 10910, 10911 and 10912, and the remaining class 10753 has a
fourth arrow to 11271. Even an incoming symbol on the second
page would lift over the entire tail and hence be a raw cycle.

There is no second or third ambiguity. Here are the complete rows
in the [sphere chart](../../data/resolutions/PI200_section217_certificate.zip).
Use only the explicit differentials and their ranks.

| Position | Chart arrow | Page |
|---|---|---|
| $(174,30)$ | $10181\to10369$ | 2 |
| $(174,30)$ | $10370\to10900$ | 4 |
| $(174,30)$ | $10371\to10570$ | 2 |
| $(174,31)$ | $10180\to10569$ | 3 |

In particular the third differential from grade 30 and the
second from grade 31 vanish. The raw final cycles at 30 and 31
are exhausted by the two incoming arrows, both from $S(175,28)$.
No identification of chart vectors with Lin units is used.

## Moving the stable test to the ordinary tower

Write $\chi$ for the comparison followed by stable pinch, taking
$U(n,s)$ to $S(n-5,s-1)$. At $U(179,30)$ its columns are
$$
                     1,0,1,0,2,4.
$$
The [check](right_stable.py) follows the top Moore generator IDs
and solves the triangular comparison equations. In particular
$v_{29523}=1+v_{29522}=0$ over the binary field.

The $g$ columns from the same input to $Y_{34}$ are
$13,1,4,8,16,0$. Their span intersects the
[raw cycle bound](../52-high/#targets-through-grade-36) in
$\langle1,4,8\rangle$. Indeed the raw cycles are generated by
$1,4,72,64$ and a vector with bit 32 set. Thus bit 16 of
$y_{30}$ must be zero. The pinch then has only coordinates 1
and 4, which must agree by the fourth differential above. This
argument applies to every raw final cycle. In particular
$\chi(y_{30})=0$ for $x\in D$.

If $2x=\theta_L$ then $2x=2x'$ extends through 31, so the grade-31
symbol of $2y$ lies in the second image from $U(180,29)$.
Indeed compare twice the chosen lift through 29 with the restriction
of that extension. Their difference is supported at 29. This
second image is $\langle2,4\rangle$ by the ordinary chart,
while the primary $h_0$ columns on $U(179,30)$ are
$16,0,0,0,0,0$. Hence $[1]y_{30}=0$. When $\lambda(x)=1$,
bits 4 and 32 are both set, giving the claimed coset.

Take the connecting lift on the full tail. Its image in
$$
       Q(29;30,32;33;S^{179})
$$
therefore has zero stable pinch in the corresponding stable
$Q(28;29,31;32)$ in stem 174. To see this, represent the image
on the tail starting at 29, through at least grade 34. Its
grade-29 symbol vanishes. Successively remove the grade-30
and grade-31 symbols by the two incoming arrows from grade 28.
A lift through grade 34 suffices for the outgoing tests in the
table. The corrections disappear on enlarging to start at 28.

The comparison commutes with right composition on these image
groups. At the accelerated stages it is natural on suspended
sources, and the one-step rule of [§66](../66-hidden19/#retaining-three-layers)
applies before and after the comparison. For a shift by four
iterate the rule on finite skeleta as in [the preceding note](right.md#filtration-shift-and-the-last-obstruction).
Consequently $\chi(y\bar\kappa)$ is zero on the stable interval
$[32,35]$, and in particular on $[31,35]$.

The sphere product through 33 has connecting lift $y\bar\kappa$
starting at $Y_{34}$. Its initial vector in $\langle1,4,8\rangle$
can be removed by the second columns of $X_{32}$.
Every raw obstruction at $Y_{35}$ can be removed from $X_{33}$.
These corrections do not change the product through 31. Their
connecting images vanish on enlarging the ordinary interval to
$[32,36]$, so their stable pinches vanish on $[31,35]$.
The remaining obstruction at $Y_{36}$ thus pinches to a stable
incoming direction at $S(194,35)$ from grades at least 31.
By [§60](../60-stable29/#the-stable-target-at-35) this cannot have
bit 2. Since the pinch reads bits 8 and 16 at $Y_{36}$, which
agree on the second kernel, the remaining obstruction misses bit 8.
It can be removed by changes at 33 and 34. Now apply the
[projection theorem](../51-tail/#consequences).

For clarity, the comparison here only needs image groups.
A class on a relative interval starting at 34 which extends over
the tail can be transferred using a group starting at 33, then
restricted to the group starting at 32. The latter restriction
is enlargement at the lower end. Both groups are unchanged by
the page-two comparisons. A residual class starting at 36 is
read in just the same way, using its initial symbol and then
enlarging the interval. This avoids any identification of raw
finite stages across those comparisons.

Finally the difference at 32 belongs to the elementary terminal
layer, so doubles agree there. The product through 32 is additive
on $A'$ using one extra layer through 29, and $2x'=2x$.
If $x\in F^{20}D$ then $x'\in F^{20}A'$ as well, so the
actual class obtained above starts at least at 24 and doubles to
zero by [§73](../73-doubles/). This proves the two implications.

## Verification

Run the three commands from the repository root.

    python3 -B math/75-h/right.py
    python3 -B math/75-h/right_stable.py
    python3 -B math/75-h/right_eta.py

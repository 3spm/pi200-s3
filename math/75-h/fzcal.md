# Keeping grade 18 in the stable Hopf comparison

Use the [notation and hypotheses of the calculation from 19](fz21.md).
This note strengthens its conclusion by one layer at the lower
endpoint. Work with an accelerated representative of the ordinary
class on the interval from 19 through 28. Write $r$ for right
multiplication by $\lambda_1$ on the lambda cochains and $f=\sigma H$
for the layer comparison. Choose the representative on the first
layer to be
$$
                  rv,\qquad [v]=2x_8+4x_{16}\quad\text{in }X_{18}.
$$
This is possible by the two primary right-product columns.
A first boundary change on the symbol is made by the connecting
class from 18 over the entire tail. This change of representative
is part of the prescription.

Since $[fv]=0$, choose $u$ with $du=fv$. Then $r u$ gives a
null of $f r v$ after adjoining stable grade 17. Use this very
null to move the stable class to grade 19. We claim that its
image through 23, after adjoining **only grade 18**, is
$$
                       (x_8+x_{16})q\nu .
$$
Equivalently the comparison in [the long calculation](fz21.md)
can be made with the null on the first layer specified as above.
In particular this asserts agreement of the forward images in
$Q_L(18;19,23;26)$. The lower endpoint matters when a later
calculation keeps the shift of a second operation.

## Transporting a specified null

Use the marked fibre $K$ of that calculation. Over the given
ordinary restriction through physical grade 21 take the lift
$\gamma$ in $K[19,21]$ with the specified null. Thus its stable
component at physical 19 is zero, and at 20 it is $r u$ in
the split accelerated interval. This latter cochain need not
be a cycle. Transfer the representative and its specified lift
together. The [marked replacements](mixed_scalar.md) are made
in the forward direction. In the finite stable replacement the
comparison is to the decreasing truncations. In cancelling
scalar pairs it is the projection of the intermediate stage off
the starting summand. The comparison of the resulting fibres
is induced by those projections. Equivalently one may perform
the construction on the corresponding
[positive-gap images](../66-hidden19/#retaining-three-layers)
before choosing representatives in the minimal diagrams.

We check that the image of $\gamma$ can use
$$
                 [1]V_{17}=[2]V_{17}=0.                        \tag{1}
$$
The point is to include the case $[v]=4$, even though this
ordinary unit itself has a nonzero second differential.
Let $D=S^{199}\cup_\eta e^{201}$, let $p:D\to S^{201}$
be the pinch and compare $p^*\gamma$ with the connecting class
from $[\Sigma D,K(18)]$ given by $v$ on the ordinary bottom
and zero elsewhere. Through grade 19 their ordinary top
components are both $rv$, all other components zero. On grade
20 the stable bottom of the connecting class is $fv$, removed
by $u$ on grade 19. Its stable top after this removal is $ru$.
Indeed the mixed map on this three-layer interval factors
from the first layer to the last, and on those layers it is
linear on the two cells separately. The first differential on
the correction $u$ has upper entry $ru$, by the
[free lambda cone calculation](c19cal.md#retaining-the-stable-coordinate-at-17).
No null of the ordinary second differential is needed. It is
allowed to remain on the bottom at 20.

The difference now starts on the single layer at 20, and its
stable top there vanishes. It extends through 21, as both
classes do and a restriction off the first layer preserves
such a lift. First boundaries on this terminal layer preserve
the two tests (1). In fact the stable part of a first boundary
on the top comes from the pure scalar boundary or the primary
right product of $U_{16}$, which misses the two bits. Thus
the image of $p^*\gamma$ in $Q_K(18;19,20;21;D)$ has a
representative starting at 20 with zero on the two tests.
This statement transfers by the split comparison on the
second page of the terminal layer. The only operation across
the two cells on that page uses the pure primary right product,
since the first matrix is diagonal between the two blocks.

To read this in the minimal diagram, any connecting change
from physical grade 18 has zero on the two stable top tests.
For the ordinary inputs $X_{18},W_{18}$ in degrees 200 and
202 this follows from the absence of incidence into those
tests in [the long diagram](fz21.hpp). Here $W$ denotes the
ordinary degree 202. For the stable inputs the correction is
confined to the stable subobject. Its first top entry is zero,
since $p^*\gamma$ has zero stable symbol at physical grade 19.
This means the stable source on the cone is a first cycle.
Its second column on the tested bits is intrinsic modulo the
first images, already seen to be zero there. In
[the stable check](fzcal.hpp) no unit of stable stems 196 and
198 at true grade 15 precedes either test, nor does any unit
of stem 196 at grade 16. Thus the second column on these bits
is zero. In this verification the omitted stable layer at
physical grade 18 in the long signed run is treated using
the pure stable calculation, independently of its higher
gauge choices. This proves (1).

## The remaining comparison

Change the lift of the null at stable grade 18 or later as
in the [joint product calculation](fz21.md#the-joint-product-calculation).
The four extra allowed units at $V_{17}$ in (1) have no
incidence with any stable test through 21 except $U_{19}[64]$,
where their scalar is zero by the first table. None precedes
a stable input at 18 or 19. Thus the prescribed changes of
the null from 18 onward still apply. All four extra units
are already allowed in the joint test at 23. The connecting
changes clearing the remaining bits start at stable grade
18 or later. This proves the claimed comparison.

Run the two checks in [the calculation from 19](fz21.md#replay)
and the pure stable check

    python3 -B math/75-h/fzcal.py

in the window of [the stable reduction](start18.md).

# The exact obstruction for the sphere product through 31

Use the [adjustment and scalar](right_pinch.md) and the symbols of
[the relative calculation](right_eta.md). Write $I_{31}$ for the
image of $G$ through 31. For $x\in A'$ take the shifted product
$b=x\bar\kappa$ through 33, using a lift through 29. Then
$$
        \boxed{b\equiv \lambda(x)a_4\pmod {I_{31}}
                         \quad\text{through grade 31}.}
$$
Here $a_4$ is the temporary class starting at $X_{29}[4]$, which
does not lie in $I_{31}$ through that cutoff. Consequently the
scalar on $A$ factors through restriction to **stage 21**.

The product can be changed from grade 32 on to extend over 35 by
[the raw obstruction calculation](right_pinch.md#moving-the-stable-test-to-the-ordinary-tower).
The [decomposition at 35](../74-theory/cuts.md#two-kinds-of-temporary-doubles)
shows that its restriction to 31 lies in $I_{31}+\langle a_4\rangle$.
The second summand is independent since an actual lift through 31
of $a_4$ would leave the obstruction with bit 8 set at $Y_{36}$
on a class starting at 32, impossible by that decomposition.
The case $\lambda(x)=0$ was proved in the scalar calculation.
We show that the other value prevents any agreement with the
actual image through 31.

## One extra relative layer for interchange

The [interchange of shifted products](right.md#lowering-the-sphere-cutoff-to-30)
between a suspended $\eta$ and the four factors of $\bar\kappa$
also works with $c=a-1$ on the stable sphere tower. At one
interchange start in $Q(a-1;a,b;d)$ with $d=b+1$. Compare after
the two products in the image on $L[a+1,d+1]$. This relative
stage is the homotopy fibre of the pair of maps from $L[a,d]$
to the layer at $a$ and the classifying GEM of the next layer at
$d+1$. Indeed one first takes the fibre of the second map to
extend at the top and then the fibre over the initial layer.

For a representative through $[a,d]$ the data for its shifted
product by the first factor consist of the pullback and two nulls,
for these two maps. Through $[a+1,d+1]$ the second product is
ordinary pullback of those data. In the argument of the linked
note, take the external-product square of nulls separately for
each coordinate of **both** GEMs. The squares have the same
underlying commuting pullbacks, since the two suspended factors
act on distinct smash coordinates. They give a homotopy of the
two lifts to the homotopy fibre. In either order one may use the
specified nulls since a change pulls back trivially after the
second factor. Thus both orders give the same image on this
interval. Iterating compares the two products with the required
lower cutoff.

## The stable test

Take $y$ as in the scalar calculation, the connecting lift of $x$
starting at 30. Its stable pinch $t=\chi y$ has initial symbol
$S(174,29)[5]$ if $\lambda(x)=1$. We have
$$
        (t\eta)\bar\kappa\ne0
         \quad\text{in }Q(33;34,36;37),
         \qquad t\in Q(28;29,31;32).                         \tag{1}
$$
To see this, keep the prescribed bottom in the cone of $\eta$
and choose the auxiliary input zero. The [joint signed check](right_stable.hpp)
gives zero first columns to $S(175,30)$. The second columns on
units 1 and 4 at $S(174,29)$ both give 4 in $S(175,31)$.
There is no contribution there from grade 30. The test on bit 1
at $S(175,32)$ gives respectively zero and one, with no contributions
from bottom changes in grades 30 and 31. All the tested intervals
are direct or empty, so one can construct the top null through 31
with this terminal test by the
[prescribed-bottom argument](../73-doubles/#the-test-for-every-lift-from-28).

Here are details of the identification of coefficients. The
second column on unit 4 can reach only 1 and 4. Its entries there
are equal, in the same signed system, to the second scalar entries
from $S(196,33)[1]$ on the corresponding units at $S(195,35)$.
These are zero and one by [the stable calculation](../41-incoming37/stable.md#the-third-page-image).
The third test on unit 4 equals the scalar from $S(196,33)[1]$
to bit 1 at $S(195,36)$. The latter equals one since the third
differential on $S(196,33)[5]$ has bit 1 set. Indeed the test
from its unit 4 and all corrections at 34 is zero with direct or
empty intervals. Thus the cited differential fixes this value
without identifying any gauge coordinates between systems.

Consequently $t\eta$ on $[29,32]$ has a representative starting
at 32 with bit 1 set. It lifts through 33 by the one-step rule.
The $g$ columns from $S(175,32)$ are $1,2,4,8,0$. The resulting
terminal symbol at $S(195,36)$ has bit 1 set and bit 16 zero.
This is nonzero modulo the incoming second and third images
$\langle 4,17\rangle$, proving (1).

## Returning to the ordinary product

Suppose $b$ agrees with an actual class through 31. The
connecting class $y\bar\kappa$ of its lift through 33 then
vanishes on $P[32,36]$, by subtracting the restriction of the
actual class. This uses the shifted connecting construction of
[the sphere product](right.md#filtration-shift-and-the-last-obstruction).
Apply the comparison to the image group from $[34,37]$ through
$[32,36]$. It follows that $t\bar\kappa$ vanishes on $L[31,35]$.

As a class on $L[33,35]$ it is therefore connecting from a
degree-195 element of $L[31,32]$. Applying shifted $\eta$ gives
a connecting representative from $L[32,33]$ by the
[same null construction](right_eta.md#the-relative-obstruction).
Its source at grade 32 is zero since all $h_1$ columns on
$S(195,31)$ vanish. Thus the connecting representative is zero
on $L[33,36]$. But interchange gives
$(t\bar\kappa)\eta=(t\eta)\bar\kappa$ in that very image
group, contradicting (1).

Finally for $x\in F^{22}A'$ the
[ordinary eta test](right_eta.md#a-half-from-22) removes the
temporary symbol at 29. The resulting representative from 30
through 35 agrees through 31 with an actual class, by the same
decomposition. Hence $\lambda(x)=0$. The adjustment from $A$
to $A'$ preserves filtration 22, giving the asserted factorization.

Use the commands of [the scalar calculation](right_pinch.md#verification)
for the additional signed and primary column checks.

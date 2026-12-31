# A Moore lift retaining the left product

Use the hypotheses of [finite EHP](../74-theory/finite.md),
[the power comparison](../74-theory/power.md) and
[the correction calculation](../74-rank/correction.md).
There is a choice of the
[Moore lift of the Hopf map](../74-outgoing/finite-hopf.md)
with an additional property. After stabilization write $W$ for
this lift and $i,p$ for the bottom inclusion and top pinch of
the stable Moore spectrum. With $\sigma$ denoting stabilization,
$$
                   \boxed{pW=\sigma H_2,\qquad WJ=i\sigma.}
$$
For an ordinary three-sphere class of absolute degree $n$ and
filtration $s$, the stable stem and filtration for $W$ are
$(n-4,s-1)$. Thus both sides of the second equality take values
in stable Moore stem $n-3$ at the original filtration $s$.
The equalities hold on high homotopy groups of accelerated
cutoffs and relative intervals, and on mapping groups out of
sufficiently suspended finite sources. Use the
[positive-gap images](../66-hidden19/#retaining-three-layers)
for ordinary comparisons. The choice of $W$ matters. We do not
assert the second identity for an arbitrary lift.

## A path model

At cutoff $s$ use the notation of
[the double suspension calculation](../74-theory/power.md#a-double-suspension-on-the-fibre).
Thus $A=Q_s^3$, $D=Q_{s+1}^2$, $B=Q_{s+1}^3$, $C=Q_s^5$,
and $H_2:B\to C$. Use the following model for the Moore target
before stabilization,
$$
          \mathcal M(C)=\{(b,c)\mid b\in\Omega C,\quad
                                  c:\bar b\longrightarrow b\}.
$$
Here $\bar b$ denotes loop reversal and $c$ is a path in
$\Omega C$. Indeed the homotopy coequalizer in based spaces
of reflection and the identity of the circle is a model for
$S^1\cup_2 e^2$. Its cylinder contributes the two-cell with
boundary the difference of the two maps. Mapping out of this
model gives $\mathcal M(C)$. Restriction to the circle is $p$.
Over the base point the fibre is $\Omega^2 C$ with inclusion $i$.
These labels agree with pinch and bottom inclusion after
stabilization by duality of the two Moore cells.

For $a\in\Omega B$ set $b=\Omega H_2(a)$. Take precisely the path
$c(a):\bar b\to b$ in the double suspension calculation. It first
uses the comparison of loop reversal with reflection of the
first circle of the letters. It then uses the rotation through
a half turn on the two reflected letter coordinates. This defines
$\widehat W(a)=(b,c(a))$ in $\mathcal M(C)$, compatibly at all
cutoffs. Given a null $\gamma:b\to *$, the image of $\widehat W(a)$
transported to the fibre along $\gamma$ is represented by
$$
               (\bar\gamma)^{-1}*c(a)*\gamma
                  \quad\text{in }\Omega^2 C .
$$
The bar applies reversal pointwise and the exponent reverses
the path parameter. This transport gives a homotopy in
$\mathcal M(C)$ by using successive initial segments of $\gamma$.

On $a=Eg$ with $g\in D$, choose the diagonal null of finite EHP.
The two-hemisphere calculation in the cited proof identifies
this very loop with $\pm E^2H_1g$. In detail, the first step of
$c(Eg)$ is constant up to a homotopy relative to the endpoints.
Rotating the filling of the diagonal in the parameter plane by
the half turn supplies the opposite hemisphere. Together with
the original filling with reversed boundary these give a map
of degree $\pm1$ on the parameter sphere. This identification
is by homotopies compatible with projections of the towers.
Choose the orientation of the Moore two-cell accordingly. Hence
on putting $g=\widetilde\eta x$ we have the homotopy
$$
                   \widehat W J\simeq i E^2 U,
                \qquad U=H_1\widetilde\eta:A\to A .
$$
The same homotopy works on fibres of projections. After
stabilization it gives $WJ\simeq i\sigma U$.

## Removing the correction

The map $U$ is an equivalence at every stage by
[its action on layer homotopy](../74-theory/power.md#a-correction-in-the-left-product).
It is therefore an equivalence on each relative interval too.
On the stated mapping groups $JU=J$ by
[the correction calculation](../74-rank/correction.md).
Consequently
$$
          (WJ)U=WJ=(i\sigma)U .
$$
Cancel the automorphism $U$ on the source. This proves the
second formula. In a diagram requiring an actual homotopy of
tower maps one may keep $i\sigma U$ instead. Its comparison
on the homotopy of the layers is that of $i\sigma$.

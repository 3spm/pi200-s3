# Doubling at the cutoff through 20

Use the ordinary, signed and finite-source hypotheses of the
[restriction calculation](cokernel.md) and the
[product comparison](../74-global/square.md). Write $A_i$ for the
absolute group in degree 200 through layer $i$, including that layer.
Put
$$
 C=\operatorname{coker}(A_{27}\to A_{20}),\qquad
 K=\ker(A_{20}\to A_{19}),\qquad
 B=\ker(C\xrightarrow{\rho}Y_{21}).
$$
Here $\rho$ is the first obstruction and $r$ is its rank.
The [ordinary counts](cokernel.md#the-ordinary-count) give
$\ell C=4+r$, $\ell B=4$ and $\dim K=3$. Projection embeds $K$
in $B$. The [two products](../74-global/square.md) give $r=1$ or $2$.

In fact $B$ lifts to an elementary subgroup of $A_{20}$ and
$$
 \boxed{2B=0,\qquad
        C\cong(\mathbb Z/4)^{r-1}\oplus(\mathbb Z/2)^{6-r}.}       \tag{1}
$$
With the [early Moore test](../74-theory/r21.md#the-sphere-product-at-21) one also has
$$
 \boxed{e_0=\dim(2A_{20}\cap K)=r-1.}                            \tag{2}
$$
Thus the two possible ranks are distinguished by a single restriction
from 20 to 19 on involutions. The argument below is uniform in $r$. The [rank calculation](../74-global/rank-one.md)
now gives $r=1$, hence $e_0=0$ and $C\cong(\mathbb Z/2)^5$.

## A Moore extension through 20

Write $P_j=S^j\cup_2e^{j+1}$ and $P[s,t]$ for the ordinary relative
tower on layers $s$ through $t$. Use $T,Y,X$ for the layers in
degrees 198, 199 and 200. Take the class $y$ of
[§34](../34-doubling/#adding-the-primary-test-in-filtration-21)
on $Y_{16}[64]$ through 18. Its connecting class
$$
                   \delta y:S^{198}\longrightarrow P[19,20]
$$
has initial symbol zero or $T_{19}[16]$. Choose any extension
$\bar\eta:P_{199}\to S^{198}$ of the Hopf map. We claim that
$\delta y\,\bar\eta=0$.

To see this, extend $\delta y$ over the cone of $\bar\eta$, with
cells 198, 200 and 201. On layer 19 take the specified class on
the generator of degree 198 and zero elsewhere. The obstruction
over layer 20 uses only the primary matrix between consecutive
layers. The possible targets on the two new cells are $Y_{20}$
and $X_{20}$ respectively. On $T_{19}[16]$ the entire degree-two
column to $Y_{20}$ and degree-three column to $X_{20}$ vanish
by the [primary check](elementary.py). The obstruction on the
original sphere is already zero. Thus an extension to the two
layers exists. Its restriction can be matched to the chosen
$\delta y$ by adding a layer-20 class, since the map from
degree-198 cohomology of the cone to that of the original sphere
is onto. This proves the claim for every choice of the second
coordinate of $\delta y$.

By naturality of the connecting map, $y\,\Sigma\bar\eta$ now lifts
through 20 on $P_{200}$. Its bottom has leading symbol $X_{17}[64]$
by §34. The construction works starting at 17 since the composition
on layer 16 is zero by degree and one can lift off that layer.
The next obstruction of the bottom at 21 can only be zero or
mask 20 by [§60](../60-targets15/#saturation-through-grade-27).
If necessary add the [Moore lift from 18](../66-hidden19/#the-two-moore-products)
with obstruction pair $(20,32)$ at 21. The new bottom lifts through
21 and still has a Moore extension through 20. It therefore
projects to an involution in $B$.

This element generates $B/K$. Its fifth obstruction at 22 has
bit 8 set by §60, whereas a change from $K$ has zero second
obstruction there. Every element of $K$ is an involution or zero
already in $A_{20}$. Together these give the claimed elementary
lift of $B$.

## The remaining cyclic factor

The same Moore lift from 18 gives an involution $v$ in $C$ with
$\rho(v)=20$. Thus $B+\langle v\rangle$ is elementary of rank
five. For $r=1$ it equals $C$. For $r=2$ the remaining coset is
represented by the sphere product on $X_{13}[32]$. Its double
in $C$ is nonzero and belongs to $K$ by the
[product test](product-rank.md#a-lower-bound-for-the-doubles).
Indeed the masks at 21 of this coset are 12 and 24. An element
killed by two would give a relative Moore extension through 27
on one of those two masks, excluded by
[§66](../66-hidden19/sigma.md#two-values-on-the-cone-of-sigma).
This proves (1) and $2C\subseteq K$.

Since $K$ injects in $C$, $2A_{20}\cap K$ has dimension at most
$r-1$. When $r=2$ use the [normalized lift on 32](../74-theory/r21.md#the-sphere-product-at-21).
Its double vanishes through 19. The normalization uses a correction
from grade 15 lifting through 27 and thus preserves its nonzero
double in $C$. This proves equality in (2). In the original basis
the extra direction in $K=X_{20}/\langle8\rangle$ is represented
by $X_{20}[4]$ by the same Moore test. In particular
$C_{20,25}$ is elementary for both values of $r$, since the kernel
of $C\to C_{20,25}$ is the line on that symbol by the
[earlier cutoff calculation](cokernel.md#doubles-from-the-kernel-of-the-first-symbol).

## Verification

Run the primary check from the repository root.

    python3 -B math/74-outgoing/elementary.py

It verifies both column vanishings in the overlapping windows of
§44, §45 and §71. For (2) and the coordinate of the double use
also the [signed check on the connecting class](../74-theory/r21.md#the-sphere-product-at-21).

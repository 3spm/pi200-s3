# Doubling in the cokernel of a restriction

Write $A_i=\pi_{200}P_{\le i}$ for the finite stages, using inclusive
upper endpoints, and set
$$
 C=C_{20,27},\qquad C_{i,j}=\operatorname{coker}(A_j\to A_i).
$$
For any of these finite abelian 2-groups put
$\ell A=\log_2|A|$ and $d(A)=\ell(2A)$. The Moore source
$P_j=S^j\cup_2 e^{j+1}$ is indexed here by the bottom degree.
Write $Y_s,X_s$ for the stem-199 and stem-200 layers.
This avoids assuming an exponent bound at finite stages.
We give a test for $d(C)>0$ using a shorter cutoff. We also give
two examples showing which data the ordinary ranks omit.

## The ordinary count

Let $r$ be the total incoming rank at $Y_{21}$ as in
[§68](../68-rank21/). The exact couple gives
$$
 \ell C_{i,j}=\sum_{s\le i<t\le j}\operatorname{rank}d_{t-s}(X_s,Y_t).
$$
Indeed the image of $A_{t-1}$ in $A_i$ loses the obstruction rank at
$t$ modulo corrections supported strictly after $i$. These corrections
account for all arrivals from sources strictly after $i$.
Equivalently use the [image calculation for inverse systems](../prime2-dec20/identities/matching.md).

In particular
$$
 \ell C=4+r,\qquad \ell C_{20,25}=3+r.
$$
The [saturated target count](../57-moore/survival.md) gives
$15+r$ arrivals in the interval 21 through 27. Of these $5+2+2+2=11$
are internal to that interval. Of the $4+r$ crossing arrivals, $r$
enter at 21, one is [accounted for through 22](../60-targets15/#saturation-through-grade-27)
and two more [through 25](../28-prime2-mask9/). The
[last one](../42-two-obstructions/) comes from a symbol lifting
through 25, proving the second equality.

If $r=3$ then $d(C)>0$ by the
[relative product argument](product-rank.md#two-coordinates-of-the-sphere-product)
below. The distinction between masks 10 and 11 matters here.
[§49](../49-targets/#grades-20-through-37) and the
[cycle equation](../55-joint21/#cost-of-three-incoming-directions)
alone allow either. We use a different element to detect a nonzero
double.

## Comparing two adjacent cuts

Let
$$
 K=\ker(A_{20}\to A_{19}),\quad
 T=\operatorname{im}(A_{20}\to A_{19}),\quad
 J=\operatorname{im}(A_{27}\to A_{20}),\quad
 I=\operatorname{im}(A_{27}\to A_{19}).
$$
The group $K$ is elementary. Its rank is three and $K\cap J=0$,
since the [three losses through 27](../42-two-obstructions/)
and [the incoming rank](../20-prime2-degree177/) exhaust the
four-dimensional layer. In particular $J\cong I$ and there is an
exact sequence
$$
 0\longrightarrow K\longrightarrow C\longrightarrow T/I\longrightarrow0.
$$
Set
$$
 e_0=\dim(2A_{20}\cap K)
     =\dim\frac{T[2]}{\operatorname{im}(A_{20}[2]\to A_{19})}.
$$
For the equality, take a lift of an element of $T[2]$ to $A_{20}$
and double it. This is independent of the lift, surjects onto
$2A_{20}\cap K$, and vanishes exactly when a lift of order at
most two exists. In Moore terms, $e_0$ counts the obstructions
to lifting the null of twice the bottom over one more layer,
after the ordinary lifting condition has been imposed.

There are exact bounds
$$
 \boxed{e_0+d(T/I)\le d(C)\le e_0+d(T)-d(I).}             \tag{1}
$$
In fact $2C$ surjects onto $2(T/I)$, and its kernel contains
$2A_{20}\cap K$ by $K\cap J=0$. For the upper bound use
$d(C)=d(A_{20})-\ell(2A_{20}\cap J)$, $d(A_{20})=e_0+d(T)$,
and $2J\subseteq2A_{20}\cap J$.

The difference between the bounds is exactly
$\dim((I\cap2T)/2I)$. Its role can be seen in the connecting map
$$
 \omega:(T/I)[2]\longrightarrow K.
$$
For $t+I$ choose a lift of $t$ to $A_{20}$, double it and subtract
the unique element of $J$ above $2t$. The result is independent
of all choices because $2K=0$ and $J\to I$ is an isomorphism.
The image is precisely $2C\cap K$. On $T[2]/I[2]$ its image has
dimension $e_0$. The quotient by this domain is $(I\cap2T)/2I$
via $t+I\mapsto 2t+2I$.

In particular if $2T=2I$, then $d(C)=e_0$.
A proof of $e_0=0$ together with $2T=2I$ would imply $r\le2$.
If $2T\subseteq I$ alone is known, the extra quotient in the
preceding paragraph must still be considered.

## A limitation of the ordinary lengths

The following abstract towers distinguish the proposed doubling
test from the ordinary lengths and from all the shorter cokernels.
They illustrate the issue even with elementary layers. They impose
none of the special primary comparison matrices of the sphere tower.

Take the stages to be $\Sigma^{200}H A_i$ with
$$
 A_i=\begin{cases}
 C_2&13\le i<20\ \text{or}\ 21\le i<27,\\
 V&i=20,\\
 0&\text{otherwise}.
 \end{cases}
$$
The transitions between consecutive copies of $C_2$ are identities.
For $V=C_4$ use reduction modulo two from 20 to 19, and inclusion
of $2C_4$ from 21 to 20. For $V=C_2^2$ use first projection and
second inclusion instead. In both examples the homotopy fibers are
single elementary layers, in degree 200 at 13 and 20 and in degree
199 at 21 and 27. All ordinary image lengths agree. The ordinary
losses are paired from 13 to 21 and from 20 to 27 in both examples.

For either tower all $C_{i,j}$ with $j-i<7$ are elementary.
Nevertheless $C_{20,27}=V$ distinguishes the two cases. The
Moore tests distinguish them sooner. On $A_i[2]$ the direction
born at 13 ends at 20 in the cyclic case and at 21 in the split
case. On $A_i/2A_i$ the direction ending at 27 begins at 21 in
the cyclic case and at 20 in the split case. Both transitions
follow by restricting the two stated maps to 2-torsion or reducing
them modulo two. These are precisely the two Moore evaluations
by the cofiber sequence, since the stage groups are concentrated
in one degree.

Run `python3 -B math/74-outgoing/cokernel.py` for the finite check.

## Even all shorter Moore tests can agree

Here is a second pair of towers. Again use the spectra
$\Sigma^{200}H A_i$. Set
$$
 A_i=\begin{cases}
 0&i<13,\\
 \langle\bar x\rangle &13\le i<19,\\
 \langle x\rangle &i=19,\\
 \langle x\rangle\oplus\langle k\rangle &i=20,\\
 \langle d,k\rangle &21\le i<27,\\
 \langle z\rangle &i\ge27.
 \end{cases}
$$
Here $x$ has order four and all other generators have order two.
Use identities on unchanged groups, send $x$ to $\bar x$ at the
map from 19 to 18, forget $k$ in going from 20 to 19, and send
$d$ to $2x$, $k$ to $k$ at the map from 21 to 20.
The map from 27 to 26 sends $z$ to $d+\epsilon k$ for
$\epsilon=0,1$. All homotopy fibers are again elementary.
Both towers have the same ordinary image lengths for every cut,
the same lengths on the 2-torsion for every cut and the same
lengths modulo two for every cut of width less than seven.

Indeed the only maps affected by $\epsilon$ have $j\ge27$ and
$20\le i\le26$. In these maps the image of the generator has
order two and reduces to zero modulo doubles exactly when
$i=20$ and $\epsilon=0$. In particular
$$
 T=C_4,\quad I=2T,\quad e_0=0,\quad
 C_{20,27}=\begin{cases}
 C_2^2&\epsilon=0,\\
 C_4&\epsilon=1.
 \end{cases}
$$
In this pair the obstruction lies entirely in the map from
$(I\cap2T)/2I$. The test $e_0=0$ need not force an elementary
cokernel even if $T/I$ is elementary and every shorter Moore
image length is specified.

## Bounds from the filtration of the obstruction group

In the actual sphere tower the following statements refine the
ordinary count. They use the filtered comparison in
[§55](../55-joint21/power.md) and the saturation in
[§60](../60-targets15/#saturation-through-grade-27).
Regard $C$ as a subgroup of $\pi_{199}P_{[21,27]}$ by the
connecting map. Its first symbol gives a homomorphism
$\rho:C\to Y_{21}$ with image of dimension $r$.
Put $B=\ker\rho$. Then
$$
 |B|=16,\qquad |K|=8,\qquad K\subset B,\qquad
 2B\subseteq K,\qquad |2B|\le2.
$$
Indeed the first scalar differential is zero, so the obstruction of
a last-layer class at 20 cannot have a nonzero symbol at 21.
Equivalently $K$ accounts for all three crossings from 20.
This proves the inclusion. The rest follows from $2K=0$ and
$[B:K]=2$. In particular
$$
  2(T/I)\subseteq B/K,\qquad 4C\subseteq 2B,\qquad 8C=0 .
$$

In fact there is an element $v\in C[2]$ with $\rho(v)=20$ in the
binary mask convention, **lifting to an involution in the prefix**.
Use the [last auxiliary row of §66](../66-hidden19/#the-two-moore-products).
It realizes the pair $(20,32)$ as a Moore boundary at 21. Thus there
is a map from $P_{200}=S^{200}\cup_2 e^{201}$ through 20 whose
bottom has obstruction of mask 20 at 21. Its bottom is killed
by two and projects to the required $v$. This also proves that
$K+\langle v\rangle$ lifts to an elementary subgroup of $A_{20}$.

It follows that
$$
 \boxed{\ell(2C)\le r,\qquad \ell(4C)\le1.}
$$
Indeed $K$ and $v$ give at least 16 elements in $C[2]$.
Thus the quotient has at most one cyclic summand of order eight.
In the other direction the [sphere product](product-rank.md#two-coordinates-of-the-sphere-product)
requires $\ell(2C\cap K)\ge 1+\ell(2B)$ if $r=3$.

One can also use a [finite James–Hopf test](finite-hopf.md) for
the terms of (1) coming from $T$.

## Doubles from the kernel of the first symbol

We can locate $2B$ more precisely. In the identification
$K=X_{20}/\langle8\rangle$ write $[4]$ for the binary dot product
with mask 4. This is well defined by the
[incoming line](../20-prime2-degree177/). We have
$$
 \boxed{[4]\big(2B\big)=0,\qquad
   2B\cap\ker(C\longrightarrow C_{20,25})=0.}
$$
In particular $4C$ has trivial intersection with that last kernel.

Here is a way to keep a common null through the shorter cuts.
Take the partial lift $y$ from §34 with initial symbol 64 at
$Y_{16}$ through 18. The
[primary product and obstruction](../34-doubling/#adding-the-primary-test-in-filtration-21)
give $x=y\eta$ with initial symbol 64 at $X_{17}$.
Its bottom lifts through 20. Indeed the obstruction of $y$ at
19 belongs to the line of 16 in stem 198, and its primary right
$\eta$ product vanishes. Thus the product of the obstruction
over the two layers 19 and 20 is zero, as in §34.

In addition, this bottom has a Moore extension through 19 starting
at 17. Take any extension $\bar\eta:P_{200}\to S^{199}$ of
$\eta$, which exists since $2\eta=0$. The class $y\bar\eta$ through
18 vanishes on layer 16, by degree. It lifts through 19 since the
obstruction of $y$ on that single layer pulls back trivially as well.
The bottom can be matched to the desired lift of $x$ through 19.
A difference on the last layer extends over the Moore source,
since the attaching map is zero in mod-two cohomology.

We may arrange that $x$ also lifts through 21 keeping such a Moore
extension through 19. By [§60](../60-targets15/#saturation-through-grade-27)
the fourth obstruction of its initial symbol is zero modulo
earlier images. Those images consist solely of the third image
of mask 20. If necessary, adjust the bottom by a lift giving that
image. It has a compatible Moore extension through 20 by the
[last auxiliary row of §66](../66-hidden19/#the-two-moore-products),
which realizes the pair $(20,32)$ as a Moore boundary from 18.
The change preserves the initial symbol and the start of the Moore
extension. Denote the resulting extension through 19 by $m$.

Project this bottom to $A_{20}$ and then to $C$. Its class belongs
to $B$ and generates $B/K$. Indeed it lifts through 21 and its
fifth obstruction at 22 is nonzero by §60. A change on the last
layer of the prefix has zero second obstruction there by the same
saturation count. Thus it does not belong to $K$.

To double the generator, use the
[Moore coextension](../54-grade23/#the-obstruction-forced-by-the-double)
$D:S^{202}\to P_{200}$ pinching to $\eta$. The class $mD$ starts
at 18 since $D$ induces zero in mod-two cohomology. The obstruction
of $m$ over layers 20 and 21, with its bottom already lifted, is
the pinch of a representative of twice that bottom. Consequently
the obstruction of $mD$ on these layers is the right $\eta$
product of this representative. It starts at 21, where its bit
2 is exactly $[4]$ of the double by the
[primary column of §58](../58-open-doubles/).

On the other hand the [scalar test of §61](../61-unit32/#why-this-extension-cannot-go-through-20)
reads zero on that bit for any lift starting at 18. Hence the
asserted coordinate is zero on the double. The argument suffices
for all $B$ because $B/K$ is cyclic and $2K=0$.
Finally the map $C\to C_{20,25}$ has kernel of order two by the
ordinary count. Its nonzero element is exactly the class of
[mask 4 at 20](../42-two-obstructions/), proving the intersection
assertion.

## A second restriction on the same subgroup

If $2B$ is nonzero, its generator has bit 1 set in $K$. Thus it
can only have mask 1 or 3 modulo the incoming line. It suffices
to rule out mask 2 in the preceding proof.

Suppose that the double of the chosen generator through 20 has
mask 2 modulo 8. The [pinch correction of §21](../21-prime2-line20.md)
using the third image from 17 lets us take the literal symbol 2.
The Moore extension still starts at 17, and $w=mD$ still starts
at 18. The bottom of $m$ has been lifted through 21. It need
not lift through 22. We explain why the hidden product test at 22
nevertheless applies.

Consider the obstruction of $m$ over layers 20 through 22 as a
map from $P_{199}$. On the bottom sphere its restriction comes
from the last single layer by the prescribed lift through 21.
Take a representative there and extend it over $P_{199}$ on that
layer. This is possible because the layer is elementary. Subtract
the resulting map from the obstruction. The remainder factors
through the top pinch, giving $z\in\pi_{200}P_{[20,22]}$.
The initial symbol of $z$ is the prescribed 2. Indeed on the first
layer the top pinch is injective and the correction was confined
to the last layer. Under precomposition by the desuspended
coextension $D$ the correction vanishes, by degree. Thus the
obstruction of $w$ over the three layers is exactly $z\eta$.

The [hidden product test](../prime2-dec20/lock20.md#excluding-the-literal-symbol-2)
now gives a lift of $w$ through 21 with obstruction at $Z_{22}$
reading one on mask 10. Here $Z,W,V$ denote stems 201, 202, 203
as in [§17](../17-prime2-filtration20.md).
The same test shows that $w\eta$ lifts through 23 with an
obstruction at $W_{24}$ having bit 8 set. In this use only the
obstruction of $w$ through 22 is needed. Indeed the primary product
on $Z_{22}$ is zero and the next possible change from $Z_{23}$
misses the tested bit.

But $w\eta$ starts at 19 since $w$ starts at 18. The
[comparison spanning layer 19](../21-prime2-line20.md#the-comparison-spanning-v_19)
and the [partial comparison at 20](../17-prime2-filtration20.md#a-partial-comparison-for-the-third-cycle-3)
give a contradiction. For clarity, remove the symbol at 19 by the
comparison with zero tested obstruction. The remaining third
cycle at 20 is in $\langle3,4,8,16\rangle$. The second comparison
removes the component on 3, still preserving bit 8. The others
are products with $\eta$ of second cycles in $W_{19}$. Correct
$w$ by their lifts through 21. Their third images at 22 do not
change the test on mask 10, hence the bit at 24 persists. Now
the corrected difference starts at 21. The second and third
images at 24 both miss the bit, as required. This excludes
mask 2 without assuming that the generator of $B/K$ survives
as an actual class.

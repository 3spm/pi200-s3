# A rank test using products on two relative groups

Use $P[a,b]$ for the interval from $a$ through $b$ inclusive, and
$M^j=S^{j-1}\cup_2 e^j$ for the Moore source with top degree $j$.
The map $\alpha:S^{199}\to M^{185}$ is the
[Moore lift of $\sigma^2$](../prime2-dec20/sigma17.md). Write
$e$ for right composition with $\eta$. For a suspended source $K$
define
$$
 D(K)=\ker\big([K,P[14,21]]\longrightarrow[K,P[12,21]]\big).
$$
Use the groups as abelian groups and precompose with the indicated
stable maps, with enough suspensions to work unstably. Then
$$
 \boxed{\begin{aligned}
 L&=eD(S^{198})+\alpha^*D(M^{185})
     \subseteq\pi_{199}P[14,21],\\
 \ell L&=r,\qquad
 \ell(eD(S^{198}))\le1,\qquad
 \ell(\alpha^*D(M^{185}))\le2 .
 \end{aligned}}
$$
Here $r$ is the rank in [§68](../68-rank21/) and $\ell$ denotes
logarithm of order to base two. The product images are elementary.
In particular the maximal value $r=3$ requires both bounds to be
sharp and the images to be disjoint. The test on $e$ uses the
ordinary relative group in degree 198. The other test uses a
two-cell source in degrees 184 and 185.

## The comparison of kernels

Exactness identifies $D(K)$ with the image of
$$
 [\Sigma K,P[12,13]]\xrightarrow{\delta}[K,P[14,21]] .
$$
Both $\eta$ and $\alpha$ induce zero in mod-two cohomology. Thus
their suspended products on the group on the left vanish on the
first layer 12 and are represented by a symbol on layer 13.
The symbol is unique since the ordinary first scalar differential
is zero. It is computed by the primary finite-source operation.
The attaching two-cell formula is used for the Moore source.
Naturality identifies the products on $D(K)$ with the connecting
images of these symbols.

In detail the [primary columns](../prime2-dec20/identities/adjacent.md#consequence-for-the-adjacent-order-four-counts)
are
$$
 \begin{array}{c|c}
 \text{operation on the input at 12} &\text{columns in }X_{13}\\ \hline
 e\text{ on }Y_{12}&32,0\\
 \alpha^*\text{ on the bottom in }U(185,12)&24,38,20,4,0 .
 \end{array}
$$
A top contribution after pinch uses $\sigma^2$, so contributes
zero to the one-step column. Both inputs in the first line lift
through 13 by [the degree-199 comparison](../13-prime2-filtration17.md#the-third-differential-from-degree-199).
The four nonzero columns in the second line have representatives
through 13 by [the Moore inputs for transport](../prime2-dec20/transport17.md).
For this use it is enough that the four displayed pure bottoms
there represent Moore second-page classes. The map $A$ in that
comparison restricts on the bottom of its source to the suspension
of $\alpha$. Higher corrections in the input cannot change the
values because a product on a single layer is zero.

Together the columns span the whole hyperplane with first bit
zero. The remaining unit 1 lifts over the tail and hence gives
zero under the connecting map. Consequently $L$ equals the
entire image of the connecting homomorphism
$$
 X_{13}\to\pi_{199}P[14,21],
$$
or equivalently the kernel of $\pi_{199}P[14,21]\to\pi_{199}P[13,21]$.
In particular $L$ is elementary. The directions 4 and 16 lift
through 21 by [§68](../68-rank21/#normalization-through-21).
Since the span of the four nonzero Moore columns contains both
directions, its image has rank at most two.

## The dimension

The dimension of the connecting image is the codimension of the
symbols lifting from 13 through 21. Through 20 the only loss
from 13 is the one detected by bit 8 in
[§45](../45-no15/#the-same-functional-detects-the-obstruction-and-the-jump)
and [§71](../71-unit2/). Indeed the earlier targets through 19
are exhausted by the six arrivals of the
[adjacent count](README.md#counting-the-dimensions). The other
five have sources after 13. Both ranks at 20 are already taken
by sources after 13 by [§57](../57-moore/survival.md).
At 21 the image from 14 onwards is exactly the one line by
[§68](../68-rank21/#normalization-through-21) and
[§60](../60-targets15/#saturation-through-grade-27). Thus there
are $r-1$ further losses from 13. This gives $\ell L=r$.

The first Moore column 24 already contributes a nonzero direction
by its bit 8. The other two possible generators can be taken from
the column 38 and the right product on the sphere input
$S^{198}$. They both restrict to zero through 20. Therefore another
description of $r-1$ is the rank of $L$ in the kernel of
projection through 20, that is, the dimension of the intersection
of $L$ with that kernel. No rank of a previously unevaluated
product is asserted here.

## Interaction with doubling in the finite cokernel

Use $C,B,K$ as in the [finite cokernel](cokernel.md), and let
$L_0$ be the kernel of the restriction of $L$ through 20.
There is a surjection
$$
 p:C\longrightarrow L_0
$$
with kernel $B+\langle v\rangle$, where $\rho(v)=20$ and $2v=0$
as in that calculation. Indeed project the connecting representative
to layer 21 and include that layer in $P[14,21]$. Its projection
through 20 is zero. The only images at 21 from sources starting
at 14 are the line 20. Thus the map has image of dimension $r-1$.
That image belongs to $L$ because the sources can start at 13.
This also follows directly by taking the connecting image of
their restrictions through 13. The dimension of $L_0$ is $r-1$,
proving the assertion.

Let $L_e=eD(S^{198})$, $L_\alpha=\alpha^*D(M^{185})$.
Then
$$
 \boxed{2p^{-1}(L_e)\subseteq K,\qquad
          \ell(2(C/K))\le\ell(L_\alpha)-1.}
$$
In particular, if $4C\ne0$ then $\ell(L_\alpha)=2$.

It is enough to prove the inclusion. If $L_e=0$, it follows from
$2B\subseteq K$ and $2v=0$. Otherwise use a representative of
the column 32 in the prefix through 20. Choose a relative bottom
starting at 13, with the zero next coordinate used in the
[normalization of §61](../61-unit32/#prescribing-the-first-two-grades).
For clarity, this normalization works at the finite cutoff.
The symbol 32 lifts through 20 by the count above. Compare a lift
with the prescribed restriction through 17. Their difference starts
at 14 with a third cycle. Every such symbol lifts through 20 by
[§60](../60-targets15/#saturation-through-grade-27) on the
three-dimensional subspace there and by the other two
[normalizing classes of §68](../68-rank21/#normalization-through-21).
Subtracting its lift gives the prescribed restriction through 14.

Now the [chosen null of §61](../61-unit32/#a-chosen-null-through-17)
uses only the bottom through 17. It shows that twice this
representative vanishes through 17. The double also lifts through
21 since the next obstruction of a class through 20 is in an
elementary layer. Hence this double has a representative starting
in layer 18 and lifting through 21. Its first symbol is a third
cycle, so [§60](../60-targets15/#saturation-through-grade-27)
supplies a lift of that symbol through 27. Subtract it. At 19
[every symbol lifts through 27](../57-moore/survival.md).
Subtract the next lift as well. The double modulo the image from
27 now belongs to $K$. Together with the kernel calculation this
proves the inclusion.

Finally $L_e\subset L_0$, and the other summand $L_\alpha$ has
one dimension visible through 20. Therefore
$\ell(L_0/L_e)\le\ell(L_\alpha)-1$. The map from $C$ into $C/K$
given by doubling factors through $L_0/L_e$ by the inclusion just
proved. This gives the second bound. If $2(C/K)=0$ then
$4C=0$ since $2K=0$.

## Two coordinates of the sphere product

On $L_0$ read $[j]$ by projecting its representative in $C$ to
$Y_{21}$ and taking the dot product with $j$. This is well defined
for $j=1,2,8$, since each test vanishes on the line of mask 20.
We have
$$
 \boxed{[1]L_e=[2]L_e=0,\qquad
 r=3\ \Longrightarrow\ [2](L_\alpha\cap L_0)\ne0.}
$$

First consider the maximal rank assumption. The image of $C$ in
$Y_{21}$ is then three-dimensional. It is disjoint from the
[coordinate plane on 1 and 2](../49-targets/#grades-20-through-37).
Projecting onto bits 4, 8 and 16 thus gives an isomorphism.
On all these connecting classes
[the sum of the four bits in mask 30](../55-joint21/#cost-of-three-incoming-directions)
is zero. Therefore the vector projecting to mask 8 has mask
10 or 11. In particular $[2]L_0\ne0$. As
$L_0=L_e+(L_\alpha\cap L_0)$, it remains to check the two zeros
on the sphere product.

Use the [basis and signed comparison of §67](../67-chi/#common-coordinates).
In that basis unit 1 at $X_{15}$ is the original mask 65.
Take the lift of the column 32 through 20 with zero next coordinate
as in the preceding section. The choice in this signed comparison
can be made directly. The symbol lifts through 20 and there is no
successor of $X_{13}[32]$ in $X_{14}$ or $X_{15}$.
For the two inputs $X_{13}[32],X_{15}[64]$ the checker repeats the
[normalization of §61](../61-unit32/#prescribing-the-first-two-grades)
in this basis. The only nonzero scalars in their upward closure
through 17 are one from each to $Y_{17}[8]$, with no intermediate
cells on any tested interval. Thus the two inputs give a lift
through 17 with zero coordinate at 14.
The difference with the lift through 20 can be adjusted at 14 as above.

The [signed check](eta.hpp) keeps $X_{13}[32]$ and all corrections in
stem 200 at grades 15 through 20. For the first two projections
the only nonzero scalars are

| Output | Inputs with scalar one |
|---|---|
| $Y_{17}[8]$ | $X_{13}[32],X_{15}[64]$ |
| $Y_{18}[64]$ | $X_{15}[128]$ |

Hence the two coefficients at 15 are 1 and 0 respectively.
The final projections use the following lists, summing the
outputs within each list.
$$
 \{Y_{21}[2]\},\qquad
 \{Y_{21}[1],Y_{20}[1]\}.
$$
In each projection the entries on $X_{13}[32]$ and $X_{15}[64]$
sum to zero. All other allowed inputs have zero entry separately
after omitting $X_{15}[128]$. The checker verifies that every
interval used is direct or empty. In each projection the contributing
inputs are an antichain, and so are the outputs. Thus the
[common projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
applies separately to each list. To use the same two coefficients
at 15, choose a single null off the permitted inputs through 15.
There are no successors from the initial unit into either input
layer there. Having determined the zero on unit 128 we may include
it among the discarded factors in both final projections. The
term at 20 is zero by the given lift. This proves the asserted
vanishing for $L_e$.

The verification uses the exact input and hypotheses of
[§67](../67-chi/#replay), including the transformed primary
matrices, ordinary charts, signed equations and Boolean reductions.
Run `python3 -B math/74-outgoing/eta.py` for the two projections.

### A two by two matrix

In fact $([2],[8])$ embeds $L_0$ into $\mathbf F_2^2$. If both
coordinates vanish, equation $[30]=0$ makes bits 4 and 16 equal.
Subtracting the line 20 then leaves at most bit 1, excluded by §49.
This proves injectivity.

Take $y_e$ to be the sphere product and $y_\alpha$ the product of the
Moore input with column 38. As shown above these generate $L_0$.
Set $h=[8]y_e$, $f=[2]y_\alpha$, $q=[8]y_\alpha$. We obtain
$$
 \boxed{r=1+\operatorname{rank}_{\mathbf F_2}
   \begin{pmatrix}0&f\\ h&q\end{pmatrix},
   \qquad r=3\ \Longleftrightarrow\ h=f=1.}
$$
In particular $h=\ell L_e$. For $f=0$ the two products together
give at most one dimension in $L_0$, whatever their separate ranks.
For $f=1$ they give $1+h$. Thus the single test $f=0$ would suffice
to delete the three pairs requiring $r=3$, while $f=1$ would delete
the six pairs requiring $r=1$.

There is one more conditional test. If $f=0$ and $[1]y_\alpha=1$,
then $r=2$ and $h=0$. Indeed the nonzero $y_\alpha$ must then
generate all of $L_0$, whereas the sphere product is killed by
$[1]$. This alternative would leave 40 pairs.

### A lower bound for the doubles

There is also a consequence in the
[finite cokernel](cokernel.md#bounds-from-the-filtration-of-the-obstruction-group).
Namely
$$
 \boxed{\ell(2C\cap K)\ \ge\ \ell(2B)+\ell L_e.}
$$
Indeed $z\mapsto 2z$ on $p^{-1}(L_e)$ induces a map from $L_e$ to
$(2C\cap K)/2B$ by the preceding section and $2v=0$.
For a nonzero direction in $L_e$ the first two bits vanish.
The cycle equation $[30]=0$ and the quotient by the line 20
leave just masks 24 and 12. Neither is possible for an element
of $C$ killed by two. Its connecting image in
$\pi_{199}P[21,27]$ would then extend over the Moore source,
contrary to [the two Moore exclusions of §66](../66-hidden19/sigma.md#two-values-on-the-cone-of-sigma).
If $2z\in 2B$, subtracting a suitable element of $B$ would give
precisely such an element of order two. This proves injectivity.
For $r=3$ the right side is at least one.

## A double-suspension test on the first product

Use the functorial mod-two resolution and the comparisons for
[left composition](../62-lambda/postcomposition.md),
[the two primary columns of $J$](../prime2-dec20/projective/p2178.md)
and [finite images](../66-hidden19/#retaining-three-layers).
On the image group containing $L_0$ there is a double suspension
$E^2$ into the corresponding relative group for the five-sphere.
It satisfies
$$
 E^2 L_e=0,\qquad
 r=3\quad\Longrightarrow\quad
 \dim\ker(E^2|_{L_0})\ge1,\qquad
 \dim E^2 L_0\le1.
$$
Here the last inequality holds for all $r$.

To specify the image group, use the notation
$Q(c;a,b;d)$ of §66 with a sphere source in the indicated degree.
The group at the output is $Q(14;15,21;22)$ in degree 199.
It is a subgroup of $\pi_{199}P[14,21]$. Indeed every element
of $L_0$ is supported on the last layer and its representative
lifts farther as a connecting class. If a given representative
starts earlier, take a null through 20 and lift off those layers
while retaining the lift through 22.

Take $u$ in degree 199 over $[12,14]$, as is possible for both
primary inputs of $e$. Its connecting class $t$ in degree 198
defines an element of $Q(14;15,21;22)$. This construction is
natural on the class of $u$ in $Q(11;12,13;14)$. Changing the
lift on layer 14 contributes zero after adjoining that layer
to the output, and a connecting image from 11 has zero further
obstruction. Thus both groups and this homomorphism transfer
across the page-two comparisons by §66. The products $et$ span
$L_e$. For the map $J$ given by suspension followed by left
composition with $\eta_3$, one has $Jt=0$ in the same image group.
In fact $J$ on the initial image group with cutoffs
$(11;12,13;14)$ is zero. It raises filtration by one, and both
primary columns from 12 vanish. Changes on layer 13 contribute
nothing through 13. Use here the unshifted natural map obtained
by forgetting the filtration improvement. Naturality of the
connecting map now gives $Jt=0$.

For completeness, the identity $E^2 e=E^2 J$ holds on these
finite images. In the functorial resolution the suspension
comparison comes from the natural maps
$S^k\wedge T_j X\to T_j(S^k\wedge X)$ obtained by simplicial
enrichment. Equivalently extend linearly in the $X$ variable
for each value of the sphere parameter and iterate. These
maps respect products of parameters and are natural in maps
of the sphere parameter. All statements pass to relative
fibers by the based path model. In particular the two composites
on $S^3\wedge T_j(S^3)$ are computed by the same parameter map
$\eta_2:S^3\to S^2$. On a representative of a homotopy class
this is precisely suspended right composition. Moving the
suspensions past $\eta_3=\Sigma\eta_2$ instead gives double
suspension of $J$. Any sign from interchanging spheres has no
effect since the right product is killed by two.
It follows that $E^2 et=0$. Since $L_0/L_e$ has dimension at
most one, the claims follow.

## Conditional pair counts

Write $h=\ell L_e$, $k=\ell L_\alpha$ and
$t=\ell(L_e\cap L_\alpha)$. The first Moore column survives
projection through 20, while $L_e$ vanishes there. Thus
$t\le\min(h,k-1)$ and $r=h+k-t$. Projecting the
[complete endpoint table](../74-global/signatures.csv) gives

| $h$ | $k$ | $t$ | $r$ | Pairs at most |
|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 1 | 40 |
| 0 | 2 | 0 | 2 | 40 |
| 1 | 1 | 0 | 2 | 40 |
| 1 | 2 | 0 | 3 | 35 |
| 1 | 2 | 1 | 2 | 40 |

Either of the two late products gives a binary test. For $e$ the
test is $h$. For the Moore lift it is $k-1$. If either is zero,
then $r\le2$, excluding $(23,0),(22,1),(21,2)$. If either is
nonzero, then $r\ge2$, excluding
$(33,0),(32,1),(30,2),(28,3),(26,4),(23,5)$.
The two alternatives for a single test are exhaustive, and their
union still gives 49 possibilities. They do not exclude an
individual pair without further information.

The [calculation of the square](../74-global/square.md) gives
$k=1$. The [sphere comparison](../74-global/rank-one.md) gives
$h=0$ in the notation of this table. Only the first row remains.
This local $h$ is distinct from the [high rank](../74-rank/).

Run `python3 -B math/74-outgoing/product-rank.py` after the
endpoint verification to check the counts.

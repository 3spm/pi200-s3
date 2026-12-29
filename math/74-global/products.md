# A common annihilator of the two product images

Use the ordinary, signed comparison, finite-source and convergence
hypotheses of [§66](../66-hidden19/) and [§71](../71-unit2/).
Write $P[i,j]$ for the relative tower on this closed interval.
Use $M^n=S^{n-1}\cup_2e^n$ and abbreviate the layers $U(n,s)$ by

| $n$ | 183 | 184 | 185 | 191 | 192 | 198 | 199 | 200 |
|---|---|---|---|---|---|---|---|---|
| Symbol | $V_s$ | $J_s$ | $L_s$ | $H_s$ | $A_s$ | $T_s$ | $Y_s$ | $X_s$ |

A mask in a symbol denotes a binary column. Applied to a vector,
$[j]$ means the binary dot product with mask $j$. A subscript
on a coordinate below is a power of two.

Use the [two product images](../74-outgoing/product-rank.md).
The rank in [§68](../68-rank21/) satisfies
$$
 r=1+\dim\langle y_e,y_\alpha\rangle.
$$
Here the two vectors are the connecting images of $X_{13}[32]$
and $X_{13}[38]$ in $\pi_{199}P[14,21]$. Both vanish through 20.
They can be read on $Y_{21}$ modulo the line of mask 20.
On that subspace the two coordinates $[2],[8]$ are jointly
injective. Indeed [§55](../55-joint21/#cost-of-three-incoming-directions)
gives $[30]=0$, and the raw cycle space misses the plane on
1 and 2 by [§49](../49-targets/#grades-20-through-37).
The [sphere product test](../74-outgoing/product-rank.md#two-coordinates-of-the-sphere-product)
gives $[2]y_e=0$. We prove
$$
                       [2]y_\alpha=0.
$$
Thus $r\le2$ even if both products are nonzero.

## A coordinate on a relative group

Use the [signed order and ideal projections](../42-two-obstructions/)
in the [product check](product.hpp). In $P[17,21]$ project to
the downward closure of $y=Y_{21}[2]$. Before the last cell this
ideal contains no cells of stem 199 or 200. Inclusion of the
last cell therefore identifies $\pi_{199}$ of this projection
with $\mathbb F_2$. The induced homomorphism vanishes on the
connecting image of $X_{16}$ since no cell of that group reaches
$y$ even after adjoining layer 16. Write $\rho$ for the resulting
homomorphism on the image in $\pi_{199}P[16,21]$ of elements
starting at 17. On a class represented in the last layer it
is just $[2]$.

## The two parts of the Moore class

Let $\alpha:S^{199}\to M^{185}$ be the
[Moore lift of $\sigma^2$](../prime2-dec20/sigma17.md).
Pinching gives $\sigma^2$ and the one-step column of $\alpha$
reads $Sq^{16}$ on the bottom. The suspension of $\alpha$ takes
the Moore input with bottom $L_{12}[2]$ and top zero to the
symbol $X_{13}[38]$.

Choose such an input $v$ on $M^{186}$ through 15 with ordinary
bottom extending through 18. Here is the existence check.
In the [window of §69](../69-incoming/), also setting
$p_{1158}=0$ by [§71](../71-unit2/), use the upward closure
of $L_{12}[2]$. The [bottom check](bottom.hpp) finds no possible
Moore obstruction in stems 184 and 185 through 15. For the
restriction to the sphere there is no possible obstruction
before 18, and the only coordinates there in the closure are
on the plane $J_{18}[16,32]$. This obstruction has a connecting
representative lifting over the tail. The
[ordinary third columns](../45-no15/ordinary.txt) on 16 and 32
are 8 and 0 modulo the second image 16 in $V_{21}$.
Thus the obstruction is on 32 alone. It can be removed by
the second column of $L_{16}[1]$ without changing $v$. Only
existence of this lift is used in the next window.

Take its connecting class
$$
              w=\delta v\in[M^{185},P[16,21]] .
$$
Its composite with $\alpha$ maps to $y_\alpha$ by naturality.
The bottom of $w$ is the image of
$b\in\pi_{184}P[19,21]$, using the longer bottom lift.
The first bit of $b$ is zero by the second test at $V_{21}[16]$.
The columns from $L_{16}[8]$ and $L_{17}[4]$ are respectively
4 and 18 at $J_{19}$, with zero preceding obstruction.
Their connecting classes become zero on adjoining layers 16
and 17. Hence $b$ can be chosen with initial mask in
$\langle 8,16\rangle$.

Both remaining directions have a uniform factorization.
The two inputs $V_{18}[1],V_{18}[2]$ lift through 20 and have
primary $\eta$ columns 24 and 8. For a suitable sum $t$ use
$t\bar\eta$, where $\bar\eta:M^{185}\to S^{183}$ extends $\eta$.
This class starts at 19 and extends through 21 by the
[one-step shift](../prime2-dec20/transport17.md). Its bottom
has the prescribed symbol. Subtract this bottom from $b$,
taking the lift off 18 first. The difference starts at 20 and
is killed by two in $P[20,21]$ because $h_0$ on $J_{20}$ is zero.
Extend this difference over $M^{185}$ and denote the extension
by $d$. The primary $\alpha$ column on $J_{20}$ is supported
on $Y_{21}[16]$. In particular $\rho(d\alpha)=0$.

The term $t\bar\eta\alpha$ also vanishes under $\rho$.
For this term work first in $P[18,21]$ with all the last layer
except $y$ projected out. The sphere class $t$ extends there,
since the last cell has stem 199. Its composite with $\bar\eta$
agrees with the image of the chosen shifted product through 21
since $[M^{185},\Sigma^{199}H\mathbb F_2]=0$.
Now project to the ideal of $y$. Use the
[dual factorization](../prime2-dec20/late24.md#the-last-mixed-calculation)
of the stable sphere map, up to sign,
$$
     \bar\eta\alpha=\pm\alpha^\vee\widetilde\eta,
  \qquad S^{199}\xrightarrow{\widetilde\eta} M^{198}
                       \xrightarrow{\alpha^\vee} S^{183}.
$$
The restriction of $\alpha^\vee$ on the bottom is $\sigma^2$.
The bottom of $t\alpha^\vee$ is zero through 20, since both
inputs have $\sigma$ column 2 at $U(190,19)$ and its next
$\sigma$ column is zero. There is no bottom contribution on
the last cell either. Thus $t\alpha^\vee$ is a pinch in this
ideal. No cell of stem 198 from 18 through 20 reaches $y$.
The last layer of the ideal has only $y$. Hence the pinch
and the projected product are zero.

By exactness of the Moore cofibration, after these subtractions
the remaining part of $w$ is a pinch of
$q\in\pi_{185}P[16,21]$. We have reduced the problem to $q\sigma^2$
for **all** such $q$.

## The first factor of the square

The second column into $J_{18}[32]$ forces the bit 1 of $q$
at 16 to vanish. Hence $q\sigma$ starts at 17 with symbol either
zero or 6 in $A_{17}$, depending on bit 16 of $q$.
Take a lift $v'$ of $U(189,16)[16]$ through 21. The signed
check finds only direct zero obstructions in its upward closure.
Its $\nu$ column is 6. Subtract the corresponding multiple of
$v'\nu$ and lift off 17 to obtain
$p\in\pi_{192}P[18,21]$. In $P[16,21]$ we have
$$
                   q\sigma^2=p\sigma
$$
by [the relation $\nu\sigma=0$](../prime2-dec20/degrees/hopf/hopf.md).

Let $a$ denote the symbol of $p$ at 18. Then
$$
         a_1=a_2,\qquad a_4=a_8,\qquad a_{128}=0 .
$$
To see this, attach **one** cell by
$(\sigma,\nu):S^{192}\longrightarrow S^{185}\vee S^{189}$,
with the second component omitted when the subtraction is zero.
On the wedge take $q$ and the indicated multiple of $-v'$.
The single top obstruction represents their product difference,
so the cancellation at 17 uses one choice of null. Project to the
cells of $A_{17}$ and the five tested cells of $A_{18}$.
On the first sphere the possible inputs are
$L_{16}[2,4,8,16]$ and all of $L_{17}$. On the second the
only possible initial unit is $U(189,16)[16]$. Any change of its lift in
$U(189,17)$ has primary $\nu$ column zero on the five tested
cells. Each set of tested inputs and outputs is an antichain
and the intervals are direct or empty. The corresponding
$Sq^8$ and $Sq^4$ coefficients give the three equalities
after the subtraction, with all corrections allowed.

In more detail, the obstruction to extending the map on the
bottom sphere over its Hopf cone is its product. A null on an
earlier output can change the displayed symbols only by a
connecting image from an earlier layer. Lifting off 16 changes
the symbols at 18 at most by the second image of $U(193,16)$,
which is on mask 348 and satisfies all three equations as
well. Lifting off 17 adds no first boundary. Equivalently take
the cone computations with the constant null on the extra cell
at 16 and cancel the two equal symbols at 17. Changes by
first boundaries are zero in this minimal tower.

The conditions for $p$ itself give two more tests. The coordinate
$H_{20}[32]$ gives $[25]a=0$. The coordinate $H_{21}[2]$ forces
bit 1 of the input correction at $A_{19}$ to vanish. Then
$H_{21}[4]$ gives $[463]a=0$. The [check](product.hpp) uses
direct or empty intervals between the participating antichains
and allows every correction at 19. Thus the possible symbols
are contained in the four-dimensional space
$$
                 a\in\langle19,28,32,320\rangle.
$$

## A cancellation rule on a Hopf cone

We give the rule used to evaluate the second factor. Use the
[binary operation lifts and section $u$](../23-prime2-compression/compression.md)
of the signed pair algebra. Project a compressed diagram to a
single last cell. Suppose its intervals from the initial column
have height at most two. Write $D_i$ for the row to a middle
cell $i$ and $B_i$ for the operation from $i$ to the last cell,
and write $W$ for the residual pair entry including direct
entries. These are binary lifts for $B_i,D_i$ and ordinary
operations for $W$.

Group occurrences of identical last operations in the same
degree. For a binary input column $a$ form
$$
                    z_B=\sum_{i:\,B_i=B}D_i a
$$
with coefficients modulo four. Suppose every $z_B$ is even
and changes of the middle nulls have zero effect on the cone
coordinate. Then for the cone of $\sigma$ the answer is the
coefficient dual to $\xi_1^8$ in
$$
           W a+\sum_B\mathcal A(B,z_B),
       \qquad \mathcal A(B,z)=B\,u(z)-u(Bz).                  \tag{1}
$$
For clarity, the cone test uses the lift on the original
sphere. In the application all the first operations have
degree at most three, and the last operations have degree
at least six. The nulls on the bottom sphere are therefore
usable on the cone. Indeed the relative extension obstructions
for these first nulls would have to be in the degree of the
top cell, eight above the bottom. For a scalar first operation
one uses the null on the **sum** of inputs, supplied by the lift.

To prove (1), insert $a$ before the first matrix in the stable
two-null formula, using right linearity of the section.
Let $F$ fold the middle factors with identical last operations.
Each column of $F$ is a single coordinate inclusion. The lifted
last row factors as $B=B'F$ with one copy of each operation in $B'$.
This factorization introduces no extra comparison track. Indeed,
restrict the compositor $c(B',F)$ to any coordinate inclusion
$\iota_i$. Both $\iota_i$ and $F\iota_i$ are inclusions, so
associativity and the
[normalization on inclusions](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/work/differentials/tracks.md)
give the identity on each restriction. The restrictions detect
tracks. Thus the corresponding intermediate nulls can be added
before applying the common last operation. The section of
the whole lifted product is the sum of $u(Bz_B)$ since
each $z_B$ separately has reduction zero. In the folded
factor take $u(z_B)$ as the first null. Any difference from
the given sum of nulls is invisible by the stated independence.
The discrepancy is exactly the left correction in (1).
This argument only needs the reductions of the **grouped**
right factors to vanish. In particular it allows individual
paths whose Steenrod products are nonzero.

## The second factor of the square

Apply this rule to $p\sigma$ on the ideal of $y$ starting at 18.
The possible middle cells above $A_{18}$ have stems 191 to 194.
There is no other last output on this ideal. Every cell of
$A_{19}$ or $A_{20}$ reaching $y$ has a direct edge with
$Sq^8$ coefficient zero. Hence a middle choice of null is
invisible. More explicitly, for first degree $d$ the difference
is in $\widetilde H^{192+d-1}(C_\sigma;\mathbb F_2)$, with
$C_\sigma$ the cone with cells 192 and 200. For $0\le d\le3$
only $d=1$ is possible. In this case the corresponding entry of
$B'$ acts on the bottom by precisely the zero $Sq^8$ coefficient.
The same direct-edge test disposes of corrections in $A_{19}$
or $A_{20}$ outside the middle. This can also be seen by
lifting the original sphere class from the upward closure of
$A_{18}$ in the ideal, allowing all later cells of stem 192.
After projection the only contributing input cells beyond
the initial ones are direct to $y$.

Here is the path computation. Write an operation as
$(d,m)$ for its degree and the mask of its Milnor indices,
numbered from zero. For each last operation the table gives
the masks of the **reduced** first operations on the indicated
input units, after summing all occurrences of that last
operation. A blank entry is zero.

| Last operation | 1 | 2 | 8 | 16 | 64 | 256 |
|---|---:|---:|---:|---:|---:|---:|
| $(9,26)$ | 1 | | 1 | 1 | | |
| $(8,10)$ | 1 | | 1 | 1 | 1 | 1 |
| $(7,10)$ | | 1 | 1 | 1 | 1 | 1 |
| $(7,5)$ | 1 | | 1 | 1 | | |
| $(7,15)$ | | | | | 1 | 1 |
| $(6,4)$ | 2 | 2 | | | | |
| $(6,1)$ | 2 | 2 | | | | |

The omitted input units have no middle paths. The first
operations in a row have degree nine minus the last degree.
Each row vanishes on all four generators $19,28,32,320$.
The unreduced sums matter for (1). The checker uses the
individual binary lifts before folding, takes the bit of
weight two of every resulting coefficient, and applies
the signed action on the lift of two. The $Sq^8$ coordinate
of the result is zero in all sixteen cases. For positive
first degree this also follows from primitivity of $\xi_1^8$,
since the action is a product of two positive-degree
operations. The scalar case uses the absence of $Sq^9$ in
the last operation of degree nine. Finally the residual
$Sq^8$ coefficients sum to zero on every permitted input
by the signed equations. We have proved
$$
                \rho(q\sigma^2)=\rho(p\sigma)=0 .
$$

## Returning to the rank

The whole composite $w\alpha$ in $P[16,21]$ can be represented
starting at 19. The two terms involving a Moore extension
start at least at 20. The only possible symbol at 19 of
$p\sigma$ is 8 by the primary columns on $A_{18}$.
Remove it if necessary by the
[third image from 16](../31-prime2-degree73/). The resulting
symbol at 20 is a raw cycle since the original connecting
representative lifts over the tail, and a null through 19
can be used while retaining that lift. Both dimensions of
the [raw cycle bound at 20](../60-targets15/#a-rank-shared-by-29-and-31)
are incoming from 17 and 18 by [§57](../57-moore/survival.md).
Remove those as well. These changes preserve the class in
$P[16,21]$, hence preserve $\rho$. We now have a last-layer
representative with bit 2 zero. Mapping into $P[14,21]$
preserves the test, since the ambiguity at the last layer
is the line of mask 20 by [§68](../68-rank21/).

This proves $[2]y_\alpha=0$, as required.

## Replay

    python3 -B math/74-outgoing/eta.py
    python3 -B math/74-global/bottom.py
    python3 -B math/74-global/product.py

The first test uses the comparison of [§67](../67-chi/). The
second uses the input of [§69](../69-incoming/) with the
known third parameter of [§71](../71-unit2/). The last
uses the [§45](../45-no15/) primary and chart inputs restricted
to stems 182 through 205 and grades 11 through 22, with
primary degree 21 and widths $18,17,15,13,11,9$. It uses
the same known second parameters, the value from §71 and
the [signed equation refinements of §67](../67-chi/#replay).
The test on the sixteen symbols includes all incidences,
even carries and residuals, without estimating any individual
unresolved differential.

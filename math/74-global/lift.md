# The class whose obstruction can change the rank

Use the ordinary tower, stable comparison, signed and finite-source
hypotheses of [the first restriction](../74-theory/b14.md), and the
finite products of [the grade-12 calculation](delta67.md). Write $B$
for the comparison $U(n,s)\to M(n-4,s-1)$ to the stable mod-two
Moore spectrum. In this calculation $B$ denotes a map. The quantity
$r$ is the rank of the incoming image at $Y_{21}$ from grades
13 through 19 in stem 200.

In the original signed coordinates of [the parity calculation](parity.md)
it suffices to consider the **single** two-grade prescription
$$
                M(196,14)[8],\qquad M(196,15)[0].
$$
Equivalently one may use the right $\eta$ product on
$M(195,13)[16]$ lifted through 15. Any extension of this product
through 19 has the same obstruction pairing at $M(195,20)[25]$.
If the pairing is zero, then $r=1$. A nonzero pairing in the stable
tower alone would still require identifying the ordinary image.
The [transition calculation](../74-theory/transition.md) and
[five mixed equations](bridge.md) show that this prescription
occurs with coefficient zero for the particular $Bx$ below.
This is what [settles the rank](rank-one.md) without evaluating
a general sixth differential.

## Ordinary lift and the comparison at 21

Let $x$ start with $X_{13}[32]$ and lift through 20 with zero
coordinate at 14, as in [the product calculation](../74-outgoing/product-rank.md).
We may require the next coordinate to be precisely $X_{15}[64]$.
Indeed the two units 32 and 64 give a lift through 18. Their only
scalar entries through that cutoff are the equal columns on
$Y_{17}[8]$ and $Y_{18}[32]$, on direct intervals with incomparable
inputs and outputs. There is no arrow from the first unit to any
correction at 14 or 15. Comparing the two lifts gives a difference
from 15 on a third cycle. [Every such cycle lifts through 27](../57-moore/survival.md).
Subtract its lift. All choices made here preserve the obstruction
modulo the line $Y_{21}[20]$.

By [the rank formula](square.md) and the
[product constraints](../74-outgoing/product-rank.md), the obstruction
of $x$ at 21 is zero modulo this line if $r=1$ and is 24 modulo
this line if $r=2$. The primary comparison gives
$$
        B(20)=0,\qquad B(24)=B(12)=20\quad\text{in }M(195,20).
$$
In particular the test $[25]$ reads $r-1$ on this comparison.
Use the image of $x$ through 19 with a lift through 20 and take
the obstruction at 21 modulo first boundaries, as in
[§66](../66-hidden19/#retaining-three-layers). This gives a
representative for $Bx$ through 19 with precisely the indicated
obstruction at 20 in the minimal tower. Connecting changes have
zero further obstruction. The first boundary on this sphere
source vanishes in the minimal Moore resolution.

## Matching the lift through the next layer

Put $D=S^{198}$, $P=D\cup_2 e^{199}$, $A=S^{200}$ and take a
coextension $f:A\to P$ of $\eta$. Use the ordinary class $m$ on
$P$ with bottom $t=T_{14}[16]$ and top $y=Y_{12}[1]$ through
15. The bottom $t$ extends through 16. The scalar obstruction
of $y$ at 16 is $T_{16}[1152]$, and the $Sq^1$ entry of $t$
there is $T_{16}[1024]$. Their sum leaves 128.

We have $mf=x$ through 15. To see this use the cone of $f$.
The $Sq^2$ entry of $y$ gives $X_{13}[32]$. The degree-three
entry of $t$ gives $X_{15}[64]$. Indeed $Sq^2 Sq^1$ on the
bottom of the cone hits its top and $Sq^3=Sq^1 Sq^2$ vanishes,
so this reads the second Milnor coefficient in degree three.
There is no intervening input from the output at 13. These are
the only entries on the last cell up to 15, and the bottom and
top inputs defining $m$ are incomparable.

Use [the relative obstruction on the cone](cone.md) with
$c=11$, $a=12$, $l=15$. Its value at 16 on the two cells of
$C=S^{198}\cup_\eta e^{200}$ has bottom $T_{16}[128]$ by the
preceding obstruction to extending $m$. Its top can be arbitrary
in $X_{16}$. On the two cells the primary comparison vanishes
on the specified bottom, on all of $X_{16}$ and also on the
$Sq^2$ entry from that bottom to the top. The last check is
needed because $C$ has a nonzero operation between its cells.

Consequently in the stable comparison, after adjoining layers
down to 10, there is a map $m'$ on the Moore source through 15
satisfying all three conditions below.

* It agrees with the image of $m$ through 13.
* Its restriction to the bottom agrees with $Bt$ through 14.
* Its composite with $f$ agrees with $Bx$ through 15.

Here and below the four-stem shift on the source is implicit.
A choice in the last layer for the bottom is immaterial. One can
change it by an arbitrary layer-15 class on the Moore source,
with no effect on the composite. This simultaneous conclusion
uses the relative obstruction. A comparison only of leading
symbols on the two spheres would lose the grade-15 information.

## The bottom correction

Choose a representative $b$ for $Bt$ through grade 15 starting
at 13, using $Q(13;14,15;16)$ on the ordinary side. Its initial
symbol is zero or 512. There is a further constraint from the
right product. On $t$ the only $Sq^2$ entry through 16 is
$Y_{16}[64]$. Its primary image under $B$ is zero. Thus by the
shifted comparison of §66 we have
$$
                      b\eta=0\quad\text{in }Q(13;14,15;16)
$$
on the stable side. In this use of the comparison the ordinary
product starts at 16 and lifts through 17. Take its image group
at the single symbol 16 before adjoining the earlier layers.

The unit 512 has no successors in the relevant input and output
stems through 15. The only nonzero $Sq^2$ columns from
$M(194,14)$ to $M(195,15)$ are
$$
         1\mapsto 2,\qquad 16\mapsto1280,\qquad
         32\mapsto292,\qquad 64\mapsto256 .
$$
The incoming columns from $M(196,13)$ are $105,104,104,72,0,0$.
Their span intersects the span of the four displayed columns
trivially, and the latter are independent. The symbol of $b$ at
14 is therefore supported on units 2, 4 and 8. All three have
zero $Sq^1$ column. Extend $b$ over the Moore source with zero
top inputs, using the direct entries through 15. On composition
with $f$ this extension contributes only a possible bit 2 at
$M(196,15)$, from unit 4. The degree-three columns on the other
two inputs vanish.

## The part coming from the pinch

Subtract this extension from $m'$, matching the bottom also in
its last layer. The result factors through the pinch of a class
$v$ in stem 195. We may take $v$ to begin at 11 since $m'$
vanishes on layer 10 and the pinch is injective on single layers.
Its symbol at 11 lies in $\langle4,8\rangle$. Indeed at 11 the
comparison is the primary map on the pinched $Y_{12}[1]$ in
[the first restriction](../74-theory/b14.md), up to the first
boundary for the two-cell source. This boundary has only the
possible unit 4, by the $Sq^1$ columns from $M(195,10)$.

Use [the removal of the first two grades](../74-theory/b14.md#removing-the-first-two-grades)
on $v$. The argument uses only its extension through 15. Subtract
the [class with zero eta product](delta67.md) as necessary to
remove unit 16 at 12. The calculation of the
[right product](../74-theory/b14.md#the-right-product) now
applies. Its test excluding 64 at 14 uses the lift of $Bx$
through 19 and allows every correction at 15. Removing unit 16
at 14 by the connecting change there leaves the simultaneous
prescription
$$
              M(196,14)[8t'],\qquad M(196,15)[2u],
              \qquad t',u\in\mathbb F_2 .
$$
This includes the bottom correction just computed.

For clarity, equalities on an interval enlarged at its lower end
suffice here. If the representative through 15 has been moved
up to 14, the discrepancy with the original comparison is a
connecting change on adjoining the lower layers. Such changes
extend through the tail. Equivalently a representative of $Bx$
through 19 vanishing through 13 can be lifted off those layers,
and its restriction through 15 adjusted to the specified one by
a connecting class. Its obstruction at 20 is unchanged.

The [test $\Gamma$](parity.md) reads zero on the first unit
and one on the correction. Therefore $u=0$. If $t'=0$ the
[earlier images](parity.md#the-quotient-at-20) have pairing
zero, which settles the implication in that case. If $t'=1$
the two symbols agree with the $\eta$ product on
$M(195,13)[16]$ in the original signed basis, with no other
initial input. Two choices agreeing through 15 differ by a
class from 16 onwards, whose obstruction is annihilated by
$[25]$. This proves the stated reduction to a single product.

## Replay

Run the [comparison and signed driver](lift.py) from the
repository root, together with the linked checks.

    python3 -B math/74-global/lift.py

The driver keeps three successive comparison blocks in the
[primary solver](../../data/resolutions/baer/compare.cc). In the
chosen ordering these are precisely the degree-zero, one and two
coefficients, each having a single operation per generator pair.
Only the output selection changes. The [signed tests](lift.hpp)
read the ordinary prescription and the stable bottom columns.

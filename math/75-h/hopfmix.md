# The mixed correction at 25

Use the [primary Hopf comparison](../74-theory/j34.md#primary-comparison-and-replay)
and the ordinary and stable signed towers of [§33](../33-secondary/)
and [§41](../41-incoming37/stable.md). Write $F=\sigma H$,
$U(n,s)$ for the ordinary layer in absolute degree $n$ and
$S(k,t)$ for the stable layer in stem $k$. We use the original
coordinates, with $Y=U(199,-)$ and $Z=U(201,-)$.

Write $F_0$ for the primary operation matrix from $U(-,s)$
to $S(-,s-1)$ and $F_1$ for the next operation matrix, from
$U(-,s)$ to $S(-,s)$. For a pair of cells
$U(n,s),S(k,t)$ the operation degree is $k+5-n$. A subscript
in parentheses on an operation denotes a zero-based Milnor
coefficient. All identities below hold jointly, before choosing
values of any free parameters.

On the [Moore representative](v22.md) the auxiliary null at
$Z_{25}[2]$ gives the following cancellation.
$$
\boxed{
  F_1(Z_{25}[2],S(196,25)[2])
  = [Sq^2] F_0(Y_{26}[3],S(196,25)[2]).
}
\tag{1}
$$
More generally let $p$ be the mask of the top obstruction at
$Y_{26}$ in [the product lift](v22.md#continuing-the-product)
and $r$ its bit 2. Its bit 8 is zero. The primary comparison
to the displayed output vanishes on $Y_{26}[1,4,16,32]$. Thus
the right side of (1) with $p$ replacing 3 is $r$ times the
original right side. The auxiliary correction there is precisely
$r Z_{25}[2]$, so the sum of those two contributions vanishes.
This statement leaves open the separate bottom coordinate in
the [stable product test](eta20.md) and any mixed contribution
from the bottom obstruction at $T_{25}[16]$.

For the auxiliary term in (1) take a representative starting on
$Z_{25}[2]$ and restricted through 26. Its stabilized Hopf
symbol at 24 vanishes. The test at 25 is exactly the scalar in
(1). Indeed the primary comparison on $Z_{26}$ vanishes there.
There is no primary two-arrow path through an intermediate
cell between the indicated input and output, since a primary
ordinary or stable arrow has positive operation degree and the
total degree for this comparison is zero. Thus the secondary
operation reads the coordinate directly on the sphere, without
a choice of an earlier nonzero null. The other term in (1) is
the cross entry from the Moore top to the auxiliary cell.
The map there is the cone of the right product $\eta$ after
collapsing the bottom, so it reads $Sq^2$.

## The comparison equation

Truncate the two towers in the common stable range, using the
[finite stable replacement](../23-prime2-compression/compression.md#stable-layers).
Only two successive arrows on either tower are needed.
Let $d_U,d_S$ be the primary arrows and $V_U,V_S$ their signed
secondary matrices in the section convention of §33. Read the
mixed entry of the three-arrow identity, using one comparison
and two ordinary or stable arrows. In the rows below it is
$$
              d_S F_1 + F_1 d_U = V_S F_0 + F_0 V_U .           \tag{2}
$$
To see this directly, form the filtered mapping cylinder, or
equivalently total the source and target with the comparison as
the off-diagonal arrow. Reindex so that the comparison advances
one step. On two successive steps its mixed track is the
commuting homotopy between $F_0d_U$ and $d_SF_0$ with the
section subtracted. This is $F_1$. On three steps the two ways
of composing the nulls give the secondary identity. Terms from
the tracks entirely on the source and target give $F_0 V_U$ and
$V_S F_0$. In general one must include the correction for the
three primary arrows. For the five pairs used below the checker
finds **no** primary triple path, in any of the orders
$F_0 d_U d_U$, $d_S F_0 d_U$, $d_S d_S F_0$. In particular
the correction is zero with either sign convention for the
totalization. All entries of (2) are then in the mod-two
Steenrod algebra.

One may use the signed diagrams separately on the two towers.
Indeed a change of secondary coordinates on either side
transports the mixed track as well. The calculation below
requires just the ordinary signed equations for the unshifted
secondary entries. It imposes no gauge on them or on the
primary comparison.

## Seven rows

Each number in the last column selects one coefficient, with
index 0 denoting the ordinary square. All masks in the other
columns are single-cell bit weights.

| Input | Output | Coefficients |
|---|---|---|
| $U(195,23)[2]$ | $S(194,24)[1]$ | 0, 1 |
| $U(198,23)[1]$ | $S(194,24)[1]$ | 0 |
| $U(198,23)[4]$ | $S(194,24)[1]$ | 0 |
| $U(195,24)[8]$ | $S(196,25)[2]$ | 0, 1 |
| $U(199,24)[2]$ | $S(196,25)[2]$ | 1 |

Adding the first four rows of (2) gives a second identity
$$
 F_1(Y_{24}[2],S(194,24)[1])
   = [Sq(0,1)] F_0(U(196,25)[3],S(194,24)[1]).
$$
Adding all seven leaves only the single coefficient on the left
of (1). For the right side, the checker groups the terms by the
free labels in the primary comparison, retaining also the constant
term. Each coefficient is a linear expression in one of the
secondary matrices. Reducing them individually gives exactly
the primary operation on the right of (1).

## Replay

Run the following from the repository root.

    python3 -B math/75-h/hopfmix.py

The [checker](hopfmix.py) keeps all primary comparison solutions
of operation degree through 12, using degree 202 and layer 27 as
upper cutoffs. The signed secondary equations through degree 7
use the [ordinary strip](../44-doubling/) on stems 189 through 203
and layers 20 through 28 and the stable resolution on stems
188 through 197 and layers 20 through 27. The stable input retains
stem 198 for intermediate terms, since a last scalar can lower the
stem by one. On the ordinary side
only constant second columns are imposed. The stable side uses
no chart equations.

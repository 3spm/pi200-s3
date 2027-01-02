# Secondary tests on the cones of the three Hopf maps

Use the [signed matrix track convention](../16-prime2-eleven-cells/corrections.md#comparing-the-two-nullhomotopies),
[compression of intervals](../23-prime2-compression/compression.md#coordinates)
and [common placements](../../A_28.md#a28translation). Put
$K=S^n\cup_f e^{n+h}$, where $f$ is a suspension of
$\eta,\nu,\sigma$ for $h=2,4,8$, respectively. Work in the stable
range of the comparison. Write $x,y$ for the bottom and top generators
of reduced mod-two cohomology. Then $Sq^h x=y$. On degree $h$
operations, extraction of the coefficient of the Milnor operation
$Sq^h$ computes the action on $x$. Indeed all decomposables kill $x$
and the dual monomial $\xi_1^h$ is primitive. The indecomposable
quotient is spanned by $Sq^h$ since the squares generate the algebra.

## The correction

For a bottom input at stem $n$ and an output test at stem $n+h-1$
let $W$ be the signed pair entry of degree $h$ on the compressed
interval. Write $A_m$ for the first arrow to a middle factor and
$B_m$ for its arrow to the test. The sum
$R=\sum_m B_m\mid A_m$ uses **left factor first** and is expanded
in the mod-two Milnor basis. Its image under multiplication is zero
by the pair null. Suppose every participating arrow has positive
degree and no degree-$h$ factor contains the term $Sq^h$.
A path with zero first arrow can be omitted with the constant null.
Then the corrected top test on this input, before changes of the
middle null, is
$$
              [Sq^h]W+L_h(R).
$$
Here $(d,i)$ denotes degree $d$ and zero-based Milnor index $i$ in
[the signed algebra](../../data/resolutions/secondary/milnor.py).
Sum the coefficients of precisely the following pairs to evaluate $L_h$.

| $h$ | Pairs |
|---|---|
| 2 | none |
| 4 | $(3,0)\mid(2,0),\ (3,1)\mid(2,0)$ |
| 8 | $(4,0)\mid(5,0),\ (4,0)\mid(5,1),\ (5,0)\mid(4,0)$ |
| 8 continued | $(6,2)\mid(3,0),\ (6,2)\mid(3,1),\ (7,3)\mid(2,0)$ |

For example the two paths
$(6,2)\mid(3,1)+(3,1)\mid(6,2)$ have zero product sum and
correction one. Thus a signed $Sq^8$ entry of one with exactly
these paths gives zero.

## Verification

Let $P_h$ be the binary span of all ordered pairs of allowed basis
elements of total degree $h+1$, and let $\mu$ be multiplication.
For an element of $\ker\mu$ the difference of the two nulls in
[§16](../16-prime2-eleven-cells/corrections.md#comparing-the-two-nullhomotopies)
defines a functional $F$ with values in the top cohomology of $K$.
In fact every right factor kills $x$. A loop at the intermediate
factor for a right arrow of degree $d$ has degree $n+d-1$ on $K$.
For $1\le d\le h$ it can contribute only at $d=1$, where the
left arrow of degree $h$ kills it by hypothesis. Thus the null
and loop conditions hold termwise. One may expand binary lifts
into distinct Milnor terms by diagonal and fold, and identical
pairs cancel by adding their left factors. Additivity on complete
relations now gives the stated linearity.

For positive-degree Milnor operations $b,c,a$ of total degree $h+1$,
write $[z]$ for the binary lift of a Steenrod operation. The bar row
$$
             b\mid(ca)+(bc)\mid a
$$
belongs to $P_h$ since any product of degree $h$ is decomposable
here. Its value under $F$ is
$$
        [Sq^h]\,\mathcal A([b],[c][a]-[ca]),
        \qquad \mathcal A(b,z)=b\,u(z)-u(bz),
$$
by rule (1) of §16, with $u$ the right-linear section. This uses
the signed product before reduction, including the factor of two
and the $Y$ components. The [checker](hopf_pair.py) verifies the
displayed value for $L_h$ on every bar row and computes the ranks.

| $h$ | $\dim P_h$ | Rank of bar rows | Rank of $\mu$ |
|---|---:|---:|---:|
| 2 | 0 | 0 | 0 |
| 4 | 6 | 5 | 1 |
| 8 | 34 | 30 | 4 |

The bar rows lie in the kernel by associativity, so the ranks give
equality with the kernel. This proves $F=L_h$ there. Adding the
loop $W$ in the pair track $u(BA)+W$ gives the claimed test.

## Using several rows at once

As in [the height-two projection](h2.md), restrict to the
predecessors of the tests and then to the upward closure of the
remaining inputs, keeping any previously specified nulls. Use
three successive antichains of inputs, middle factors and tests,
in one signed diagram. For the columnwise rule require that each
bottom input individually lifts over the middle factors and the
path hypotheses above hold on every tested row. For top inputs
with only direct or empty intervals use their scalar columns.
Here the input antichain is taken before adding middle changes.

Choose a lift over the middle factors for each input separately,
with constant null on its zero arrows. The calculation gives its
entire output column by projecting this same lift to each test.
Sum the lifts in the suspended mapping group. Every other middle
choice differs by an image of a map into the product of the
middle factors. At stem $n$ the resulting column is $[Sq^h]B$
and at stem $n+h$ it is the scalar column of $B$. All other
middle factors give zero. In particular a middle factor at stem
$n+h$ with zero first arrow still supplies a scalar change.
Use **one coefficient for this change across all tests**.
This argument avoids adding duplicate first arrows in a binary
lift. When first obstructions cancel only after combining inputs,
the columnwise rule requires further justification.

Run `python3 -B math/75-h/hopf_pair.py` at the repository root.

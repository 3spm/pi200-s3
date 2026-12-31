# The ordinary scalar on the first top unit

Use the signed placement and hypotheses of the
[two-layer comparison](thetak.md), including the marked fibre
for $R$ with its second copy displaced by two layers. Put
$$
 \beta=D(C_{12}[1],L_{16}[2]),\qquad
 h=D(J_{12}[1],L_{16}[2]),\qquad
 g=D(C_{12}[2],L_{16}[2]).
$$
The first and last entries are scalars and the middle entry is
the coefficient of $Sq^2$. We obtain
$$
              h+\beta+g=0,\qquad
              \boxed{\theta=1\ \Longrightarrow\ \beta=1.}
$$

For the first identity use the same marked fibre on stems 182
through 204 and physical grades 11 through 20. Extend the signed
calculation through span five, using widths $15,14,12,10$.
The [ordinary check](thetab.hpp) exports the sum $h+\beta+g$
and the pure matrices at gaps two and three. Identical reduced
labels are given the same name throughout, including in the sum.
A label which itself represents a product may be treated as a
free bit with that name. This relaxes the equations.

Use the [identification of the pure diagrams](thetak.md#the-two-copies-of-the-ordinary-matrix)
on the full strip. It allows these same pure matrices at both gaps
on both blocks. In the [triangular calculation](mixed_scalar.md)
the primary matrix is diagonal. At either gap the unknown new
matrix enters its first equations by the coboundary against this
primary matrix. The mixed part of that coboundary uses only the
mixed part of the new matrix. The same holds for the new gauge
changes. Thus one can keep the mixed solution at gap two and
insert the two copies of the ordinary matrix before solving the
span-four equations. Repeat this at gap three before solving
the span-five equations. This also retains the pure choices
when setting the incidence order for the next step. The
[replay](thetab.py) uses only the unshifted placement and the
resulting equations reduce the exported sum to zero.

Under $\theta=1$ the [cone projection](thetak.md#the-cone-projection)
gives $h=1$ and the [degree-192 calculation](m38.md) gives $g=0$.
This proves the second assertion in the same ordinary placement.

From the repository root run with assertions enabled.

    python3 -B math/75-h/thetab.py

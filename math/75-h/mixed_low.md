# The stable Hopf comparison in layers 13 through 16

Use [the mixed scalar comparison](mixed_scalar.md) with $X_s=U(200,s)$
and $T_s=S(195,s)$. Suppose $x$ starts at $s$ and lifts through
$s+3$. For the indicated initial symbols of $x$, its stable Hopf
image $F x$ has a representative starting at $s+1$ after adjoining
stable layers down to $s-2$.

| $s$ | Allowed initial symbols | Mixed third column in $T_s$ |
|---:|---|---|
| 13 | All | In the line on 80 |
| 14 | Span of 8 and 32 | Zero |
| 15 | Bit 128 zero | Zero |
| 16 | All | Zero |

Here the representative can be obtained by adding connecting
classes to a lift of the image off its initial layer. These
changes extend over the tail, so longer lifts are preserved.

The [signed tests](mixed_low.hpp) give zero primary comparison
from every unit of $X_{13},\ldots,X_{17}$. They give the table of
mixed third columns, with all the relevant intervals empty or
direct. On a sum of units any second-column carries have zero
mixed projection by the diagonal primary matrix. The ambiguity
from the next ordinary layer is zero by the same primary
comparison. At 13, the stable unit $S(196,11)[1]$ has second
column 80. Thus the stable image is zero at the tested layer
modulo the second images from $s-2$ in all four cases. Subtract
these by connecting lifts. In particular for $s=16$ the image
has an absolute representative from 17, so the
[source bound](a29low.md) excludes a partial lift from 16 with
connecting symbol $Y_{29}[4]$.

## Replay

    python3 -B math/75-h/mixed_low.py

The [driver](mixed_low.py) uses the original ordinary primary
strip and second columns of [§45](../45-no15/), with the sphere
matrix in the Lin basis. It uses stems 185 through 202 and grades
9 through 22 in the fibre indexing, primary limit 21 and widths
13, 12, 10, 8. The sphere stem and grade have been increased by
four and three respectively. The primary comparison uses the
[strip extension](v23.py) to degree 16 in the indicated range.
The two primary matrices are diagonal blocks. In each bidegree
all ordinary units precede all sphere units, preserving both
orders. All ordinary-to-sphere second scalars are imposed by
the primary comparison with shared free parameters. No stable
second or ordinary third columns are supplied. The triangular
restriction on pairs is applied to the gauge changes and the
signed equations together.

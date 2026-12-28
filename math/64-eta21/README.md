# The remaining symbol at grade 21 lifts through 29

Use the [ordinary and signed hypotheses of §60](../60-incoming32/),
including naturality for the $\eta$ product. Write $Y,X,Z,W$ for
the layers in stems 199 through 202. We obtain
$$
 \boxed{\quad X_{21}[18]\text{ lifts through }29,\qquad
         d_8\colon X_{21}\longrightarrow Y_{29}\text{ is zero}.\quad}
$$
The extra rank $A_{29}$ of [§60](../60-targets15/#a-rank-shared-by-29-and-31)
can therefore come only from grades **13 through 19**. In particular
its first possible page is ten. This does not decide its value.

## The correction in grade 22

By the [exact rank count through 27](../57-moore/survival.md),
exactly five of the six dimensions at $X_{21}$ fail through 27.
Every remaining symbol is in $\langle18,8\rangle$ by
[§55](../55-joint21/power.md). These symbols lift through 28
since the three incoming ranks at $Y_{28}$ from grades at least 20
are [already attained from 22 and up](../60-targets15/#why-grade-18-lifts-one-step-farther).

Replace the basis vector 16 at $X_{21}$ by the old mask 18.
Write $a,b$ for the coefficients of the old masks 18 and 8.
Take a lift through 28. Denote the coordinates at $X_{22}[1,2,8]$
by $u,v,w$, and the coordinate at $X_{24}[2]$ by $h$. In order
from top to bottom, each row below gives the corresponding
obstruction after using the zeros in the preceding rows.

| Output | Row |
|---|---|
| $Y_{24}[4]$ | $v$ |
| $Y_{25}[1]$ | $u$ |
| $Y_{27}[2]$ | $b$ |
| $Y_{27}[1]$ | $a+h$ |
| $Y_{28}[16]$ | $w+h$ |

Here and below the [checker](check.hpp) uses every possible
correction in the indicated stems. For each output the remaining
input predecessors form an antichain and all intervals to the test
are direct or empty. The grade-22 inputs have no predecessor among
the allowed initial units. After $u=v=b=0$ the coordinate $h$ has
no remaining predecessor in stem 200. Thus the coordinates that recur
are common to the projections, by the
[projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
In particular the remaining nonzero symbol is exactly 18, and every
such lift has $w=h=1$.

## Nulling the product through grade 23

Regard the lift as starting at 19 with zero inputs before 21.
Use the cone of $\eta$ with bottom stem 200 and top stem 202.
Take the auxiliary top input $W_{19}[16]$, with other auxiliary
coordinates zero. Through grade 23 the complete nonzero obstruction
columns in stem 201 are as follows.

| Input | $Z_{22}$ | $Z_{23}$ |
|---|---:|---:|
| $W_{19}[16]$ | 16 | 40 |
| $X_{21}[18]$ | 16 | 8 |
| $X_{22}[8]$ | 0 | 32 |

The first row uses scalars and the other rows use $Sq^2$.
The input set, including all still allowed grade-22 coordinates,
is an antichain. The reached obstruction cells are an antichain and
the intervals across are direct or empty. No input at grade 23
contributes. With the prescribed bottom restriction, the table
therefore computes the obstruction to continuing the null on top.
Its sum vanishes in every coordinate. Equivalently, the product of
the given lift with $\eta$, viewed on grades 19 through 28, has
a representative starting at 24.

## The obstruction at 29

Suppose the eighth differential is nonzero. Its image would have
bit 4 set by the [raw cycle bound and earlier image at 29](../52-middle/#passing-to-the-grade-model).
By changing the lift by $X_{27}[16]$, whose second image is 8,
we may take the literal obstruction 4. This change preserves the
null through grade 23.

Let $y$ denote the connecting class on grades 29 through 32. The
[product calculation of §52](../52-middle/#two-products-with-the-same-leading-symbol)
gives a representative of $y\eta$ supported at 32 with terminal
test $[5]=1$. This calculation already works after passage to
grades 24 through 32. Indeed the correction cancelling $X_{30}[64]$
is from $Z_{28}[8]$, and any changes on grades 30 and 31 use
only corrections from 29 and up.

On the other hand $y\eta$ is the obstruction to continuing the
product just constructed from grade 24. Thus its image on grades
24 through 32 is zero, by exactness. This would give a connecting
representative with terminal test one from a source in grade 24
or later. All such images lie in $\langle13,8,64,256\rangle$ by
[§60 on incoming arrows](../60-incoming32/), and the test vanishes
there. This contradiction proves the lift through 29.

For the assertion about $A_{29}$ also use the
[exhaustion at 20](../57-moore/survival.md),
[vanishing of $E_7(X_{22})$](../44-doubling/through28.md)
and the [exclusion of further arrivals from grade 23 and above](../60-targets15/#the-possible-targets-from-23).

## Replay

    python3 -B math/64-eta21/replay.py

The [driver](replay.py) uses 2,165 columns of [§44](../44-doubling/),
with the ordinary chart, in stems 183 through 209 and grades 18
through 34. It uses the [change of basis of §63](../63-lift185/change.py)
on both ends and checks the round trip. Take cover 181,
$D_s=357-(s-18)$ and terminal stage 35. The primary degree limit
is 21 and the widths are $17,16,14,12,10,8,6,4$. All tests are
in one signed calculation with no added equations.

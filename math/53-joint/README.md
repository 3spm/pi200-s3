# A joint loss in grades 19 and 21

Keep the chart, tower, and convergence hypotheses of the
[calculation through grade 28](../44-doubling/through28.md).
Use the [common diagram on ideals](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
with its signed equations on the same range of stems and grades.
Write $X_s=U(200,s)$ and $Y_s=U(199,s)$. All coordinates use binary
masks in the given ordinary bases. We prove
$$
                         z_{19}+z_{21}\ge 3.
$$
This reserves one more outgoing rank than the two
[already charged to grade 21](../42-two-obstructions/).

## The common obstruction

Suppose first that the literal mask 1 in $X_{19}$ lifts through
grade 27. Suppose separately that a symbol at $X_{21}$ lifts
through 27. We will show that the second symbol must have bit 4 zero
whenever the first lift exists.

For the first lift put $b=1$. For the second start at grade 19 with
zero through grade 20, put $b=0$ and take the corrections at 20 to
be zero. Write $u_i,v_i,w_i$ for the coordinates with bit $i$ at
grades 20, 21 and 22. In the second case $v$ is the given symbol.
Set $d=v_2+v_{16}$. Brackets in the following table select output
bits. Each expression must vanish on a lift.

| Output | Expression |
|---|---|
| $Y_{23}[1]$ | $u_2+d$ |
| $Y_{24}[4]$ | $d+w_2$ |
| $Y_{24}[16]$ | $u_1+u_8+d+v_4+v_{32}$ |
| $Y_{25}[2]$ | $b+u_1+u_2+d$ |
| $Y_{25}[8]$ | $w_2$ |
| $Y_{26}[16]+Y_{27}[1]$ | $K(b+u_1)+A u_2+u_8+L d+H v_4+v_{32}+B w_2$ |

Here $K,A,L,H,B$ are coefficients in the same signed calculation for
both inputs. In particular $H$ is the sum of the two scalar entries
from $X_{21}[4]$ to the outputs in the last line.

The [checker](check.hpp) takes the seven outputs and all their
stem-200 predecessors after grade 19, together with the first bit
at 19 if it occurs. Both sets are antichains. Each interval between
the two sets is direct or empty. Project to the downward closure of
the outputs and then restrict to the upward closure of the retained
inputs. The projection onto the removed cells has the zero initial
coordinates specified above. At all later grades the removed layers
have zero $\pi_{200}$, so a null there extends from the initial zero.
For the lift starting at 21 take the null constant through 20 and
preserve the specified initial symbol on the retained cells at 21.
Thus one choice of relative lift supplies all the corrections in a
column. The direct scalar entries give the table, with the last two
outputs added over $\mathbb F_2$. Their contributions from later
corrections cancel.

The first five rows give $w_2=d=u_2=0$, $u_1=b$, and
$u_8+v_{32}=b+v_4$. Substituting in the last row gives
$$
                             b+(1+H)v_4=0.
$$
The first lift requires $H=0$. A second lift with $v_4=1$
would require $H=1$. Thus they cannot both exist.

## Counting the loss

If the first lift is impossible, the space of actual leading symbols
at grade 19 has dimension at most four in the five-dimensional layer.
There is no previously charged outgoing rank at 19, so $z_{19}\ge1$.

Otherwise every actual symbol at 21 has $v_4=0$. The outputs
$Y_{23}[1],Y_{24}[8],Y_{24}[16]$ give the three functionals of
masks $18,23,54$ on $X_{21}$. For each test separately all entries
from $X_{21}$ are direct or empty and no later stem-200 cell reaches
that output. Consequently $d=0$, $v_1=v_4$ and $v_{32}=v_4$.
This puts the actual symbols in $\langle18,8\rangle$.
The [failure of the literal mask 8](../42-two-obstructions/) leaves
dimension at most one. Thus at least five of the six dimensions at
21 are outgoing. The [initial allowances](../../data/baseline_787/transfer/jumps.py)
charge two of them, giving $z_{21}\ge3$.

## Effect on the list

The [three preceding tests](../../data/duals_three_tests.json) leave
128 pairs. The extra outgoing rank reduces the common upper bounds
on $a+b$, $a+2b$ and $a+3b$ by one each. With the [integer certificates](../../data/duals_joint.json)
this excludes one pair at each $b=0,\ldots,8$, leaving 119 pairs.

## Verification

Run `python3 -B math/53-joint/replay.py` from the repository root.
This uses the primary and ordinary inputs of the
[grade-28 check](../44-doubling/through28.py) with one more gap,
of width six. The signed calculation uses no chosen values of the free
coefficients in the table.

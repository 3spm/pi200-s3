# The two ordinary tests from 19 and the parity at 18

Use the hypotheses of [the exchange from 20](v20.md) and
[the two incoming tests](xi.md). Use inclusive endpoints on
the three-sphere interval $B[i,j]$ and ordinary units $Y,X,Z,W$
in degrees 199 through 202. Put $\alpha=z_{23}$ from
[the common projection](../70-grade21/#the-common-projection-at-26-and-30).

## The exchange now tests a well-defined bit

The image of $\pi_{201}B[19,31]$ in $Z_{19}$ is exactly
$$
                      \boxed{\langle6,8,16\rangle.}
$$
On this space the test $\theta$ given by $[5]$ on the
obstruction at $X_{32}$ is linear, independent of the chosen
lift, and $\theta(6)=0$. Write $\theta_i=\theta(i)$.
In particular the relative pinch relation
$\pi v\in\langle\pi u\rangle$ on $[20,35]$ is **equivalent
to $\theta_8=1$**. There is no prior existence condition.
If $\theta_8$ or $\theta_{16}$ is one then $S_{32}=0$.

### Through 29

The [ordinary chart](../45-no15/ordinary.txt) has zero second
columns at 19 and the third column reads just bit 1, with image
$X_{22}[4]$ and no second ambiguity. Thus the last four units
lift through 22. For any of these choices one can lift through
25 retaining the symbol at 19. At 23 the two third images come
from 20. At 24 and 25 the incoming images exhaust the groups
by pages five and six respectively, hence are supplied from 20
or later. These are the [corrections through 29](../../A_28.md#a28z15).

Apply the [five joint rows](../44-doubling/#a-common-set-of-corrections)
to a lift through 25. The first four rows vanish, so the last
row on bit 2 at $X_{26}$ is the sum of bits 2 and 4 of the
initial symbol. This reading uses only the lift through 25,
as the last row is the obstruction itself. The other units
$1,4,8$ there are supplied by the second and third images.
This proves the asserted description through 26. From 27
through 29 the second and third images exhaust the incoming
space at each stage, so all three masks lift through 29.

### An obstruction at 30 seen by R

In fact for any degree-201 lift $z$ through 29 starting at
19 or later, if $\alpha=0$ then
$$
                       [1](\partial z)_{30}=0.                    \tag{1}
$$
Apply $R$ to $z$ in $Q(18;19,28;29)$ and lift the resulting
image through 29. By [naturality of the obstruction](w.md#applying-the-operation-to-an-obstruction)
and $[1]R|_{X_{30}}=[1]$ the left side of (1) is the first
test $l$ on this lift. At 19 the [primary columns](h30B.py)
miss bits 1 and 16. The other three units in $X_{19}$ are
[incoming](../72-incoming19/). Subtract their connecting lifts
over the tail, which preserve $l$. This argument takes place
after allowing earlier origins of the connecting lifts, since
only the literal obstruction at 30 is in question. The result
starts at 20, and there $l=0$ for $\alpha=0$ by
[the reduction at 20](w.md#consequences-for-the-earlier-doubles).

At 30 remove the four known units $4,16,32,64$ by sources
from 23 or later. If $\alpha=1$ the remaining possibility 3
can be removed from 22 by [the same coefficient](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30).
If $\alpha=0$ it is absent by (1). At 31 the only possibility
is 6, supplied from 29 by [the incoming calculation](sat.md#the-relative-count).
This proves the exact image at 19.

By [the exclusion from 20](from20.md), changing the lift
with fixed initial symbol has zero test at 32. Additivity follows
by addition of lifts. To see the vanishing on 6, take a lift
of $W_{19}[4]$ through 32 by [persistence at 19](l19.md).
The obstruction at 33 lifts over the tail, so its symbol
is in the line of 56 and can be removed from 31. The same
argument at 34 removes the whole second kernel from 31 and
32 by [the late raw cycles](adj201.md#the-late-raw-cycles).
Now apply $R$ in $Q(18;19,33;34)$. Its initial symbol is
$Z_{19}[6]$ by [the primary comparison](z19lift.py), hence 6
lifts even through 34. This proves the assertions, using
[the exchange](v20.md) for the pinch interpretation.

### Rank loss on restricting to 18

In the [notation of the relative count](sat.md#the-relative-count)
put $j=i_{30}-1$ and $p=i_{32}$. We have proved
$$
 \boxed{\begin{aligned}
 \log_2|B_{18}(29)/B_{18}(31)|&=j-\alpha,\\
 \log_2|B_{18}(31)/B_{18}(32)|&=p-\max(\theta_8,\theta_{16}).
 \end{aligned}}
$$
Indeed after 18 the extra incoming line at 30 occurs exactly
for $\alpha=1$, while at 32 the four known images are from
29 or later and the extra line is detected by the stated test.
These are successive order losses. No independence between
different stages is required.


## Only one parity at 18

Assume $\alpha=0$. There is a well-defined bit $\rho$ such
that every $z$ through 29 starting at 18 satisfies
$$
           \boxed{[1](\partial z)_{30}
                      =\rho\,([1]+[4]+[8])z_{18}.}               \tag{2}
$$
All eight initial units lift through 29 by the
[second and third chart](../45-no15/ordinary.txt) and the
[extension argument](../../A_28.md#a28z15). By (1) the
left side of (2) is a linear functional on the initial units.
The lifts through 30 on masks
[9](h30alpha.md) and [12](h30sigma.md) give equality of
the values on $1,4,8$.

For the five remaining units $2,16,32,64,128$ the primary
$R$ image is zero. We claim that through 19 the $R$ image
after adjoining earlier layers is zero as well. Use the
[marked scalar comparison](mixed_scalar.md#the-scalar-test)
for $R$, with ordinary target delayed two physical layers as in
[the calculation on 31](w23edge.md). In detail, the connecting
operation uses
$$
             Q(17;18,21;22)\longrightarrow Q(15;16,19;20).
$$
Use the given lift through 22. The first-boundary correction on
the accelerated side is allowed by adjoining grade 17 of the
target. With primary image zero, the next symbol is given by
the third column on the bottom unit with marked initial input
zero, modulo the primary image of $Z_{19}$ and second images
from $Z_{17}$ in the target. Equivalently, take the obstruction
to continuing the null to the next layer in the marked fibre.

The [marked check](z19lift.hpp) finds **no path** to the target
cells at 18 or to bits 1 and 16 at 19 from any of the five
units or the ordinary changes at 19. Thus on adjoining earlier
layers only the three incoming units at 19 need to be removed.
By (1)'s argument with these removals, $l$ on the resulting
image through 29 is zero. This proves (2).

If $\alpha=1$ all possible incoming symbols at 30 are
already supplied from 22 on. If $\alpha=0$ the extra direction
is supplied from 18 or later precisely for $\rho=1$.
In particular $\rho=1$ would imply $S_{30}=0$. When $\rho=0$
a source for that incoming direction would need to start by 17.

Run `python3 -B math/75-h/z19lift.py` at the repository root.
The marked test uses the same comparison as at 31 with physical
grades 17 through 26, stems 192 through 204, primary degree 21
and retained widths $12,11,9,7,5,3$. Only the second and third
columns are used in the proof.

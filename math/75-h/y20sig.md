# A square product with a prescribed correction at 16

Use the hypotheses of [the short lifts](a29cone.md), ordinary
inclusive layers $D[a,b]$ and letters $L,H,Y,X,Z$ for stems
$185,192,199,200,201$. Suppose $k$ of degree 185 on $D[17,20]$
has initial symbol $r L_{17}[1]$. The two shifts of $k\sigma^2$
give the initial symbol $r Y_{19}[8]$. After subtracting the
connecting image of $r X_{16}[1]$ we can take its symbol at
20 to have bit 4 zero. In particular $k\sigma^2$ vanishes on
adjoining 16.

## The two shifts and the common correction

Start with the signed inputs of [the joint placement](a28T14.py),
restricted to stems 181 to 208 and grades 14 to 23. Make the
following changes, giving the former masks of the new units,
$$
 H_{18}[1]\mapsto 15,\quad T_{19}[4]\mapsto 6,\quad
 T_{19}[32]\mapsto34,\qquad T=U(198,-).
$$
The [driver](y20sig.py) checks the inverse on the full restricted
input. It uses primary bound 21, retained widths
$19,18,16,14,12,10,8,6,4$, the unshifted placement of the joint
comparison and the refinements of §67. Use the Boolean substitutions
of [the test from 13](a28value13.hpp).

Use the first $\sigma$ cone on $k$ with zero initial auxiliary
choice. Through 17 this is the null supplied by the restriction
of $k$ to that single layer. Its composite with the second $\sigma$
gives the specified null there for $k\sigma^2$. A change of the
first null on this layer has zero product with $\sigma$.
In degree 192 the product starts at grade 18 on the new
unit 1 with coefficient $r$. The reading at $H_{19}[1]$ is
zero, allowing every $L_{18}$ input. These assertions are direct
$Sq^8$ tests on the joint projection. For precision, the first
cone supplies a representative for $k\sigma$ starting at 18
inside the upward closure of $L_{17}[1]$ and every later input.
The only reached stem-192 unit at 18 with nonzero entry is the
specified one. There are no paths to $H_{19}[1]$ from the
permitted inputs at 17 and 18. Thus for the second product we
use that specified 18-unit, allowing all stem-192 inputs at 19
except unit 1.

For the second cone use $r X_{16}[1]$ on the auxiliary. On the
outputs $Y$ through 19 and $Y_{20}[4]$ the only nonzero entries
are
$$
       H_{18}[1]\longrightarrow Y_{19}[8],\qquad
       X_{16}[1]\longrightarrow Y_{19}[8].
$$
They cancel. The first is the $Sq^8$ entry and the second is the
ordinary scalar. In each projection the reached outputs and
contributing inputs are separately antichains and every interval
across is empty or direct. Before the two branches reach the
common test, take the auxiliary in the upward closure of its
single unit. It extends through 18. There is no path from this
unit to $X_{17}[16]$ or $Z_{18}[128]$ and no path to any $Z$
through 17 except possibly $Z_{17}[4]$. In particular a null
for its right product through 16 gives only this possibility at
17, using the same choice of lift. These are properties of the
selected correction. The same diagram verifies the $Sq^2$
entry from $X_{16}[1]$ to $Z_{17}[4]$ is one. On adjoining
grade 14 clear it by $W_{14}[2]$, whose scalar entry there is
also one. On this joint projection the two columns have no other
entries through 17 or on bit 128 at 18. This specifies the
correction without changing signed coordinates.

The second cone calculation computes the obstruction to continuing
the product null after the indicated change on the auxiliary.
The given product lifts through 22, since each right operation
vanishes on individual obstruction layers and supplies a further
lift. The connecting change also lifts through 22. Thus the
representative at 20 lifts through 22 and is in the span of 1
and 4 by the [raw bound](adj199.md#the-image-under-the-right-hopf-product).
Remove bit 1 by $X_{18}[4]$. This last correction does not change
the right product through 18. The argument uses a common lift
before reading the final layer, so it never transports a signed
coefficient on a symbol already nonzero at 19.

Run `python3 -B math/75-h/y20sig.py` from the repository root.

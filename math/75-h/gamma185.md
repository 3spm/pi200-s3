# A forced first Moore coefficient in degree 185

Use the common placement and notation of [the compatibility test](compat.md).
Write $N_s=U(187,s)$. Use $D$ for a direct entry, in particular
the $Sq^1$ entry between equal stems and the scalar between successive
stems. The following identity relates a top test to two ordinary columns
of [the filtration-18 row](moore18.md).
$$
 \boxed{D(L_{12}[2],L_{16}[2])
       =D(C_{12}[1],L_{16}[2])=\beta=1+A_2+A_3.}
$$
In particular when $i_{18}=0$ both coefficients are one. This is
a constraint on the entries in the specified placement. It does not
settle the branch.

## The relative comparison

Use the [map from an eta null to a Moore extension](b30cone.md)
with the parameter $S^{176}$, so that the ordinary bottom is in
degree 185 in both tests. Apply it on the fibre of the projection
to stage 11. Keep the image through 14 of lifts through 15 on
the interval starting at 12. We explain the endpoint conventions.

The square used to define the comparison is a homotopy of finite
diagrams. Thus it applies to fibres of the restrictions as well,
and the ordinary comparison of the image groups is the one of
[the relative identity](thetak.md#the-relative-identity) with
$Q(11;12,14;15)$. For these two-cell parameters the same comparison
follows by taking the mapping space out of the parameter before
taking fibres. Equivalently, in the primary comparison before
cancelling scalar pairs, the two diagonal copies have the ordinary
comparison and the off-diagonal term is the corresponding Cartan
contraction as in [the primary equations](b30cone.md#necessary-primary-equations).
There is no change of the initial symbols from the margin at 11.
An ordinary first boundary vanishes. For the top coordinates
the possible first boundaries from a suspended bottom in $C_{11}$
use the primary $Sq^1$ and $Sq^2$ entries to $C_{12}$ and $N_{12}$,
respectively. Both rows are zero on both units of $C_{11}$. The obstruction at 16 modulo first boundaries
transfers by [naturality](w.md#applying-the-operation-to-an-obstruction).
These statements concern relative lifts only.

On the initial layer the two components of a pair $(x,w)$ map to
$(x,Tx+Rw)$. Let $m$ read the three bits $1,2,8$ separately on
$C_{12}$. Let $f=[1]+[2]+[4]$ on $L_{16}$. Then
$$
 mTL_{12}[2]=(1,0,0),\quad mTL_{12}[8]=0,\quad
 mR(N_{12})=0,\quad fR(C_{16})=0.
$$
The [primary certificate](gamma185.txt) uses the equations of
[the same comparison](b30cone.py) in the earlier stems. The first
two fields specify a column and a test. The rest give the seven
fields of the equation as in that calculation. Summing the rows
within each test gives the claimed scalar identity. No operation
has degree above 16, and all stems are in the stable range for
these operations.

## Reading the signed row

Take $b=L_{12}[2]+aL_{12}[8]$, with $a$ the $Sq^2$ entry from
$L_{12}[2]$ to $C_{15}[16]$. On the cone on $\eta$ take zero
initial top. In the upward closure of these inputs the ordinary
obstructions through 16 vanish. The only possible top test
through 15 is $C_{15}[16]$, and the second input has coefficient
one. These tests and the final top layer at 16 are direct on the
[common projection](../42-two-obstructions/). Hence there is a
lift through 15 with a pure top obstruction in $C_{16}$.

The transferred Moore extension has initial bottom $b$ and
initial top with $m$-value $(1,0,0)$. The bottom component of the
source obstruction is zero, so the Moore top obstruction at 16
has $f$-value zero. For any Moore input through 15 the sum of
the three tested entries at 16 is a direct test. In particular
there is no first boundary in that sum. Include every input in
degrees 185 and 186 from 12 through 15. The contributing inputs
are incomparable, with no predecessor in those degrees, and all
intervals to the three tests are direct or empty. After summing,
every input after 12 has zero coefficient. Among the initial
inputs the only possible contributions for the above data come
from $L_{12}[2]$ and $C_{12}[1]$. Their respective entries are
$D(L_{12}[2],L_{16}[2])$ and $\beta$. Equality follows, and
the final formula for $\beta$ is in [the first Moore test](moore18.md).

Run `python3 -B math/75-h/gamma185.py` with assertions enabled
from the repository root. The [signed check](gamma185.hpp)
includes all later changes to the two Moore components.

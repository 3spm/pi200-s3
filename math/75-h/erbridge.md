# Reading the absolute double in the marked fibre

Use the ordinary finite towers, the [marked construction for the
degree-lowering map](a28mixed14.md) and the [triangular comparison](mixed_scalar.md).
Write $U$ for the source tower and $V$ for the target of $R$,
with the loop shifts understood. Their ordinary page-two coordinates
are identified by the [finite power comparison](../74-theory/power.md#a-correction-in-the-left-product).
In the accelerated diagram put
$$
 K_j=\operatorname{fib}(U_j\longrightarrow U_{j-2}
                                  \xrightarrow R V_{j-2}).
$$
Thus on a relative interval the marked fibre is the fibre of
$U[a,b]\to V[a-2,b-2]$. We read degree $n$ on $K$ so its two
blocks have degree $n$ in the ordinary notation. The second block
is starred and occurs two layers later. All endpoints are inclusive.

Let $x$ be an ordinary degree-200 class through 27, with
$2x=0$ absolutely through 20. Suppose its double at 21 has
symbol $t$ in $X_{21}$. This symbol is unique since
[there is no incoming image](in21.md). Take an ordinary
degree-201 class $z$ on $[17,24]$ agreeing with $x\eta$ on
adjoining the lower layers and restricting through 21.
Then in the minimal marked diagram there is a degree-201 lift
on $K[14,22]$ with the following properties.

* Its quotient agrees with $z$ through 21 after adjoining layers
  14 to 16. In particular the quotient inputs may start at 17
  with the specified symbol of $z$.
* The starred inputs start no earlier than ordinary layer 12.
* Its obstruction at physical layer 23 is $(0,t^*)$ in degree 200.

Here $z$ may be any such lift. It need not represent a specified
choice of null of $x\eta$ on the earlier layers. For an $x$ with
leading input 38 at 13 in the case $\theta=1$, the
[finite double criterion](c21test.md) gives $t=X_{21}[18]$,
with $[48]t=1$ in the original basis.

## Passing to the accelerated fibre

Use the [relative image groups](../66-hidden19/#retaining-three-layers)
$Q(c;a,b;d)$ and the [absolute images](../74-theory/finite.md#what-passes-through-the-ordinary-comparisons)
$I_b$. Transfer $z$ using $Q(16;17,23;24;U)$.
Choose an accelerated representative $\widetilde z$ on $[17,24]$.
Its restriction to $[14,21]$ is the transferred class in
$Q(13;14,21;22;U)$, in the sense of equality in that image group.
In particular its absolute image through 21 is the transferred
$x\eta$. On absolute $I_{21}$ we have
$$
 R\widetilde z = R(x\eta)=(Rx)\eta=2x ,
$$
identifying the target by the comparison. The Hopf map here
is right precomposition on the suspended parameter. It commutes
with $R$ by adjunction, and the final identity is the
[finite correction result](../74-rank/correction.md).
The restriction of $x$ belongs to $I_{21}$ and so does the product.
No identification of entire raw stages is needed.

The map $Q(12;17,21;22;V)\to I_{21}$ is injective in degree 200.
Indeed in the **ordinary minimal** target the kernel on $[12,21]$
comes from degree 201 through layer 11, and
[there are no such inputs](../60-grade18/#the-incoming-ranks).
Both image groups and this map transfer through the comparisons.
The same holds with 20 as the terminal test and 21 as the upper
lift cutoff. Thus $R\widetilde z$ is zero on $V[12,20]$. Its
class on $V[12,21]$ is the image of the transferred symbol $t$
from $Q(12;21,21;22;V)$. To see this, lift the ordinary double
off the layers through 20, retaining its lift through 22, then
use injectivity and naturality. This argument permits a null
starting at 12 even if the raw accelerated tower has earlier cells.

Choose such a null through 20. Together with $\widetilde z$ it gives
a lift on $K[14,22]$. Since its quotient extends through 23, its
obstruction at 23 is the starred obstruction to continuing this
null at ordinary layer 21, up to sign. Indeed the compatible
extension of the quotient leaves precisely the last layer of
the target in the homotopy fibre description. The obstruction
is the symbol of $R\widetilde z$ after lifting it off $[12,20]$
using that null. It lifts through 22 in the target, since
$\widetilde z$ does. Its page-two value is $t$ for every such
null, because the incoming image from 12 through 20 is zero.
The primary matrix of $K$ is diagonal, so the marked obstruction
on page two is $(0,t^*)$.

## Recovering the prescribed quotient in the minimal diagram

For any of these marked diagrams the obstruction gives a natural map
$$
 Q(13;14,21;22;K)\longrightarrow Q(22;23,23;24;K).
$$
Use a representative through 22. A change coming from layer 13
is connecting and extends over the tail. A remaining change
vanishing through 21 starts at 22, so its obstruction at 23 is a
first boundary. The obstruction always extends along the tail.
These observations prove well-definedness and naturality. The
target is exactly the page-two group at 23. Thus transfer of
the lift in the left group gives a representative $w$ on
$K[14,22]$ in the minimal diagram with the asserted obstruction,
since first boundaries there are zero.

By naturality under projection to $U$, the quotient of $w$ and
the given $z$ agree in $Q(13;14,21;22;U)$. On $U[14,21]$ their
difference is therefore connecting from a degree-202 class on
$U[13,13]$. The marked layer splits, so lift that class to
$K[13,13]$ and subtract its connecting image on $K[14,22]$.
This preserves the obstruction at 23 and leaves the quotient
equal to the prescribed $z$ on $U[14,21]$. Use a fibration
replacement of the projection of finite diagrams to realize the
homotopy to that representative, keeping the lift through 22.
Equivalently lift the homotopy under the composite projection
$K[14,22]\to U[14,21]$. In this way the ordinary inputs
through 16 vanish and the symbol at 17 is the prescribed one.
All changes stay on $K[14,22]$, so no earlier starred origin
has been introduced.

If $z$ is given through 27, use $Q(16;17,23;27;U)$ at the
first step. The resulting quotient through 21 still equals the
prescribed restriction of $z$. In particular its lift through 27
in the ordinary diagram can be used to test any quotient
coordinates through 21. To use such a test in a signed placement,
choose that placement on the pure quotient block of the marked
calculation. The starred block may use an independent placement.
By the triangular comparison, the normalizations of mixed entries
preserve both pure blocks. Only tests comparing unidentified
signed coefficients across the two blocks would require a common
choice there.

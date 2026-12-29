# Five short lifts and their simultaneous Moore comparisons

Let $U(n,s)$ and $M(n,s)$ be the ordinary and stable Moore
coordinates of the [short lift criterion](a29sigma.md).
Use the [Moore coextension](../60-products15/)
$\alpha:S^{200}\to P=S^{185}\cup_2e^{186}$ of $\sigma^2$.
The following five ordinary products $x=v\alpha$ through 15
have extensions through 18.

| Bottom symbol of $v$ | Initial symbol of $x$ |
|---|---|
| $U(185,12)[2]$ | $X_{13}[38]$ |
| $U(185,12)[4]$ | $X_{13}[20]$ |
| $U(185,12)[8]$ | $X_{13}[4]$ |
| $U(185,13)[1]$ | $X_{14}[115]$ |
| $U(185,13)[2]$ | $X_{14}[124]$ |

If the initial layer of $v$ is $a$, take $c=a-1$.
Write $b$ for the bottom restriction of $v$, with the extension
specified below. There is a single stable Moore-target class $m$
on the Moore source through 15, after the degree shift by four,
with these properties on adjoining layers down to $c-1$.

* It agrees with $Bv$ through 13.
* It restricts on the bottom to $Bb$ through 15.
* Its product with $\alpha$ agrees with $Bx$ through 15.

Here $B$ is the [Moore comparison](../74-theory/b14.md).
The three requirements matter because changing the extension on
a single cell can change a higher product.

## The ordinary lifts

Take the given bottom unit with zero top coordinate. The
[signed calculation](a29cone.hpp) gives no reachable ordinary
scalar outputs in degree 184 through 17 and no reachable outputs
in degree 185 through 15. These tests concern the scalar on the
bottom and the $Sq^1$ from bottom to top. Thus $v$ exists through
15 with $b$ extending through 17. The top obstruction at 16
has zero bit 1 by a direct or empty interval. The initial
product on $\alpha$ is the $Sq^{16}$ column on the bottom
by the [cone calculation](../74-global/products.md). This gives
the table.

Take the connecting class of $v$ on layers 16 through 18.
Through 17 its bottom is zero, so on this restriction it comes
from the top pinch, with input in degree 185. Composing with
$\alpha$ on the pinch gives $\sigma^2$. To check the obstruction
on the whole interval, represent the top input through 17.
This input extends through 18. Indeed the obstruction to extending
it maps to zero on the Moore source, where the connecting class
already exists. The top pinch induces an injection on the single
obstruction layer because it is injective on mod-two cohomology.
The remaining difference on the Moore source is supported at 18,
so precomposition with $\alpha$ kills it.

The first $\sigma$ product of the extended input starts at 17
in degree 192. The next primary $\sigma$ column from $U(192,17)$
to $U(199,18)$ is identically zero. Thus the whole connecting
class composes to zero through 18. By naturality this proves
the claimed extension of $x$.

## Matching both cells

Apply the [relative cone argument](../74-global/cone.md) with
$l=15$, $D=S^{185}$, $A=S^{200}$ and $f=\alpha$.
The same exact triangle has
$C\simeq S^{185}\cup_{\sigma^2} e^{200}$. The map from $C$
to $A$ is the top pinch. The map to $D$ has degree two on the
bottom and is zero on mod-two cohomology. These are exactly
the properties used in the argument. In the
[image groups](../66-hidden19/#retaining-three-layers) use
$$
 v\in Q(c;a,14;15;P),\qquad b\in Q(c;a,15;16;D),\qquad
 x\in Q(c;a,16;17;A).
$$
The chosen representatives already match through 15.

Use the null given by $v$ through 15. On the bottom of $C$ the
relative obstruction at 16 is the obstruction to extending the
Moore null of $2b$, hence precisely the top obstruction of $v$
computed above. It lies in $U(185,16)\langle 2,4,8,16\rangle$.
Allow an arbitrary $X_{16}$ on the top. There is no primary
operation between the two cells of $C$ since the attaching map
is the composite of two cohomologically zero maps. The
[primary comparison](a29cone.py) is zero on both of the indicated
spaces. Thus this representative of the obstruction maps to
zero on the second page.

The relative cone argument shifts all cutoffs down by one under
$B$. It now gives $m$ through 15 agreeing with $Bv$ through 13,
with the prescribed bottom through 14 and product through 15.
Use $b$ through 17 to specify $Bb$ also at 15. Any change needed
at this last layer lifts to the Moore source, and has zero
product with $\alpha$ on that layer. This gives all three
agreements simultaneously.

## Replay

    python3 -B math/75-h/a29cone.py

The ordinary check uses stems 182 through 205, layers 11 through
22 and widths 18, 17, 15, 13, 11 with the refinements of the
[ordinary product calculation](../74-global/product.py).
It also checks the right $\eta$ input $Y_{12}[2]$ for $X_{14}[68]$.

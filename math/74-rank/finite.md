# An exact product test in a finite cokernel

Keep the [Hopf operations](README.md) and the [tower comparison](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/bockstein_20261214/R_comparison.md)
of the project. Use a **functorial** mod-two Adams tower $T_{<s}$
for spaces, retaining filtrations below $s$. For instance use the
partial totalizations of the mod-two resolution with functorial
fibrant replacement. In particular a based nullhomotopy of maps of
spaces induces a nullhomotopy at each of these stages. A minimal
chart for a single space by itself does not provide the functorial
maps.

Let $G=\pi_{200}(S^3)_{(2)}$, $B=2G$, and use the classifying map
of the bundle
$$
 S^3\longrightarrow SU(3)\xrightarrow{p} S^5\xrightarrow{f} BS^3 .
$$
The connecting map $q$ on homotopy is induced by $f$ under the
loop identification. Set
$$
 V_s=\operatorname{coker}\big(
 \pi_{201}T_{<s}(SU(3))\xrightarrow{p_s}
 \pi_{201}T_{<s}(S^5)\big).
$$
Brackets mean projection of an actual five-sphere class into this
cokernel.

## The rank at the finite cut

There is a homomorphism
$$
 \theta_s\colon G/F^sG\longrightarrow V_s,\qquad
 x\longmapsto [(Hx)\eta_{200}].
$$
Indeed the filtered James–Hopf comparison lowers filtration by at
most one and [right composition](../04-general-lemmas.md) raises it
by at least one. These statements concern the actual image filtrations.
The image of $\theta_s$ is elementary. For every $s$ one has
$$
 \dim B/(B\cap F^sG)\le\operatorname{rank}\theta_s\le b .
$$
In particular
$$
 \boxed{\ker(G\to V_{35})=G[2],\qquad
           \operatorname{rank}\theta_{35}=b .}
$$

For the upper bound, if $2x=0$ then
$q((Hx)\eta_{200})=2x=0$ by the
[power formula](../prime2-dec20/identities/power.md).
By actual bundle exactness the product lifts to $\pi_{201}SU(3)$.
Its projection therefore lies in $\operatorname{im}p_s$.

For the lower bound suppose the product projects into
$\operatorname{im}p_s$. Its image under $f_s$ vanishes because
$fp$ is nullhomotopic. By naturality this image is the projection
of $2x$ in $\pi_{201}T_{<s}(BS^3)$. The
[looped classifying-space comparison](../31-prime2-degree73/ehp.md#three-comparison-maps)
identifies the actual image filtration there with that on $G$.
Thus $2x\in F^sG$. At $s=35$ this forces $2x=0$, since
$F^{35}G=F^{38}G$ is [split](../51-tail/#consequences).
In particular the test does not require exactness of the bundle
sequence at any finite stage. Even a lift through $p_s$ which
fails to extend to a higher stage gives the required vanishing.

The source at 35 is the [finite image](../51-tail/#consequences)
$$
 G/F^{35}G\cong\operatorname{im}\big(
   \pi_{200}P_{<37}\longrightarrow\pi_{200}P_{<35}\big)
$$
in the notation of that calculation. Moreover $\theta_{35}$
factors through $G/F^{24}G$ since
[§73](../73-doubles/) gives $2F^{24}G=0$.
The source and target identifications specify a test of the induced
product. They do not assert a stagewise inverse to the comparison
from the ordinary chart to the functorial tower.

## Finite upper bounds without computing the induced James–Hopf map

For $u\ge35$ put
$$
 E_u=\operatorname{im}\big(
 (\pi_{200}T_{<u}(S^5))[2]\to\pi_{200}T_{<35}(S^5)\big).
$$
Write $e$ for right composition by $\eta_{200}$ at the stage, and
$\pi$ for the quotient to $V_{35}$. Since $2H=0$,
$$
 b\le\dim\pi(eE_u).
$$
Thus **any** finite stage at the source gives an upper bound,
and the upper bounds decrease weakly with $u$. In the quotient,
intersecting the product with the image of $p_{35}$ is essential.

One can also impose the double-suspension constraint before taking
the quotient. Let $U$ be any subgroup of $\pi_{201}T_{<35}(S^5)$
containing the projection of $E^2\pi_{199}S^3$. Then
$$
 b\le \dim\pi(eE_u\cap U).
$$
Indeed, for $\alpha=Hx$, $\alpha\eta_{200}$ is a double suspension
modulo $2\pi_{201}S^5$ by the
[Moore-space order-four criterion](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/work/lower_orderfour/criterion.md).
For clarity, that criterion identifies $G$ with the kernel of the
retraction to the double-suspension fibre on the homotopy of the
fibre of squaring. The injection lifts $H$. Doubling a lift is
the pinch of $\alpha\eta_{200}$, so its class modulo two lies in
the kernel on the pinch subgroup, which is precisely the image of
double suspension there. Since $E^2\phi=2$, the actual product
belongs to $E^2\pi_{199}S^3$.

For example, take the stage image on $\pi_{199}$ of
$$
 T_{<35}(S^3)\longrightarrow T_{<35}(\Omega^2S^5)
                    \longrightarrow\Omega^2T_{<35}(S^5).
$$
The first map comes from the double suspension unit, and the second
uses the loop comparison twice. The mod-two resolution has the
natural map from the free simplicial vector space on loops to the
loops of the free simplicial vector space, obtained by linear
extension of the looped unit. It commutes with the unit and
multiplication, and hence gives the comparison on partial
totalizations. Only commutation with the maps from actual spaces
is required here.

## A decreasing sequence of upper bounds with an exact last term

In fact for $35\le u\le102$ form the intersection **at the later
stage** before projecting to the fixed cokernel. Put
$$
 L_u=e\big((\pi_{200}T_{<u}(S^5))[2]\big)
       \cap E^2\big(\pi_{199}T_{<u}(S^3)\big)
       \subseteq\pi_{201}T_{<u}(S^5),\qquad
 r_u=\dim\operatorname{im}(L_u\to V_{35}).
$$
Then
$$
                         r_{35}\ge r_{36}\ge\cdots\ge r_{102}=b .
$$
Naturality gives the inclusions on projection, and the argument
above puts the products representing $\theta_{35}$ in every image.
For the reverse bound at 102 take an element of the intersection
and project the two witnesses to stage $<101$. By the
[four finite images](cuts.md) they become an actual involution
on the five-sphere and an actual class on the three-sphere. Their
products agree in stage $<101$, where projection of the actual
degree-201 five-sphere group is injective. Thus the common value
comes from the actual intersection
$e(C_{200}[2])\cap E^2 A_{199}$. Its image modulo $2C_{201}$
has dimension $b$ by (1) of that calculation. Every element of
$2C_{201}$ lifts along $p$ since $2q=0$, so the image in $V_{35}$
has dimension at most $b$ as well.

The rank in the boxed test and the dimensions of these finite
intersections have not been evaluated.

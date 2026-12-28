# Postcomposition by a map of filtration one

We need one case of a composition rule with an **actual map** on the
left. In the notation of [Baer, Proposition 2.2](https://arxiv.org/pdf/2609.23984#page=4),
the usual Leibniz rule takes a suspended class on the right. Our
right input on $S^{18}$ does not have that property. Here is a direct
construction for the mod-two Bousfield–Kan tower.

Let $X=S^m$, $Y=S^n$, $m>n>1$, and $f:X\to Y$. Let $a$ be the
filtration-one class of $f$, given by the Steenrod operations on its
mapping cone. For the applications below $f=\sigma_{11}:S^{18}\to S^{11}$
is the suspended Hopf map and $a=h_3$. There is a map of spectral
sequences raising filtration by one, preserving absolute stem and
inducing
$$
                   b\longmapsto a\smile E b
$$
on the second page. Here $E$ is algebraic suspension and the cup
product is Yoneda composition. In particular the induced map on
third pages commutes with $d_3$. No desuspension of $b$ is required.
We work in positive stems away from the fringe throughout.

## Lifting the map of towers

Write $R$ for the reduced free simplicial $\mathbb F_2$-vector space
functor, with unit $\eta$ and multiplication $\mu$. Use
$C^j Z=R^{j+1}Z$ and $W_j Z$ the intersection of the kernels of the
codegeneracies. Recall the [primary tower description](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/work/differentials/tracks.md#1-primary-matrices-in-the-actual-tower).
For partial totalizations $T_j Z$ there are natural principal
fibrations, with $T_{-1}=*$,
$$
      T_j Z \longrightarrow T_{j-1} Z
                 \xrightarrow{k_j} B_j Z=\Omega^{j-1}W_j Z
                 \qquad(j\ge1).
$$
The layer $L_j Z$ is $\Omega^j W_j Z$ and $T_0 Z=RZ$. Use the
based path model for each principal fibration. The naturality here
uses the matching splitting by the cofaces with positive index and
the identification of the boundary of a simplex with a based sphere.
All are functorial for maps of the underlying spaces. Equivalently
one can construct the tower recursively by homotopy pullback of
these natural boundary problems.

Choose a simplicial **linear** nullhomotopy $h$ of $R f$. It exists
by normalization over a field since $f$ is zero on reduced homology.
The homotopies $H_j=R^j h$ use the simplicial enrichment, applying
the functor at the same parameter. They commute with every
codegeneracy, including the last by linearity of $h$ and
$\mu R h=h\mu$. Thus they restrict to $W_j$. They commute with all
cofaces $C^j\to C^{j+1}$ except possibly the last, by naturality of
the unit. The matching projection commutes with $f$ itself. We do
not require the homotopies to commute with the matching splitting.

Write $f_j=T_j f$ and $g_j=B_j f$ and use $G_j=\Omega^{j-1}H_j$
on $B_j$ to contract $g_j$. Define
$$
               A_j:T_j X\longrightarrow T_{j+1}Y
$$
by lifting $f_j$ with the path $G_{j+1} k_{j+1}^X$ from
$k_{j+1}^Y f_j=g_{j+1} k_{j+1}^X$ to zero. To see the compatibility
with the projections $p_j$, a point of $T_j X$ is a pair $(u,\gamma)$
with $\gamma$ a path from $k_j^X u$ to zero. The two paths over
$f_{j-1}u$ defining $f_j(u,\gamma)$ and $A_{j-1}p_j(u,\gamma)$ are
$g_j\gamma$ and $G_j(k_j^X u,-)$. The square $G_j(\gamma(-),-)$,
constant on the two opposite-to-origin edges, gives the comparison
between them. At level zero use $h$ to contract $f_0$. This gives
the squares $p_{j+1} A_j \simeq A_{j-1}p_j$ with specified
homotopies. Adjacent arrows freely generate the tower, so these
squares give a map of towers up to coherent homotopy. For instance,
replace each source by the iterated mapping cylinders of the arrows
above it on any finite segment and use the indicated homotopies on
the cylinders. Taking homotopy fibers gives the asserted shift and
commutation with differentials.

## The map on fibers

Let $i_j:L_j\to T_j$ be the fiber inclusion. On a point of $L_j X$
the homotopy from $f_j i_j$ to zero is $\Omega G_j$ on the fiber
(or $h$ at zero). Consequently the induced map $L_j X\to L_{j+1}Y$
compares the two contractions of $k_{j+1}^Y f_j i_j$ obtained by
applying $k_{j+1}^Y i_j$ to the fiber homotopy and by applying
$G_{j+1}$ to $k_{j+1}^X i_j$. This is just the path formula for a
map on homotopy fibers.

On a layer the boundary problem is constant on the codimension-two
skeleton. The faces therefore give a pinch sum of the cofaces,
projected to $W_{j+1}$, after $j$ loops. One can make the preceding
comparison in $C^{j+1}$ by including $W_{j+1}$ there. Indeed the
alternating sum of the faces on $W_j$ already lands in $W_{j+1}$ by
the cosimplicial identities. Equivalently, collapse the skeleton,
use the same sphere parametrizations for both contractions and add
the maps in the simplicial vector space. This homotopy is natural for
the level maps $C^{j+1} f$. For $j=0$ use the difference of the two
vertices. All coface contractions now cancel except the last.
Before looping $j$ times the resulting loop of maps is the
restriction of $R^j D$, where
$$
 D:\ RX\longrightarrow\Omega R^2Y,\qquad
 D=(R\eta_Y\,h)^{-1} * (R h\, R\eta_X).
$$
Here $D$ is written as a loop of linear maps based at zero. Applying
$R^j$ means applying it to the parametrized maps. The common
endpoint of the two homotopies at parameter zero is
$R\eta_Y\,R f$. The direction of the loop does not matter over
$\mathbb F_2$. The codegeneracies of the difference are zero on
$W_j$ by the same identities.

## Identifying the operation

We give details because the value of a shifted map on the second
page cannot be inferred from the ordinary map on that page, which
vanishes here. Use the usual dual description of $\pi_* C^j Z$ as
the linear generator space $\widetilde H^*(R^j Z)$. A class $v$ in
this space is evaluated by the linear extension of a representing
cocycle to $C^j Z$. Write $u$ for the bottom generator of $RY$.

First evaluate $D$ on a Steenrod word $P u$ of degree $m+1$.
Precompose with $\eta_X$, which detects the only homotopy group
of $RX$. The second path in $D$ then evaluates $P u$ on the
nullhomotopy $h\eta_X$ of $\eta_Y f$. The first path uses the
linear extension of $\eta_Y^*(P u)$ on $RY$. This linear map to
$K(\mathbb F_2,m+1)$ is null as a linear map since $m+1>n$.
Contracting it identifies the first path with the restriction along
$f$ of a nullhomotopy on $Y$. Thus the difference evaluates $P$ on
the extension of the bottom generator across the cone of $f$.
There is no choice in that evaluation since $H^m Y=0$. Words of
other degrees give zero for dimension reasons. Call the resulting
functional $\theta(P)$. For $\sigma_{11}$ it is one on $Sq^8$,
by the mod-two Hopf invariant of the octonionic Hopf map and
suspension. It is zero on decomposables since the intervening
cohomology groups of the cone vanish.

For clarity, use the free unstable **module** bar resolution of the
sphere module $M_n=\Sigma^n\mathbb F_2$. Write $F$ for the free
unstable module on graded vector spaces, forgetting the module
structure between iterations. Its simplicial resolution has terms
$F^{j+1} M_n$. A generator in degree $j$ is a nested word
$[P_1|\dots|P_j]$ of operations with the instability bounds at every
step, acting on the bottom class. There is a natural comparison to
the algebra resolution $H^*C^\bullet Y$ by applying the free
unstable algebra functor on modules levelwise and sending the
generators to the same nested words. The innermost operation uses
$u$, and each subsequent operation acts on the generator obtained
by linear extension at the next free vector space. The maps respect
faces by evaluation of operations and degeneracies by insertion of
units.

This comparison computes the usual Ext identification. Indeed,
the free unstable algebra on $M_n$ is $H^*Y$. The module bar
resolution is split over graded vector spaces and has free
degeneracies. Applying the free unstable algebra functor on
modules gives a free simplicial resolution, as in
[Bousfield–Kan, §§12–13](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/bk-ss.pdf#page=21)
and the [archived primary comparison](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/work/differentials/tracks.md).
One can also compare it first to the Dold–Kan free resolution
there by the ordinary chain comparison theorem. The simplicial
homotopy equivalence survives application of the functor.
Comparison over the augmentation with the algebra cotriple
resolution is therefore a homotopy equivalence of free resolutions.
Passing to linear generators (quotient by products and positive
operations) and normalizing gives the required isomorphism on
homology. Normalization on the dual side quotients by degeneracies,
equivalently restricting the linear functionals to $W_j$.

On these generators the dual of the fiber map just constructed is
$$
 [P_1|\dots|P_j|P]\ \longmapsto\
                     \theta(P)[P_1|\dots|P_j].
$$
On the right use bottom degree $m$ and set a word violating
instability to zero. To see this, pull the linear extension of the
outer class back by the parametrized $R^j D$. Under the free
vector space adjunction this evaluates the outer class on the
previous loop of maps. The coefficient of the circle generator
commutes with each Steenrod operation by the suspension identity,
or by the Cartan formula since the loop is based at zero.
Iterating strips off the outer operations until the evaluation of
$D$ above. The restriction to normalized terms is legitimate since
the two contractions respect codegeneracies on the total sum.

Finally $\theta$ is the degree-one cocycle for the extension of
unstable modules given by the two cells of the cone. In the bar
resolution a comparison lifting this cocycle applies it to the
innermost letter, leaving the outer letters unchanged on bottom
degree $m+1$. This is a chain comparison by the bar differential
(the last two faces combine by the cocycle equation). Applying
$F(\Sigma V)\to\Sigma F(V)$ at each outer letter then imposes
the bounds for bottom degree $m$. Dually this is exactly suspension
of the right argument followed by Yoneda composition with $a$.
This proves the claimed identification and the required naturality
on the third page.

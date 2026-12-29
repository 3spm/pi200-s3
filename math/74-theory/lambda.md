# Reconstructing double suspension on the kernel of left multiplication

Write $U_m(n,s)$ for the ordinary unstable Adams second page of $S^m$
in absolute degree $n$ and filtration $s$. Work in positive relative
stems, with the [lambda conventions of Baer, §2](https://arxiv.org/pdf/2609.23984#page=3)
and the [primary chain comparisons](../31-prime2-degree73/ehp.md).
Set $A=U_3(n,s)$, $C=U_5(n+2,s)$ and use
$$
 J:A\to U_3(n+1,s+1),\qquad E^2:A\to C,\qquad
 H:U_3(n+2,s+1)\to C .
$$
Here $J$ is suspension followed by left multiplication by $\eta_3$.
Let $h$ be right multiplication by $h_0$, preserving absolute degree
and raising filtration by one.

In a minimal comparison for $J$ take the scalar part and the
$Sq^1$ coefficient $K:U_3(n,s)\to U_3(n+2,s+1)$.
For an input killed by the scalar $J$ and by $h$, we have
$$
                     \boxed{E^2x=H(Kx).}                       \tag{1}
$$
Consequently $E^2x=0$ exactly when $Kx$ lies in
$J U_3(n+1,s)$. No additional ambiguity from $h$ is needed in this
test. The criterion holds on the entire joint kernel. There is a
cone model below for $E^2$ even without either vanishing condition.

## A homotopy interchanging the two actions of $h_0$

Use the full lambda algebra over $\mathbb F_2$, graded by stem and
word length. Denote its differential by $d$ and write $L_i,R_i$
for left and right multiplication by $\lambda_i$. There is a
derivation $D$ preserving length with
$$
             D\lambda_i=\lambda_{i+1},\qquad
             dD+Dd=L_0+R_0.                                   \tag{2}
$$
For the first assertion apply the derivation of the free algebra to
$$
 \lambda_i\lambda_{2i+1+m}
 =\sum_{j=0}^{m-1}\binom{m-1-j}{j}\lambda_{i+m-j}\lambda_{2i+1+j}
 \quad (m\ge0).
$$
For $m\ge2$ the coefficient on
$\lambda_{i+m+1-j}\lambda_{2i+1+j}$ for $0\le j\le m$ on the left
after straightening is
$\binom{m-1-j}{j-2}+\binom{m-j}{j}$, with out-of-range terms
zero. On the right it is
$\binom{m-1-j}{j}+\binom{m-j}{j-1}$.
Pascal's formula gives equality, including at $j=m$ where both
sides are zero. At $m=0$ the two terms on the left cancel, and
at $m=1$ the two sides both give
$\lambda_{i+1}\lambda_{2i+2}+\lambda_{i+2}\lambda_{2i+1}$.
Both sides of the second assertion are derivations. On $\lambda_i$
for $i\ge1$, use
$$
 d\lambda_i=\sum_{j=0}^{i-1}
    \binom{i-1-j}{j+1}\lambda_{i-1-j}\lambda_j .
$$
The resulting sum is $\lambda_i\lambda_0$ plus
$\sum_{j=1}^{i-1}\binom{i-1-j}{j-1}\lambda_{i-j}\lambda_j$,
as required by straightening $\lambda_0\lambda_i$.
Both sides vanish on $\lambda_0$.

Write $\Lambda(m)$ for the subcomplex with first letter below $m$,
and $H_{m-1}$ for removal of a leading $\lambda_{m-1}$ and zero on
the other admissible words. Define
$$
 D_m z=Dz+\lambda_m H_{m-1}z .
$$
This lands in $\Lambda(m)$. In an admissible word, raising an index
away from the first place either preserves admissibility or produces
a pair $\lambda_i\lambda_{2i+1}=0$. Since $H_{m-1}$ is a chain map,
$$
             dD_m+D_md=L_0+R_0+(d\lambda_m)H_{m-1}.            \tag{3}
$$
In particular $d\lambda_3=0$, so the original homotopy works on
$\Lambda(3)$ after truncation.

One useful inclusion is
$$
           \lambda_{q-1}\Lambda(2q+1)\subseteq\Lambda(q+1),
           \qquad q\ge1 .
$$
Induct on word length simultaneously in $q$. The only nonzero
case requiring straightening is a leading $\lambda_{2q}$. Use
$\lambda_{q-1}\lambda_{2q}=\lambda_q\lambda_{2q-1}$, then apply
the induction hypothesis at $2q$ to the tail.
In particular $L_0\Lambda(3)\subseteq\Lambda(2)$.

## The cone of $J$

On $L=\Lambda(3)$ the operation $J$ is $L_1$, since
$\lambda_1x$ is admissible for admissible $x\in L$.
It is the chain comparison lifting $h_1$ with the two algebraic
suspensions in [§73](../73-doubles/#a-partial-class-in-stem-198).
In fact left multiplication by $\lambda_1$ commutes with the
lambda differential and all right coefficients in the free
resolution by associativity. The initial scalar evaluates
$Sq^2$. After desuspending the output resolution twice the
target of the comparison is a resolution of the sphere module.
The usual free comparison uniqueness therefore identifies this
map up to chain homotopy, as in the
[analogous computation for $P$](../31-prime2-degree73/ehp.md#primary-computations).

Write $H=H_2:L\to\Lambda(5)$.
In any positive stem its kernel is precisely $\lambda_1 L$,
since admissible words starting with $\lambda_0$ have stem zero.
Define $\phi$ by
$$
             d(\lambda_2 z)=\lambda_1\phi z+\lambda_2 dz .
$$
The difference has zero $H$ and $L_1$ is injective on cochains.
Thus $\phi$ is a chain map giving the algebraic EHP boundary.
In particular $\phi E^2=L_0$ since $d\lambda_2=\lambda_1\lambda_0$
and $L_0 L\subseteq\Lambda(2)$.

Use pairs $(a,b)$ with differential
$$
           (a,b)\longmapsto(da+Jb,db).
$$
At stem $k$ and filtration $s$ in $\Lambda(5)$, both entries
have length $s+1$ in $L$, of stems $k+2,k$ respectively.
Projection $(a,b)\mapsto Ha$ is a quasi-isomorphism. Indeed it
has chain section $z\mapsto(\lambda_2 z,\phi z)$ and its kernel
is contracted by $(Jc,b)\mapsto(0,c)$. In this model
$$
              E^2 x\ \sim\ (D_3 Jx,hx),\qquad h=R_0 .          \tag{4}
$$
In fact the section on $E^2x$ gives $(\lambda_2x,L_0x)$.
Add the chain homotopy with value $(0,D_3x)$ and use (3)
and $D_3 Jx=\lambda_2x+J D_3x$, since $\lambda_1\lambda_3=0$.

If $Jx=db$ for a cocycle $x$, then (4) has the simpler
representative
$$
                           (hb,hx).                            \tag{5}
$$
To see this, the two first entries differ by
$dD_3 b+L_0b$ by (3). The second term belongs to $\lambda_1 L$,
so the projections under $H$ are cohomologous. Also (5) is a
cocycle by $hJ=Jh$. This argument does not require $hx$ to be a
boundary.

## Moore coordinates and the whole image

The Moore cochain complex on $L$, writing bottom first, has
differential $(x,y)\mapsto(dx,dy+hx)$. This is the free lambda
resolution formula with the only positive source operation $Sq^1$.
On this complex $J$ acts on the two entries by left multiplication
by $\lambda_1$. In particular if $hx=dy$ and $Jx=db$, the top of
$J$ on the Moore lift $(x,y)$ after removing its bottom by $b$ is
$$
                         Jy+hb .
$$
Its $H$ image is precisely $E^2x$ by (5). Changing the lift adds
an image of $J$. Changing the null of the bottom adds an image of $h$,
which is also killed by $H$: by (3), $h=L_0$ on cohomology of $L$.
Also $h^2=0$ on $H^*L$ in positive stem, since
$L_0\lambda_1=0$ and $L_0L\subseteq\Lambda(2)$.

For passage to minimal coordinates use the
[two-cell rule](../57-moore/#the-comparison-on-two-units)
on the primary comparison and changes of resolutions. Restriction
to the bottom is the scalar operation $J$ and the lower-to-upper
entry is the $Sq^1$ coefficient $K$. Contractible pairs remain
contractible and chain homotopies transfer by the same Cartan
rule. In the ordinary minimal coordinates $d=0$, so for $hx=Jx=0$
one may take the pure bottom and the zero bottom null. This proves
(1), including independence of the choice of compatible comparison.

One can also see the transferred coordinates explicitly.
Take a contraction $(i,p,S)$ of the linear cochain complex $L$
onto its cohomology, with $pi=1$ and $dS+Sd=1+ip$.
On the cone of $J$ a projection to the cone of $pJi$ is
$(a,b)\mapsto(pa+pJSb,pb)$. This is a chain map by the
contraction identity and an equivalence by the two summands.
For $pJi x=0$ use $SJi x$ as the null of $Ji x$ in (5).
The projection gives the pair
$$
   (Kx,p h i x),\qquad K=p h S J i+p J S h i .
$$
Indeed on the Moore complex the comparison into $L$ is
$(x,y)\mapsto(ix,iy+Shi x)$ and the comparison back is
$(x,y)\mapsto(px,py+phSx)$. Applying $J$ between these maps
gives this same $K$ on the bottom-to-top entry. On the joint
kernel this agrees modulo $J$ with the minimal calculation above.
The pair formula uses the particular cone coordinates just chosen.

The following gives all the ranks of powers of $h$ on the five-sphere.
Take direct sums over filtration and put $V=\ker J\subseteq A$.
In the displayed formulas $K$ takes values modulo the image of $J$.
Then
$$
 \boxed{\begin{aligned}
 h^m C&=E^2 h^{m-1}V,\\
 h^m C\cap\operatorname{im}H&=H K(\ker h\cap h^{m-1}V),\\
 \dim h^m C&=\dim h^m V+\operatorname{rank}
    (K\bmod J\mid_{\ker h\cap h^{m-1}V}),\qquad m\ge1 .
 \end{aligned}}                                                 \tag{6}
$$
Use the natural shifts of filtration in each equality.
For the first identity it suffices to show $E^2\phi=h$.
Given a cocycle $z\in\Lambda(5)$, take
$x=\phi z$ and $b=\lambda_2z$ in (5). This gives
$E^2\phi z=H(hb)=hz$, as desired.
Now $V=\operatorname{im}\phi$ and $\phi E^2=h$.
Apply $\phi$ to the first line of (6) and use
$\ker\phi=\operatorname{im}H$, (1) and $\ker H=\operatorname{im}J$.
This proves the other two lines. In particular $h^3 C=0$ in
positive stem.

The same formulas hold at the abutment with $h=2$, using
log-order in place of dimension for groups which are not elementary.
For $K$ use the top of $J$ on a Moore extension, modulo $J$.
The required identity $HKx=E^2x$ on the joint kernel is the
[homotopy fibre argument](README.md#an-exact-kernel-identity).
The actual equality $2=E^2\phi=\phi E^2$ then gives the same
proof. For the [finite version](finite.md) there is a partial operation
on the kernel of $J$, exact EHP on the accelerated stages and
an exact part on the one-step image groups in the ordinary tower.

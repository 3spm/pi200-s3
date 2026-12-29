# A finite James–Hopf test for doubling

Use the accelerated free-group comparisons for
[the second James–Hopf map](../prime2-dec20/degrees/hopf/hopf.md#computing-the-jameshopf-coefficients)
and the [mixed-word splitting](../prime2-dec20/powerlift/#filtered-doubling).
The following argument gives a Moore lift **before** the connecting
map $q$ to the three-sphere. It requires no power formula at a finite
stage of the ordinary Adams tower.

## The sign map

Let $K$ model the two-sphere, $u:K\to K$ have degree $-1$, and write
$$
 A(m)=F(K)/\Gamma_{2m},\qquad B(m)=F(K\wedge K)/\Gamma_m.
$$
Then $F(u):A(m)\to A(m)$ is homotopic to group inversion,
compatibly with the projections.

Indeed pinch $K$ into two copies of itself and apply the mixed-word
splitting in the cited proof of filtered doubling. Fold the first copy
by the identity and the second by $u$. Every mixed word has a lowest
mixed bracket. Its restriction to the two letter inputs is a map
$K\wedge K\to\Gamma_2F(K)$. The adjoint after inclusion into $F(K)$
is a Whitehead product in $S^3$ and is zero since $S^3$ is an H-space.
The null lifts to $\Gamma_2$, since $F(K)/\Gamma_2$ has homotopy only
in degree two. As in the mixed-word argument, insert this null in the
larger word, extend freely, and use its weight bound to work at every
cutoff. The only remaining factors are the two single letters,
so the composite is homotopic to the product of the identity and
$F(u)$, in one of the two orders. The composite itself is induced
by a map of degree zero on $K$. This proves the assertion. The
subdivision convention of the cited splitting allows the pinch,
the degree map and the homotopies to be represented on common models.

The filtered James–Hopf map $H:A(m)\to B(m)$ is natural in $K$.
As $u\wedge u$ has degree one,
$$
 H\circ\mathrm{inv}\simeq H F(u)=F(u\wedge u)H\simeq H.
$$
In particular $2H_*=0$ on positive homotopy groups of these stages.
There is also a compatible Moore lift. On $\Omega A(m)$ the loop
of pointwise inversion is homotopic to loop reversal, by the usual
interchange of pointwise and loop multiplication. The map $\Omega H$
commutes with reversal. Hence $\Omega H$ is homotopic to its loop
inverse. Multiplication gives a nullhomotopy of twice $\Omega H$.
For $P_1=S^1\cup_2 e^2$ the adjoint extension is a map of towers
$$
 \Omega A(m)\longrightarrow \operatorname{Map}_*(P_1,B(m))
$$
restricting to $\Omega H$ on the lower cell.

## What transfers to the ordinary filtration

For $i<j$ put
$$
 T^{(k)}_{i,j}(n)=\operatorname{im}\big(
 \pi_n P^{(k)}_{\le j}\longrightarrow\pi_n P^{(k)}_{\le i}\big),
$$
with $P^{(k)}$ the ordinary tower of $S^k$. Then
$$
 H:T^{(3)}_{i,j}(n)\longrightarrow T^{(5)}_{i-1,j-1}(n)[2]
$$
is defined in the range of the comparisons and kills doubles. The
proof works equally well on the relative image groups of
[§66](../66-hidden19/#retaining-three-layers), lowering all four
indices by one. Indeed a page-two isomorphism gives an isomorphism
on the indicated image groups. Filter an image by raising the
starting grade of the representative through the higher stage.
The graded pieces at $s\le i$ are the symbols lifting through $j$
modulo incoming symbols, using the connecting lift to remove an
incoming symbol. These quotients depend only on page two and later
pages because $s<j$. For the absolute image one starts below the
first nonzero layer. This transfers the homomorphism and its
annihilation by two without requiring an inverse on the individual
stages. The same image argument applies to the Moore lift when using
the finite-source comparison, as in [§55](../55-joint21/power.md).

For instance take $T=T^{(3)}_{19,20}(200)$ and
$I=T^{(3)}_{19,27}(200)$ as in the [cokernel test](cokernel.md).
Right multiplication by $\eta$ also kills doubles, with target
$T^{(3)}_{20,21}(201)$ by the one-step shift of §66. Thus with
$$
 N=\ker(H|_T)\cap\ker(e|_T)
$$
one has $2I\subseteq 2T\subseteq N$ and
$$
 d(C_{20,27})\le e_0+\ell(N/2I).
$$
The two different contributions beyond $e_0$ in that test have
separate bounds
$$
 d(T/I)\le\ell\big(N/(N\cap I)\big),\qquad
 \dim((I\cap2T)/2I)\le\ell\big((I\cap N)/2I\big).
$$
No dimension of $N$ is assumed. In particular this calculation
does not import the identity $eR=2$ on actual homotopy groups into
a finite stage.

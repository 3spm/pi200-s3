# The filtration used at cut 37

This checks the first row of [filtered.md](../differentials/filtered.md)
and explains how to apply the filtration-36 comparison of
[f36.md](../exponent/f36.md) to the same bound. No equality of unstable
towers will be assumed.

The prefix can be measured with a Massey–Peterson tower of \(X=S^3\).
The geometric estimate uses a Bousfield–Kan tower. Write \(F^s_P,F^s_B\)
for their respective filtrations on the finite 2-primary homotopy group.
What is needed is
\[
                          F^s_P\subseteq F^s_B.
 \tag{1}
\]
Indeed the prefix bounds the quotient by \(F^s_P\), and every subgroup of
the bounded tail has length and generator number no larger than that tail.

There is a citation issue worth isolating. [Bousfield–Kan, Theorem 13.3,
pp. 99–100](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/bk-ss.pdf#page=21)
identifies the second page. Their introduction on p. 80 does not prove
agreement on all subsequent pages with the Massey–Peterson tower.
The following argument proves (1) directly.

## Cohomology at finite Massey–Peterson stages

Use the principal tower with structure maps in [Strom, §5.3, p. 185,
items (1)–(5)](https://www.impan.pl/shop/en/publication/transaction/download/product/88690#page=15).
All cohomology is over \(k=\mathbb F_2\).
Take the finite-type unstable free resolution \(P_\bullet\to M=\Sigma^3 k\)
used to realize the spherical sequence. Its generators in \(P_j\) have
degree at least \(3+j\), as holds for the lambda resolution and its minimal
summand. Write \(T_0=K(P_0)\), and for \(j\ge1\) write
\[
 T_j=\operatorname{fib}(T_{j-1}\xrightarrow{k_j}K_j),\qquad
 K_j=K(\Omega^{j-1}P_j).
\]
The coaugmentation \(X\to T_0\) realizes the augmentation. The map
\(k_1\) realizes \(d_1\). The restriction of \(k_{j+1}\) along
\(\Omega K_j\to T_j\) realizes \(\Omega^j d_{j+1}\).
Here \(\Omega\) on modules denotes algebraic looping.

Set \(L_j=\operatorname{im}(P_j\to P_{j-1})\) and
\(R_j=\Omega^{j-1}L_j\) for \(j\ge1\). These \(R_j\) are reduced unstable
modules, meaning that \(Sq_0\) is injective. Indeed \(L_1\) embeds in
\(P_0\). If \(C\) is reduced, \(\Omega\) preserves exactness of
\(0\to A\to B\to C\to0\), by the snake lemma applied to the natural top
square \(\Phi N\to N\), with cokernel \(\Sigma\Omega N\). Free unstable
modules are reduced, and looping a free module shifts its basis degrees
down by one here. Induction therefore gives injections
\(\Omega^iL_j\to\Omega^iP_{j-1}\) for \(0\le i<j\) and exact sequences
\[
             0\to R_{j+1}\to\Omega^jP_j\to\Omega R_j\to0 .
 \tag{2}
\]

For a reduced module \(R\), the free unstable algebra \(U(R)\) is
polynomial on any lifts of a homogeneous basis of \(R/Sq_0R\).
Indeed, iterating \(Sq_0\) on these lifts gives a vector-space basis,
and \(x^2=Sq_0x\). More generally \(U(N)\) has a vector-space basis of
square-free monomials on a homogeneous basis of \(N\), by the same
relations. In particular an inclusion of modules induces an injection
of free unstable algebras.

We claim that \(H^*T_{j-1}\) is free with basis \(1,u\) over a polynomial
subalgebra obtained by pulling back, along \(k_j\), lifts in
\(\Omega^{j-1}P_j\) of polynomial generators of \(U(R_j)\). Here \(u\)
is a degree-three lift of the sphere class from \(T_0\). In particular
the ideal of the positive polynomial generators is precisely the kernel
of \(H^*T_{j-1}\to H^*X\). This holds at \(T_0\) by the square-free basis,
since \(P_0/L_1=\Sigma^3 k\).

Suppose the claim holds at \(T_{j-1}\). The [Eilenberg–Moore spectral
sequence, Theorem 3.2](https://pi.math.cornell.edu/~hatcher/SSAT/SSch3.pdf)
for the homotopy fiber of \(k_j\) converges with the usual
cohomological Tor second page. Its base \(K_j\) is 3-connected and the
spaces are simply connected of finite type. Choose polynomial generators
of \(H^*K_j\) adapted to (2) after suspending once. The generators
corresponding to \(\Sigma\Omega R_j\) pull back to the polynomial
generators in the claim. The remaining generators correspond to
\(\Sigma R_{j+1}\) and their pullbacks belong to the ideal of the first
ones, because the composite from \(X\) is null. In the Koszul calculation
first take homology for the former variables, using freeness. The
remaining differential is zero. Equivalently quotient the partial
Koszul complex by its regular sequence before tensoring the rest.
The Tor page consequently has the graded dimensions of
\[
                       H^*X\otimes\Lambda(R_{j+1}).
 \tag{3}
\]
All these statements can be made degreewise for the locally finite
polynomial algebras. A Koszul generator loses one degree, accounting
for the desuspension in (3).

These dimensions are attained. In the Serre spectral sequence of
\(\Omega K_j\to T_j\to T_{j-1}\), the classes furnished by the next
\(k_{j+1}\) restrict to the indicated \(U(R_{j+1})\) in the fiber by
(2). Choose lifts of polynomial generators. All monomials in their
restrictions are independent permanent cycles in column zero.
Their products with \(u\) survive in column three. In fact \(d_2,d_3\)
vanish on the entire fiber column by naturality from the path fibration
of the 3-connected \(K_j\). The other possible source for column three,
column one, vanishes. No longer differential can enter column three.
The chosen products support no differential by multiplicativity.
Thus the corresponding lifts and their products with \(u\) are
independent in total cohomology. Their dimensions match (3) by the
square-free description of \(U(R_{j+1})\). This proves the claim for
the next stage.

In particular, for every \(j\ge1\),
\[
 H^*T_j\longrightarrow H^*X\text{ is onto},\qquad
 \ker(H^*T_{j-1}\to H^*X)\subseteq\ker(H^*T_{j-1}\to H^*T_j).
 \tag{4}
\]
The latter assertion holds since \(T_j\to T_{j-1}\) kills the positive
classes pulled back by \(k_j\).

## Comparing filtrations and using the primary matrices

Write \(B_j=\operatorname{Tot}_j(R^{\bullet+1} X)\) for the mod-two
Bousfield–Kan approximation, \(R\) the reduced free vector-space monad.
It is a principal tower with \(B_j=\operatorname{fib}(B_{j-1}\to C_j)\)
for a GEM \(C_j\), as explained in [tracks.md, §1](../differentials/tracks.md).
Build maps \(T_j\to B_j\) under \(X\). For \(j=0\) this is possible by
surjectivity on cohomology since \(B_0\) is a GEM. Given the preceding
map, the composite \(T_{j-1}\to B_{j-1}\to C_j\) is null on \(X\), so
it is null on \(T_j\) by (4), applied to each fundamental class. Its
chosen nullhomotopy can be adjusted to the prescribed one on \(X\).
The difference lies in \([X,\Omega C_j]\), and lifts from
\([T_j,\Omega C_j]\) by (4). This constructs the next map including the
homotopy under \(X\). Taking kernels of the maps from \(\pi_{200}X\) to
the two stages \(s-1\) proves (1). At this degree localization and
2-completion identify the same 2-primary summand.

Use [Baer, §2, pp. 3–5 and Theorem 2.5](https://arxiv.org/pdf/2609.23984#page=3)
for the spherical Massey–Peterson realization carrying the comparison
to Moore. For this tower the primary matrices on the adjacent GEM
arrows are already given by the looped resolution differentials, by
the tower axiom above. Split scalar unit pairs in the unstable free
resolution before looping the coordinate changes. The resulting minimal
resolution is isomorphic to the one in the prefix calculation by free
resolution comparison and degreewise triangular inversion. This realizes
the primary coordinates of [tracks.md](../differentials/tracks.md)
without its separate cosimplicial calculation in §1. Its pair-track
proof from §2 onward applies directly to this principal tower, including
the hidden-doubling calculation on the same coordinates. For the extra
filtration-36 estimate only injectivity of Baer's comparison on the
whole row is used. This is independent of the choice of minimal basis.
The argument does not identify its map with the first geometric lift.

The precise realization input here is the standard spherical
Massey–Peterson resolution with the prescribed adjacent GEM composites
and Baer's morphism of spectral sequences from that realization. A
second-page identification by itself would not supply this input.

## Checking the gap of two in the geometric comparison

The cubical formula at stage \(i\) uses precisely \(\operatorname{Tot}_{i-1}\),
by [Dundas–Rognes, Proposition 3.2, p. 5](https://arxiv.org/pdf/1704.05226#page=5).
Their cofinality proof is about the indexing categories and applies before
looping in spaces. The augmentation and the restriction dropping the first
unit direction commute with this identification. At \(i=37\) the fiber
therefore maps onto \(F_B^{37}\), with three loops shifting degree 200
to 197.

The derivative input is [Blans–Blom, Theorems 4.4.1 and 4.4.7, Corollary
4.4.4](https://arxiv.org/pdf/2410.20504#page=69). For the reduced finitary
functors in this construction the strong chain rule keeps the homotopies
of squares. Forget the right action throughout. The derivatives of the
suspension-spectrum and infinite-loop-space functors are both unary,
with the remaining action via the augmentation. The derivative of the
counit is the bar augmentation because its target is unary and its unary
map is the identity. This gives the adjunction used for the final
overlap in each diagonal. The free left module argument is natural in
the space on the smash-product vertices. Thus the retraction after
extension to \(H\mathbb F_2\) is a retraction of whole face diagrams.
No retraction compatible with a right action is required.

For the ordinary row the cumulative losses are \(1,4,11,26\). The
uncapped and capped targets at the four lifts are as follows.

| layer degree | upper stage \(h_k\) | lower stage | first index \(i\) where the cap changes the ordinary map |
|---|---:|---:|---:|
| 2 | 36 | 34 | 36 |
| 4 | 33 | 29 | 34 |
| 8 | 26 | 18 | 30 |
| 16 | 11 | 0, terminal projection | — |

For each later diagonal of degree \(d_n\) the transition of the grade
\(a\) quotient is needed at indices
\(c_n+2-a\le i\le38-a\). These are the ranges of the successive
arrows, excluding the initial object. The upper edge is the important
one for the cap. In the table an \(E\) refers to the suspension spectrum
of the actual fiber and \(R\) to its relative cofiber, as in filtered.md.

| grade | latest \(i\) | derivative nullity used |
|---|---:|---|
| 1, 2 | 37, 36 | original cube, including \(P_2R^1\simeq P_2E^0\) |
| 3 | 35 | \(E^1\) and the first uncapped Adams transition |
| 4 | 34 | \(E^1\) or \(R^2\) using the first fiber |
| 5 | 33 | \(E^2\) and the second uncapped Adams transition |
| 6–8 | 32 down to 30 | \(E^2\) or \(R^3\) using the second fiber |
| 9 | 29 | \(E^3\) and the third uncapped Adams transition |
| 10–16 | 28 down to 22 | \(E^3\) |

At the lower edge, in block \(d_{k-1}<a\le d_k\) the starting index is
at least \(c_{k-1}+1\), since \(c_n\ge c_k=c_{k-1}+d_k-1\).
Thus every indicated transition lies in its proven range.

The key point is that the grade-two quotient at index 36 uses the
original cube. To see why, write \(R\) for the cofiber of the suspended
loop target in the suspended fiber. On \(P_2\) the map to the original
suspended source is an equivalence. In the indecomposables bar all
nonlinear terms of arity at most two use only the unchanged linear
arity. The all-unary fiber is precisely the loop of the quadratic
target and is removed by the cofiber. At grade three, the lower-target
loop reappears as a direct summand, together with the homogeneous
third derivative of the actual fiber. The splitting is natural because
the suspended loop target through degree three equals the looped spectrum
target, its first nonlinear term having degree four. The grade-three
transition needs the genuine Adams step \(34\to33\) at \(i=35\).
It never asks for a nullhomotopy of the identity of stage 34 at \(i=36\).
The same argument applies at grades five and nine.

The transition of a relative cofiber uses the square of arrows with a
null source transition. After extension by \(H\), factor the square through
the arrow from zero to the lower target, using the square homotopy
concatenated with the source nullhomotopy. Under the functor taking a
map to the inclusion of its loop target in its fiber, this intermediate
arrow becomes an identity. Applying indecomposables pointwise preserves
the identity, so its cofiber vanishes. This does not assume exactness
of the indecomposables functor. For the ordinary row it is unnecessary
to prescribe a particular nullhomotopy on the unchanged subobject of
the pushout. Nullity follows by first factoring the transition through
the higher old piece after the mod-two extension and then applying its
null transition. The last overlap of the pushout is used *before* this
extension to obtain the intermediate map of derivative fibers. The
square homotopy here is supplied by the pushout itself. An unrelated
choice of homotopy of the two composites would not justify this step.

The identification of the geometric layer spectra and the final cutoff
use [Nervo, §§1.2–1.3, Propositions 1.3.1 and 1.3.6](https://arxiv.org/pdf/2609.31269#page=12).
At \(p=2,n=1,k=6\), the latter proposition gives an isomorphism through
degree 197 since \(197<2\cdot2^7-12-3=241\). Thus the argument needs
only the six layers, even though the geometric input involves the
circle. At the first layer [Nervo, Example 1.3.3](https://arxiv.org/pdf/2609.31269#page=13)
identifies the spectrum as \(\Sigma(S/2)\). This explains the use of
the stable stem 196 in the first image.

## A small check of the third layer

At the third layer put \(N=H^*W^1(3)\) and \(D=\mathcal A(2)\).
The freeness argument in [main-audit.md](../highvanish/main-audit.md)
applies to this \(N\). Indeed, by [Nervo, Proposition 1.2.5, Remark 1.2.6
and Proposition 1.3.1](https://arxiv.org/pdf/2609.31269#page=9), \(N\)
is the quotient of the two odd-sphere modules, both \(D\)-free. The
inclusion splits over the finite Frobenius algebra \(D\), so \(N\) is
graded free over \(D\). All syzygies in a minimal free \(\mathcal A\)
resolution are therefore \(D\)-free as well. If the first possible
generator degree at one filtration is \(t\), the next is at least
\(t+8\). In fact reduction modulo \(D^+\) embeds the syzygy modulo
\(D^+\) in the previous free module modulo \(D^+\), since its quotient
is \(D\)-free. The generator coefficients of a minimal syzygy all have
positive degree, and every operation of positive degree below eight
is in \(D^+\). Further reduction modulo \(\mathcal A^+\) gives the claim.

The self-contained check [layer3.py](layer3.py) computes the minimal
resolution through internal degree 39, starting at the bottom cell in
degree nine. In cohomological degree \(q\), the starting basis consists
of length-three admissible square words of sum \(q+5\) ending in 2 or 3.
For a free cover, use all admissible words on each free generator.
The action of a single square is by ordinary Adem reduction followed,
for the starting module, by projection to the specified basis. In each
degree take a basis of the current module modulo all positive square
images, lift those vectors as new generators, and compute the next kernel
by elimination. Powers of two suffice since the Adem relations express
every positive operation in these generators. The check tests spanning
of the prescribed image and that every kernel relation has only
positive-degree coefficients. Truncating at degree 39 cannot change a
lower degree since operations have nonnegative degree.

The lists below are the generator degrees through 39, given as offsets
from \(9+8f\).

| filtration \(f\) | offsets |
|---|---|
| 0 | 0, 8, 12, 24, 28 |
| 1 | 0, 4, 6, 7, 8, 16, 20, 20, 22 |
| 2 | 0, 12, 13, 14 |
| 3 | none |

Consequently the least possible stem at \(f\ge26\) is at least
\[
              40+8(f-3)-f=16+7f\ge198 .
\]
This rules out every third-layer contribution to the required stem
197 above the cut, including potential contributions at arbitrarily
large filtrations. Run **python3 -B layer3.py**. The fourth through
sixth layers are checked in [check_late.py](../highvanish/check_late.py)
using the same freeness argument.

## Accounting at this cut

The first image is \(I_{34,36}\), including both the top and bottom
Moore cells and the cost of lifting the representative to the next
geometric fiber. The [pinch calculation](pinch196.md) gives length
at most three. On the second layer restart at 29 and retain filtrations
at least 33. The incoming \(d_2\) from 32 and 35 and outgoing \(d_2\)
from 35 have their ordinary ranks. The source and target of the
[\(d_3\) on filtration 35](../lower/check/proof.md) also have their
ordinary \(E_3\) coordinates, since every earlier incoming source is
above 29. This permits the five dimensions there to be exhausted by
the four secondary losses and the one third-page loss. The next two
thresholds, 26 and 11, have zero second-page tails by the degree
arguments. The remaining ordinary fifth and sixth layers cost one
in total by the preceding checks.

Thus the proposed tail allowance is \(3+0+0+0+1=4\) for either length
or generators. With the prefix \(90,84\), this gives **94 and 88**,
and \(b\le46\) using \(a\ge1\). The filtration comparison changes
neither total. The geometric proof uses the stated derivative and
layer identifications, finite-type 2-completion and separated
convergence of the stable Adams towers. This audit does not independently
certify the complete prefix matrices or the tmf coefficient calculation.

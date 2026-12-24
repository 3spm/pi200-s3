# The known split class has high unstable Adams filtration

13 December 2026. This is a geometric argument accompanying the source audit.
It uses the stable filtration-four Adams self-map constructed in
`work/lower_ehp/filtration.md`, the ordinary split-class construction in
`work/lower_ehp/seed.md`, and ordinary mod-two Adams resolutions by GEMs.
No new high-stem differential or chart entry is used.

## Result

One may choose the established split element

\[
z\in\pi_{200}(S^3),\qquad 2z=0,
\]

with **ordinary unstable Adams filtration at least 93**. In particular,
if the filtration-34 candidate is nonzero on the limiting unstable Adams
page, its resulting element cannot be zero or the known split generator.
Under the retained convergence and exponent-four premises this proves the
conditional implication

\[
u\ne0\text{ in }E_\infty(U;200,34)
\quad\Longrightarrow\quad
a+b\ge2,\qquad a+2b\ge2.
\]

The implication does **not** require the original Moore symbol32 to survive
on the ordinary Moore limiting page. It does not assert that u survives.
It also does not imply a second split order-two factor or an order-four
element: the multiplicity bounds remain separate.

## A realization lemma in the stable range

Let \(M=S/2\), \(P_b=S^b\cup_2e^{b+1}\), and
\(I=\operatorname{fib}(S\to H\mathbb F_2)\). Suppose a stable map

\[
A:\Sigma^8M\longrightarrow M
\]

lifts to \(I^{\wedge r}\wedge M\). If

\[
b+9+(r-1)\le2b-2,
\tag{1}
\]

then its unstable representative
\(A_b:P_{b+8}\to P_b\) can be factored as r maps that induce zero on
all reduced mod-two homology, preceded by an unrestricted map.
Consequently A_b has unstable Adams filtration at least r, in the sense
needed for composition into any target Adams tower.

Here is a proof with the dimension bounds made explicit.

Put

\[
E_j=\Sigma^b(I^{\wedge j}\wedge M),
\qquad X_j=\Omega^\infty E_j,
\qquad 0\le j\le r.
\]

All E_j have homotopy concentrated in degrees at least b, since I and M
are connective. Thus all X_j are (b−1)-connected.
The stable maps \(E_j\to E_{j-1}\) are null after smashing with
\(H\mathbb F_2\). For example,
\(H\mathbb F_2\to H\mathbb F_2\wedge H\mathbb F_2\) has the
multiplication retraction; the preceding map in its fiber triangle is
therefore zero. Smashing that identity with the remaining factors proves
the assertion at every j.

The counit

\[
\Sigma^\infty X_j\longrightarrow E_j
\]

induces an isomorphism on mod-two homology in degrees at most 2b−2.
To verify the range, Freudenthal makes the unit on the (b−1)-connected
space X_j an isomorphism on homotopy through degree 2b−2. The triangle
identity makes the infinite-loop counit a retraction of that unit, so the
counit is an isomorphism in those degrees and a surjection in the next
degree. The corresponding homology assertion follows. Naturality now
shows that \(X_j\to X_{j-1}\) is zero on reduced mod-two homology in
degrees at most 2b−2. This assertion is deliberately restricted to that
range, not to all homology of these infinite-loop spaces.

Let N=b+9, the dimension of P_{b+8}. The given stable lift is adjoint to
a map P_{b+8}→X_r, which by cellular approximation factors through the
N-skeleton of X_r. Make the transition maps cellular and use the sequence
of skeleta

\[
X_r^{(N)}\longrightarrow X_{r-1}^{(N+1)}
 \longrightarrow\cdots\longrightarrow X_1^{(N+r-1)}.
\tag{2}
\]

Every arrow of (2) is zero on **all** reduced mod-two homology. Indeed its
source has dimension m≤N+r−2, and the inclusion of the (m+1)-skeleton of
its target into the full target induces a homology isomorphism through
degree m. The full transition is zero in these degrees by (1). There is
no source homology in larger degrees. The one extra target skeleton is
essential: using only m-skeleta would not justify the top homology degree.

The last full transition is a map

\[
X_1^{(N+r-1)}\longrightarrow X_0=QP_b.
\]

By (1) and Freudenthal, it has a lift to P_b: the stabilization unit
P_b→QP_b is (2b−1)-connected, while this source has dimension at most
2b−2. The lift is still zero on all reduced mod-two homology because
the unit induces a homology isomorphism through that source dimension.
Together with (2) this gives r homology-null maps.

Their composite, preceded by P_{b+8}→X_r^{(N)}, stabilizes to A.
Stabilization is injective on maps from P_{b+8}, since its dimension N
is at most 2b−2. Thus the composite equals the specified unstable
representative A_b up to homotopy.

## Why these factorizations imply Adams filtration

A composite of r mod-two homology-null maps into a space Y lifts through
r stages of any compatible ordinary Adams resolution of Y by mod-two
GEMs. This can be proved without a multiplicative structure on the tower.

For the last map f_1:Z_1→Y, its composite into the initial GEM is null:
maps into each K(F2,n) are classified by mod-two cohomology, on which f_1
is zero. Choose a lift Z_1→Y_1. If f_2:Z_2→Z_1 is the preceding
homology-null map, the composite Z_2→Y_1→K_1 is again null, because
precomposition by f_2 is zero on mod-two cohomology. Lift through Y_2
and continue. Arbitrary maps at the source can be precomposed without
affecting the conclusion.

Homology-null maps form an ideal under composition with arbitrary maps.
Thus the number of such factors adds when the factorizations of
successive A_b's are concatenated.

## Apply the lemma to the known generator

The archived self-map argument chooses A with a lift to M_4, equivalently
stable Adams filtration at least four. It uses the actual stage-4 lift
of the degree-eight Moore element, its order-two property in that
truncation, and extension across the Moore spectrum. Its KU-homology
action is an isomorphism. These are precisely the self-map hypotheses
allowed in the independent split-class construction.

For r=4, condition (1) reads b+12≤2b−2, or b≥14. All the suspended
Moore maps used in the degree-200 construction satisfy this range: with
the seed extension F:P_{16}→S^3, the generator is

\[
z=F\,A_{16}A_{24}\cdots A_{192}\,i_{200}.
\]

There are 23 self-maps. Each factors through four homology-null maps,
giving 92 such factors. The seed F is homology-null too, since the
positive reduced homology degrees of P_{16} and S^3 are disjoint.
Therefore z has ordinary unstable Adams filtration at least

\[
1+23\cdot4=93.
\]

The ordinary Hopf/K-theory detector in `seed.md` proves that this allowed
choice still generates a split C2. No identification of two arbitrary
extensions or of two arbitrary unstable self-map representatives is
being made.

If u is nonzero on E∞ at filtration34, convergence gives an element
x∈F^34X whose coset modulo F^35X is nonzero. Since z∈F^93X⊂F^35X,
x is neither0 nor z. Writing X=⟨z⟩⊕X0, its X0-component is nonzero.
Hence X0 has order at least2 and needs at least one generator, yielding
the displayed lower-bound implication.

## References and scope

The Freudenthal range used here is Hatcher, *Algebraic Topology*,
Corollary4.24, printed pp.360–361:
<https://pi.math.cornell.edu/~hatcher/AT/ATch4.pdf#page=24>.
The stable Moore self-map input and the exact choice of the split class
remain the archived constructions in `lower_ehp/filtration.md` and
`lower_ehp/seed.md`; their cited primary source for Adams self-maps is
Carrick–Davies, *A synthetic approach to detecting v1-periodic families*,
<https://arxiv.org/abs/2401.16508>.

The new argument here is the bounded skeletal realization and its
application to the filtration of the existing class. It does not claim
priority for the general filtration principle. It supplies an independence
certificate conditional on final survival, not a new survivor.

An independent review by the relative-obstruction agent found no flaw in
the connective-range, skeletal-padding, or final Freudenthal steps.

# Comparing the James–Hopf operation with the primary calculation

The application only needs naturality of ordinary and two-cell Adams differentials, plus a map of actual filtered groups for the primary rank bound. For the next layer see the separate argument in `R_secondary.md`.

## Statement

Use reduced simplicial models at the prime two. Let \(T\) denote the mod-two Bousfield–Kan tower and let \(P\) be the minimal unstable-module resolution of \(\Sigma^3\mathbb F_2\). The operator of interest is
\[
  R:\Omega S^3 \xrightarrow{H_2}\Omega S^5
    \xrightarrow{\Omega f}\Omega BS^3\simeq S^3 ,
\]
where \(f\) is adjoint to \(\eta_3\). A zigzag of tower maps suffices if every backwards arrow is an isomorphism from the second page and on the filtrations in use. The conclusion needed for the numerical application is weaker than a full formula for this map on lambda words.

1. There is such a zigzag from \(\Omega T(S^3)\) to \(T(S^3)\), of total filtration shift zero. It acts also after mapping out of a highly suspended finite complex with two cells.
2. In minimal coordinates its leading operation is represented by a matrix \(P\to\Omega P\) in the following restricted sense. For an input of absolute stem \(n\), test the comparison square only in the quotient by Milnor operations of excess greater than \(n-3\). The scalar at \(U(6,2)\to U(5,2)\) is one. The operation on a high two-cell source is obtained by applying the same leading matrix to its cohomology, then taking primary homology.
3. The weakened matrix system has exactly the same projected output for this application as the one previously imposing all unstable comparison equations. Thus it is unnecessary to identify the operation geometrically with a particular formula on every lambda word.

## A comparison via the total filtration

For \(X=S^3,BS^3\), use the accelerated lower mod-two central tower of its free Kan loop group
\[
 A_i X=GX/\Gamma_{2^{i+1}}GX,\qquad i\ge0 .
\]
The layers \(\Gamma_{2^i}/\Gamma_{2^{i+1}}\) are simplicial vector spaces. Let \(C^q X=L^{q+1}X\) be the mod-two free vector space resolution. Take the inverse diagram of the two restriction maps and form
\[
 D_t X=\operatorname{holim}_{i+q\le t}
     \operatorname{Tot}_q A_i(C^\bullet X).
\]
Use homotopy totalizations. The coaugmentation and quotient give comparisons
\[
 A_t X\ \longrightarrow\ D_t X\ \longleftarrow\ \Omega T_t X .
\]
For the second arrow use natural equivalences between the loop group and derived loop space level by level.

The first complex of the total filtration is the total complex of the normalized cosimplicial first complexes for \(A\). Adding a diagonal attaches independent fibers, one for each pair on that diagonal. At \((i,q)\) the fiber is the \(q\)-fold loop of the normalized degree-\(q\) part of the \(i\)th layer. The only connecting arrows one step away are the vertical connecting map for \(A\) and the horizontal alternating coface sum. Codegeneracies on the layers are linear and normalization is split. Equivalently use a Reedy fibrant replacement of the double tower and compute the same relative fibers. Comparisons are made in positive stem and at fixed internal degree, where the ordinary complexes have finite filtrations.

**The comparison of the two edge maps.** Write \(J^i(X)\) for the homotopy of the \(i\)-th accelerated layer with its first differential. There is a natural quasi-isomorphism
\[
             J^\bullet(X)\longrightarrow \mathcal W^\bullet(H_*X)
\]
for nice spaces in the sense of [Bousfield and Curtis, §2](https://math.mit.edu/~hrm/palestine/bousfield-curtis-spectral-sequence.pdf#page=3). To see the map itself, use their [intermediate filtration and Proposition 13.1](https://math.mit.edu/~hrm/palestine/bousfield-curtis-spectral-sequence.pdf#page=21). Between weights \(2^i\) and \(2^{i+1}\) insert the subgroup of weight \(2^i+1\). Denote the even and odd layer groups by \(V_i,W_i\), and the successive arrows by \(a_i:V_i\to W_i\) and \(b_i:W_i\to V_{i+1}\), with the connecting degree understood. Then
\[
 0\to\operatorname{coker} a_i\to J^i\to\ker a_i\to0.
\]
The projection to \(\ker a_i/\operatorname{im}b_{i-1}\) is a chain map for the next differential by the exact-couple definition. The kernel is acyclic. Indeed its two successive pieces are \(\operatorname{coker}a_i\) and \(\operatorname{im}b_{i-1}\). The composite from the former to the latter at index \(i+1\) is the isomorphism induced by \(b_i\), since odd homology vanishes. Proposition 13.1 identifies the remaining complex and differential with the fundamental complex. All maps are natural by the weight maps in §§12–13.

Both \(S^3\) and \(BS^3\) are nice. Their mod-two cohomology rings are a one-relation complete intersection and a polynomial algebra, respectively. The terms \(C^q X\) are simply connected products of mod-two Eilenberg–Mac Lane spaces of finite type in each degree. Their homology coalgebras are cofree, and the augmented cosimplicial homology is a resolution as in §6.1 by the extra contraction of the free vector space resolution after forgetting the operations. Equivalently, on cohomology the contraction is the inclusion of free generators, given by extending a cocycle linearly to the free vector space. Normalization is an exact direct summand, so we can use the preceding quasi-isomorphism on each column.

The resulting comparison is exactly the double complex of [Bousfield and Curtis, Lemmas 6.3 and 6.4 and proof 6.5](https://math.mit.edu/~hrm/palestine/bousfield-curtis-spectral-sequence.pdf#page=10). Taking homology in the cosimplicial direction first identifies the left edge by Lemma 6.4. Taking accelerated homology first leaves only accelerated index zero by Lemma 6.3. The right edge there is the mod-two Hurewicz map on the cosimplicial GEMs. It identifies each homotopy group with the spherical primitives detected in that lemma. Indeed the dual is projection of the free unstable algebra to the fundamental generators modulo products and positive operations. These calculations are first quadrant in the two filtration indices for each fixed internal degree. Thus the two specified tower maps induce isomorphisms on page two.


**Two-cell sources and filtrations.** The layers on each side are GEMs. A suspended two-cell source whose attachment is zero on mod-two cohomology gives a short exact sequence on first complexes, since precomposition by the attachment and its suspension into each GEM is zero. Comparing the two long exact sequences on homology proves the same page-two isomorphism for these sources. For ordinary homotopy, use the convergent towers of the project, including the accelerated tower convergence in [Bousfield and Curtis, Theorem 2.1](https://math.mit.edu/~hrm/palestine/bousfield-curtis-spectral-sequence.pdf#page=2). The total tower is under the same space. Its inverse limit is the homotopy limit of the double diagram, by taking all finite diagonals. Taking the accelerated limit first gives the totalization on the cosimplicial GEMs, which are already mod-two complete. In the positive degrees in use one can also check convergence directly. The stages have finite homotopy groups there and in the next degree. The inverse systems of images stabilize at every fixed stage. Thus the actual image filtration and the limiting pages agree. A filtered comparison inducing isomorphisms on the limiting pages between complete separated groups gives a filtered isomorphism by successive lifting.

## Maps with opposite filtration shifts

On the free simplicial group \(F[S^2]\), the simplicial James–Hopf invariant with two inputs goes to \(F[(S^2)^{\wedge 2}]\) and halves the weight bound. Use [Pavutnitskiy and Wu, Corollary 3.9 and Theorem 3.10](https://msp.org/agt/2019/19-1/agt-v19-n1-p03-s.pdf#page=21). Its restriction to positive words agrees with the James construction. It induces a map from stage \(i\) of the accelerated tower to stage \(i-1\) on the five-sphere.

Represent the adjoint \(S^4\to G(BS^3)\) of \(f\) by a map into \(\Gamma_2 G(BS^3)\). The obstruction is the mod-two Hurewicz class in \(H_5(BS^3)=0\), and the quotient map is a fibration of simplicial groups. Extend freely to a homomorphism on the free simplicial group. It takes weight at least \(k\) to weight at least \(2k\), by the commutator and power identities. The composite therefore preserves the accelerated filtration. At stage zero take the constant map. This is compatible with the tower since the image of the second factor is in weight at least two. For coset independence one can use the proof of Corollary 3.9 directly. If two words differ by an element of weight at least \(2^{i+1}\), their difference in the group ring lies in that power of the augmentation ideal. Every order-\(j\) augmented Fox coefficient of their James–Hopf images agrees mod two for \(2j<2^{i+1}\), by the polynomial bound of Theorem 3.8. The augmentation-ideal criterion in §3 therefore identifies the images modulo weight \(2^i\). This is essential because James–Hopf is a map of pointed sets degreewise. At the abutment the map is \(R\).

Finally, \(T(S^3)\to\Omega T(BS^3)\) is an isomorphism from page two. The comparison is induced by the map \(L\Omega Z\to\Omega L Z\) extending the looped unit linearly. Compatibility with multiplication and unit follows on free generators. For a connected free unstable algebra \(U(M)\) take desuspended indecomposables \(Q'U(M)=\Omega M\), with the module loop functor on the right. For a GEM, cohomology after looping is the free unstable algebra on these desuspended indecomposables. Thus one can compute the simplicial cohomology resolution for \(\Omega C^\bullet BS^3\) by applying \(U\Omega\) to a free unstable-module resolution of the module generated by the degree-four class and its iterated top squares. The justification is the free simplicial comparison in the project's primary-resolution proof. The only possible positive derived functor of \(\Omega\) is the desuspended kernel of top square. This follows from \(0\to\Phi P\to P\to\Sigma\Omega P\to0\) on free modules, where \(\Phi\) doubles degrees.

Here top square is injective and its desuspended cokernel is \(\Sigma^3\mathbb F_2\). Applying \(U\) preserves this simplicial equivalence by its finite length filtration in each internal degree, whose associated graded is exterior algebra. The augmentation identifies the fundamental class by cohomology suspension. Both simplicial algebras are free resolutions with a degeneracy basis and the comparison is an equivalence over the augmentation. Passing to ordinary indecomposables and then quotienting by positive operations gives the claimed page-two isomorphism. Together the arrows above give the asserted zigzag.

For normalization, the 2-local EHP segment
\[
 \pi_5 S^2\to\pi_6 S^3\xrightarrow{H_2}\pi_6 S^5
\]
has group orders \(2,4,2\), so \(H_2\) is onto. The last arrow of the composite on its nonzero image has value \(\eta_3\eta_4\ne0\). See [Neisendorfer, §4.9](https://citeseerx.ist.psu.edu/document?doi=06f5b9f9225e4f4eab5699117639eb3da0b3e3be&repid=rep1&type=pdf#page=158). In the primary resolution the only lines at absolute 6 are filtrations 2 and 3, and at 5 only filtration 2 occurs. In particular the filtration-2 to filtration-2 scalar must be one. It suffices here that the two classes have no earlier detections and that the nonzero \(\eta_3\eta_4\) has filtration exactly two, which follows also by its leading product.

## Transferring the leading operation

Use \(u\) for the degree of a layer factor \(K(\mathbb F_2,u)\). Take the based component and positive degrees. A layer map between GEMs yields a matrix of Steenrod operations on looping once, determined up to operations of excess \(>u-1\) on each input. This is the cohomology suspension description of the induced map on desuspended indecomposables. Composition is matrix multiplication in this range. The adjacent connecting map \(\Omega L_s\to L_{s+1}\) is itself a loop map for the towers used here. For a tower of simplicial groups use its classifying-space fiber sequences. For the unlooped BK tower use its principal matching fibrations. Thus its matrix \(d\) is defined through excess \(u-1\) and \(d^2=0\) through \(u-2\). The successive connecting composite on \(\Omega^2 L_s\) is null, and \(K(\mathbb F_2,u-2)\) detects exactly the operations of excess at most \(u-2\) applied to its fundamental class, including top squares. For any tower map linearized as above, the adjacent comparison square commutes through excess \(u-2\), by looping the connecting square once. A zero-degree input after looping requires only the scalar part of the ordinary homotopy square.

These cutoffs compose as needed. An operation of degree \(e\) on a generator of degree \(a\) produces degree \(a+e\). Testing a composite first through \(u-2\) never needs an intermediate layer map on anything above the degree one below its layer dimension after traversing one connecting arrow. Changes by terms of higher excess at an intermediate layer therefore make no difference.

To remove a scalar pivot from degree \(u\) in one layer to degree \(u-1\) in the next, make homogeneous row and column changes isolating the unit and transport the neighboring arrows. The transformations are triangular in positive operation degree after their scalar part. The only remaining entries that could meet this pair are those entering its first generator or leaving its second. The first vanish in the comparison range by the component of \(d^2\) ending at the second generator. The second vanish even through excess \(u-2\) on inputs of layer degree \(u-1\), by the component starting at the first generator. Thus inclusion and projection give comparison squares through the required cutoff. Removing the pair preserves the retained equations for \(d^2\), since any path through the pair with both endpoints retained uses an isolated zero entry. Perform this in increasing internal degree, locally finitely, or truncate at the highest internal degree in any desired square.

A backwards comparison that is an isomorphism on page two now has invertible scalar part in the remaining coordinates. Invert its triangular matrix recursively in operation degree. This gives an inverse comparison in the same range. On a high suspended two-cell test, take the primary cohomology complex before removing pairs. The same transformations and inverses act there because all operations in the small cell gap are in range and a scalar pair cancels on both cells. Thus the resulting matrix computes the comparison on primary homology, which commutes with later differentials by the zigzag. In the BK endpoints choose the minimal coordinates of the original calculation throughout. There the adjacent matrices are the given \(P\) matrices evaluated after the indicated loops. The input degree \(u=n-1\) gives precisely the stated cutoff \(n-3\).

## Numerical test of the weaker assertion

The second solver changes only the excess admitted on an equation, replacing the unrestricted unstable-module bound by the above bound. It retains the same unknowns. A homotopy normalization is still permitted. Adding a full unstable-module comparison boundary \(dh+hd\) changes no equation by \(d^2=0\) in the original resolutions. Its degree-zero matrix is zero by minimality. On the two-cell complex the change is a primary boundary homotopy. The pivots used for normalization are those of the original full homotopies, with no truncation on the choice of representative beyond the original operation width.

At width 16 the weaker solver has 1,410,282 pivots and the original has 1,410,292. The full scalar tables and the projections through operation degree 8 agree byte for byte. The following hashes are shared by both solvers.

* Scalar tables have SHA-256 54e2b209f180ec9e5bee46bc589170121c80d8c69a0d76f189165354ccb4d96e.
* Projected operations have SHA-256 185135bc6d962bf649a855ab58df048a9e821bbc90a9b5cfebc71eca05086f36.

The ungauged calculation gives identical scalar rows. The two ordinary uses are checked directly in [joint_bound.py](joint_bound.py). The next symbols used in the generator estimate require [the secondary argument](R_secondary.md).

# A possible filtered realization of the operator \(\lambda_1 H_3\)

This is an argument for review. The main numerical reductions do not require it. I use mod-2 Bousfield–Kan resolutions, the free simplicial vector space functor \(L\), and the conventions of [the primary-resolution comparison](../differentials/tracks.md). The operation considered here is related to the factorization of 2 in [the numerical notes](README.md). There is no assumption that the chosen section in that factorization reduces to this operation.

## 1. A one-step lift

Let \(X,Y\) be simply connected spaces of finite type and \(f:X\to Y\) a based map zero on reduced mod-2 homology. Choose a *linear* nullhomotopy \(v:Lf\simeq 0\). This exists since, on normalized simplicial chains over the field, a chain map inducing zero on homology is chain homotopic to zero. Write \(C^s X=L^{s+1}X\), \(d^i=L^i u L^{s+1-i}\) where \(u\) is the unit, and \(s^i\) for the codegeneracies induced by monad multiplication. Set \(v_s=L^s v\). These are simplicial homotopies linear in the input variable. Applying \(L\) to a homotopy means using its simplicial enrichment, extending pointwise linearly.

Use the cubical model
\[
 F_j X=\operatorname{tfib}_{A\subseteq[j]} L^{|A|}X
\]
with the directions ordered from outermost to innermost. The transitions omit the outermost direction. There is a map of towers \(F_j X\to F_{j+1}Y\), shifted by one and over \(f\). Indeed use the innermost direction of the target as an extra one. On the initial face use the maps \(L^k f\) for vertices of size \(k\). On the other face the nullhomotopy required for a map to the fiber is \(L^k(v u_X)\). This uses \(u_Y f=(Lf)u_X\). The homotopies are compatible with all remaining directions by naturality of the unit. They also restrict to the maps for one fewer outer direction.

The map of primary terms before passing to minimal resolutions is represented by
\[
 g_s:C^sX\longrightarrow \Omega C^{s+1}Y,\qquad
 g_s=(d^{s+1}v_s)^{-1}*(v_{s+1}d^{s+1}).
\]
The star concatenates paths, so the displayed loop is based at zero. Here and below one may use a reduced simplicial model for a double interval, collapsed at its endpoints. The maps are linear, since both paths are linear in the input and \(d^{s+1}\) has at least one outer \(L\).

To see the primary terms, write \(U_s(X)\) for the total fiber of the \(s\)-cube with vertices \(L^{k+1}X\) and arrows obtained by applying one additional outer \(L\) to all the arrows. Thus \(F_{s+1}X\to F_sX\to U_s(X)\) is a fiber sequence. All arrows in the last cube are linear. Its total fiber identifies with \(\Omega^s W_s(X)\) for \(W_s=\bigcap_{i<s}\ker s^i\), by the usual normalization splitting. More explicitly, the cube uses the cofaces other than \(d^0\). Taking the total cofiber in simplicial vector spaces quotients its final vertex by the sum of those coface images. The splitting by codegeneracies gives the normalized summand. The cube is cofibrant since the latching inclusions split, as seen by writing the coface images as degenerate summands for the reversed indexing. Total fiber is the corresponding iterated loop space. For the shifted map the extra innermost direction on the target gives the fiber of \(U_s Y\to U_s(LY)\). The initial-face map \(U_s(f)\) is null by the homotopies \(v_k\) on the vertices. Compare its nullhomotopy in the terminal face to the one above. At its final vertex the difference is exactly \(g_s\), and the induced map of total fibers is its normalized \(s\)-fold loop. All homotopies in this comparison retain the outer \(L\).

There are useful identities on cohomology. For \(0\le i\le s\),
\[
 g_{s+1}d^i \simeq (\Omega d^i) g_s.
\]
For the remaining coface
\[
 g_{s+1}d^{s+1}\simeq (\Omega d^{s+1})g_s+(\Omega d^{s+2})g_s.
\]
The first identities follow from naturality in the outer directions. For the last, paste the two paths at the two successive innermost units. The intermediate path cancels, using \(d^{s+1}d^{s+1}=d^{s+2}d^{s+1}\). Signs are immaterial over the field. All earlier codegeneracies commute in the corresponding manner, and \((\Omega s^s)g_s\simeq0\) since multiplication cancels the final unit, using linearity of \(v\) in the innermost case. This also verifies the normalized description. These identities use sums of maps to looped simplicial vector spaces, hence give sums on primitive classes.

## 2. The primitive submodule and the one-step chain map

Assume \(H^*X=U(M_X)\), \(H^*Y=U(M_Y)\) where \(U\) is the free unstable algebra on an unstable module in the usual Massey–Peterson sense. Take \(X=S^5\) and \(Y=BS^3\) below. Write \(P(M)\) for a free unstable-module resolution. After applying \(Q'\) of the primary-resolution comparison and normalizing, the target complex is equivalent to \(\Omega P(M_Y)\). At the level of each GEM \(C^sY\), the free unstable module on the looped fundamental classes is exactly \(Q'H^*C^sY\), sitting in \(H^*\Omega C^sY\). Here the cofaces act by the loop of the coface. The simplicial module of these classes therefore has a map, lowering resolution degree by one, into \(H^*C^\bullet X\) given by \(g_s^*\). The identities at the end of §1 make the alternating face sum a chain map. In using this assertion on the normalized quotient, the last codegeneracy maps to zero and the others give degenerate terms.

One must justify using \(P(M_X)\) here instead of \(\Sigma\Omega P(M_X)\). In each degree the image \(I_s\) of the indicated map is a free unstable submodule on a vector subspace of the linear fundamental classes. Indeed \(g_s\) is linear, so fundamental classes can be represented by linear cocycles, and \(H^*C^sX\) is the free unstable algebra on its fundamental classes. The identities of §1 imply that the \(I_s\) form a simplicial module, including for the generally nonlinear first coface. The subspaces of linear generators are preserved by degeneracies, which are dual to linear codegeneracies. Thus one may take the simplicial comparison
\[
 H^*C^\bullet X\longrightarrow U(P(M_X)_\bullet)
\]
to send \(I_\bullet\) to \(P(M_X)_\bullet\). To see this, split off degenerate generators in each dimension, first for the image and then for the rest. These splittings are compatible because the images and kernels of the linear map of generator spaces defining \(I_s\) commute with the preceding degeneracies and the corresponding linear face retractions. Equivalently, normalize with the retractions dual to \(d^{i+1}\). The last face on \(I\) is the indicated sum, and all these retractions are linear on generator spaces. The augmentation at zero lands in \(M_X\) since \(X=S^5\). Prescribed boundaries for the image generators can now be filled in \(P(M_X)_\bullet\), which resolves \(M_X\) on underlying graded vector spaces. Fill the other boundaries in \(U(P(M_X)_\bullet)\) as in the primary-resolution comparison. This yields a chain map
\[
 \Omega P_{s+1}(M_Y)\longrightarrow P_s(M_X)
\]
whose scalar coefficients give the induced map on \(E_2\). It is determined up to chain homotopy by its initial class, by freeness and exactness of the target resolution. The comparison after \(Q'\) still has the canonical effect on the \(E_2\) bases since all simplicial comparisons over the augmentation are homotopic.

For \(Y=BS^3\) the module \(M_Y\) is spanned by the iterated squares of the degree-four generator of \(H^*Y\). The lower positive squares on the generator vanish, by degree. Top square is injective, so \(L_1\Omega M_Y=0\) and \(\Omega M_Y=\Sigma^3\mathbb F_2\), with all higher derived loops zero. See [Nguyễn Thế Cường, §§2–3](https://www.viasm.edu.vn/Cms_Data/Contents/viasm/Media/file/ntcuong.pdf). The simplicial resolution \(\Omega C^\bullet Y\) computes the same spectral sequence as that of \(S^3\) after shifting homotopy degree by one. Indeed the canonical comparison \(C^\bullet(\Omega Y)\to\Omega C^\bullet Y\) comes from the map \(L\Omega Z\to\Omega LZ\) extending the looped unit linearly. Its compatibility with the unit and multiplication gives the cosimplicial comparison. The cohomology of \(\Omega C^\bullet Y\) is the free unstable algebra on the simplicial module \(Q'H^*C^\bullet Y\), whose normalized complex resolves \(\Sigma^3\mathbb F_2\) by the calculation just made. The augmentation identifies the generator by cohomology suspension. The comparison therefore induces an isomorphism on \(E_2\), by the free-resolution comparison of the primary-resolution note.

Take \(f\) adjoint to \(\eta_3\). The map on \(E_2\) from the sphere fundamental class must give \(\lambda_1\), since this is the only nonzero associated group in the target total degree. Explicitly in stem one the possible positive filtration terms are \(\lambda_1\lambda_0^j\), with those for \(j>0\) boundaries of \(\lambda_2\lambda_0^{j-1}\). The abutment class is nonzero, so its only possible leading term is nonzero as well. Thus the comparison is the class of \(Sq^2\) in \(\operatorname{Ext}^1_{\mathcal U}(\Sigma^3,\Sigma^5)\).

## 3. Identification in the lambda resolution

Here \(\Sigma^k\) denotes \(\Sigma^k\mathbb F_2\). The usual lambda resolution \(C(n)\) of \(\Sigma^n\) is free on admissible lambda words of length \(s\) in \(\Lambda(n)\), with generator degree \(n+\sum(i_j+1)\). Its cochain differential with coefficients in an unstable module \(V\) is
\[
 d(w\otimes v)=dw\otimes v+\sum_{a>0}w\lambda_{a-1}\otimes Sq^a v .
\]
The coefficient \(v\) has the degree of the generator. This differential squares to zero by the Adem relations and the dual lambda identities. The right products lie in the indicated truncation by admissibility and instability. One direct exactness check is to write a basis element as the sequence of the positive letters \(i_j+1\), followed by the admissible Steenrod word acting on the generator in *reverse order*. Every letter is at most \(n\) plus the sum of the preceding letters, by instability. The lambda portion has successive letters strictly less than twice the preceding letter and the Steenrod portion has successive letters at least twice their predecessors. Filter first by length and then by lexicographic order on these concatenated sequences. Scalar terms of the differential shorten the sequence. An Adem reduction on the Steenrod part of the moved letter shortens it or decreases the lexicographic order, and the dual of an inadmissible lambda rewrite decreases that order too. On the associated graded, the differential just shifts the division between the portions one step left when permitted. Every nonempty sequence that occurs has exactly two such divisions, paired by this differential. Indeed include all initial strict drops and subsequent weak doublings, choosing the vertex of transition on either side of the division. This proves exactness in positive internal degrees above the augmentation by finite filtration.

In this resolution the map \(C_{s+1}(3)\to C_s(5)\) dual to left multiplication by \(\lambda_1\) is a chain map by the displayed cochain formula, associativity and \(d\lambda_1=0\). Its initial coefficient is precisely the \(Sq^2\) class. Thus the shifted comparison above has this effect on the entire second page. Also \(C_{s-1}(5)\to\Omega C_s(3)\) dual to taking the coefficient after initial \(\lambda_2\) is a chain map. The prefix terms of the lambda differential have smaller initial index. In degree one the extra terminal operation \(Sq^3\) onto the degree-two desuspended generator vanishes by instability. This realizes the usual algebraic Hopf map \(H_3\) of [Baer, Proposition 2.1](https://arxiv.org/pdf/2609.23984#page=3), which commutes with the unstable Adams differentials.

Composing gives
\[
 C_s(3)\longrightarrow C_{s-1}(5)\longrightarrow \Omega C_s(3),
\]
and hence a primary chain map on the minimal resolution by chain comparison and functoriality of \(\Omega\). At the high stems under test the generator operations of the looped complex are the same operations as before looping. Its generator coordinates have been shifted down one. Consequently the small-degree equations used by the tester are ordinary Steenrod chain map equations for a lift of internal degree one. On \(E_2\) the operation is \(R=\lambda_1 H_3\), and the shifted comparison and Hopf map give its proposed naturality on later pages. The analogous formula for \(J=\lambda_1 E\) follows from unstable composition by left \(\eta_3\), with the right argument suspended, or by composing the same \(C_{s+1}(3)\to C_s(5)\) comparison with the coefficient map \(C_s(5)\to\Sigma^2 C_s(3)\) dual to inclusion.

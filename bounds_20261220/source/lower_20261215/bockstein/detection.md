# Actual detection from the two null relations

Work at two. Write \(U(n,s)\) for the mod-two unstable Adams second page of \(S^3\), in absolute degree \(n\) and filtration \(s\), in the [primary coordinates of the project](../../work/differentials/tracks.md). Write \(S(k,s)\) for stable sphere Ext in stem \(k\). In the minimal resolution a mask records the nonzero coordinates in increasing generator order, starting with bit 1.

**Claim.** Suppose \(A:S^{131}\to S^3\) is an actual map with symbol \(1\in U(131,9)\), and suppose \(A\nu=A\eta=0\). Put
\[
 W=S^{131}\cup_\nu e^{135}\cup_\eta e^{133},\qquad
 p:W\longrightarrow S^{135}\vee S^{133}.
\]
Take \(y,\gamma\) as in [the degree-65 calculation](../literature/nu65.md), so that \(y\) is detected by \(h_2h_5^2\), \(\gamma\in F^5\pi^S_{67}\), and \(\nu y=\eta\gamma\). For **every** extension \(B:W\to S^3\) of \(A\) and **every** lift \(L:S^{200}\to W\) of \((y,-\gamma)\) under \(p\), the actual composite \(BL\) has Adams filtration exactly 12 and symbol **3** in \(U(200,12)\). In particular it is nonzero.

The inputs here are the stated hypotheses on \(A\), the cited construction of \(y,\gamma\), the project primary comparison, and the [archived January 2025 sphere chart](../../work/sources/c225/README.md) in the [Lin–Wang–Xu conventions](https://arxiv.org/html/2412.10876v1). Only the listed primary Ext groups and products are used from this chart. For completion use Bousfield–Kan, *Homotopy Limits, Completions and Localizations*, in the simply connected finite-type case. The standard stable mod-two Adams resolution is used for a finite suspension spectrum.

Both choices exist. The assumed nulls give \(B\). The exact stable cofiber sequence gives \(L\), and the spaces involved are in the Freudenthal range in degree 200. The wedge projection is interpreted stably in that range. The argument below concerns actual products and does not require a differential rule for products of nonpermanent cycles.

## The two leading classes

For the source \(W\), the filtration-\(s\) primary group in the tower for maps to \(S^3\) is computed with coefficients \(\Sigma^s\widetilde H^*W\) in the project's unstable resolution. Equivalently, on the \(s\)-line take maps to the GEM layer and use the primary differential. This is the same comparison for suspended coefficient modules as in [the primary comparison, §1](../../work/differentials/tracks.md). The contributing single-cell groups in dimensions 131, 133 and 135 start in filtrations 9, 11 and 10, respectively. The coefficient exact sequence thus gives zero below filtration 9, and in filtration 9 restriction to the bottom is injective. In that degree \(U(131,9)\) is one-dimensional. The extension exists on the primary page as well, with both obstruction coefficients zero. Consequently every \(B\) has filtration 9 and the same unique symbol extending 1. In particular a different null of either attaching composite has no effect on this symbol.

For the stable factor, desuspend \(W\) by 131 and work in stem 69. The three cells contribute the sphere stems \(69,65,67\). All three have zero Ext in filtrations less than 3. In filtration 3 the top projection is an isomorphism
\[
 E_2(W;200,3)\ \xrightarrow{\ \cong\ }\
 S(65,3)\oplus S(67,3)
 =\langle h_1^2h_6,\ h_2h_5^2\rangle\oplus0.
\]
Indeed the incoming coefficient connecting map from \(S(66,2)\) to \(S(69,3)\) is onto, sending \(h_2h_6\) to \(h_2^2h_6\). The outgoing coefficient map on \(S(65,3)\) multiplies by \(h_2\) and is zero. The same isomorphism holds for the subcomplex \(C=S^{131}\cup_\nu e^{135}\), omitting the zero summand. These are just the long exact sequences for the cohomology modules, whose nonzero primary attachments are \(Sq^4\) and \(Sq^2\).

Any actual lift \(L\) has filtration at least 3. Its image \(y\) has filtration exactly 3, hence so does \(L\). There is no incoming differential on the top sphere in this filtration since \(S(66,1)=S(66,0)=0\). Thus its top symbol is \(h_2h_5^2\) already on the second page. This determines the full symbol uniquely by the isomorphism above, including all bottom-cell ambiguity. In particular it comes from \(C\) on the second page even if the actual map needs both attachments. No choice of the higher correction to \(y\), or of \(\gamma\) with the stated properties, changes this computation.

## Why the primary product detects an actual composite

Here is a direct connecting-map argument for the range used here. It suffices to work on finite complexes, all of them suspensions. Let \(g:D\to V\) induce zero on reduced mod-two cohomology. For a map \(f:V\to S^3\) represented in filtration \(j\ge 1\), precomposition by \(g\) raises filtration by at least one. The resulting next symbol is the connecting operation for
\[
 0\longrightarrow\Sigma \widetilde H^*D
 \longrightarrow\widetilde H^* Cg
 \longrightarrow\widetilde H^* V\longrightarrow0
\]
with the whole sequence suspended by \(j\). Here a symbol refers to the particular chosen tower representative, modulo the primary differential. It could still become a boundary from an earlier filtration.

To see this, write \(Y_j\to Y_{j-1}\) for the principal totalization stage with fiber \(G_j\), a product of Eilenberg–Mac Lane spaces. Choose a representative \(v:V\to G_j\) for \(f\) at that stage. Then \(vg\) is null, so choose an extension over \(Cg\). The composite with the next primary obstruction \(G_j\to B G_{j+1}\) vanishes on \(V\) up to the null supplied by the lift of \(f\). The resulting class on \(\Sigma D\) is exactly the new layer class of \(fg\). In the path model of \(Y_{j+1}\) it is the difference between the path supplied by that lift after precomposition and the path coming from the chosen extension. Pullback from \(\Sigma D\) to \(Cg\) on maps to the GEM is injective, since \(\Sigma g\) induces zero on cohomology. Thus the new class is obtained by extending a primary cocycle, applying the primary differential and reading the unique preimage on the suspended source. This is the cochain definition of the connecting map. The primary comparison is natural for these short exact sequences of suspended modules. This also explains the extra suspension at each step.

Apply this observation three times to \(L\). For clarity, such a factorization can be used in spaces even though the right symbol was computed stably. Take a stable mod-two Adams resolution
\[
 T_{i+1}\longrightarrow T_i\longrightarrow K_i,\qquad T_0=\Sigma^\infty W,
\]
with \(K_i\) a product of suspended mod-two Eilenberg–Mac Lane spectra, finite in each degree, chosen to give a free cohomology resolution. The transitions are zero on reduced mod-two cohomology. The \(T_i\) are supported in degrees at least 131. For example, use the ordinary resolution by smashing with the fiber of the unit to \(H\mathbb F_2\), which is connective. A lift of \(L\) to \(T_3\) exists by its filtration. The three cofiber short exact sequences, with their successive suspensions, splice to the standard length-three extension of \(\widetilde H^*W\) by \(\Sigma^3 H^*T_3\). Pushing out by the cohomology map of this lift gives the Adams symbol of \(L\). Indeed the free terms of the resolution are \(\Sigma^i H^*K_i\), and the cocycle in the third term is the restriction of the lift along the cohomology surjection from \(K_3\). This is dimension shifting in that resolution.

Choose finite-type CW models and use skeleta of dimensions 203, 202, 201 for \(T_1,T_2,T_3\), respectively. After cellular approximation we have the three transitions between these skeleta, ending at \(W\), and the lift from the 200-sphere. Each transition still induces zero in cohomology. In every potentially contributing degree the target skeleton has the full cohomology of its spectrum, since its cutoff is strictly above the source dimension. The comparison of the three short exact sequences with the full ones is natural. The pushed-out extension is therefore unchanged. These skeleta and maps can be realized by spaces. Induct on cell attachments and apply Freudenthal, since all bottom cells are in degree at least 131 and all relevant dimensions are at most 204. The same argument after desuspending once allows suspended representatives. The composite from the 200-sphere represents \(L\) by injectivity of stabilization.

Starting with \(B\) in filtration 9, the three connecting maps and final ordinary pullback therefore compute a representative for \(BL\) in filtration 12. Algebraically this is the Yoneda product by the right symbol suspended by 9. Stable coefficients can be used to compute this product. In the needed range the right module begins in internal degree \(131+9=140\) and computations end at \(200+12=212\). No instability relation can occur there, since \(212<2\cdot140\). Thus a stable free resolution and its lifts agree in the relevant degrees with their unstable counterparts. The argument computes the product of genuine maps even if it is unnecessary to decide intermediate differentials in any auxiliary spectral sequence.

## The product and its independence of basis

By naturality it suffices to restrict the extension to \(C\) and use the primary lift on \(C\). The following are the raw columns in the computed right bases, with bit masks in the fixed two-dimensional \(U(200,12)\).

| Coefficient | First column | Second column |
|---|---:|---:|
| \(C\), initial wider computation | 3 | 0 |
| \(C\), degree-limited recomputation | 3 | 0 |
| \(W\), direct joint computation | 3 | 0 |

One need not identify the two raw basis vectors individually. The kernel is precisely the line pinching to \(h_1^2h_6\). In fact \(h_2 h_1=0\), so at the primary level \(h_1\) coextends over \(\nu\) to a class in stem 5, filtration 1 of the desuspended \(C\). Multiplying by \(h_1 h_6\) gives a class with top \(h_1^2h_6\). After pairing the first factor with the extension one obtains an element in \(U(136,10)\). Right multiplication there by \(h_1h_6\) vanishes identically. The \(h_1\) matrix has columns \(4,0\) and the subsequent \(h_6\) matrix on \(U(137,11)\) has columns \(0,0,0\). Associativity of the primary product proves the kernel assertion. The other top generator \(h_2h_5^2\) therefore gives mask 3. This also permits addition of the kernel generator without changing the answer.

Finally \(U(201,s)=0\) for \(0\le s\le10\), excluding every incoming differential into filtration 12. The constructed representative comes from an actual composite, so it cannot support an outgoing differential. Its nonzero second-page symbol therefore survives and detects the composite in filtration exactly 12. Equivalently, the finite tower obstruction to raising this representative past 12 cannot be canceled by an earlier choice. The usual mod-two completion of the simply connected sphere agrees with the two-primary homotopy group in this positive finite stem. Detection itself already holds in the finite tower. No assertion about the order of \(BL\) follows from this argument alone.

## Reproduction

Run **python3 -B detection.py** for the small verifier on saved data. Run **sh detect_W.sh** to recompute the two right coefficient matrices from the wide unstable resolution with a C++17 compiler. The raw tables are **detect_nu.prod** and **detect_W.prod**, with matching dimension and coverage files. For the two coefficients the degree-zero free generator has quotient basis \(1,Sq^4\) and \(1,Sq^2,Sq^4\), respectively. The code resolves those quotients by degree-ordered elimination through relative stem 69 and filtration 3. The map from the filtration-9 generator at internal degree 140 is lifted for three stages. Unit coefficients on the generators at internal degree 212 give the columns above. The measured peaks were 74,268,672 and 107,560,960 bytes. The [stored decision](../shared/detection.json) includes the stable chart row identifiers and the checks for all incoming sources.

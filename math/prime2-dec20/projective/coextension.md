# A single coextension rules out the lower obstruction

Let \(K(m)=\Sigma^{m-1}M\) have top cell \(m\), where \(M=S/2\). On the sphere chart use the project's ordinary binary coordinates \(U(n,s)\). In the Moore chart use raw cohomology coordinates on both cells. Then the entire image of
\[
                 d_3: K(191)_{12}\longrightarrow K(190)_{15}
\]
has zero top coordinate 2. This assertion does not use solutions of any third differential system.

Indeed choose a suspended coextension \(\tilde\eta:S^{192}\to K(191)\) of \(\eta_{191}\), using \(2\eta=0\). It induces a map of filtration shift one and commutes with \(d_3\) on the third page. In the cone of this coextension \(Sq^2\) on the Moore top hits the added cell, by the map to the cone of its composite with the pinch. The same holds after desuspending once.

In the ordinary minimal resolution all five \(U(192,13)\) rows have zero coefficients at the generators of \(U(190,12)\) and \(U(191,12)\). Thus the whole source maps to zero by the primary connecting-map comparison. At the target, the \(U(191,16)\) row of mask 64 has only \(Sq^2\) from \(U(190,15)\) mask 2 and no term from \(U(189,15)\). Hence the same comparison reads precisely the indicated top bit. No second differential can remove this output, since the ordinary \(d_2\) on \(U(192,14)\) vanishes. It follows by commutation that the top bit vanishes, and the primary and second boundary ambiguities cannot change it.

Run **python3 -B coextension.py PATH** on the supplied source tree to verify the primary rows. The second differential statement is from the project's ordinary secondary calculation.

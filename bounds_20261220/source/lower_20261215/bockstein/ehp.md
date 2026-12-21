# The first suspension tests for the right factor on \(S^{61}\)

This is a finite primary calculation. Write \(U_k(n,s)\) for the mod-two unstable Adams second page of \(S^k\) in absolute stem \(n\) and filtration \(s\). Masks count basis vectors from bit zero. Use the primary identification and right product of [Baer, §§2 and 3.3](https://arxiv.org/pdf/2609.23984#page=4), with the project’s [Yoneda convention](../../work/differentials/leibniz.md). The left factor is the unique nonzero symbol in \(U_3(61,7)\), denoted by \(x\).

| Map on the row \(U_k(k+139,5)\) | Columns |
| --- | --- |
| \(x\circ -\) for \(k=61\) | \(0,3,0,0\) in \(U_3(200,12)\) |
| \(E,E^2,E^3\) for \(k=61\) | \(1,2,4,0\) in each case |
| \(E,E^2\) for \(k=62\) | \(1,2,4,0\) in both cases |
| \(E\) for \(k=63\) | \(1,2,4\) |

The dimensions of these four rows are \(4,4,3,3\). The product with \(x\) and the three suspensions out of \(S^{61}\) are direct chain lifts. For the product the generator in the left factor defines the scalar cochain in filtration 7. Lift to the target complex \(\Sigma^7 R(S^{61})\) by solving the primary chain equation on each successive generator in filtrations 8 through 12. On internal degree \(t+7\) all operations are evaluated in the target at the original degree \(t\), with its own instability bound. This realizes composition with the sevenfold suspension of the right factor. For suspension \(E^k\) use the analogous map \(R(S^{61+k})\to\Sigma^k R(S^{61})\) starting at filtration zero. Each basis comparison inverts the differential only on its image by triangular elimination. An input outside that image aborts. The program also checks equality with the stored generator differentials.

## The two EHP lines

The first two relevant algebraic \(P\) maps have source \(S(79,3)\) and \(S(78,3)\) in stable notation. Both are one-dimensional. Their generators are \(h_1 h_4 h_6\) and \(h_0 h_4 h_6\). In the lambda algebra \(P_k(v)=d(\lambda_k)v\). For \(k=61,62\), the class of \(d\lambda_k\) generates the one-dimensional \(U_k(2k-1,2)\). Each differential is nonzero with no possible length-one primitive in \(\Lambda(k)\). Evaluate the indicated right products by the coefficients of indecomposable squares. The generator numbers in the compact resolution files give
\[
 \begin{array}{c|ccc|c}
 k&\text{initial}&h_1\text{ or }h_0&h_4&h_6\\ \hline
 61&15&21&46&158\\
 62&15&21&49&173
 \end{array}
\]
The final column selects precisely mask 8 in both cases. As \(E P=0\), these values and the three direct matrices determine all remaining columns uniquely. In particular the \(P_{62}\) line has no preimage under \(E_{61}\). The stable differential on \(h_0 h_4 h_6\) is irrelevant to the bit-2 candidate.

## A representative through \(S^{75}\)

Use \(C\nu(m)=S^m\cup_\nu e^{m+4}\). On the primary page the extension over \(C\nu(131)\) of the sole generator \(A=h_3 h_6\in U_{61}(131,2)\) is unique, since \(A h_2=0\) and \(U_{61}(135,2)=0\). The corresponding extension for \(xA\in U_3(131,9)\) is likewise unique. The stable right factor in \(E_2(C\nu;69,3)\) pinches isomorphically to \(S(65,3)\), since \(h_2:S(66,2)\to S(69,3)\) is onto and \(h_2:S(65,3)\to S(68,4)\) is zero. In a common cone basis the two products have columns \(2,8\) and \(3,0\), respectively. The \(h_1^2 h_6\) top component is in the kernel of the latter map. Indeed it factors through a filtration-one coextension of \(h_1\) followed by \(h_1 h_6\). The primary product \(U_3(136,10)\,S(64,2)\) is identically zero, as checked in the [filtration-12 test](detect12.md). Consequently the component pinching to \(Y=h_2 h_5^2\) gives mask 2 or 10 in \(U_{61}(200,5)\). This ambiguity disappears under one suspension.

Here is an independent lambda calculation tracking that component. Parentheses list subscripts of a lambda word. Set
\[
\begin{aligned}
 A&=(7,63),&Y&=(3,31,31),\\
 a&=d(75)+(71,3)+(63,11),&
 b&=(15,23,31)+(39,15,15),\\
 c&=(23,23,31)+(23,39,15)+(39,23,15).
\end{aligned}
\]
The differential identities are \(da=A\lambda_3\), \(db=\lambda_3 Y\), \(dc=\lambda_7 b+(11)Y\). A representative for the cone pairing is \(z=A b+aY\).

To see the pairing in the same coordinates, use the lambda complexes \(V(Q)\) of [Bousfield–Curtis, §3](https://math.mit.edu/~hrm/palestine/bousfield-curtis-spectral-sequence.pdf#page=5) in the dual notation of the project. For a suspended cofiber coefficient module whose two generators are connected by \(Sq^4\), use the complex of pairs \((A,a)\) with differential \((dA,da+A\lambda_3)\), with the internal degrees separated by four. This computes Ext in that coefficient. Indeed its degree zero cycles are precisely module maps to the two-cell module by the defining formula for the lambda differential. Its positive cohomology vanishes on free modules by the two-term filtration and the corresponding fact for the two single coefficients. Termwise exactness in the other variable and dimension shifting now give the identification. Multiplication by \((b,Y)\) sends \((A,a)\) to \(A b+aY\), naturally and compatibly with the differential because \(db=\lambda_3Y\). Evaluating on the identity of the two-cell coefficient gives the right class itself, so dimension shifting identifies the operation with Yoneda composition. The suspension cuts needed for the four letters and the stable right factor hold in internal degrees 133 and 137.

By direct admissible reduction,
\[
 z=d\bigl(\lambda_{63}c+\lambda_{71}b+\lambda_{75}Y\bigr).
\]
The eight terms of \(z\) have first index at most 59. In \(\Lambda(72)\) through \(\Lambda(75)\) the first two summands inside the differential are already allowed, so the class equals \(P_{75}(Y)\) after suspension to \(S^{75}\). To test nonvanishing, eliminate the length-four boundaries in internal degree 144 in increasing order of the first subscript. For first index at most 74, the 77,869 admissible columns have rank 75,545 and leave ten terms of \(z\) after reduction. Allowing index 75 increases the rank to 76,343 among 78,711 columns and the residual becomes zero. Thus this primary class first vanishes at \(S^{76}\). The calculation does not decide all differentials out of its desuspension in \(U_{61}(200,5)\).

## Files

The raw matrices are in the four-column text tables under sus61. Each line lists input absolute stem, input filtration, input index and output index of a nonzero entry. The complete small decision table is in [primary61.json](../shared/primary61.json). The inclusion to the formal Moore-module calculation is also recorded there. It is unnecessary for the sphere assertions.

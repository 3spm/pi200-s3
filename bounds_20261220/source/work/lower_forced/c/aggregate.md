# The third layer at 2

Work under the project's ordinary tower, stable layer and convergence hypotheses. Let \(W_i\) be the stage through arity \(2^i\), with layers \(L_i=A,B,C,D,E\) for \(i=1,\ldots,5\) at the circle. Thus \(A=\Sigma M\) for \(M=S/2\). Write \(T_n=\pi_n T\) here and \(\ell H=\log_2 |H|\). Let \(i_k\) denote the homomorphism induced by the fiber inclusion and \(p_k\) the stage projection. The boundary maps are
\[
 \partial_k(n)\colon (W_{k-1})_n\longrightarrow (L_k)_{n-1}.
\]
All statements use *actual* homotopy groups at 2. An Adams-page upper bound on a layer supplies no lower bound on its order.

## The first-layer detector

There is a split order-two class in \(X=(W_5)_{197}\) whose composite with
\[
 q\colon X\longrightarrow A_{197}=\pi_{196} M\longrightarrow KO_{196} M=\mathbb Z/2
\]
is nonzero. Here is a short proof identifying the first projection itself as a detector, refining the location of the split class in the inherited §220 construction.

The second and third layers have zero stable Adams second pages in stem 13. In each triple below the numbers are the cochain dimension, incoming rank and outgoing rank. All higher rows vanish using the inherited freeness bounds \(3+4f\le 13+f\) and \(9+8f\le 13+f\).

| \(f\) | \(B\) | \(C\) |
|---|---|---|
| 0 | 2,0,2 | 2,0,2 |
| 1 | 8,2,6 | |
| 2 | 11,6,5 | |
| 3 | 8,5,3 | |

Higher layers start at 23. The first projection therefore injects the 2-primary \(\pi_{16} S^3=\mathbb Z/2\) into \(A_{13}=\pi_{12} M\). The Moore exact sequence and the classical tables \(\pi_{12}S=0\), \(\pi_{11}S=\mathbb Z/8\) at 2 identify the latter with \(\pi_{11}S[2]\). For the connective image-of-J spectrum \(j\), the unit is an isomorphism on stem 11, which is entirely image J, and \(\pi_{12}j=0\). Thus \(\pi_{12}M\to\pi_{12}(j\wedge M)\) is an isomorphism. The map to \(KO_{12} M\) is an isomorphism as in §220. Indeed \(j\to ko\to\Sigma^4 ksp\) gives injectivity since \(\pi_9(ksp\wedge M)=0\), and the target has order two. The relevant coefficient facts can also be read from the [stable tables](https://spheres.konradvoelkel.com/classical-stable/) and the [image-of-J calculation of Bruner and Rognes](https://digitalcommons.wayne.edu/mathfrp/79/).

Let \(g\colon S^{13}\to W(S^1)\) generate, and extend it to \(G\colon M_{13}\to W(S^1)\), with \(M_d\) the two-cell Moore space of bottom degree \(d\). Compose with 23 iterates of the Adams self-map \(M_{21}\to M_{13}\) and restrict to the bottom \(S^{197}\). This self-map exists by Freudenthal, since \(M_{13}\) is 12-connected and \(M_{21}\) has dimension 22. The resulting class has order at most two. Complexification is an isomorphism on the \(KO\)-homology of the bottom class in degrees \(0\bmod8\) for \(M\), so each iterate carries that class to the corresponding Bott translate by the Adams self-map property in \(KU\). The stable adjoint of the first projection of \(G\) extends \(KO\)-linearly and takes the initial bottom class to a nonzero class. Consequently the composite with \(q\) is nonzero, as claimed. This argument does not require the spherical Hopf invariant description of the first projection or an identification of that projection with Mahowald's map.

## Exact criterion for a third-layer contribution

Put \(U=\operatorname{im}\partial_3(198)\subseteq C_{197}\) and \(V=\ker(\partial_4(197)i_3)\subseteq C_{197}\). One has \(U\subseteq V\) by exactness. There are two induced homomorphisms:
\[
 t\colon\ker\partial_2(198)\to C_{197}/\operatorname{im}(\partial_3(198)i_2),
 \qquad
 w\colon V\to E_{196}/\operatorname{im}(\partial_5(197)i_4).
\]
For \(t\), lift from \(A_{198}\) to \((W_2)_{198}\) and take \(\partial_3(198)\). For \(w\), send \(c\) to \(i_3 c\), lift it to \((W_4)_{197}\), and take \(\partial_5(197)\). In each case the difference of two lifts lies in the image of the preceding fiber, which disappears in the stated quotient. This also proves additivity without choosing a linear section. In particular \(w(U)=0\). If \(u_B,u_A,v_D,v_E\) are the log-orders of the images of \(\partial_3(198)i_2,t,\partial_4(197)i_3,w\) respectively, the precise third-layer contribution is
\[
 c_3=\ell\big((\ker w)/U\big)
    =\ell C_{197}-u_B-u_A-v_D-v_E\ge0.
\]
Indeed \(\ker w/U\) maps isomorphically to the kernel of \((W_3)_{197}\to(W_2)_{197}\) intersected with the image of \(X\). This records all incoming and outgoing tests, including those that skip a layer. In particular a proposed class must pass the last test in the quotient of \(E_{196}\), not merely map to zero in \(D_{196}\).

Let \(K\) be the kernel of \(X\to(W_2)_{197}\). Then \(K\subseteq\ker q\) and \(\ell K\ge c_3\). Since \(q\) splits, the exponent-four assumption gives
\[
 L\ge1+c_3,\qquad G\ge1+\lceil c_3/2\rceil.
\]
In particular, to gain one unit in both objectives it suffices to prove
\(\ell C_{197}>u_B+u_A+v_D+v_E\). Equivalently, writing \(p_f,q_f\) for the total ordinary stable Adams incident incoming and outgoing ranks at \((197,f)\) in \(C\) across actual pages \(r\ge2\), the inherited diagonal of size 98 gives the exact threshold
\[
 \sum_f(p_f+q_f)+u_B+u_A+v_D+v_E\le97 .
\]
No term can be evaluated by counting chart slots marked as outgoing cycles alone.

## Replay

The low stem triples are in [seed.log](seed.log). Use [replay.sh](replay.sh) with the project's corrected Lin resolution, the index generated by the stable layer scripts and [the small cochain calculator](small.cc). This small calculator is a modification of the shared stable layer algorithm, using an extra cross term for products and a matrix-size check. The proof uses the first two blocks of that log, then the inputs of §220 only for the Moore periodic self-map and ordinary \(\pi_{16}S^3\) calculation.


## A sufficient test in filtration thirteen

The same argument as [the calculation for the second layer](../../stabletails/later.md), with the tower pulled back to the third fiber, gives an additional implication under [the filtered lifting hypotheses](../../lower/criterion.md). Write
\[
 I_s=i_3(F^s C_{197}),\qquad I_s^\infty=I_s\cap\operatorname{im}(X\to(W_3)_{197}),\qquad
 T_L(h)=\sum_{f\ge\max(0,h)}\dim E_2(L;196,f).
\]
Then
\[
 \ell I_s^\infty\ge \ell I_s-T_D(s-1)-T_E(s-5).
\]
Indeed starting with the Adams tower on C, the positive grades of each restricted polynomial approximation are all multiples of 8. There are two grades through arity 16 and four through arity 32. The first diagonal of the lifting argument therefore loses one index to D and gives a fiber tower with transition threshold two. The second diagonal has loss \(2+4-1=5\) to E. Each actual obstruction factors through an image from filtration \(s-l\) to \(s-l-1\) for the corresponding loss \(l\), using the ordinary groups when \(s-l\le0\). The Adams length of that image is bounded by the displayed tail since its filtration is strictly above the truncation index. Passing to images cannot increase the lifting index.

By the degree-196 support bounds D vanishes above 11 and E above one. Thus \(I_{13}=I_{13}^\infty\). In particular proving
\[
 \ell F^{13} C_{197}>\ell\big(U\cap F^{13} C_{197}\big)
\]
would already raise both lower bounds to two. There are seven second-page possibilities at filtrations 13 and 14, with no ordinary outgoing target. The ordinary incoming and geometric incoming ranks there remain necessary.

## The immediate incoming symbol at filtration two

The geometric map \(\partial_3(198)i_2\) from \(B_{198}\) to \(C_{197}\) lands in \(F^2\). Modulo \(F^3\) its image lies in the line
\[
 \langle x_{189}h_3h_1\rangle\subset E_2(C;197,2).
\]
Thus the independent symbol \(x_{69}h_1 h_7\) of [the ordinary calculation](survival.md), if permanent, cannot arise from this immediate boundary. This argument leaves the separate earlier-layer image \(t\) open.

Here is the comparison in detail. Pull the third stage back over the fiber \(\Omega^\infty B\) of the second stage. Its connecting map on loop spaces has source \(\Omega^\infty\Sigma^{-1}B\) and target \(\Omega^\infty C\). The adjoint of the connecting map factors through the quadratic approximation \(T(\Sigma^{-1}B)\) because the stable source starts in degree four in the suspension variable, and the target has degree eight. For this statement use the odd-sphere unitary polynomial model of [the lifting comparison](../../lower/criterion.md), §§2–3. The first two positive grades of the suspended source are \(J=\Sigma^{-1}B\) and \((J^{\wedge 2})_{h\Sigma_2}\). The corresponding truncated functor identifies with \(T(J)\) by the homogeneous formula and connectivity comparison of that argument.

With minimal stable Adams towers for \(J,C\), the spectra \(T(J_i)\times_{J_i}J_{i+1}\) have mod-two homology-null transitions. The transition factors through \(T(J_i)\), with the first map landing after mod-two base change in the quadratic part, and the second map killing that part. Successive lifts to \(C_i\) therefore give a map of pointed towers \(\Omega^\infty J_{i+1}\to\Omega^\infty C_i\). The leading loss is at most one.

By [the second-layer computation](../../lower_height2/second.md), \(E_2(B;198,s)=0\) below filtration three, and the only symbol in filtration three is \((x^B_{63}h_7)h_3h_1\). Apply the [restricted primary comparison](../../crosscheck/incoming4.md), §§2–3, on generator stems 189 through 197 of J. All operations in this range are stable since even after two loops their source degrees are at least 187 and the outputs are at most 197. The minimal primary operations cannot decrease stem, so entries outside the window cannot affect the matrix identity. Precompose the comparison with a resolution lift for the symbol \(x^B_{63}h_7\) at \(E_2(J;189,1)\). The resulting degree-zero lift in that range represents its image at \(E_2(C;189,0)\). Thus the product maps to \(E_2(C;189,0)h_3h_1\), the asserted line. The target has no possible ordinary incoming differential in filtration two. There is no ambiguity from changing an ordinary symbol by such a boundary.

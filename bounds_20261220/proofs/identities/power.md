# The uncorrected James–Hopf map recovers doubling

Let \(A_n=\pi_n(S^3)_{(2)}\), \(B_n=\pi_n(S^5)_{(2)}\), and let \(H:A_n\to B_n\) denote the second James–Hopf invariant. Use \(q:B_n\to A_{n-1}\) induced by \(\bar\eta:\Omega S^5\to S^3\langle3\rangle\to S^3\), the extension of \(\eta_3\) used in the project. Write \(R=qH\), \(e(x)=x\eta_n\), and \(J(x)=\eta_3 E x\). We work in degrees \(n\ge 8\) so all indicated loop-space homotopy groups are abelian and the connected covers do not affect them.

Then
\[
                eR=Re=2\,\mathrm{id}_{A_n}.
\]
This sharpens equality up to a self-equivalence. In particular it identifies the entire filtration jump table of the composite with the jump table of doubling, without having to show a self-equivalence preserves the Adams filtration.

Use the diagrams and Lemmas 3.1–3.3 in [S. D. Theriault, *2-Primary Exponent Bounds for Lie Groups of Low Rank*, pp. 125–127](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A91D310265DC90779CC2A34CAFDED0F0/S0008439500021172a.pdf#page=7). Write \(j:S^3\langle3\rangle\to SU(3)\langle3\rangle\) for inclusion. The two fiber rows preceding Lemma 3.3 extend one term to the left to give
\[
\begin{array}{ccccccc}
\Omega^2S^3\langle3\rangle &\xrightarrow{\Omega H}&\Omega^2 S^5&\xrightarrow{\phi}& S^3 &\xrightarrow{i}&\Omega S^3\langle3\rangle\\
\downarrow{\rm id} &&\downarrow\epsilon &&\downarrow E^2&&\downarrow{\rm id}\\
\Omega^2S^3\langle3\rangle &\xrightarrow{\Omega^2 j}& \Omega^2 SU(3)\langle3\rangle &\longrightarrow& \Omega^2S^5 &\xrightarrow{\Omega\bar\eta}& \Omega S^3\langle3\rangle .
\end{array}
\]
Indeed take the induced map of homotopy fibers of the right square with \(i\simeq(\Omega\bar\eta) E^2\). In the path model the map on the preceding loop-of-the-base term is the identity. The upper identification is the EHP fiber sequence with its given map \(H\), and the lower identification comes from the sphere bundle of \(SU(3)\). Thus we can and do use \(\epsilon\) satisfying \(\epsilon\,\Omega H\simeq\Omega^2 j\). A reversal of the loop convention changes a sign, which has no effect on the final doubled class.

On homotopy groups
\[
             2q=q\,2=q E^2\phi=i\phi=0
\]
by Lemma 3.2 and exactness of the top row. Consequently \(\ker j_* = \operatorname{im}q\) has exponent at most two.

Let \(f\) be a lift of \(\Omega H\) through the fiber of squaring as in Lemma 3.3. In that lemma take \(\gamma\) induced using the indicated \(\epsilon\). With \(p\) the fiber projection, its diagram gives
\[
 (\Omega^3 j)\gamma\,\Omega f\simeq(\Omega\epsilon) p\,\Omega f
       \simeq (\Omega\epsilon)(\Omega^2 H)\simeq\Omega^3 j .
\]
In particular the homomorphism \((\gamma\Omega f)_* -1\) has image in \(\operatorname{im}q\), so \(2(\gamma\Omega f)_*=2\).

Finally apply Lemma 3.1, looped once, to \((\Omega f)_*x\) and then apply \(\gamma_*\). Squaring on the fiber is projection to the sphere, precomposition by \(\eta\), then inclusion of the loop summand. The restriction of \(\gamma\) to that summand is \(\Omega^3\bar\eta\) by Lemma 3.3. We find
\[
 2x=2\gamma_* (\Omega f)_*x=q((Hx)\eta_n)=eRx.
\]
The last identity follows by adjunction. The same argument with \(H\), which is a loop-space-domain map on the adjoints and hence commutes with precomposition by the corresponding desuspension, gives \(Re=eR\). No atomicity or choice of inverse of \(\gamma\Omega f\) enters this computation.

Other direct consequences are \(RJ=0\) and \(2A_n\subseteq\operatorname{im}J\) by EHP exactness and \(H(2x)=0\). The smash product \(x\wedge\eta_2\) also gives \(E^2(e-J)x=0\), with the suspension sign absorbed by \(2\eta_n=0\). Hence \(J^2=Je=eJ\), using \(J=q E^2\) and adjunction. These identities do not assert \(JR=eR\).

## Two consequences for left multiplication

First, for any high-degree \(x\in A_n\),
\[
 2x=0\quad\Longleftrightarrow\quad E^2x\in\operatorname{im}(H:A_{n+2}\to B_{n+2}).
\]
Indeed \(\phi E^2:S^3\to S^3\) has degree two by applying Lemma 3.2 on the bottom homotopy group, where \(E^2\) is an isomorphism. Degree two induces doubling here by the group multiplication of \(S^3\). Apply EHP exactness. For any lift \(\beta\) with \(H\beta=E^2x\), one has
\[
 R\beta=Jx,\qquad 2\beta=eJx=J^2x.
\]
Thus \(J(A_n[2])\subseteq\operatorname{im} R_{n+2}\) and \(J^2(A_n[2])\subseteq 2A_{n+2}\). No Adams filtration is asserted for this lift.

Second, for \(v\in B_n\), one has
\[
 Jqv=\eta_3^2 v,\qquad JR x=\eta_3^2 Hx.
\]
To prove the first identity, write \(\epsilon_X:\Sigma\Omega\Sigma X\to\Sigma X\) for evaluation. Let \(m:\Omega S^4\to S^3\) be James multiplication. In the bundle description the extension \(\bar\eta\) into \(S^3\) is \(m\,\Omega\Sigma\eta_3\), since the clutching map is \(\eta_3\) and \(m\) is the loop of the bottom inclusion \(S^4\to BS^3\). Compare
\[
 \eta_3\Sigma\bar\eta
   =\eta_3(\Sigma m)\Sigma\Omega\Sigma\eta_3,
 \qquad
 \eta_3^2\epsilon_{S^4}
   =\eta_3\epsilon_{S^3}\Sigma\Omega\Sigma\eta_3 .
\]
The second equality is naturality of evaluation. Use the [natural James splitting](https://peterjhaine.github.io/files/James_Hilton-Milnor_EHP_Published.pdf#page=9). On the first summand both maps agree by restriction to the generator. On summand \(k\) both factor through \(\Sigma(\eta_3^{\wedge k}):S^{4k+1}\to S^{3k+1}\). For \(k=2\) the full maps lie in \(\pi_9 S^3\). For \(k=3\) the remaining maps lie in \(\pi_{10} S^3\). Both groups have zero 2-primary part by [So and Theriault, Lemma 6.2](https://arxiv.org/pdf/1807.02337#page=12). For \(k\ge4\) the smash factor is zero since its stable class is \(\eta^k=0\) and this dimension is in the stable range. Here \(\eta^4=0\) also follows by stabilizing \(\eta_3^3=2\nu'\). Composition with the suspension of the adjoint of \(v\) proves the identity.

The tempting statement \(J=e\) on the entire image of \(q\) fails. Take \(v=\nu_5\). Then \(qv=\eta_3\nu_4=\nu'\eta_6\) by [Gray, §2](https://people.math.rochester.edu/faculty/doug/otherpapers/gray4.pdf#page=3), so \(eqv=\nu'\eta_6^2\ne0\) by the preceding low-stem table. Yet \(Jqv=\eta_3 E(\nu'\eta_6)=0\), since \(E\nu'=\pm2\nu_4\) modulo the Whitehead square, that square maps to zero in the group \(S^3\), and \(\eta_3\nu_4\) has order two. This example concerns the full image of \(q\). The [commutation calculation](commute.md) proves the more specific identity \(JR=eR\).

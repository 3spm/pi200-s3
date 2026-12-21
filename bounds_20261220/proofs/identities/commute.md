# Left and right Hopf multiplication agree on the image of the James–Hopf composite

Let \(x\in\pi_n S^3\) at two, with \(n\ge8\). Use the James–Hopf invariant \(H\), the connecting homomorphism \(q\), and the operations \(e,J,R=qH\) of the [power-map calculation](power.md). Then
\[
          (e-J)x=\nu' E(Hx),\qquad JR x=eR x=2x .
\]
Here \(\nu'\) is either generator of \((\pi_6 S^3)_{(2)}\cong\mathbb Z/4\). The sign is immaterial since \(2Hx=0\). The first formula also gives a second proof of the comparison \(JR=Re\) which does not require the normalization of doubling.

## A commutation formula before desuspension

Let \(Z=\Omega S^3\), let \(z:S^{n-1}\to Z\) be adjoint to \(x\), and write \(a:\Sigma Z\to S^3\) for evaluation. Write \(h:\Sigma Z\to S^5\) for the adjoint of the second James–Hopf map, so \(h\Sigma z=Hx\). We claim
\[
 (\Sigma a)(\eta_2\wedge 1_Z)-\eta_4\Sigma^2a
       =\pm[\iota_4,\iota_4]\Sigma^2 h
       \qquad\text{on }\Sigma^3 Z
\]
on every finite word stage, with a fixed sign convention for the Whitehead product. Precomposing with \(\Sigma^3 z\) gives
\[
 E((e-J)x)=\pm[\iota_4,\iota_4]E^2 Hx
\]
by naturality of the smash product. To see the first term, \((\eta_2\wedge 1_Z)\Sigma^3 z=(\Sigma^2 z)(\eta_2\wedge 1_{S^{n-1}})\), and the last factor represents \(\eta_{n+1}\).

Use the [James construction and its suspension splitting](https://peterjhaine.github.io/files/James_Hilton-Milnor_EHP_Published.pdf), representing \(Z\) by \(J(S^2)\). Pull back along the suspension of the word map \(m_k:K=(S^2)^k\to J_k(S^2)\). Let \(p_i:K\to S^2\) denote the individual projections and \(p_{ij}:K\to S^4\) the projection to two letters followed by their smash quotient. Concatenation of loops and the defining ordered-pairs formula for the second James–Hopf map give
\[
 a\Sigma m_k=\sum_i\Sigma p_i,\qquad
 h\Sigma m_k=\sum_{i<j}\Sigma p_{ij}
\]
in the relevant order, which ceases to matter after suspension. Thus the first expression to compute on \(\Sigma^3 K\) is
\[
 \left(\sum_i\Sigma^2p_i\right)(\eta_2\wedge 1_K).
\]
Use the pinch of \(S^2\) to write this sum. The composite of \(\eta_2\) with pinch into \(\bigvee_i S^2\) is the sum of the copies of \(\eta_2\) and one copy of \(\pm[\iota_i,\iota_j]\) for each \(i<j\). This is the degree-three Hilton formula. Indeed the only terms in degree three are these singletons and pairs, and the common coefficient on pairs is determined by folding two copies. The degree-two postcomposition of \(\eta_2\) has Hopf invariant four, while \([\iota_2,\iota_2]\) has Hopf invariant two up to sign.

Smash this formula with \(1_K\) and send summand \(i\) to \(S^4\) by \(\Sigma^2p_i\). The singletons give \(\sum_i\eta_4\Sigma^3 p_i\), exactly the term being subtracted. Each bracket gives
\[
             \pm[\iota_4,\iota_4]\Sigma^3p_{ij}.
\]
For the latter identification one may adjoint the bracket to the loop commutator. Its two entries use the same parameter in \(K\), projected respectively by \(p_i,p_j\). The commutator factors through their smash, so this is the generalized Whitehead product followed on the source by the diagonal in the parameter and the two projections. Interchanging the second suspension coordinate with \(S^2\) introduces no sign. This proves the required formula on every product.

These pullbacks detect the formula on each stage. The suspension of \(m_k\) has a homotopy section. For every \(1\le r\le k\), use the top smash summand in the suspension splitting of the product of its first \(r\) factors and set the remaining letters equal to the basepoint. The resulting wedge of spheres maps by \(\Sigma m_k\) to \(\Sigma J_k(S^2)\) by a homology equivalence, since each top quotient is the smash quotient onto its corresponding James cell. Both spaces are simply connected. Suspending twice more provides the required detection on \(\Sigma^3J_k(S^2)\). Finally \(z\) factors up to homotopy through some finite stage.

## Desuspension and application of \(R\)

Use the low-dimensional groups and suspension relations of [So and Theriault, Lemma 6.2](https://arxiv.org/pdf/1807.02337#page=12). Choose the sign of the quaternionic Hopf map \(\nu_4\) so that \([\iota_4,\iota_4]-2\nu_4\) has Hopf invariant zero. EHP for \(S^3\to\Omega S^4\) makes this difference a suspension \(E\nu'\), where \(\nu'\) generates \(\pi_6S^3\) at two. Indeed the stable suspension of the difference is twice a generator of the order-eight stable three-stem, up to sign. Since \(2Hx=0\) by EHP for \(S^2\to\Omega S^3\), the term \((2\nu_4)E^2 Hx\) vanishes. Also \(E\) on homotopy into \(S^3\) is injective by James multiplication. This proves the first formula.

One has \(H\nu'=\eta_5\), since the kernel of \(H:\pi_6S^3\to\pi_6S^5\) is the image of \(J\) on the order-two group \(\pi_5 S^3\) and \(\pi_6 S^5\) has order two. Naturality of the James–Hopf invariant under precomposition by a suspension and \(q E=\eta_3\circ(-)\) now give
\[
 R(e-J)x=q((H\nu')E Hx)=q(E(\eta_4 Hx))=\eta_3^2 Hx.
\]
The [left multiplication calculation](power.md) gives \(Jqv=\eta_3^2 v\). Therefore the last display equals \(JR x\). On the other hand \(RJ=0\) by EHP and \(Re=eR\) by adjunction. This proves \(JR=eR\), and the power-map calculation identifies both with doubling.

In particular every \(R x\) lies in \(\ker(e-J)\), and every double in the target is recovered through both left and right Hopf multiplication on exactly the same input. The example with \(q\nu_5\) in the power-map calculation shows why the restriction to the image of \(R\) matters.

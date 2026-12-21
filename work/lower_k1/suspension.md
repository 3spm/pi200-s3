# A concrete test for independence from the known summand

**Proved using the classical seed.** The particular split order-two class \(z\) of §220, Test 11, lies in
\[
 \operatorname{im}\big((\nu'\eta_6)_*:\pi_{200}S^7\to\pi_{200}S^3\big)
 \quad\text{and}\quad
 \ker\big(E^2:\pi_{200}S^3\to\pi_{202}S^5\big)
\]
at 2. This holds for every choice of extension of the degree-16 seed and every choice of the degree-eight Adams map in that construction.

## Choosing the extension

Let \(P_b=S^b\cup_2 e^{b+1}\) with bottom \(i_b\) and pinch \(p_b\). Taking the double adjoint of the seed extension from §220 gives
\[
 F:P_{16}\to S^3,\qquad F i_{16}=g\in\pi_{16}S^3_{(2)}.
\]
Write \(A_b:P_{b+8}\to P_b\) for suspended copies of Adams's self-map. The double adjunction is natural under precomposition by the suspended maps, so \(z=F A_{16}A_{24}\cdots A_{192}i_{200}\).

By Toda's Theorem 7.7 as used by [Andrade Claudio and Spreafico, p. 646](https://www.dmf.unisalento.it/~spreafico/TopApp.pdf#page=4), the unique nonzero 2-primary seed is \(g=\nu'\eta_6\mu_7\). The 2-primary group \(\pi_{16}S^7\) is elementary, so choose an extension \(U:P_{16}\to S^7\) of \(\mu_7\), and let \(F_0=\nu'\eta_6 U\). Also \(\nu'\) has order four, so \(E^2\nu'\) is even in \(\pi_8S^5_{(2)}\cong\mathbb Z/8\). Precomposition by the suspension \(\eta_8\) is a homomorphism into \(\pi_9S^5_{(2)}\cong\mathbb Z/2\), and hence \(E^2(\nu'\eta_6)=0\). These small groups are in Toda, Chapter XIV, [table transcribed by Wu, rows \(k=3,4,9\)](https://www.math.uni-bielefeld.de/~sek/top/hopf/spheres.htm).

This choice of \(F_0\) already proves the existence of a section with the two claimed properties. The next argument handles arbitrary \(F\).

## Why Moore-extension choices agree

Use \(Q_b=P(4,b)=S^b\cup_4 e^{b+1}\), with bottom \(j_b\). Set \(B_b=j_{b+1}p_b:P_b\to Q_{b+1}\). For all \(b\ge16\) there is a map \(H_b:Q_{b+9}\to Q_{b+1}\) with
\[
 B_b A_b=H_b B_{b+8}.
\]
Indeed \(p_b A_b i_{b+8}\) is killed by two and is in the stable 7-stem \(\mathbb Z/16\) at 2, so it is divisible by four. Its composite with \(j_{b+1}\) vanishes. Consequently \(B_b A_b\) factors as \(h_b p_{b+8}\) with \(h_b:S^{b+9}\to Q_{b+1}\). Freudenthal identifies this last homotopy group with \(\pi_8(S/4)\), annihilated by four because \(4\,1_{S/4}=0\), proved in §1 of **height-one.md**. Hence \(h_b\) extends over \(Q_{b+9}\), giving \(H_b\).

The difference \(F-F_0\) has zero bottom restriction and therefore is \(u p_{16}\) with \(u\in\pi_{17}S^3_{(2)}\). This group has order two by Toda, Chapter XIV, row \(k=14\), so is killed by four. Thus \(u\) extends over \(Q_{17}\), and \(F-F_0\) factors through \(B_{16}\). Successively applying the displayed factorization pushes \(B\) all the way to \(B_{200}i_{200}=0\). The precomposing maps are suspensions, so precomposition preserves the difference. Therefore \(F\) and \(F_0\) give the identical class \(z\) for the chosen \(A_b\). No independence of the self-map choice is needed for this argument. It is proved separately in **choices.md**.

## What would improve the lower bounds

The subgroup \(\langle z\rangle\) splits by §220. Any homomorphism \(f\) on \(X=\pi_{200}(S^3)_{(2)}\) vanishing on \(z\) factors through the complementary direct summand. Hence
\[
 G\ \ge\ 1+g(\operatorname{im} f),\qquad
 L\ \ge\ 1+\log_2|\operatorname{im} f|,\qquad
 b\ \ge\ \dim_{\mathbb F_2}(2\operatorname{im} f).
\]
Here \(g\) denotes the minimum generator count. One can take \(f=E^2\), ordinary stabilization, or any postcomposition killing \(\nu'\eta_6\). Even an order-two nonzero image suffices for \(G\ge2,L\ge2\). The same inequalities apply to the quotient by the image of \((\nu'\eta_6)_*\). This does not assert that any of these images or quotients are nonzero. The certified lower bounds remain \(a\ge1,b\ge0,L\ge1,G\ge1\).

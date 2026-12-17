# Two stable right actions

At two write \(M=S/2\) and \(P_n=\Sigma^n M\) with bottom inclusion \(i_n\) and pinch \(p_n\). A subscript \(M\) on a stable sphere map means its smash with the identity of \(M\). Then
\[
 \exists\, B:P_6\to S,\qquad
 B i_6=\nu^2,\quad \operatorname{AF}(B)\ge2,\quad B\sigma_M=0,
 \qquad \bar\kappa\sigma=0 .
\]
In fact every extension of filtration at least two has the asserted property.

## A Moore extension

Use the minimal mod-two Adams tower \(A_f\to S\), with \(Q_f=\operatorname{cofib}(A_f\to S)\). The layers indexed by \(s<f\) of \(Q_f\) are products of shifted mod-two Eilenberg–Mac Lane spectra. Their groups in degree \(n\) have dimensions \(\dim\operatorname{Ext}^{s,n+s}\). The [low chart calculation](right.json) gives
\[
 (\dim E_2^{s,7+s})_{s<2}=(0,1),\qquad
 (\dim E_2^{s,14+s})_{s<3}=(0,0,1).
\]
The first nonzero entry is \(h_3\), the second \(h_3^2\).

The map \(\pi_7 S\to\pi_7 Q_2\) is onto, since \(\sigma\) has filtration one and the target has order at most two. Hence \(\pi_6 A_2\to\pi_6 S\) is injective. Its image contains \(\nu^2\), detected by \(h_2^2\) and of order two. Thus its lift has order two and extends over \(P_6\). Take \(B\) to be the composite to the sphere.

Put \(\xi=B\sigma_M:P_{13}\to S\). It lifts to \(A_3\), since precomposing the chosen lift to \(A_2\) by \(\sigma_M\) kills its projection to the mod-two Eilenberg–Mac Lane layer. The bottom restriction \(\nu^2\sigma\) vanishes. Indeed \(\eta\nu=0\) and \(\eta:\pi_{10}S\to\pi_{11}S\) is injective by the visible \(P h_1^2\to P h_1^3\) product on the [stable Adams chart](https://github.com/pouiyter/morestablestems/blob/280a6c0d9b9d20dabbbf5b32ab807943cb64b123/Adams-classical-Einfty.csv#L5-L32), so \(\nu\sigma=0\).

Write \(\xi=z p_{13}\) with \(z\in\pi_{14}S\). Its image in \(\pi_{14}Q_3\) vanishes because \(p_{13}^*\) there has kernel \(2\pi_{14}Q_3=0\). Hence \(z\) has filtration at least three. This leaves only the filtration-four class \(\kappa\).

To eliminate that class, commute the two stable sphere actions on \(M\) up to sign. Since \(B\eta_M\) vanishes on the bottom it factors through \(p_7\) by some \(a\in\pi_8S\). Thus
\[
   (z\eta)p_{14}=\pm\xi\eta_M=\pm B\eta_M\sigma_M
              =\pm (a\sigma)p_{14}=0 .
\]
Here \(\pi_8S\cdot\sigma=0\), as shown in [the sphere calculation](keta.md#the-sphere-calculation). Explicitly, \(\eta\sigma^2=0\) and \(\epsilon+\eta\sigma\in\langle\nu,\eta,\nu\rangle\) by [Isaksen, Example 4.1.1](https://arxiv.org/pdf/1407.8418#page=56) and [Table 19](https://arxiv.org/pdf/1407.8418#page=119). The shuffle into \(\nu\langle\eta,\nu,\sigma\rangle\) vanishes by \(\pi_{12}S=0\). Consequently \(z\eta\in2\pi_{15}S\). The class \(\eta\kappa\) is indivisible since its filtration-five symbol \(h_1d_0\) is independent of the only double from filtration four, \(h_0^4h_4\), and no lower filtration occurs in stem 15. This forces \(z=0\).

## The 20-stem

The [27-stem chart](https://github.com/pouiyter/morestablestems/blob/280a6c0d9b9d20dabbbf5b32ab807943cb64b123/Adams-classical-Einfty.csv#L66-L71) gives \(|\pi_{27} S|=8\). The [fiber sequence of Carrick–Davies, equation (1.1)](https://arxiv.org/pdf/2401.16508#page=4) presents \(j\) as the fiber of \(\psi^3-1:ko\to\tau_{\ge4}ko\). Bott periodicity gives \(\pi_{20}j=0\) since \(\pi_{21}ko=0\) and multiplication by \(3^{10}-1\) on \(\pi_{20}ko\) is injective. Similarly \(\pi_{27}j=C_8\) since \(v_2(3^{14}-1)=3\). [Their Proposition 7.5](https://arxiv.org/pdf/2401.16508#page=41) gives surjectivity of \(\pi_{27}S\to\pi_{27}j\), hence injectivity by order. Every element of \(\pi_{20} S\) maps to zero in \(j\), so its composite with \(\sigma\) vanishes in \(\pi_{27}S\). This includes \(\bar\kappa\sigma\).

The stable Moore null product is realized after suspension with target \(S^n\) for \(n\ge16\) by Freudenthal, since the source then has top dimension \(n+14\). Run **python3 -B right.py** to reproduce the chart entries and products used above from the archived sphere chart.

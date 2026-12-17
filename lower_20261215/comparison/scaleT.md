# The degree-lowering map and its right actions

Write \(X_m=\pi_m(S^3)_{(2)}\). The operation needed for the second lift is a homomorphism \(T_m:X_m\to X_{m-1}\) for \(m\ge 6\) satisfying
\[
 T_{m+1}(x\eta_m)=2x,\qquad
 T_{m+k}(x\alpha)= (T_mx)\alpha'
 \quad\text{if } \alpha=\Sigma^4\beta:S^{m+k}\to S^m,\quad
 \alpha'=\Sigma^3\beta .
\]
Here \(x\in X_m\) and \(\eta_m\) is the suspended Hopf map. The formulas use actual homotopy groups. They require no filtration estimate for \(T\).

Use [Theriault, *2-Primary Exponent Bounds for Lie Groups of Low Rank*, Lemma 3.3 and Proposition 3.4, pp. 126–127](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A91D310265DC90779CC2A34CAFDED0F0/S0008439500021172a.pdf/2-primary-exponent-bounds-for-lie-groups-of-low-rank.pdf#page=8). Choose his right homotopy inverse \(\delta\) to \(\gamma\). Let \(p\) be the fiber projection and \(\bar\eta:\Omega S^5\to S^3\langle3\rangle\to S^3\) the map in his construction. Define
\[
 D:\Omega^4_0S^3\xrightarrow{\Omega\delta}\Omega^4_0S^5\{2\}
     \xrightarrow{p}\Omega^4S^5,
 \qquad T=(\Omega^3\bar\eta)D:\Omega^4_0S^3\to\Omega^3S^3 .
\]
Passage to connected covers here is harmless on the indicated positive homotopy groups. Taking \(\pi_{m-4}\) gives \(D_m:X_m\to\pi_m(S^5)_{(2)}\) and \(T_m\) as above. A representative of \(x\alpha\) after four adjunctions is the adjoint of \(x\) precomposed with \(\beta\). Hence \(D_{m+k}(x\alpha)=(D_mx)\alpha\) and the displayed formula for \(T\) follows by three output adjunctions.

In Theriault's proposition the power map on \(\Omega^4_0S^3\) is homotopic to
\[
 (\Omega^4\bar\eta)\,(\Omega^2\eta^*)\,D .
\]
On \(\pi_{m-4}\), the middle map precomposes a map from \(S^m\) with \(\eta_m\). Indeed \(\eta^*\) precomposes with \(\eta_2:S^3\to S^2\), giving \(\Sigma^{m-4}\Sigma^2\eta_2=\eta_m\) after the loops and adjunctions. Thus the power map applies \(\bar\eta\) to the loop adjoint of \((D_mx)\eta_m=D_{m+1}(x\eta_m)\), exactly the effect of \(T_{m+1}\) on \(x\eta_m\). The power map acts by doubling, proving the first identity. Changes of sign from ordering suspension coordinates have no effect on the Hopf map. Using the given \(\delta\) incorporates the correction by a self-equivalence in Lemma 3.3.

## Application in degree 61

If \(x\eta=e\,u\nu^2+d\,v\bar\kappa\) in \(X_{62}\) as in the [degree-62 factorization](../root/core/proof.md), both right factors admit four desuspensions. For \(\nu^2\) the desuspended map has source dimension 58 and target dimension 52. For \(\bar\kappa\) these dimensions are 58 and 38. Both pairs are in the Freudenthal range. Consequently
\[
 2x=e\,(T_{56}u)\nu^2+d\,(T_{42}v)\bar\kappa
 \in X_{55}\nu^2+X_{41}\bar\kappa .
\]
Vanishing of those two subgroups therefore proves order at most two, including every possible hidden additive extension of the degree-61 symbol.

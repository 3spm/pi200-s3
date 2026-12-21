# Consequences if the sole class is the split height-one class

Localize at two. Write \(A_n=\pi_n S^3\), \(e(x)=x\eta_n\), \(R(x)=\bar\eta_* H(x)\), with \(H\) the second James–Hopf map for \(S^3\) and \(\bar\eta:\Omega S^5\to S^3\) the standard extension. The given height-one calculations are in the archive *work/lower_k1/degree198.md*, *degree199.md*, *ehp.md*, *tower.md*. Their class \(z\) of order two satisfies
\[
 z\eta_{200}=0,\quad E^2 z=0,\quad H(z)=4\rho,\quad |\rho|=8 .
\]
By the exponent-four theorem \(R(z)=4\bar\eta_*(\rho)=0\).

Use [Theriault, Lemma 3.3 and Proposition 3.4](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A91D310265DC90779CC2A34CAFDED0F0/S0008439500021172a.pdf/2-primary-exponent-bounds-for-lie-groups-of-low-rank.pdf#page=8). In the notation of their proofs choose \(\delta=\Omega f\circ(\gamma\Omega f)^{-1}\). The self-map \(\gamma\Omega f\) is a homotopy equivalence and \(f\) is a lift of \(\Omega H\). On high homotopy groups let \(T_n:A_n\to A_{n-1}\) be projection of the section followed by \(\bar\eta\). Thus \(T_n=R_n u_n\) for an automorphism \(u_n\). The proposition gives \(2=eT=Te\) since precomposition by the suspended Hopf map commutes with these space maps on sufficiently high homotopy groups. No filtration condition on \(u\) is used.

If \(A_{200}=\langle z\rangle\), then \(u_{200}\) fixes \(z\). It follows that
\[
 2A_{199}=T_{200}e(A_{199})=0,\qquad
 2A_{201}=eT_{201}(A_{201})=0 .
\]
More generally \(b_{199},b_{201}\le a_{200}-1\) where \(a_n,b_n\) count cyclic factors of orders two and four. Indeed \(V=A_{200}[2]/2A_{200}\) has dimension \(a_{200}\). The ranks of \(T_{200}\) and \(e\) restricted to \(A_{200}[2]\) are at least \(b_{199}\) and \(b_{201}\), since their images contain the corresponding doubles by \(Te=eT=2\). Both maps annihilate \(2A_{200}\) and vanish on a nonzero split direction in \(V\), respectively \(u_{200}^{-1}z,z\). Thus each rank is at most \(a_{200}-1\).

The left Hopf product \(L(x)=\eta_3 E x\) into degree 200 vanishes when \(A_{200}=\langle z\rangle\), by EHP since \(H(z)\ne0\). Its restriction to this degree also vanishes by \(E^2 z=0\) and the injection of \(E\) on \(\pi_*S^3\) supplied by James extension of the identity of the group \(S^3\). On the height-one kernels the right Hopf product into degree 200 vanishes as well. The corresponding left and right primary and hidden images on surviving symbols must be ordinary boundaries. No assertion is made about survival of their source symbols.

The raw \(R_{201}\) image is zero under the same assumption. In fact the height-one quotient of \(A_{201}\) is zero. The nonzero detector on \(z\) from \(\Omega^2 S^3\) can be precomposed with \(\Omega^2 R\) on \(\Omega^3 S^3\), hence it factors through the trivial degree-198 height-one quotient of that space as in *tower.md*. Equivalently use the factorization through the local detector of *height-one.md*. This step uses the indicated looped comparison.

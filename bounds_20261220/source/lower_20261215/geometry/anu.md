# Killing the double after right multiplication by \(\sigma\)

Let \(P_n=S^n\cup_2 e^{n+1}\) and \(A=S^{28}\cup_{2\nu} e^{32}\). Write \(j:S^{28}\to A\) for the bottom inclusion. We use the 2-primary parts throughout.

The stronger [unmultiplied order argument](order_full.md) avoids the tmf input below. This calculation gives an independent check of the weaker conclusion.

**Claim.** Suppose \(x'\colon S^{28}\to BS^3\) is adjoint to \(x:S^{27}\to S^3\), \(k:A\to BS^3\) restricts to \(x'\), and \(v':P_{31}\to A\) has bottom \(\nu_{28}\). If \(\beta:S^{62}\to P_{31}\) satisfies \(E\beta=2w\) for some \(w:S^{63}\to P_{32}\), then
\[
                       k v'\beta\,\sigma_{62}=0.
\]
In particular the [mixed-cell argument](../literature/kD.md) giving \(\operatorname{ad}(2x_{61})=(Y\Sigma v)\beta\) implies \(2(x_{61}\sigma)=0\). Indeed in the [construction](x61.md), the cone square for \(\Sigma v\) factors through \(A\). First map the 31-sphere by \(\nu_{28}\), keeping the top cell of \(P_{31}\) unchanged. Then map \(A\) to \(W\) using the relation \(2i\nu=0\) coming from the top cell of \(W\) and \(\eta\nu=0\). This factorization can be used as the choice of the original cone square.

## The stable input in dimension 31

Every \(a\in\pi_{24}^S\) satisfies \(a\sigma=0\). Indeed the mod-two Adams filtration of \(a\) is at least 5. The group \(F^6\pi^S_{31}\) is cyclic. Its associated graded has just one consecutive \(h_0\)-tower, in filtrations 11 through 16. Run `python3 -B anu.py` for [the project stable chart check](anu.json). The [Adams image-\(J\) theorem and \(e\)-invariant](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.pdf#page=478) give a 2-primary \(J\) generator \(\rho\) of order 64 detected with that order by \(e\). In degree \(31=8\cdot4-1\) the complex \(e\)-invariant suffices. Now \(32\rho\) belongs to \(F^6\) since each doubling raises the filtration. This proves injectivity of \(e\) on the cyclic \(F^6\), without needing to know the exact filtration of \(\rho\).

On the other hand \(e(a\sigma)=0\). Lift the bottom \(K\)-class to \(C(a)\), possible since \(a\) is torsion and \(KU_{24}\) is torsion free. Its Chern character has zero top part since that cell is odd. Pull this lift back along \(C(a\sigma)\to C(a)\) induced by \(\sigma\) and the identity. The Chern character still has zero top part. This proves the assertion.

Consequently
\[
                        [x',x']\,\sigma^2=0.
\]
Under adjunction this is the Samelson product \(\langle x\sigma,x\sigma\rangle\), up to sign, by the smash formula for Whitehead products of suspended arguments. The smash of \(x\sigma\) with itself factors through \(E^{34}(x\sigma):S^{68}\to S^{37}\). That suspension is already stable and is zero by the preceding paragraph.

## Two James calculations

For a connected space \(X\) with bottom cell of degree \(d\) in the range below, the James pair \((J(X),X)\) gives the exact segment
\[
 \pi_{r+1}(X\wedge X)\xrightarrow{P}\pi_r X
 \xrightarrow{E}\pi_{r+1}\Sigma X
 \xrightarrow{H}\pi_r(X\wedge X).
\]
Here \(d\ge28\) and \(r\le69\). The quotient agrees with \(X\wedge X\) below the third stage, which starts at \(3d\), and Blakers–Massey identifies relative homotopy with that of the quotient in this range. The connecting map is natural, sends the bottom generator for a sphere to its Whitehead square, and commutes with precomposition by suspensions with the index shifted by one. These properties follow from the attachment of the reduced product's second stage and the relative boundary map.

Stably \(2w\) factors through \(i_{32}\eta p\) by the [Moore identity](../../work/lower_orderfour/criterion.md), with \(i_{32}\) the bottom inclusion and \(p\) the pinch. Thus \((\Sigma v')2w\) is stably zero because \(\nu\eta=0\). More precisely \(2w-i_{32}\eta p w\) lies in the kernel of the first suspension since the next group \(\pi_{64}P_{33}\) is stable. By the exact segment for \(P_{32}\), it is a multiple of \([i_{32},i_{32}]\). The term involving \(i_{32}\eta\) is killed already unstably by \(\Sigma v'\). Hence
\[
 E(v'\beta)=c [\Sigma j,\Sigma j]\nu^2,\qquad c\in\{0,1\}.
\]
Take \(\tau\in\pi_{56}S^{28}\) with \(E\tau=[\iota_{29},\iota_{29}]\), possible by the same exact segment since the Hopf invariant of this odd-dimensional square vanishes. The segment for \(A\) gives
\[
               v'\beta=c j\tau\nu^2+P\zeta,\qquad
               \zeta\in\pi_{63}(A\wedge A).
\]
The first summand vanishes after \(\sigma\) by \(\nu\sigma=0\). It remains to control \(P(\zeta\sigma)\).

## The mixed cells

Represent \(\zeta\) on the 63-skeleton \(D\) of \(A\wedge A\). It has a bottom 56-cell and two 60-cells attached by \(2\nu\) up to signs. Its next cell in the full smash would be in degree 64. On the quotient \(S^{60}\vee S^{60}\) the coefficients of \(\zeta\) are multiples of \(\nu\), so \(\zeta\sigma\in\pi_{70}D\) has a bottom representative \(\gamma\in\pi_{14}^S\). This is the ordinary stable cofiber exact sequence since all dimensions here are within the stable range.

The bottom representative belongs to \(\langle\sigma^2\rangle\). To see this, use \(\pi_7 tmf=0\) and \(\pi_{14}tmf=\mathbb Z/2\) with \(\kappa\) detected, as in the [low tmf chart](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/TmfHomotopy.pdf#page=2) and [Behrens–Mahowald–Quigley, Lemma 7.3](https://msp.org/gt/2023/27-7/gt-v27-n7-p04-p.pdf#page=54). In \(tmf\wedge D\), the image of \(\zeta\sigma\) is zero since \(\sigma\) maps to zero. The bottom cell is injective in this degree on \(tmf\)-homology. Its kernel consists of multiples of \(2\nu\) on \(\pi_{11}tmf\), and every such product belongs to \(2\pi_{14}tmf=0\). Therefore \(\gamma\) is killed by \(tmf\). Since \(\pi^S_{14}\) has basis \(\sigma^2,\kappa\), the conclusion follows. This argument avoids choosing any mixed-cell null tracks.

By naturality of \(P\), the remaining contribution after \(k\) is a multiple of \([x',x']\sigma^2\), already shown to vanish. This proves the claim. It does not assert \(2x_{61}=0\).

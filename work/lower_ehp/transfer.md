# Stabilization through the first Goodwillie projection

Write \(M=S/2\), \(QZ=\Omega^\infty\Sigma^\infty Z\), \(W(Z)=\operatorname{fib}(Z\to\Omega^2\Sigma^2Z)\) and \(X=\pi_{197}W(S^1)=\pi_{200}S^3\). Localize at two. Let \(q:X\to\pi_{196}M\) denote the first Goodwillie projection, with the identification specified below. Let \(s\) denote stabilization and \(H\) the ordinary second James–Hopf invariant. Then
\[
 p qx=sH(x),\qquad \iota_* qx=j_* s(x),\qquad
 \bar\eta qx=e_*s(x).
\]
Here \(p:M\to\Sigma S\) is the top pinch, \(\iota:\Sigma M=\mathbb RP^2\to\mathbb RP^\infty\) the stable inclusion, \(j:Q_0 S^0\to Q\mathbb RP^\infty\) the looped quadratic James–Hopf map, \(e\) a fixed 2-local self-equivalence of \(Q_0S^0\), and \(\bar\eta:\Sigma M\to S\) an extension of \(\eta\). All equalities use consistent signs for the connecting maps.

## Identifying the projection

For a based connected space \(Z\), write \(J_{2,2}:\Omega^2\Sigma^2 Z\to QD_{2,2}Z\) for the quadratic projection of the Snaith splitting. It is canonically null on the unit \(Z\) since there is no pair in a configuration of size one. This gives a natural map
\[
 W(Z)\longrightarrow\Omega QD_{2,2}Z
\]
whose restriction along \(\Omega^3\Sigma^2 Z\to W(Z)\) is \(\Omega J_{2,2}\). The target is 2-homogeneous by the free two-point configuration model.

Here is a connectivity check that this map identifies the quadratic Goodwillie stage. Suppose \(Z\) is \((m-1)\)-connected with \(m\ge2\). The double unit is \((2m-1)\)-connected by Freudenthal. Let \(C\) be its homotopy cofiber. Blakers–Massey applied to the pushout with \(*\leftarrow Z\to\Omega^2\Sigma^2 Z\) says that \(W(Z)\to\Omega C\) is at least \((3m-2)\)-connected. The space \(C\) is \((2m-1)\)-connected, so stabilization on it has still higher connectivity. In the Snaith splitting of the suspension spectrum of \(C\) there are exactly the summands of weight at least two. Each summand of weight at least three starts in degree at least \(3m\). Thus the composite to \(\Omega QD_{2,2} Z\) agrees with \(W\) to order two. Apply [Goodwillie, *Calculus III*, Definition 1.2 and Proposition 1.6](https://arxiv.org/pdf/math/0310481#page=14). The calculation can be made on connected inputs throughout, since the iterated joins defining the polynomial stage at a connected input are connected.

In particular at \(Z=S^1\) the first nontrivial projection on homotopy is the double loop space Snaith projection, using
\[
 D_{2,2}S^1\simeq\Sigma\mathbb RP^2\simeq\Sigma^2M.
\]
This identifies the geometric Goodwillie projection. The proof uses no claim that an independently constructed map to the Cohen colimit has the same filtered model.

## Two projections out of the Moore spectrum

By [Kuhn, *The geometry of the James–Hopf maps*, §1, Theorem 1.2 and Corollary 1.4](https://msp.org/pjm/1982/102-2/pjm-v102-n2-p11-s.pdf#page=5), evaluation to the single loop space induces the top pinch on this summand, giving the first equality. The inclusion of two-dimensional little cubes in arbitrarily high dimension sends the quadratic projection to the quadratic projection by the skeleton inclusion \(\Sigma\mathbb RP^2\to\Sigma\mathbb RP^\infty\). Indeed selecting all unordered pairs and including their configurations commute. Stabilization of the input on this side gives the second equality, where \(j\) is the loop of the quadratic projection on \(QS^1\).

By [Kuhn, Proposition 2.1](https://msp.org/pjm/1982/102-2/pjm-v102-n2-p11-s.pdf#page=7) or [Snaith, Theorem 1.5.10](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/snaitharf.pdf#page=37), there is a stable map \(t:\Sigma^\infty\mathbb RP^\infty\to S\) extending \(\eta\) on the bottom cell such that \(e=(\Omega^\infty t)j\) is a 2-local self-equivalence. Taking \(\bar\eta=t\iota\) gives the third equality. In particular the kernel, rank and element-order tests using \(\bar\eta q\) are exact for ordinary stabilization. No filtration assertion is needed about the self-equivalence.

## Consequences for possible lifts

Let \(i:S\to M\) be the bottom inclusion. If \(p y=0\) we have \(y=i\tau\) and \(\bar\eta y=\eta\tau\), independently of the choice of \(\tau\). More generally choose any coextension \(\widetilde\eta:S^2\to M\) with \(p\widetilde\eta=\eta\). For \(p y=\eta v\) write \(y=\widetilde\eta v+i\tau\). Then
\[
 \bar\eta y=(\pm2\nu)v+\eta\tau .
\]
Indeed \(2\operatorname{id}_M=i\eta p\) by [the Moore identity](../lower_orderfour/criterion.md), so \(2\bar\eta\widetilde\eta=\eta^3=4\nu\) in the cyclic stable 3-stem of order eight. The low-stem relations are also in [Carrick–Davies, §4](https://arxiv.org/pdf/2401.16508).

For \(2v=0\) one has the stronger \(\iota_*\widetilde\eta v=0\). The reduced homological Atiyah–Hirzebruch sequence gives \(|\pi_3^S\mathbb RP^\infty|\le8\) from the cells in homological degrees 1, 2, 3, with successive coefficients \(\pi_2^S,\pi_1^S,\pi_0^S\). The transfer is onto the cyclic group of order eight by Kahn–Priddy, hence is an isomorphism in that degree. Thus \(\iota\widetilde\eta\) is divisible by two. In particular any lift through \(q\) of \(\widetilde\eta v\) with \(2v=0\) is stably zero and has stable Hopf invariant \(\eta v\).

The [known split class](seed.md) has zero stabilization. A single \(y\in qX\) with \(\bar\eta y\ne0\) would therefore prove \(G,L\ge2\). A class \(y\in qX\) of exact filtration below 99 would also suffice by [the filtration test](filtration.md). The high-filtration proposal with pinch detected by \(h_1 MPx_{141,25}\) loses its Moore detector to the [stable third differential](../lower/proof_eta.md) and the [remaining page-four calculation](../exponent/pre33.md). No new summand is claimed.

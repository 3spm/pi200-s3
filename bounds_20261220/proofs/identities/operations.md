# Hopf operations on the high homotopy groups of the three-sphere

Write \(A_n=\pi_n(S^3)_{(2)}\), \(C_n=\pi_n(S^5)_{(2)}\) and work with \(n\ge 12\). Products of operators act from right to left. The notation \(q\) here denotes the connecting map of the sphere bundle of \(SU(3)\). The comparison with a stable Moore spectrum sometimes uses the same letter for a different operation.

Use the project’s identities from [the power calculation](power.md) and [commutation calculation](commute.md). In particular, with \(E\) denoting suspension and \(H\) the second James–Hopf invariant, set
\[
 e x=x\eta_n,\quad Jx=\eta_3 E x,\quad D=e-J,\quad R=qH,
 \qquad N x=\nu' E^3x.
\]
The changes in degree of \(e,J,D,R,N\) are respectively \(1,1,1,-1,3\). The element \(\nu'\) generates the order-four part of \(\pi_6 S^3\).
We use
\[
 eR=Re=JR=RD=2,\quad RJ=DR=JD=DJ=0,\quad
 J^2=eJ=Je,\quad D=\nu' E H.
\]
Also \(2e=2J=2R=0\), and \(4A_n=0\). These inputs concern actual homotopy groups.

## Proposition 1. A pair of factorisations

With the above conventions one has
\[
 \boxed{RN=J^2,\qquad NR=D^2,\qquad RN+NR=e^2.}
\]
The maps satisfy in addition
\[
 HN=E^2 J,\quad N^2=0,\quad JN=ND=0,\quad
 DN=NJ,\quad J^3=D^3=2N.
\]

**Proof.** The identity \(H\nu'=\eta_5\) follows from EHP. Indeed, the 2-primary group in dimension six has order four, the preceding image of \(J\) has at most two elements, and \(\pi_6 S^5\) has order two. The James–Hopf invariant is natural in precomposition by suspensions. Hence
\[
 HN x=\eta_5 E^3x=E^2 Jx,\qquad RNx=qE^2 Jx=J^2x.
\]

For the other order use [Theriault, Lemma 4.3, pp. 128–129](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A91D310265DC90779CC2A34CAFDED0F0/S0008439500021172a.pdf#page=10). On taking homotopy groups of the displayed diagram one obtains
\[
 E^3(qv)=E^2(\eta_4 v)=\eta_6 E^2 v.
\]
For \(v:S^n\to S^5\), the two maps \((Ev)\eta_{n+1}\) and \(\eta_6 E^2 v\) into \(S^6\) agree after one suspension, by writing \(v\wedge\eta_2\) in the two orders. Signs from permuting spheres do not affect the account. Indeed both terms involving a Hopf map and a suspended factor are killed by two. After postcomposition by \(\nu'\) they agree already, since suspension on homotopy into \(S^3\) is injective by the James retraction. Thus
\[
 NR x=\nu' E^3 q H x=\nu'\eta_6 E^2 H x
       =e(\nu' E H x)=eD x=D^2 x.
\]
Expanding \((J+D)^2\) proves the last identity in the box.

The composite \(N^2\) is zero since \(\nu' E^3\nu'\) is in the zero 2-primary group \(\pi_9 S^3\). One has \(JN=0\) since \(\eta_3 E\nu'=0\). To see the latter, \(E\nu'\) is twice a quaternionic Hopf map up to sign and a Whitehead product. The Whitehead term vanishes after mapping into an H-space, and \(\eta_3\nu_4\) has order at most two. These low stems are the same inputs as in the commutation calculation, see [So and Theriault, Lemma 6.2](https://arxiv.org/pdf/1807.02337#page=12). Since \(E^2 D=0\), one has \(ND=0\). The map \(N\) commutes with right \(\eta\) by suspension and composition, so \(DN=eN=Ne=NJ\). Finally \(J^3=JRN=2N\) and \(D^3=NRD=2N\). This proves the assertions. Changing the generator \(\nu'\) has no effect on the boxed identities.

## Proposition 2. Lifts and independent checks

For \(x\in A_n\),
\[
 Rx=0\quad\Longrightarrow\quad
 ex\in R A_{n+2},\quad Dx\in R A_{n+2},\quad D^2x=0.
\]
Also \(N(\ker J_n)\subset J A_{n+2}\).

For the first assertion, \(2x=0\). Choose a Moore extension \(u:P_n\to S^3\) with \(P_n=S^n\cup_2 e^{n+1}\) and write \(p\) for the pinch in each degree. By naturality, \(Ru=z p\) since it restricts to zero on the bottom. Here \(z\in A_n\). The identity \(eR=2\) on these sources follows by the same loop argument as on spheres, as explained below. The Moore identity \(2_{P_n}=i\eta_n p\) gives
\[
 (ez)p=eRu=2u=(ex)p.
\]
Thus \(ex=ez+2w\) for some \(w\in A_{n+1}\). Take a coextension \(\widetilde\eta_n:S^{n+2}\to P_n\) of \(\eta_{n+1}\), desuspending from a compatible choice in degree \(n-1\). Then
\[
 R(u\widetilde\eta_n+ew)=ez+2w=ex .
\]
Since \(J\) of any involution lies in the image of \(R\) by the EHP lift in the power calculation, this proves the assertion for \(Dx\). Applying \(D\) gives zero by \(DR=0\), independently confirming the vanishing obtained from Proposition 1. For \(Jx=0\), the equation \(HNx=E^2 Jx\) and EHP exactness give the final inclusion.

For precision about the Moore source, the diagram of [Theriault, Lemmas 3.1–3.3](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A91D310265DC90779CC2A34CAFDED0F0/S0008439500021172a.pdf#page=8) can be evaluated on maps from a sufficiently suspended finite complex throughout. In the power calculation take the lift of the actual looped \(H\) and the map of fibers induced by the right square. Their composite, followed by the inclusion into the looped \(SU(3)\), agrees with that inclusion. Its difference from the identity therefore has values in the image of \(q\) by exactness on such mapping groups. That image is killed by two since \(q E^2\phi=0\) and \(E^2\phi=2\) after looping. The squaring formula on the fiber now gives \(2=eR\) on the same mapping groups. All source identifications here are by suspension or adjunction, with enough suspensions for abelian group structures. This argument needs the uncorrected map \(qH\), because a chosen splitting of the fiber alone can change \(R\).

## What can be counted

Write \(K_n=A_n[2]\) and \(B_n=2A_n\). Then
\[
 J^2 K_n + D^2 K_n\subseteq B_{n+2}.
\]
Indeed the first containment is the EHP lift. The ordinary Moore extension gives \(e^2 x=2u\widetilde\eta_n\) for \(x\in K_n\), and the boxed sum gives the other containment. In particular
\[
 b_{200}\ge \dim_{\mathbb F_2}\big(RN(K_{198})+NR(K_{198})\big).
\]
A second rank in this sum would exclude 113 of the current 846 pairs. The specific bit-2 candidate at \(U(198,13)\) is known to have order four if it survives, so its two squares cannot be counted here.

Another exact test is \(\operatorname{im}D^2=N(\operatorname{im}R)\). It records **which** inputs of \(N\) may contribute. A nonzero square forces a corresponding nonzero lowered class, and the dimension of a space of independent squares is a lower bound on the dimension of that space of lowered classes. These implications apply on the abutment. An equality of homotopy operations does not by itself identify their representatives on any earlier Adams page.

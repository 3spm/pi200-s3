# Detecting the hidden doubles in \(\pi_{200}(S^3)\)

Work at 2. For any finite abelian 2-group \(A\), write
\(\ell(A)=\log_2|A|\) and \(G(A)=\ell(A[2])\). When \(4A=0\), put
\(b(A)=\ell(2A)\), \(a(A)=G(A)-b(A)\), so
\(A\cong(\mathbb Z/2)^{a(A)}\oplus(\mathbb Z/4)^{b(A)}\).
All four quantities are additive on direct sums.

## 1. A complete rank criterion for the hidden extensions

Let \(F^s A\) be a finite decreasing exhaustive separated filtration with elementary graded pieces and \(4A=0\). Let
\[
 K=A[2],\quad D=2A,\quad P_s=2F^s A,\quad Q_t=D\cap F^t A.
\]
The two filtrations \(P,Q\) on \(D\) record the best filtration of a half and the filtration of its double. Define
\[
 \rho(s,t)=\dim_{\mathbb F_2}\operatorname{im}(2:F^s A\longrightarrow A/F^t A).
\]
Then \(A\) is a filtered direct sum of cyclic groups of two forms.

* There are \(a_s=\dim\operatorname{gr}^s(K/D)\) copies of \(\mathbb Z/2\) in filtration \(s\), with the quotient of the induced filtration.
* There are \(m_{s,t}\) copies of \(\mathbb Z/4\) with generator in filtration \(s\) and double in filtration \(t>s\), where
\[
 m_{s,t}=\rho(s,t+1)-\rho(s,t)-\rho(s+1,t+1)+\rho(s+1,t).
\]

In particular the graded dimensions and the table of \(\rho\) determine the filtered isomorphism type. To recover the first multiplicities, subtract the row sum and the column sum at \(s\) from \(\dim\operatorname{gr}^s A\).

**Proof.** Put \(D_{s,t}=P_s\cap Q_t\). Choose lifts in each \(D_{s,t}\) of a basis of
\[
 D_{s,t}/(D_{s+1,t}+D_{s,t+1}).
\]
The dimension of this quotient is \(m_{s,t}\) by inclusion-exclusion and \(\rho(s,t)=\dim P_s-\dim D_{s,t}\). Descending induction shows that the lifts with indices at least \((s,t)\) span \(D_{s,t}\). The dimensions telescope to \(\dim D\), so together the lifts form a basis adapted to both flags. As \(P_s\subseteq Q_{s+1}\), only \(t>s\) occurs.

For each basis vector \(d\) at \((s,t)\) choose \(x_d\in F^s A\) with \(2x_d=d\). This half has exact filtration \(s\), since \(d\notin P_{s+1}\). Extend the basis of \(D\) to a filtered basis of \(K\) by lifting bases of the graded pieces of \(K/D\). The \(x_d\) and these extra lifts are independent as cyclic generators, by doubling a putative relation and then using independence in \(K\). For \(y\in F^u A\), express \(2y\in P_u\) using basis vectors with first index at least \(u\). Subtract the corresponding halves. The remainder belongs to \(K\cap F^u A\), where the chosen filtered basis applies. This proves the claimed splitting.

For \(i<j\) it follows that
\[
 b(F^iA/F^jA)=\rho(i,j),\qquad
 G(F^iA/F^jA)=\sum_{s=i}^{j-1}\dim\operatorname{gr}^sA-\rho(i,j).
\]
Thus \(\sum_{\alpha}\rho(i_\alpha,j_\alpha)\le b(A)\) for pairwise disjoint intervals \([i_\alpha,j_\alpha)\). Each summand counts precisely the pairs with both ends in its interval. Here \(F^iA/F^jA\) is an interval in the actual abutment. Replacing it by a raw interval of a tower requires a separate survival argument.

## 2. Exact counts from Moore obstruction maps

Suppose \(T_s\to T_{s-1}\xrightarrow{f_s} B L_s\) is a homotopy fiber sequence, where \(L_s\) is a product of mod-2 Eilenberg–Mac Lane spaces. Put \(A_s=\pi_n T_s\), \(u_s=\dim\pi_n L_s\). Work in positive degrees large enough for all the groups to be abelian, and assume finiteness in the indicated degrees. Write
\[
 P_n(d)= S^n\cup_d e^{n+1},\qquad
 c_s(k)= \dim\operatorname{im}\big([P_n(2^k),T_{s-1}]
    \xrightarrow{f_s\circ-} [P_n(2^k),B L_s]\big),\qquad k\ge1.
\]
Then
\[
 \boxed{\ell(A_s[2^k])-\ell(A_{s-1}[2^k])=u_s-c_s(k).}
\]
In particular, if the tower starts at zero in the indicated stem and stabilizes there at \(A\) of exponent dividing four, then
\[
 G(A)=\sum_s(u_s-c_s(1)),\qquad
 \ell(A)=\sum_s(u_s-c_s(2)),\qquad
 b(A)=\sum_s(c_s(1)-c_s(2)).
\]
These identities use ranks of the full obstruction maps on actual lifts. They do not turn an available differential target into a forced differential.

**Proof.** Put \(d=2^k\), and let \(v\) be the rank of \(\pi_{n+1} f_s\). The kernel of \(A_s\to A_{s-1}\) is elementary of rank \(u_s-v\), so all of it is killed by \(d\). For a target \(T\) the Moore sequence is
\[
 0\longrightarrow \pi_{n+1}T/d\longrightarrow [P_n(d),T]
   \longrightarrow(\pi_nT)[d]\longrightarrow0.
\]
The top-cell subgroup maps under \(f_s\) to a subgroup of rank \(v\), since \(d\) kills \(\pi_{n+1}BL_s\). Modulo that subgroup the image of the obstruction map is precisely the cokernel of \(A_s[d]\to A_{s-1}[d]\). Indeed a bottom class has obstruction zero modulo the top-cell image exactly when one may change its Moore extension by a top-cell class and then lift to \(T_s\). The cokernel therefore has length \(c_s(k)-v\). Subtracting the cokernel length from the kernel length proves the formula.

For a spectral sequence obtained from these stages, the outgoing ranks computing \(c_s(k)\) are counted once, by the target stage. This follows by filtering the source of \(f_s\) by the first stage at which the class is visible, then filtering its image by the induced image filtration. In a nonminimal tower, the first differential must be counted as well. The stage formula itself requires no spectral sequence convention.

## 3. A splitting with two Moore factors

Write \(M=S/2\) for the mod-2 Moore spectrum and \(C=C\eta\) for the cofiber of the stable Hopf map. In expressions \([\Sigma^n W,S^3]\), use the finite *space* realizing the indicated high suspension of \(W\), with unstable target \(S^3_{(2)}\). For the complexes used below one may take \(n\ge16\). Write
\[
 X_n=\pi_n(S^3)_{(2)},\qquad
 E_n=[\Sigma^n M,S^3],\qquad
 B_n=[\Sigma^n(M\wedge M),S^3],\qquad C_n=[\Sigma^n C,S^3].
\]
Then there is an isomorphism of abelian groups
\[
 \boxed{B_n\cong X_{n+1}\oplus X_{n+1}\oplus C_n.}
\]
The isomorphism does not assert that Adams filtrations split.

**Loop maps used in the proof.** Write \(Y_m=\Omega^m S^3\), \(Z_m=\Omega^m S^5\), and
\(e_m:Y_m\to Y_{m+1}\) for precomposition by \(\eta_m:S^{m+1}\to S^m\), with \(e_m^Z\) the analogous map on \(Z\). For \(m\ge8\) there are loop maps \(A_m:Y_{m+1}\to Y_m\) with
\[
 e_m A_m\simeq 2_{Y_{m+1}},\qquad A_m e_m\simeq 2_{Y_m},\qquad 2_{Y_m}A_m\simeq * .
\]
Here \(2\) is the power map. To see this, write \(F_m:Y_m\to Z_m\) for the looped right inverse followed by projection in [Theriault, Lemma 3.3 and Proposition 3.4, pp. 126–127](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A91D310265DC90779CC2A34CAFDED0F0/S0008439500021172a.pdf#page=8). More explicitly \(F_m\) is \(\Omega^{m-3}(p\delta)\), where \(p\) projects from the homotopy fiber of squaring on \(Z_3\). High looping removes the connected-cover and base-component distinctions. Put \(q_m=\Omega^m\bar\eta:Z_{m+1}\to Y_m\) and \(A_m=q_m F_{m+1}\). That proposition gives \(q_m e_m^Z F_m\simeq 2_{Y_m}\). Since \(F_m\) is a sufficiently iterated loop of a fixed map,
\(F_{m+1} e_m\simeq e_m^Z F_m\) by naturality of precomposition by the suspended Hopf map. Similarly \(e_m q_m\simeq q_{m+1} e_{m+1}^Z\). These give the first two identities. The projection \(p\) has null composite with squaring by the fiber sequence of Lemma 3.3. Hence \(2F_{m+1}\simeq *\), giving the third identity. Looping a power map agrees up to homotopy with the loop power map, by the interchange of the two multiplications.

**Proof of the splitting.** For bottom inclusion \(i\) and top pinch \(p\), the identity \(2_M=i\eta p\) is [Angeltveit–Rognes, equation (8.3), p. 1279](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/angeltveit-rognes.pdf#page=57). Consequently \(M\wedge M=C(2_M)\) admits the two-cell matrix presentation
\[
 \operatorname{cofib}\left(
 S^0\vee S^1 \xrightarrow{\ \left(\begin{smallmatrix}2&\eta\\0&2\end{smallmatrix}\right)\ }
 S^0\vee S^1
 \right).
\]
Indeed coning the bottom of the domain of \(i\eta p\), on which the map is zero, gives \(M\vee S^1\). The remaining cell is attached by \((i\eta,\pm2)\). Choosing orientation gives the displayed presentation. Upon suspension by \(m=8\) the stable source identities and attaching maps lie in the stable range by Freudenthal.

Applying based mapping spaces into \(S^3\) at this suspension identifies the mapping space from the cofiber with the homotopy fiber of
\[
 f:Y_m\times Y_{m+1}\to Y_m\times Y_{m+1},\qquad (x,y)\mapsto(2x,e_m x+2y).
\]
Precompose \(f\) by \((x,y)\mapsto(x-A_m y,y)\) and postcompose by \((u,v)\mapsto(u-A_m v,v)\). These are homotopy equivalences, with inverses obtained by changing the signs. Loop multiplication is homotopy commutative here. The three loop identities give \((x,y)\mapsto(0,e_m x)\). Its homotopy fiber is the product of \(Y_{m+1}\), \(\Omega Y_m\) and the homotopy fiber of \(e_m\), the last being the mapping space from \(\Sigma^m C\). Taking \(\pi_{n-m}\) gives the group isomorphism.

In particular for any one of \(I=a,b,G,\ell\),
\[
 2I(X_{200})=I(B_{199})-I(C_{199}).
\]
This gives a lower certificate from a lower estimate on the first term and an upper estimate on the second. The quantities on the right still require independent computation. Applying a further based mapping-space functor to the product equivalence gives the corresponding splitting after smashing all three source complexes with the same additional finite complex, in sufficiently high suspensions.

## 4. Single Moore factors and the induced differential on involutions

Put \(L_n=\ell(X_n)\), \(G_n=G(X_n)\), \(a_n=a(X_n)\), \(b_n=b(X_n)\),
\(S_n=X_n[2]/2X_n\), and \(h_n=\dim\operatorname{im}(e:X_n\to X_{n+1})\). The preceding loop maps induce degree \(-1\) homomorphisms \(R\) satisfying \(eR=Re=2\) and \(2R=0\) on homotopy groups, where \(e\) is right multiplication by \(\eta\). In particular \(4X_n=0\). The sequence
\[
 0\longrightarrow X_{n+1}/2X_{n+1}\xrightarrow{p^*} E_n
 \xrightarrow{i^*} X_n[2]\longrightarrow 0
\]
and \(2_M=i\eta p\) identify \(b(E_n)\) with \(r_n=\operatorname{rank}(e:S_n\to S_{n+1})\). Since \(\ker e\subseteq X_n[2]\) and \(2X_{n+1}\subseteq e(X_n[2])\), this gives
\[
 h_n=b_n+b_{n+1}+r_n,\qquad
 G(E_n)=L_n+L_{n+1}-h_n .
\]

Moreover \(e^2(X_n[2])\subseteq2X_{n+2}\). Indeed lift \(x\in X_n[2]\) to \(z\in E_n\), and lift \(\eta_{n+1}\) to \(\widetilde\eta:S^{n+2}\to\Sigma^n M\) using \(2\eta_{n+1}=0\). The Moore identity gives \(2\widetilde\eta=i\eta_n\eta_{n+1}\), so \(e^2x=2z\widetilde\eta\). Thus the \(S_n\) with \(e\) form a complex, and
\[
 b_{n+2}\ge\dim e^2(X_n[2]),\qquad r_{n-1}+r_n\le a_n .
\]
From the cofiber sequence for \(\eta\),
\(\ell(C_{n-1})=L_{n-1}+L_{n+1}-h_{n-1}-h_n\).
Substitution yields
\[
 \dim H_n(S,e)= L_n+\ell(C_{n-1})-G_{n-1}-G_{n+1},
 \qquad
 2b_n\le G_{n-1}+G_{n+1}-\ell(C_{n-1})\le L_n .
\]

For completeness the doubles of \(C_n\) can also be read directly from \(X\). By [Angeltveit–Rognes, equation (8.4)](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/angeltveit-rognes.pdf#page=57), the map \(\eta\wedge1_C:\Sigma C\to C\) is \(i\nu p\), with \(\nu\) the Hopf invariant one class. Apply the loop factorization \(2=eR\) to a map \(z:\Sigma^n C\to S^3\), with bottom restriction \(x\in\ker e_n\). The loop construction of \(R\) is natural in the further suspended source, so \(2z=p^*((Rx)\nu)\). The cofiber sequence gives
\[
 b(C_n)=\operatorname{rank}\left(
 \ker(e:X_n\to X_{n+1})\longrightarrow X_{n+2}/e X_{n+1},\quad x\longmapsto(Rx)\nu
 \right).
\]
This calculation takes place in the unstable homotopy groups of \(S^3\). The stable identities were used only on the highly suspended finite sources.

## 5. Two independent right products for every order-four summand

Set \(T_n=E_n[2]/2E_n\), and use \(e\) also for right multiplication on Moore sources by \(\eta\wedge 1_M\). Then
\[
 \boxed{\operatorname{rank}(e:T_{n-1}\to T_n)=2b_n+b(C_{n-1}).}
\]
Indeed apply the Moore sequence to \(M\wedge M\), with respect to one Moore factor. The identity \(2_M=i\eta p\) identifies the indicated rank with \(b(B_{n-1})\). Section 3 computes that multiplicity.

The \(2b_n\) independent classes can be made explicit. Take generators \(x_j\in X_n\) of cyclic summands of order four. In \(E_{n-1}\) let \(u_j=p^*x_j\), and choose \(v_j\) restricting to \(Rx_j\). Both are killed by two, since \(eRx_j=2x_j\) and \(2v_j=p^*(eRx_j)\). In \(T_n\) the classes
\[
                    e u_j,\quad e v_j
\]
are jointly independent. Restriction to the bottom sends the second family to the independent \(2x_j\) and kills the first family and \(2E_n\). If a sum of the first family is a double then \(p^*(e\sum_j\epsilon_j x_j)\in p^*(eX_n[2])\). As \(2X_{n+1}\subseteq eX_n[2]\), this means that \(e\sum_j\epsilon_j x_j=e y\) for some \(y\in X_n[2]\). Applying \(R\) forces \(\sum_j\epsilon_j 2x_j=0\), proving the claim.

Each of the displayed representatives in \(E_n\) is annihilated by the Moore Bockstein \(\beta=p^*i^*\), by \(R\), and by right multiplication by \(\nu\). The first two assertions follow from \(\beta e=Re=2\) on Moore sources, and the last follows from \(\eta\nu=0\). These are simultaneous tests on representatives. A calculation using finite Adams pages must allow all later boundaries at each tested target.

The same shear calculation gives an unconditional stable equivalence on three Moore factors,
\[
 M^{\wedge3}\simeq \Sigma M\vee\Sigma M\vee (M\wedge C).
\]
In the source matrix of Section 3 smashed with \(M\), take \(A:M\to\Sigma M\) to be \((\Sigma i)p\). Then \((\eta\wedge1_M)A=A(\eta\wedge1_M)=2\) on the respective objects by \(2_M=i\eta p\), and \(2A=0\). The stable triangular matrix therefore reduces by invertible row and column shears to the single entry \(\eta\wedge1_M\). The other domain and codomain summands contribute the two copies of \(\Sigma M\).

## Scope of the counts

The ranks \(\rho\) and their interpretation as ranks of the second homotopy Bockstein are the ones used in the project's earlier **beta2.md**. Section 1 supplies a filtered splitting proof. Sections 2–5 are independent ways to obtain or constrain these counts. No numerical estimate for an uncomputed obstruction rank is assumed here.

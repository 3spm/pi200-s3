# An exact count using the two Hopf multiplications

In high degrees set \(A_n=\pi_n(S^3)_{(2)}\), \(B_n=2A_n\), \(K_n=A_n[2]\) and \(V_n=K_n/B_n\). Thus \(b_n=\dim B_n\) and \(a_n=\dim V_n\). The maps in [the doubling formula](power.md) and [the commutation calculation](commute.md) satisfy
\[
 R e=eR=JR=2,\quad RJ=0,\quad
 D=e-J,\quad RD=2,\quad DR=0,\quad JD=DJ=0 .
\]
Here \(D,J\) raise degree by one and \(R\) lowers it by one. The last two zero composites use \(eJ=Je=J^2\). Each of the three operations kills doubles and has image in the involutions. Write an overline for the induced map on \(V\).

For \(n\ge 10\) there are two exact counts
\[
\begin{aligned}
 a_n&=b_{n-1}+b_{n+1}+\operatorname{rank}\bar D_{n-1}
      +\operatorname{rank}\bar J_n+c_n,\\
 a_n&=b_{n-1}+b_{n+1}
       +\operatorname{rank}\bar J_n +\operatorname{rank}(\bar R_n|_{U_n}) + k_n,\\
 c_n&=\dim\frac{K_n\cap\ker J_n}{D A_{n-1}+B_n},\qquad
 k_n=\dim\frac{K_n\cap\ker R_n\cap\ker J_n}{B_n}.
\end{aligned}
\]
Here \(U_n=(K_n\cap\ker J_n)/B_n\). This uses the kernel of the actual map into \(K_{n+1}\). Taking the kernel only after quotienting its target by doubles could enlarge it.

To prove the first count, the map \(J:V_n\to K_{n+1}\) hits all of \(B_{n+1}\) by \(JR=2\), so its rank is \(b_{n+1}+\operatorname{rank}\bar J_n\). Its kernel contains the image of \(D A_{n-1}\) modulo \(B_n\). Applying \(R\) to that image gives \(B_{n-1}\) by \(RD=2\). The kernel of that restriction consists precisely of the classes of \(D K_{n-1}\). This proves the formula by rank-nullity twice.

For the second identity restrict \(R:V_n\to K_{n-1}\) to \(U_n\). Its image contains \(B_{n-1}\), since \(Dy\) is in the defining kernel and has \(RDy=2y\). Its kernel has dimension \(k_n\). Thus the dimension of \(U_n\) is exactly \(b_{n-1}+\operatorname{rank}(\bar R_n|_{U_n})+k_n\). Together with the rank of \(J\) this gives the second formula. This proof does not require a value of \(R^2\).

The first identity is often more useful for lower bounds. The [adjacent filtration tests](adjacent.md) give the further estimate \(a_{200}\ge2+b_{199}+b_{201}\) using actual split classes in addition to the formal operations. No positive value for either adjacent multiplicity is assumed.

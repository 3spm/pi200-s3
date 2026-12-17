# A fourth differential by two compositions with \(\eta\)

Use the ordinary tower and the common internal-degree interval in [scalar.md](scalar.md). No identification with a synthetic spectrum is needed. Write \(P[a,b]=\operatorname{fib}(Y_b\to Y_{a-1})\), so \(P[a,a]=L_a\). Use \(E_j(n)\) for the ordinary \(E_2\) vector space in filtration \(j\) and absolute stem \(n\), and write \(D_j:E_j(n)\to E_{j+2}(n-1)\) for \(d_2\). All degrees used here are large enough to use abelian groups and compatible suspensions of \(\eta\). In the successive-fiber version of scalar.md take homotopy of \(P\) and \(L\) one degree lower throughout.

The external inputs for the geometric implication are the principal tower with GEM fibers and looped primary resolution, the stable mapping-groupoid comparison in [Baues §2.6 and Theorem 5.5.6](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/baues5.pdf#page=171), and [Nassau Theorem 1.1 and §1](https://arxiv.org/pdf/1011.2471). [Scalar.md](scalar.md) explains the use of these inputs to obtain **one simultaneous geometric solution** of the pair-track equations. No multiplicative refinement of the comparison and no higher track equivalence is used here. The additional primary fact about \(\eta\) is the usual cell attachment for \(\mathbb{CP}^2\) and the top square on its degree-two generator.

In a principal tower \(Y_j=\operatorname{fib}(Y_{j-1}\to K_j)\) put \(L_j=\Omega K_j\). For partial totalizations take \(K_j=\Omega^{j-1}W_j\) at positive \(j\). For a tower \(X_{j+1}\to X_j\to K_j\) use \(Y_j=X_{j+1}\) and \(P[a,b]=\operatorname{fib}(X_{b+1}\to X_a)\), with the one-degree shift already indicated. If the primary formula is given only up to decomposables, loop the entire tower once more and decrease every sphere and cone dimension by one. This kills the products by cohomology suspension and retains the exact couples in the relevant degrees by adjunction. The common alignment in [scalar.md](scalar.md) still works, since the last unaligned source arrow is before the terminal index. In particular the argument works for the principal Massey–Peterson tower under the stated realization hypotheses.

Let \(A_j:E_j(n)\to E_{j+1}(n)\) and \(B_j:E_j(n)\to E_{j+1}(n+1)\) be the \(Sq^1,Sq^2\) matrices of the primary resolution. Let \(V_j^{(2)}:E_j(n)\to E_{j+2}(n+1)\) be the \(Sq^2\) coefficient matrix of the secondary correction, for the same assignment as for \(D\). For \(x\in\ker B_j\) define
\[
   c_2(x)=\frac{\widehat B_j\widehat x}{2}\pmod2,\qquad
   \chi_j(x)=V_j^{(2)}x+A_{j+1}c_2(x).                  \tag{1}
\]
The hats denote integer lifts by zeros and ones. The numerator is even coordinatewise. For a single basis vector in the kernel the carry is zero. Also \(B_{j+1}A_j=A_{j+1}B_j=0\) by \(d^2=0\) since \(Sq^2 Sq^1\) and \(Sq^1 Sq^2\) are independent.

## Two facts about finite portions of the tower

1. Suppose a representative \(u\in\pi_n P[a,b]\) has connecting obstruction \(\delta u\in\pi_{n-1}P[b+1,d]\). If this is the image of \(v\in\pi_{n-1}P[c,d]\) with \(b<c\le d\), one may lift \(u\) through stage \(c-1\) so its connecting obstruction **is \(v\)**. In fact the obstruction through \(c-1\) vanishes by assumption. Choose any lift. Its obstruction differs from \(v\) by a connecting image from \(\pi_nP[b+1,c-1]\) by exactness, so adjust by that class. For \(c=b+1\) the assertion is immediate.
2. Suppose \(u\in\pi_nP[j,d]\) is zero after projecting to \(P[j,k-1]\), and a chosen class in \(\pi_n L_k\) represents the projection of \(u\) to \(P[j,k]\). One may lift \(u\) to \(P[k,d]\) with exactly that leading class. Indeed any two choices at \(L_k\) differ by a connecting image from \(\pi_{n+1}P[j,k-1]\). That same connecting class exists through \(d\), so it adjusts the leading representative without changing the image. In particular if the leading term has an identity-pair boundary one can remove it when that boundary is available from the preceding layer.

These statements use just the fiber sequences for nested intervals. All connecting maps commute with precomposition by the suspended Hopf maps with the source degrees shifted as necessary. Signs can be fixed by the same conventions throughout and have no effect on the mod-2 leading classes.

More explicitly \(P[c,d]\to P[a,d]\to P[a,c-1]\) is a fiber sequence for \(a<c\le d\). Its connecting map on spheres is induced by the map from the loop of the last term to the first, giving the precomposition statement by adjunction. The connecting obstruction of a class on \(P[a,b]\) is also unchanged when that class is lifted into \(P[a',b]\) for \(a\le a'\le b\), since the map of these sequences is the identity on \(P[b+1,d]\).

There is a useful endpoint check. Every composition \(\zeta\eta\) on \(P[j,d]\) extends to \(P[j,d+1]\), since its obstruction is the composition with \(\eta\) of a class of \(L_{d+1}\), which is zero for a GEM. In particular even a leading representative in \(L_d\) can be chosen to be a \(d_1\)-cycle. To see this, lift the extension to \(P[d,d+1]\) when the earlier projection vanishes. Its leading class is a cycle. Any other leading choice for the same class on \(P[j,d]\) differs by a connecting class from \(P[j,d-1]\), which also lifts through \(d+1\). Thus neither choice has a component on the source of an outgoing identity pair. Components on targets of incoming identity pairs may be removed by Fact 2 using \(L_{d-1}\). The same check applies at any earlier leading index.

## Hidden composition on a three-layer portion

Suppose \(\zeta\in\pi_n P[j,d]\) with \(d\ge j+2\) has leading vector \(x\) on the split minimal summands. Then \(\zeta\eta\) has a representative starting at \(j+1\) with leading vector \(B_j x\). This first claim only needs \(d\ge j+1\). If \(B_jx=0\), the composition has a representative in \(\pi_{n+1} P[j+2,d]\) with leading vector
\[
                     \chi_j(x)+B_{j+1}u                 \tag{2}
\]
for some \(u\in E_{j+1}(n)\). The claim is existence of such a representative. Other choices can also differ by \(d_2\)-boundaries. Fact 2 permits the stated choice to be made through the whole interval.

To prove this, first use just two stages. Extend the leading vector over \(C_\eta^n=S^n\cup_\eta e^{n+2}\) into \(L_j\) using the bottom generator. The first obstruction on the top cell is \(B_jx\), since \(Sq^2\) takes the bottom generator to the top by suspension from the positive cells of \(\mathbb{CP}^2\). This represents the composition in the next fiber. Indeed the extension gives a null of the composed bottom class, to be compared with the composed null from the chosen lift. On each output \(K(\mathbb F_2,n+2)\) collapse to the top sphere induces an isomorphism on degree-\((n+2)\) cohomology, so the comparison is the top-cell obstruction. This is the two-cell argument for ordinary doubling in scalar.md with \(\eta\) in place of 2.

If \(B_jx=0\), the cone map lifts to \(P[j,j+1]\). Arrange that its bottom agrees with the corresponding projection of \(\zeta\) by adding a map from the cone to \(L_{j+1}\). Any difference in the fiber extends since precomposition by \(\eta\) is zero on the homotopy of a GEM. Such an adjustment changes the next top-cell obstruction by an element of \(\operatorname{im} B_{j+1}\) in minimal coordinates. As in the preceding paragraph the new obstruction represents \(\zeta\eta\) in \(L_{j+2}\). Identity-pair boundaries can be removed using the preceding stage. To prove (2) it remains to calculate the obstruction on the original lift.

For clarity, at either step write \(T\to K\) for the map whose fiber is the next portion of the tower, where \(K\) is a GEM. A map \(S^n\to T\) with chosen lift includes a null into \(K\). An extension over \(C_\eta^n\) into \(T\) gives a second null after precomposition with \(\eta\). The difference of the two nulls represents the lift of the composition in \(\pi_{n+1}\Omega K\). On each factor of \(K\) of degree \(n+2\), the null on the bottom sphere is unique up to homotopy, and the class on the cone maps to exactly that difference under the inverse of top collapse in cohomology. Other factors contribute no \(\pi_{n+1}\Omega K\). This proves the obstruction interpretation for the actual portion of the tower. If a correcting map from the cone into \(L_{j+1}\) has both bottom and top components, its top component contributes \(d_1\) only, which is zero after projection to the minimal summands. The bottom component contributes \(B_{j+1}\), with the same input vector for all output coordinates.

### Intrinsic operation test

Use the aligned input \(e:X\to E_j\) of internal degree \(p=n+j\) representing the column \(x\), output projection \(q:E_{j+2}\to Y\) of degree \(p+3\), and arrows \(f,g\) at \(j,j+1\), as in the operation test of scalar.md. Here \(E_j\) without a stem means the aligned GEM. Put \(w=A_jx\). Use an intermediate map \(J\) into \(E_{j+1}\) from the sum of

* all intermediate factors in degrees \(\ge p+3\), by inclusion, and
* one copy \(X'\) of degree \(p+1\), by the column \(w\).

Choose a triangle \(fe\Rightarrow Jv\), with \(v\) given by the high components and \(\phi=Sq^1:X\to X'\), since the entry in degree \(p+2\) is zero by \(B_jx=0\). Choose \(qgJ\Rightarrow0\), since the high components are killed by positivity and \(B_{j+1}w=0\). Compare the null from these two triangles with \(qN_j e\). The difference is a degree-two operation. Changing the first triangle contributes only \(\operatorname{im} B_{j+1}\), since the other possible product is \(Sq^1Sq^1=0\). Changing the second contributes zero since the possible \(Sq^1\) from \(X'\) composes with \(\phi=Sq^1\). The primary class of \(v\) is prescribed even if \(w=0\).

This comparison is intrinsic under pointed track equivalences, since the two pastings start at the same composite and end at zero. After evaluation on the cone generator every component of \(v\) is null by dimension and \(Sq^1=0\) on the cone. The second triangle precomposed with this restriction of \(v\) gives the same null as applying \(qgJ\) to a null of the restriction, by running the two homotopies on a square. The test computes the required top-cell obstruction by the path-square proof of scalar.md. On the low entries the triangles can be taken before the alignment loops since the operations have degrees at most two. A different null on the cone changes the result only by the allowed ordinary image.

In Nassau's algebra choose binary lifts of \(x,w\). The low components of the first triangle have boundaries \(2\sigma(Sq^1)c_1\) and \(2\sigma(Sq^2)c_2\), where \(c_1=(\widehat A_j\widehat x-\widehat w)/2\bmod2\). Thus take \(G\) with components \(\mu_0 Sq^1 c_1,\mu_0 Sq^2 c_2\) and zero high components. The second triangle on \(X'\) is \(F=\mu_0 Sq^2 c_3\) with \(c_3=\widehat B_{j+1}\widehat w/2\bmod2\).

The test is the kernel class of \(qH_j e-q b_{j+1}G-F\phi\). Apply the additive projection \(a\mapsto a-u(\partial a)\) to each term. The first projects to \(Sq^2 V_j^{(2)}x\) and the last to zero by right-linearity. In the middle term [Nassau (1.5)–(1.7)](https://arxiv.org/pdf/1011.2471) give \(a\mu_0=\mu_0a+\kappa(a)\). The first carry contributes zero because \(\kappa(Sq^2)Sq^1=Sq^1Sq^1=0\). The second gives \(Sq^2 A_{j+1} c_2\) since \(\kappa(Sq^1)=1\). This proves (1) and (2).

There is a shorter calculation for the only two inputs below. Each is a single column killed by \(B_j\), so \(c_1=c_2=0\) and the first triangle is strict in the chosen matrices. The second need not be strict. Its term \(F\phi\) is in the image of \(u\) by right-linearity and contributes zero to the kernel projection. Thus the answer on either input is just the \(Sq^2\) coefficient of \(V_j\) modulo the ordinary image. Here one takes all output projections together as one coordinate projection onto a product of equal-degree factors. This gives a single ambiguity vector in \(\operatorname{im} B_{j+1}\).

Changing coordinates by \(V\mapsto V+dK+Kd\) has no effect on (2) modulo the indicated ordinary image. Indeed the products in degree two are a degree-zero coefficient paired with \(Sq^2\), or \(Sq^1Sq^1\). The first type gives the ordinary image or vanishes on \(\ker B_j\), and the second is zero.


## Double composition

Take \(z\in E_f(n)\) with \(D_f z=a\in E_{f+2}(n-1)\). Assume
\[
 B_{f+2}a=0,\qquad B_{f+3}\big|_{E_{f+3}(n-1)}=0
\]
where the second condition means that the **map** is zero. Put \(b=\chi_{f+2}(a)\in E_{f+4}(n)\). Suppose \(B_{f+4}b=0\). Then \(B_{f+1}B_f z\) has a representative surviving the outgoing tests through \(d_3\), and its fourth differential has a representative
\[
             \chi_{f+4}(b)+B_{f+5}u
       \quad\text{in }E_{f+6}(n+1),\qquad u\in E_{f+5}(n).       \tag{3}
\]
On the fourth page this is taken modulo earlier boundaries, in particular the \(d_2\) and \(d_3\) images at that target. If the displayed coset avoids these images, the source and its fourth differential must both be nonzero on that page.

Choose \(t\in\pi_nP[f,f+1]\) over \(z\) and take its connecting obstruction in \(\pi_{n-1}P[f+2,f+6]\). Its leading class is \(a\). By adding a class from \(L_{f+1}\) to \(t\), arrange that this leading vector is supported on the minimal summands. Compose \(t\) with \(\eta\). It lifts to \(L_{f+1}\) with leading vector \(B_fz\). Its obstruction is the composition with \(\eta\) of the preceding obstruction, by naturality. By (2) and Fact 2 this has a representative in \(P[f+4,f+6]\) with leading vector exactly \(b\). Fact 1 now gives
\[
       t_1\in\pi_{n+1}P[f+1,f+3]
\]
with this exact connecting obstruction. Thus one can choose \(b\) before passing to a quotient by the incoming \(d_2\). Equivalently, an unwanted \(d_2\)-boundary here can be removed by changing the intermediate lift.

Compose \(t_1\) with \(\eta\) again. It lifts to \(P[f+2,f+3]\) with leading vector \(B_{f+1}B_fz\). Its obstruction is the composition with \(\eta\) of the obstruction with leading vector \(b\). Again (2) supplies a representative starting at \(f+6\) with the vector in (3). Fact 1 supplies a lift through \(f+5\) with that obstruction. This is exactly the asserted fourth differential by the exact-couple definition.

## Numerical consequence at filtrations 32 and 33

For \(n=198,f=30\) the [raw parity verifier](../thirdpage/verify_eta.py) checks the following in the common minimal basis. Its coefficient input is the primary resolution together with the 51 identities in [eta.cert](../thirdpage/eta.cert), verified as combinations of the simultaneous triple equations. This numerical input is separate from the geometric argument.

* \(z=8,\ a=16,\ B_fz=64,\ B_{f+1}B_fz=256\).
* \(B_{32}a=0\) and \(B_{33}\) vanishes on \(E_{33}(197)\), with \(\chi_{32}(a)=32\).
* \(B_{34}\) and \(B_{35}\) vanish on \(E_{34}(198),E_{35}(198)\), respectively, with \(\chi_{34}(32)=128\).
* The \(d_2\) from \(E_{34}(200)\) to \(E_{36}(199)\) has columns \(0,64,64,64\).

Thus \(128\) is nonzero modulo the incoming \(d_2\) at the target. If it dies by an incoming \(d_3\), that costs a dimension at \((200,33)\) after \(d_2\). Otherwise (3) is nonzero and costs a dimension at \((200,32)\) on the fourth page. The target represents an actual connecting obstruction, so it is a cycle for the earlier outgoing tests. This proves **one** further noncycle across these two filtrations beyond the \(d_2\) losses. It does not give two losses or a fixed choice of the source filtration. In a length ledger that has only charged \(d_2\) in these rows this lowers \(a+2b\) by one. A separate generator saving using hidden doubling in the same rows may overlap it, so no additional decrease of \(a+b\) is claimed here.


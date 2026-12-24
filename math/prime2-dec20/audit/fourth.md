# An exact fourth-layer rank test without a chosen Whitehead inverse

Let \(X_i=P_{2^i}I(S^1)\), \(Y_i=\Omega^2 P_{2^i}I(S^3)\), and \(T_i=\mathrm{fib}(X_i\to Y_i)\). Denote the corresponding layer spectra by \(A_i,B_i,C_i\), where \(B_i=\Sigma^{-2}S^3(i)\), \(C_4=D\), \(C_5=E\). Write \(f_i:A_i\to B_i\), \(\gamma_i:C_i\to A_i\), \(\delta_i,\beta_i\) for the adjacent connecting maps on the two sphere towers, \(s_{i+1}\) for the reverse Whitehead map on the circle, and \(F^r\) for ordinary stable Adams filtration. All groups are two-primary. A degree in parentheses refers to homotopy. Use the project’s sphere comparison and support computations, including the prior **work/higher/lower/stage.md**, **aggregate.md** and the new **work/late/dtest/rows.md**. In these degrees \(X=\pi_{197}T_5\cong\pi_{198}Y_5=\pi_{198}Y_4\cong \pi_{200}S^3\).

Define
\[
 P=\operatorname{im}(\pi_{199}Y_2\to B_3(198)),\qquad
 I=\operatorname{im}(\pi_{199}Y_3\to B_4(198)),\qquad
 \nu=\dim I.
\]
For \(r\ge3\) put
\[
 R_r=\operatorname{im}\big(F^{r+1} A_3(198)\xrightarrow{f_3}
       B_3(198)\to B_3(198)/P\big),\qquad
 \epsilon=\operatorname{rank}\big(d_2:D(197,4)\to D(196,6)\big)
\]
where the entries with two indices denote the ordinary Adams second page. The quotient in the definition uses the **entire** incoming image, including the earlier-stage maps.

The following are exact statements about actual filtered groups.
\[
 \begin{split}
 R_r&=\operatorname{im}\big(f_3s_4 F^r A_4(197)\to B_3(198)/P\big),\\
 \ell\,\beta_3(R_4)&=\ell f_4(F^4A_4(197))=\epsilon,\qquad
 \beta_3(R_5)=0,\\
 \gamma_4 F^rD(197)&= F^r A_4(197)\cap\ker f_4 .
 \end{split}                                                     \tag{1}
\]
Here \(\ell\) denotes binary log-order. Put \(K_3=\ker(X\to\pi_{197}T_3)\). The union of the corresponding images in the abutment gives
\[
 \ell K_3\ge 3-\nu+\ell R_4-\epsilon,\qquad
 \dim K_3[2]\ge 3-\nu + \dim R_5.                              \tag{2}
\]
In particular \(R_5\) is elementary abelian. If the filtration-seven lift test of **work/late/moore_layers.md** is used, its penalty \(1-\epsilon\) combines with (2) to give
\[
 L\ge 3-\nu+\ell R_4+\ell J_C(7)+\ell J_2.                    \tag{3}
\]
Here \(J_2,J_C(7)\) are the high actual images in \(T_2,T_3\) defined there. The first layer supplies one further unit in the count underlying (3). These tests need actual survivor and incoming ranks to infer an improved numerical bound.

## Saturation under the Whitehead equivalence

The following step applies for all adjacent layers in positive degrees for which the Whitehead equivalence and the same filtration shifts hold. On the circle let
\(Q_j=\delta_{j-1}s_j+s_{j+1}\delta_j\). This is an automorphism by [Behrens, Theorem 1.8 and Corollary 1.10](https://arxiv.org/abs/1012.0810) and [Nervo, proof of Corollary 2.2.17](https://arxiv.org/pdf/2609.31269#page=35). The reverse maps are stable connecting maps from the symmetric product filtration and have filtration at least one by the cohomology surjection onto the preceding stage. The forward maps lower filtration by at most one. This is the two-grade comparison of **work/crosscheck/incoming4.md**, §2, with degrees \(2^i,2^{i+1}\) substituted for the adjacent degrees. The factorization through the quadratic approximation is as in **work/higher/lower/aggregate.md**, §2. In particular \(Q_j\) preserves filtration. Since these homotopy groups are finite, it permutes each filtration subgroup. The identities \(\delta_j\delta_{j-1}=0\) and \(s_js_{j+1}=0\) hold on homotopy groups by the exact couples.

At any such pair let \(N=F^r A_{i+1}(n-1)\cap\ker\delta_{i+1}\). Then
\[
 \delta_i F^{r+1} A_i(n)=N.
\]
The inclusion is the filtration estimate. Conversely \(Q_{i+1}\) permutes \(N\) and coincides with \(\delta_i s_{i+1}\) on it. Thus every element in \(F^{r+1}A_i(n)\) differs from an element of \(s_{i+1}N\) by an element of \(\ker\delta_i=\operatorname{im}\delta_{i-1}\), whose image under \(f_i\) lies in the full incoming subgroup \(P_i=\operatorname{im}(\pi_{n+1}Y_{i-1}\to B_i(n))\). Consequently
\[
 (f_i F^{r+1}A_i(n)+P_i)/P_i=(f_i s_{i+1}N+P_i)/P_i.
\]
The adjacent map \(\beta_i\) kills \(P_i\) and sends this subgroup onto \(f_{i+1}N\) by naturality. Its kernel is precisely the contribution which lifts through \(Y_{i+1}\). This uses saturation of the whole subgroup and makes no assertion that \(Q\) preserves any specified coordinate or the kernel of \(f\).

For \(i=3,n=198,r\ge3\) the group \(A_5(196)\) has filtration one. Thus \(N=F^r A_4(197)\). There are no subsequent obstructions to lifting from \(Y_4\) in this degree.

## Strict filtered lifting for \(D\)

Consider a stable fiber sequence \(C\to A\to B\) inducing a short exact cohomology sequence and use subscript in square brackets for the universal Adams tower (smash with powers of the fiber of the unit to mod-two homology). Suppose all positive-filtration second-page terms in degree \(m\) of \(B\) survive. For each \(r>0\) the group \(\pi_m B_{[r-1]}\) maps injectively to \(\pi_m B\) on its positive-filtration subgroup. Indeed the truncated second page agrees with the full second page in all rows at least \(r\), and maps onto the full second page in the first row. In degree \(m\) the comparison remains injective in the rows at least \(r\) on each page, since their full images receive no boundaries. Strong convergence gives the assertion.

An element of \(\pi_m A_{[r]}\) mapping to zero in \(\pi_m B\) therefore maps to zero in \(\pi_m B_{[r-1]}\). Its image in \(\pi_m B_{[r]}\) is a connecting image from \(\pi_{m+1}(B_{[r-1]}/B_{[r]})\). The corresponding group for \(A\) surjects onto that group by the mod-two homology surjection and the field Künneth formula. Subtract the lifted connecting image. This does not change the element in \(\pi_m A\) and gives a representative from \(\pi_m C_{[r]}\) by exactness after smashing. This proves strictness. The same argument shows that any two representatives in \(\pi_m B_{[r]}\) with equal ordinary images have equal connecting images in \(\pi_{m-1}C_{[r]}\).

Use this with \(B=B_4,m=197\), since the two positive-filtration terms of \(G_{199}\) in rows three and five both survive by **stage.md**, §4. It gives the last identity in (1).

## A single primary row and a single differential

In the relative bar algorithm of **work/late/dtest/rows.md** take all admissible last indices from 2 onwards in length four. Word degree 209 corresponds to stem 197 and filtration 5. Running from **work/audit** gives

~~~sh
../late/dtest/bits 4 2 255 209 5
# 5 209 197 24788 21119 3668 1
~~~

Thus \(E_2(A_4;197,5)\) has dimension one. The relevant exact cohomology-module sequence has dimensions
\[
 A_4(198,4)_2 \to B_4(198,4)_3\to D(197,5)_4\to
 A_4(197,5)_1\to B_4(197,5)_1\to D(196,6)_1,
\]
where subscripts indicate dimensions. The map on the left is zero by **aggregate.md**, §1. Hence \(f_4\) is zero on the row-five second page here, and the last connecting map is an isomorphism. Since there is no higher target, \(f_4F^5A_4(197)=0\).

The sole candidate in \(f_4 F^4 A_4(197)\) is the nonzero class \(y\in F^5 B_4(197)\). Represent it at stage five, then lower to stage four. This element lifts to \((A_4)_{[4]}\) exactly when its connecting image in \(D_{[4]}(196)\) vanishes, and this criterion is independent of the representative by strictness above. The connecting map has filtration at least one by the cohomology short exact sequence. The induced operation is the Ext connecting map, obtained by lifting the stable boundary once in the Adams tower. Thus the connecting image is in filtration at least six with leading candidate the unique nonzero class at \((196,6)\) on the second page. In the truncated tower starting at row four the only possible incoming differential there is \(d_2\) from row four, and its rank is \(\epsilon\) by surjectivity in row four and the isomorphism in row six. There is no higher support at stem 196 by **rows.md**. The connecting representative lifts from row six, so if \(\epsilon=0\) its leading class is permanent and nonzero there. If \(\epsilon=1\), it vanishes. This proves the middle assertion of (1).

## Actual images and order two

Under the identification of \(X\) with \(\pi_{198}Y_5\), a class maps to zero in \(\pi_{197}T_3\) exactly when its restriction in \(\pi_{198}Y_3\) is in the image of \(\pi_{198}X_3\). This is naturality of the boundary for \(T_i\to X_i\to Y_i\). In particular every class above \(\ker(\beta_3|R_4)\) belongs to \(K_3\). All such lifts exist by exactness and \(\pi_{198}Y_5\cong\pi_{198}Y_4\). Their kernel under restriction is \(B_4(198)/I\), elementary of dimension \(3-\nu\).

For \(R_5\), the defining classes in \(B_3(198)\) can be chosen in \(f_3s_4 F^5 A_4(197)\). They have filtration at least six. To see the order-two lift explicitly, let \(a\in F^5 A_4(197)\) and take \(u=\delta_3s_4 a=Q_4a\). By (1), \(u=\gamma_4 z\) for \(z\in F^5 D(197)\). The Moore argument of **work/late/moore_layers.md** gives a lift of \(z\) of order at most two to \(\pi_{197}\mathrm{fib}(T_5\to T_3)\). Its projection in \(X\) restricts in \(\pi_{198}Y_3\) to \(f_3s_4a\), up to sign. To check this, put \(U=\mathrm{fib}(X_5\to X_3)\). The boundary \(\pi_{198}X_3\to\pi_{197}U\) is an isomorphism by the two vanishings for \(X_5\), and \(\pi_{197}U\to\pi_{197} A_4\) is injective since \(A_5(197)\) is hit from \(A_4(198)\). Hence the element of \(\pi_{197}U\) is exactly the boundary of the projection of \(s_4a\). Commuting fibers for the square of sphere stages identifies the two restrictions in \(\pi_{198}Y_3\) up to the interchange sign of the two loops. Equivalently a representative in the total fiber gives a square in \(Y_3\) between the nullhomotopies on the two paths, and trivializing the component at \(X_5\) identifies the opposite edges as these loops. This proves (2). No injectivity of the entire aggregate fiber into \(X\) is assumed.

## Exact formula before taking a high-filtration subgroup

Write \(R_{\rm all}=(f_3 A_3(198)+P)/P\). Then the order of the entire remaining contribution after stage three is given by
\[
 \ell K_3=3-\nu+\ell R_{\rm all}-\ell f_4\ker(\delta_4:A_4(197)\to A_5(196)).
\]
In fact \(A_i(198)\to\pi_{198}X_i\) is surjective with kernel \(\ker\delta_i\), for \(0\le i\le3\). At index zero this is the identification of the first stage with its single layer and the injectivity of \(\delta_0\). At the next index \(i\), the map \(\pi_{198}X_{i-1}\to A_i(197)\) is injective by induction, so the long exact sequence gives surjectivity. The kernel is contained in \(\ker\delta_i\), and contains \(\delta_{i-1}A_{i-1}(199)=\ker\delta_i\) by Whitehead exactness. Consequently the entire image in \(\pi_{198}Y_3\) from the circle stage equals \(R_{\rm all}\). Its obstruction to lifting has image \(f_4 \delta_3 A_3(198)=f_4\ker\delta_4\). The kernel of restriction from \(X\) is the elementary subgroup of dimension \(3-\nu\) already computed. This proves the formula.

Equivalently the surjection \(\ker\delta_4\to R_{\rm all}\) sending \(\delta_3x\) to \(f_3x+P\) has kernel \(\delta_3(f_3^{-1}P)\), and is strict with the one-position shift on the indicated high filtration subgroups by saturation. Its composite with the obstruction is exactly the restriction of \(f_4\). In particular a calculation of the adjacent primary symbols alone cannot count the whole kernel of this surjection.

## The first three primary tests vanish before taking incoming images

Use the new computations in **work/late/rel**. At stem 197 and filtrations \(4,5,6\) the module-level connecting homomorphism for the reverse map,
\[
 E_2(D;197,r)\xrightarrow{\gamma_4}
 E_2(A_4;197,r)\xrightarrow{S_4}
 E_2(A_3;198,r+1)\xrightarrow{f_3}
 E_2(B_3;198,r+1),
\]
is zero in each case. This is the calculation in **m5.out**, **m6.out** and **m7.out**. The first arrow is onto. At rows four and six the target of \(f_4\) on the second page vanishes. At row five use the primary row computation above. Thus the *entire* filtered stable map \(f_3s_4\) has zero primary map there. This step uses only the identification of the reverse stable map with the symmetric-product connecting map and ordinary stable Adams naturality. There is no need to identify the geometric forward map with Wang's primary formula.

Consequently
\[
 f_3s_4F^r A_4(197)\subseteq F^{r+2} B_3(198),\qquad 4\le r\le 6.
\]
The same holds for the images \(R_r\) with the quotient filtration by \(P\). Moreover \(2F^4 A_4(197)\subseteq F^6 A_4(197)\), since the ordinary product \(h_0\) is zero on the surjecting row four of \(D\) by **work/late/dtest/rows.md**. Therefore
\[
       2f_3s_4 F^4 A_4(197)\subseteq F^8 B_3(198).
\]
In particular any contribution to \(\epsilon\) requires a genuine permanent class in row six of \(B_3(198)\), with zero outgoing \(h_0\) **on the last page**, and nonzero image in row five under the forward map to \(B_4(197)\). The latter requirement follows since the forward map loses at most one and the nonzero element of \(F^5 B_4(197)\) has filtration precisely five. A nonzero second-page \(h_0\) product is allowed if that product later dies.

## Vanishing of the residual ordinary differential

The direct chain-equation certificates in [the adjacent calculation](../late/beta/beta.md), using the [mixed transfer](../late/rel/transfer.md), give zero on the whole leading map \(B_3(198,6)\to B_4(197,5)\). Consequently the residual possibility in the preceding paragraph cannot occur, and
\[
 \boxed{\epsilon=0,\quad f_4(F^4A_4(197))=0,\quad \gamma_4 F^4D(197)=F^4 A_4(197).}
\]
The lower count from the truncated tower in **work/late/moore_layers.md** becomes five independent involutions in \(\mathcal K\). Ordinary projection to \(X\) can still have kernel. For the next incoming test the adjacent calculation also gives
\(\dim \beta_3 F^5 B_3(199)\le2\), since \(B_4(198)\) is entirely in filtration four. No bound of two on the *full* incoming rank \(\nu\) follows from this alone.

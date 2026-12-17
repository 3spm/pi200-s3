# How far the prime-3 lower-bound method goes at 2

## What reaches the unstable group

Let \(X=\pi_{200}(S^3)_{(2)}\). Under the exponent-four premise,
\(X=C_2^a\oplus C_4^b\) with \(C_m=\mathbb Z/m\). Write \(G=a+b\) and \(L=a+2b\).

| Quantity | Lower bound on the full group | What would raise it by at least one |
|---|---:|---|
| \(a\) | 1 | A second independent order-two element modulo \(2X\) |
| \(b\) | 0 | A nonzero double in \(X\) |
| \(G\) | 1 | A nonzero element in the complement of the split summand |
| \(L\) | 1 | A further unit of log-order remaining after both attaching images are subtracted |

The most substantial intermediate gain is an **elementary abelian subgroup of rank at least three** in the degree-four Goodwillie approximation, including two independent directions in the quotient of its second layer. The same two directions force at least two units of loss at subsequent stages under the filtered comparison. This rules out crediting the two early products to the final group. The proof also gives a range of higher-filtration products in which **all later outgoing losses vanish**.

The known summand is the ordinary section \(z\) in §220 of the supplied audit. Mahowald's degree-16 detector and 23 degree-eight Adams steps give an element of order two detected by a homomorphism to \(C_2\). It maps nontrivially to the first stage. See the details on the [seed](../lower_ehp/seed.md) and [ordinary sections](../lower_k1/tower.md). This last statement uses the indicated height-one identification. The summand is counted only once.

## The comparison with 3

The corrected prime-3 audit uses the ordinary sequence
\[
 \pi_{195}M_3\longrightarrow\pi_{197}F_3\longrightarrow
 T_{197}\longrightarrow\pi_{194}M_3\longrightarrow\pi_{196}F_3 ,
\]
where \(M_3=S/3\) and \(F_3\) is the next layer. With the audit's comparison and stable hypotheses, the third layer has no contribution in the relevant degrees. Two independent elements of the outgoing kernel, a layer of base-three length four, and an incoming image of length one give \(c\ge 2+4-1=5\). The kernel estimate suffices even if the splitting in stable stem 193 is left open. This is the rationale in §1 of the supplied 24 November audit.

Three changes matter at two.

1. The first layer is \(\Sigma(S/2)\). The shift in the Moore stems changes, and the layers after the second must still be tested.
2. The doubling map on the mod-two Moore spectrum satisfies \(2_M=i\eta p\). The odd-primary argument using \(\pi_1 M=0\) fails. Even the first layer can contain order-four classes.
3. Log-order survives an extension. Generator count and the number of summands of each order depend on the extension. A stable subgroup of order two need not split in an unstable group.

## Exact count with all incoming and outgoing maps

Use \(W(Y)=\operatorname{fib}(Y\to\Omega^2\Sigma^2Y)\), \(T_k=P_{2^k}W(S^1)\) and the layer spectra \(D_k=W^1(k)\), denoted \(A,B,C,D,E,F\) in order. Write \(T_{k,n}=\pi_n T_k\) and \(D_{k,n}=\pi_n D_k\). The circle fiber sequence gives \(X=\pi_{197}W(S^1)_{(2)}\). The finite-stage comparison uses [Nervo, Propositions 1.3.1 and 1.3.6](https://arxiv.org/pdf/2609.31269#page=12) at \(k=6\). The range contains degree 197. We use ordinary Adams convergence for the connective finite-type layer spectra and the project comparison for the unstable tower. All ordinary groups being counted here are finite 2-groups. Neither an infinite alternating sum nor an exchange of two spectral-sequence limits is needed.

Put \(\delta_{k,n}:T_{k-1,n}\to D_{k,n-1}\), \(I_k=\operatorname{im}\delta_{k,198}\), \(K_k=\ker\delta_{k,197}\), \(J_k=D_{k,197}/I_k\), and \(\ell H=\log_2|H|\). Exactness gives
\[
 0\longrightarrow J_k\longrightarrow T_{k,197}\longrightarrow K_k\longrightarrow0 .
\]
With \(u_k=\ell I_k\) and \(v_k=\ell\operatorname{im}\delta_{k,197}\), the analogue of the prime-3 formula is
\[
 \boxed{L=\sum_{k=1}^{5}\ell D_{k,197}
                -\sum_{k=2}^{5}(u_k+v_k).}
\]
Here \(D_{6,196}=D_{6,197}=0\) by the [support calculation](../higher/lower/stage.md). Each attaching map uses the **entire preceding stage**, including higher attachments. The two losses are lengths of images. Substituting dimensions of preliminary pages for them without a bound in the correct direction would invalidate the estimate.

For any such extension define \(\varepsilon_k\) to be the rank of
\[
 K_k[2]\longrightarrow J_k/2J_k,\qquad
 x\longmapsto [2\widetilde x].
\]
This is independent of the lift. For \(gH=\dim H/2H\) and \(tH=\ell(2H)\), reduction modulo two gives
\[
 \begin{aligned}
 gT_{k,197}&=gJ_k+gK_k-\varepsilon_k,\\
 tT_{k,197}&=tJ_k+tK_k+\varepsilon_k.
 \end{aligned}
\]
Indeed the kernel of \(J_k/2J_k\to T_{k,197}/2T_{k,197}\) consists precisely of these doubled lifts. This proof imposes no exponent bound on intermediate stages. On \(X\), the exponent assumption then gives \(G=gX\), \(b=tX=L-G\), and \(a=G-b=2G-L\). In particular even proving \(G\ge2\) would not distinguish \(C_2^2\) from \(C_2\oplus C_4\).

## First two stages

The Moore coefficient sequence gives
\[
 \ell\pi_n A=g\pi_{n-1}S+g\pi_{n-2}S,\qquad
 t\pi_n A=\operatorname{rank}\bigl(\pi_{n-2}S[2]\xrightarrow{\eta}\pi_{n-1}S/2\bigr).
\]
Both generator count and log-order are at least \(3,2,1\) in degrees \(196,197,198\), respectively. The product \(\eta_7\gamma\), with \(\gamma\) detected by \(Q_3+n_1\), contributes a nonperiodic class of exact filtration seven in stable stem 195. Its one possible incoming second differential is zero. An image from \(X\) must have first-layer filtration at least ten by the unstable vanishing below eleven and the one-step comparison. Thus no element pinching to that exact product is obtained this way. The coefficient sequence uses 2-torsion on the pinch side, so nondivisibility of a stable class by itself is insufficient for a pinch lift. See [Moore coefficients](../lower_orderfour/mooreaggregate.md) and [the product check](../exponent/gamma.md).

Write \(Q=\pi_{197}B/\partial\pi_{197}M\), \(M=S/2\). The [first](../lower_height2/aggregate.md) and [second](../lower_height2/second.md) stable product constructions give
\[
 C_2^3\subseteq\pi_{197}B,\qquad C_2^2\subseteq Q,\qquad C_2^3\subseteq T_{2,197}.
\]
A [fourth ordinary product](../crosscheck/af6/ordinary.md) strengthens the first subgroup to \(C_2^4\). Its symbol has mask 4 in filtration six, which belongs to the possible primary incoming image. Thus this addition earns no further quotient rank.

The first three product symbols have binary masks 15 in filtration four and 1 and 2 in filtration five. The filtered incoming map has image contained in \(\langle1\rangle\) at four and in \(\langle1,5\rangle\) at five. The [nonzero scalar](../crosscheck/kahn.md) at four is needed to exclude a hidden filtration jump before using the second containment. No ordinary Adams incoming differential kills the products at these positions. Thus masks 15 and 2 contribute independently to \(Q\), and \(z\) projects independently to \(A\).

The [filtration-four](lift4.md) and [filtration-five](lift5.md) lifting tests give the stronger restriction
\[
 C_2^2\hookrightarrow\operatorname{coker}(X\to T_{2,197}),\qquad v_3+v_4+v_5\ge2 .
\]
The proof varies an actual nullhomotopy, removes a first-differential boundary in the universal Adams tower, and tests the possible primary images. This is a lower bound on the losses. It cannot be used as an upper bound when claiming survivors.

## A range with zero outgoing losses

Let \(I_s'\) be the image of \(F^s\pi_{197}B\) in \(Q\), and \(T_V(h)\) the sum of the ordinary \(E_2\) dimensions in stem 196 of layer \(V\) in filtrations at least \(h\). Pull the remaining tower back over \(\Omega^\infty B\). Under the filtered polynomial comparison in [later.md](../stabletails/later.md),
\[
 L\ge1+\ell I_s'-T_C(s-1)-T_D(s-5)-T_E(s-13).
\]
The three losses vanish for \(s\ge17\). The last possible nonzero filtration is 14 for \(C\), at most 11 for \(D\), and 1 for \(E\). Thus every element of \(I_{17}'\) lifts and
\[
 \boxed{L\ge1+\ell I_{17}',\qquad G\ge1+gI_{17}'.}
\]
The [simultaneous two-step lifting argument](../lower_forced/c/second_high.md) further replaces the last two losses by \(T_D(s-3)\) and \(T_E(s-11)\). Under the additional compatibility of the filtered splittings proved there, the threshold improves from 17 to **16**. The same inequalities then hold with \(I_{16}'\). This moves the sufficient range by one filtration, with no change to the global lower numbers.

For the generator inequality, the subgroup projecting to \(I_{17}'\) lies in the complement of \(z\), and generator number is monotone on subquotients of finite abelian groups. An order-four element of \(I_{17}'\) would also force \(b\ge1\). The missing input is a nonzero **ordinary** survivor in this range modulo \(\partial\pi_{197}M\).

There is a parallel restriction on the first layer. The [stable image calculation](../lower_k1/image.md) gives
\[
 \ell\operatorname{im}(\pi_{196}M_{34}\to\pi_{196}M_{32})=1
\]
for the sphere Adams tower smashed with \(M\). This line already comes from the periodic class. In particular \(F^{34}\pi_{196}M\) supplies no extra ordinary Moore class. This statement does not settle the boundary or lifting questions at filtration 33.

## Last attaching maps

The fifth layer in stems \(195,196,197\) has a single \(C_2\) in filtrations \(2,1,0\), respectively. Its groups in stems 198 and 199 vanish. The [fifth-layer argument](../lower_k1/fifth.md) and [full stage test](../higher/lower/stage.md) give
\[
 L=2+r-u_5-v_5,\qquad
 r=\ell\ker(T_{4,197}\to\pi_{197}L_{K(1)}A),\qquad
 0\le u_5,v_5\le1 .
\]
There is one unit for \(z\) and one for the possible fifth-layer contribution before its incoming map. Both boundaries annihilate positive right products by suspensions in the specified degrees, and they annihilate doubles. Either \(u_5=0\) or \(r\ge2\) would force \(G,L\ge2\). When \(r=1\), a nonzero residual suspension product also suffices. The [aggregate block inequalities](../lower_k1/tower.md) show how to combine bounds on earlier losses without reusing an incoming source.

The exact sequence alone permits \(r=0,u_5=1,v_5=0\), giving \(L=1\). None of the new intermediate numbers excludes all cases with \(L=1\). The open tasks are isolation of a surviving quotient class or a stronger bound on an actual attaching image, then the doubling test for the surviving extension.

## Verification scope

Use the paths in this note relative to the certificate's **prime2** directory. From the archive root run **python3 -B prime2/verify.py**. The check covers the indicated finite matrices, arithmetic and support bounds. The realization of stable classes, convergence, the natural geometric comparisons, ordinary Kahn–Priddy detection and the compatibility of filtrations are mathematical inputs documented in the linked notes. The numerical lower bounds on \(X\) have not been raised on the strength of those comparisons alone.

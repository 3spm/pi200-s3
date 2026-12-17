# A third split summand by selecting a lift

15 December 2026. Under the project's [tower and stable-chart hypotheses](LOWER.md#scope), the 2-primary group \(X=\pi_{200}(S^3)_{(2)}\) contains \(C_2^3\) as a direct summand. In the notation \(X=C_2^a\oplus C_4^b\),
\[
 \boxed{a\ge3,\qquad a+b\ge3,\qquad a+2b\ge3.}
\]
All three inequalities improve by one. The same holds for \(a+3b\ge3\). This gives no positive lower bound for \(b\).

The new input is a second class in degree 61, one filtration above the first. Its last possible differential has a target whose Moore image is already a boundary. The argument below keeps the choice of nullhomotopy in the comparison. This reveals a nonzero doubling operation and allows the obstruction to be removed **before** projecting to the sphere.

## A rank bound for choosing lifts

Let \(q:A_s\to D_s\) be a map of descending towers with mod-two generalized Eilenberg–Mac Lane layers, indexing \(D\) to incorporate the comparison shift. Work in the abelian homotopy degrees of the [shifted fiber construction](collective/scale61proof.md#a-shifted-fiber-of-the-comparison)
\[
                   G_s=\operatorname{fib}(A_s\longrightarrow D_{s-1}).
\]
Its adjacent primary map contains the comparison as a cross term. Write \(H\) for the \(Sq^1\) action on scalar homology, the second page of \(G\). The [doubling test](collective/scale61proof.md#a-doubling-test-for-a-tower-of-generalized-eilenbergmac-lane-layers) shows that if a lift \(x\) lasts to page \(r\) and \(Hx=0\) on the second page, a representative \(y\) of its differential obtained by lifting the boundary satisfies
\[
                         Hy\in B_r ,
\]
where \(B_r\) denotes boundaries of lengths strictly less than \(r\) at the doubled target. This statement uses the actual lift of the boundary, so it does not require \(H\) to be defined on an arbitrary quotient chosen as a proxy for page \(r\).

Here is the simultaneous version. Let \(S\) be a space of projected inputs with a linear section to page \(r\) of \(G\) represented by such lifts. Let \(K\) be a space of changes of lift on that page with zero projection. In the second-page target let \(V\) contain the possible boundary representatives, let \(B\) contain \(B_r\) at the doubled target, and let \(C\) be a subspace of \(r\)-cycles each of whose page-\(r\) images lies in \(d_r K\), including possibly zero. Set \(R=V\cap H^{-1}B\). Then at least
\[
                 \dim S-\big(\dim(R+C)-\dim C\big)
\]
independent projected inputs admit lifts with zero \(r\)-th differential. Indeed the composite of the section with \(d_r\) modulo \(d_r K\) has image represented by \(R\) intersected with the \(r\)-cycles. The quotient kills the contribution of \(C\), giving the indicated rank bound. On a basis of the kernel choose compensating elements in \(K\), then extend linearly. For passage to the next page the projected inputs must also avoid incoming boundaries. This local criterion by itself makes no assertion about later differentials.

## The calculation at the fourth page

Here \(A\) is the triple-looped sphere tower and \(D_s\) has Moore filtration \(s-1\), using the resolution map of [Baer, Theorem 2.5](https://arxiv.org/pdf/2609.23984#page=5). Write \(U(n,s)\) for the sphere second page in absolute degree \(n\). The [degree-61 proof](collective/scale61proof.md) checks the following data, with stable row numbers from [Lin, Wang and Xu](https://zenodo.org/records/14875701).

* The generator \(t\in U(61,8)\) lifts to \(E_4G\) with \(H=0\). The possible fourth target is spanned on the second page by a lift of \(w\in U(60,12)\) and the image of Moore row 367.
* In those coordinates \(H=[1,0]\) into row 379, with no earlier incoming boundary there. The coefficient 1 is forced by comparing \(Sq^1Sq^2\) and \(Sq^2Sq^1\) on a single entry of the primary comparison square. All unspecified contributions to that entry are allowed.
* Consequently \(R=\langle367\rangle\). The stable \(d_4(334)=367\) makes the same line removable. If its image was already a boundary, the zero correction suffices. The obstruction rank after selection is **zero**.

The selected boundary lifts to \(G_{13}\). Projecting to \(A_{13}\) and then lifting once more, the image in \(D_{12}\) stays zero. Thus any proposed sixth target in \(U(60,14)\) must map to a Moore boundary by the third page. Its nonzero image, row 397, lasts to page five. This excludes the sixth differential. The [full argument](collective/scale61proof.md) treats all earlier and later pages, including the high comparison range and the absence of incoming arrows. Convergence gives an actual \(x_0\in F^8\pi_{61}S^3\setminus F^9\).

## From the new input to a split factor

1. [Correct the high component and compute the order](root/scale/order.md). The high correction can precede the order test. It gives \(x\equiv x_0\bmod F^{20}\) with \(q(x\eta)=0\). The degree-62 factorization and [Theriault's power map](comparison/scaleT.md) give \(2x\in X_{55}\nu^2+X_{41}\bar\kappa=0\), where \(X_j=\pi_jS^3_{(2)}\). A genuine degree-62 class removes the possible lower term on the top of \(P_{61}\).
2. [Use both attaching maps](bockstein/scale13.md). The corrected extension gives \(C':P_{68}\to S^3\) killing \(\nu_M,\eta_M\). Composing with the Moore coextension of \(\theta_5\) yields \(A'\) of filtration 10 in degree 131. Extend it across the two Hopf cells and use the same right lift as in the [first construction](LOWER.md#2-reaching-degree-200). The two product matrices give mask 1 in \(U(200,13)\) for every allowed correction. There are no incoming sources. The construction uses actual maps, excluding outgoing differentials.
3. [Choose the compatible extension](collective/extend.md). The existing calculation of the double uses the degree-62 decomposition and the corrected top obstruction. It applies to this input as well. Its value \(d\,vN\theta_5 y\) is zero since [\(vN\) lies in filtration 16](root/extend/threecells.md), [that subgroup is in the image of \(\eta\)](collective/extend19.md) and [\(\eta y=0\)](literature/extend_eta.md).
4. Every double lies in \(X_{199}\eta\). Its filtration-13 symbol belongs to the span of mask 32, independent of mask 1. The previous two order-two generators have exact filtration 12 and filtration at least 24, respectively. Comparing first at 12, then at 13, and using the established indivisibility of the high generator proves independence in \(X/2X\). Dual linear functionals there retract \(X\) onto the three order-two generators.

The [replay](REPLAY.md) checks the finite inputs, both product matrices and the [rank calculation](root/scale/selection.json). The tower maps, their geometric interpretation, convergence and stable records enter as in the linked proofs. In particular the comparison is used as a map of resolutions, which is stronger than knowing its scalar ranks. The replay is an arithmetic certificate, with the topological proof supplied separately.

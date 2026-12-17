# The first hidden multiplication-by-two operation

Use the notation and stable range of the note on secondary equations. At one fixed absolute stem \(n\) put \(E_j=E_2^{j,n+j}\). Let
\[
 A_j:E_j\longrightarrow E_{j+1},\qquad
 T_j:E_j\longrightarrow E_{j+2}
\]
be respectively the matrices of the \(Sq^1\) coefficients of the primary resolution and the \(Sq^1\) coefficients of the two-step correction \(V\). Thus \(T_j\) uses operation degree **one** in \(V\), while \(d_2\) uses operation degree zero and decreases the absolute stem.

## Statement

For \(y\in\ker A_j\) which represents an actual \(x\in F^j\pi_nY\), one has \(2x\in F^{j+2}\). In the next associated-graded group, it has a representative
\[
 T_j y+A_{j+1}z\qquad\text{for some } z\in E_{j+1}. \tag{1}
\]
Here representation by \(y\) means that \(i_jy\) is the image of \(x\) in \(\pi_nY_j\) after the split primary coordinates have been chosen. In particular the representative (1) must be a permanent cycle up to the ordinary boundary indeterminacy. Check the raw kernel \(\ker A_j\) on the primary page before applying this assertion. If using only raw matrices, one must allow the full image of \(A_{j+1}\) and all incoming boundaries at the output. The vector \(z\) need not survive independently. The operation for the actual tower uses the *same* assignment of \(V\) as the secondary equations. Arbitrary solutions of those equations need not have geometric meaning.

## Proof

Write \(M^n=S^n\cup_2 e^{n+1}\). Use \(n\) in the high range of the computation, so in particular \(M^n\) is a double suspension. Extend \(y\) to a map \(e:M^n\to L_j\) by using the bottom mod-2 cohomology generator on the selected minimal \(K(\mathbb F_2,n)\) coordinates. The composite \(k_{j+1} i_j e\) is null. By triangularity the only possible nonzero outputs have degree at least \(n+1\), and in degree \(n+1\) the coefficient is \(A_jy=0\). Choose a nullhomotopy through the minimal factors of absolute stem at least \(n\), giving a lift \(\widetilde e:M^n\to Y_{j+1}\).

The bottom sphere of this lift and the given image of \(x\) in \(Y_{j+1}\) can differ by a class of \(\pi_n L_{j+1}\). Every such class extends to \(M^n\) since \(L_{j+1}\) is a mod-2 GEM. Add the corresponding map into \(Y_{j+1}\) to arrange agreement on the bottom sphere. This uses the group of maps from a suspension, so composition with \(k_{j+2}\) respects addition. On the minimal output coordinates of stem \(n\) the change in \(k_{j+2}\widetilde e\) belongs to \(\operatorname{im} A_{j+1}\). Indeed after the block splitting the only input degree that can contribute is \(n\), since the source Moore space has no lower cohomology and the primary entries all have positive degree.

For a lift agreeing on the bottom sphere, the image of \(2x\) at \(j+2\) is represented by the top-cell obstruction \(k_{j+2}\widetilde e\) projected to those minimal coordinates. This is exactly the Moore-space calculation of ordinary multiplication by two in the secondary-equations note, now starting at \(Y_{j+1}\) with an extension on the Moore space, instead of a map into its fiber. More explicitly, the extension supplies a null of twice the bottom sphere. Comparing the image of that null with twice the null supplied by \(x\) at \(j+2\) gives the fiber class. On any \(K(\mathbb F_2,n+1)\) output the collapse of the bottom sphere induces an isomorphism from the top-sphere cohomology group, so the answer is the class of the displayed obstruction itself. We may therefore use the original lift and compute modulo \(\operatorname{im} A_{j+1}\).

It remains to calculate that obstruction on the original lift. Apply the path-square argument for the scalar \(d_2\) to \(e\) instead of a sphere, using the suspension adjunction for \(M^n\). It identifies the obstruction with the difference of the pair null track on \(e\) and the null track obtained by applying the next primary arrow to the chosen null of \(k_{j+1}i_j e\). After the output projection, only intermediate factors of absolute stem \(n\) matter. Those above \(n\) cannot reach the output and the chosen null has no factors below \(n\). The endpoints and the pair track are in the stable range of the secondary-equations note. On the stem-\(n\) factors the first primary arrow composed with the vector \(y\) is zero already as a stable homotopy class, since \(A_j y=0\). Accordingly we may choose the restricted null by first taking a stable null of this composite and then evaluating it on the Moore generator. Other choices differ by an element in the image of \(A_{j+1}\), by the same argument as for changing the lift.

Write \(B=\sigma(Sq^1)A_j\), \(B'=\sigma(Sq^1)A_{j+1}\) with \(0/1\) lifts in \(D_0\), and \(Y\) for the \(0/1\) lift of the column \(y\). In the matrix track category the comparison just described is the class
\[
 (u(B'B)+V)Y-B'G,\qquad \partial G=BY. \tag{2}
\]
Indeed, precomposing the first null by \(Y\) and postcomposing the second by \(B'\) give the two pastings from \(B'BY\) to zero. The comparison-functor composition constraints at their shared initial maps cancel by associativity. The choice of comparison track on \(Y\) can be incorporated into \(G\). The class in (2) is a degree-one operation evaluated on the bottom Moore generator.

Since \(A_jy=0\), we have \(BY=2\sigma(Sq^1)c\) for a binary carry vector \(c\). Take \(G=u(BY)=\mu_0 Sq^1 c\). Right-linearity gives \(u(B'B)Y=u(B'BY)=0\) because \(2\sigma(Sq^1)^2=0\). In fact the square projects to zero by the Adem relation and every element of \(\ker(D_0\to A)\) is killed by two. From [Nassau, equations (1.5)–(1.7)](https://arxiv.org/pdf/1011.2471), \(a\mu_0=\mu_0a+\kappa(a)\), where \(\kappa(Sq^1)=1\). Thus \(B'G=Sq^1 A_{j+1}c\), already in the allowed image. Any alternative \(G\) differs by a scalar kernel entry and gives a change in that same image. Finally \(VY=Sq^1 T_j y\), and \(Sq^1\) on the bottom Moore generator is the top generator by the Bockstein calculation. This gives (1).

## Safe accounting

If one uses (1) to bound the number of generators, count a rank only after projecting off the ordinary image and allowing the relevant boundary indeterminacy. Loss of domain cycles or additional incoming boundaries can lower the observed rank. Such losses consume dimensions in the corresponding groups and cannot be counted a second time. This statement alone does not justify any specific numerical rank optimization.


## Stronger identity on the entire raw kernel

Let \(E_s(n)\) denote the ordinary minimal \(E_2\)-space at absolute stem \(n\). Restore the stem argument on the matrices, and write \(D_s(n):E_s(n)\to E_{s+2}(n-1)\) for the actual ordinary \(d_2\). There is a version of the tower spectral sequence obtained by using suspended Moore spaces as the source throughout. In high degrees the \(E_1\) group at \((s,n)\) is \([M^n,L_s]\), and the differentials land at \((s+r,n-1)\). For example one may apply the based mapping-space functor with fixed source \(M^k\) to the tower and consider homotopy degree \(n-k\), with \(k\) chosen so that the degrees under consideration are in the abelian range. Only fiber sequences and exact couples are needed, with no extra convergence assertion.

Use the basis changes of the secondary-equations note. Two-term identity summands are still contractible for \(d_1\) after applying maps from Moore spaces, and their tracks with minimal factors do not contribute to \(d_2\) projected to the minimal part. A map from \(M^n\) into a minimal GEM is specified by its bottom and top generator coefficients, a pair \((x,y)\in E_s(n)\oplus E_s(n+1)\). The primary differential sends this pair to \((0,A_s(n)x)\), since \(Sq^1\) from the bottom to the top is the only possible positive operation. Consequently
\[
 E_2^{M}(s,n)=\ker A_s(n)\ \oplus\
 \big(E_s(n+1)/\operatorname{im} A_{s-1}(n+1)\big).
\]
The differential on these groups is
\[
 d_2^{M}(x,[y])=
 \left(D_s(n)x,\ [\,T_s(n)x+D_s(n+1)y\,]\right). \tag{3}
\]
The first component follows by restriction to the bottom sphere. For an input supported only on the top generator the formula follows by precomposing with collapse to the top sphere. Both are natural maps of the exact couples. For the remaining term, use the lift of the bottom generator on \(M^n\) from the proof above. The exact-couple \(d_2^{M}\) is by definition its next obstruction modulo \(d_1^M\). The calculation of (2) identifies its top component with \(T_s(n)x\) modulo \(\operatorname{im} A_{s+1}(n)\). This part of the proof used only the existence of the first lift, which holds for every \(x\in\ker A_s(n)\). No adjustment to match a prescribed permanent sphere class is needed. All terms are additive, since the Moore spaces are suspensions in this range. Ordinary commutation \(DA=AD\) also shows that the diagonal terms in (3) are well-defined.

Taking the top component of \((d_2^M)^2(x,0)=0\) now gives the necessary constraint
\[
 \big(D_{s+2}(n)\,T_s(n)+T_{s+2}(n-1)\,D_s(n)\big)
           \big(\ker A_s(n)\big)
   \ \subseteq\ \operatorname{im} A_{s+3}(n-1). \tag{4}
\]
This relation holds for the same degree-zero and degree-one entries of the single secondary assignment. In particular it is valid without assuming that any of the chosen input vectors is a permanent cycle. With both \(D\) and \(T\) unknown it is a quadratic constraint, and when the relevant blocks of \(D\) are known it is linear in \(T\).


## Combining rank bounds without assuming survival

Consider the finite prefix of the filtration, meaning the quotient \(P=\pi_nY/F^s\pi_nY\). As in the main application assume the tower gives the stated filtration and that the group under consideration is a finite abelian 2-group. Write \(U_j=E_j(n)\) for \(0\le j<s\). Use zero beyond this interval when computing images in the prefix. Let \(Z_j^\infty\subseteq U_j\) consist of the representatives which occur from actual lifts, and let \(B_j^\infty\) consist of representatives of zero. Thus the associated graded is \(Z_j^\infty/B_j^\infty\). Choose any subspaces \(Z_j\supseteq Z_j^\infty\) and \(B_j\subseteq B_j^\infty\). For example use \(\ker d_2\) for \(Z_j\) and any known subspace of the incoming \(d_2\) image for \(B_j\).

Put \(K_j=\ker A_j\) and define
\[
 \begin{split}
 C_j&=A_{j-1}U_{j-1}+B_j,\\
 L_j&=\dim(A_{j-1}Z_{j-1}+B_j)\\
    &\quad+\dim\big((T_{j-2}(K_{j-2}\cap Z_{j-2})+C_j)/C_j\big).
 \end{split}
\]
Then the generator charge satisfies
\[
 g(P)=\dim_{\mathbb F_2}(P/2P)\ \le\ \sum_{j=0}^{s-1}(\dim Z_j-L_j). \tag{5}
\]
In particular a loss established by this formula survives arbitrary additional differentials.

First take the actual \(Z^\infty,B^\infty\). Give the image \(2P\) the filtration induced from \(P\) by intersection. The ordinary leading terms in output filtration \(j\) supply the image of \(A_{j-1}Z_{j-1}^\infty\) modulo \(B_j^\infty\). By (1), hidden leading terms from the raw kernel two steps earlier supply at least the displayed quotient dimension in addition. Indeed, projecting off \(C_j\) annihilates all the ordinary terms and the entire ambiguity in (1). Thus the length of this graded piece of \(2P\) is at least \(L_j-\dim B_j^\infty\). Summing and subtracting from the length of \(P\) proves (5) for the actual subspaces.

Now enlarge an input cycle subspace \(Z_i\) by one dimension. If its image under \(A_i\) increases, its intersection with \(K_i\) does not. Otherwise that intersection increases by only one dimension. Thus the total increase of the two affected \(L\)'s is at most one, and the right side of (5) cannot decrease. Next shrink \(B_j\) by one dimension. If the second summand of \(L_j\) increases, then \(C_j\) has decreased by one dimension. The first summand necessarily decreases by one in that case because \(A_{j-1}Z_{j-1}\subseteq A_{j-1}U_{j-1}\). Consequently \(L_j\) cannot increase. Repeating these two monotonicity steps proves (5) for all the claimed choices.

When the differential or correction matrices are uncertain, the upper bound must hold uniformly over the allowed choices, or one must bound the maximum of the right side over those choices. Merely evaluating a convenient solution of the secondary system does not suffice.


## Length losses from both doublings

Suppose additionally that \(4P=0\) for the finite prefix group. The next argument is conditional on this exponent input. For compact notation take direct sums over the prefix,
\[
 U=\bigoplus U_j,\qquad A=\bigoplus A_j,\qquad T=\bigoplus T_j,
 \qquad Z=\bigoplus Z_j,\qquad B=\bigoplus B_j.
\]
Here \(A,T\) raise filtration by one and two, respectively, with outputs past the cutoff set to zero. For a subspace \(R\) and an ambiguity subspace \(S\) put
\[
 [R:S]=\dim(R+S)-\dim S .
\]
Define \(Q=A^2,\ K=\ker A,\ K'=\ker Q\). Then
\[
 u=[AT(K\cap Z):B+QU],\qquad
 v=[TA(K'\cap Z):B+AU].
\]
A first uniform length bound is
\[
 \ell(P)\le \dim Z-\dim(B+QZ)-u-v. \tag{6}
\]
In particular the two hidden terms can be added to the ordinary \(A^2\) loss.

To see this, take the true cycles and boundaries first. Doubling twice gives \(QZ^\infty\subseteq B^\infty\). If \(y\in K\cap Z^\infty\), its first double is represented two steps later by \(Ty+Az\). Its next ordinary double represents zero, so \(ATy\in B^\infty+QU\). If \(y\in K'\cap Z^\infty\), then \(Ay\) represents the first double and belongs to the raw kernel \(K\). Its hidden double represents zero, so \(TAy\in B^\infty+AU\). Thus the right side for true cycles and boundaries is exactly the actual length. As in (5), enlarging \(Z\) by one dimension costs at most one dimension in the combined losses. Indeed either \(QZ\) grows, or \(K'\cap Z\) grows. In the second case either \(A(K'\cap Z)\) grows, or \(K\cap Z\) grows. When shrinking \(B\), an increase of either quotient rank requires a loss in \(\dim(B+QZ)\), and both quotient ranks cannot increase at once because \(AT(K\cap Z)\subseteq AU\) and \(QU\subseteq AU\). This proves (6).

### When both doublings jump

There is one more computable loss. It is particularly simple when the ordinary links vanish, in which case it measures \(T^2\). In general set
\[
 J=K\cap(AT)^{-1}(QU),\qquad S=AU+TA(K').
\]
Choose any homogeneous right inverse \(R:QU\to U\) for \(Q\) on its image, lowering filtration by two. On \(J\) define
\[
 W=T+A R A T,\qquad w=[TW(J\cap Z):B+S] .
\]
Then \(AW=0\) on \(J\), and a different choice of \(R\) only changes the output of \(TW\) by an element of \(TA(K')\), already in \(S\). One has
\[
 \ell(P)\le
 \dim Z-\dim QZ-[B:QU]-u-v-w . \tag{7}
\]
When \(Q=0\), (7) improves (6) by exactly \(w\), with \(W=T\) on \(J=K\cap\ker(AT)\). In general both (6) and (7) are valid and one takes the stronger bound.

Here is the extra point in the proof. For \(y\in J\cap Z^\infty\) choose actual lifts \(x\) and choose \(b(y)=Ty+Az(y)\) representing \(2x\) two filtrations later. Choose on a homogeneous basis and extend by sums, so the chosen \(b(y)\) depends linearly on \(y\). This is permissible since representatives of the associated-graded classes add. We then have
\[
 A b(y)\in B^\infty\cap QU .
\]
Its class in \((B^\infty\cap QU)/Q Z^\infty\) defines a linear map. For a vector in its kernel choose \(t\in Z^\infty\) with \(Qt=A b(y)\), in the appropriate filtration one above that of \(y\). Then \(b(y)+At\) belongs to \(K\) and represents a double \(2(x+x')\), where \(x'\) represents \(t\). Applying (1) again gives
\[
 T(b(y)+At)\in B^\infty+AU
\]
since \(4(x+x')=0\). The vectors \(b(y)+At\) and \(Wy\) both belong to \(K\) and differ by an element of \(AU\), hence by an element of \(A(K')\). It follows that
\[
 [TW(J\cap Z^\infty):B^\infty+S]
 \ \le\ \dim(B^\infty\cap QU)-\dim QZ^\infty .
\]
Together with the proof of (6) and the decomposition of \(\dim B^\infty\) into its part in \(QU\) and its quotient rank, this proves (7) on the true subspaces.

The same monotonicity holds for (7). In the previous cycle-space argument, when \(K\cap Z\) grows, either \(AT(K\cap Z)\) modulo \(QU\) grows or \(J\cap Z\) grows, so at most one additional dimension can be lost. On shrinking \(B\) use the flag
\[
 QU\subseteq AU\subseteq S\subseteq U.
\]
The outputs counted by \(u,v,w\) lie respectively in \(AU,S,U\) and are taken modulo the preceding member of the flag plus \(B\). A one-dimensional decrease in \(B\) can raise at most one of the three quotient ranks, and that requires a one-dimensional decrease in \([B:QU]\). Indeed, on removing one vector from \(B\), take the first member of the flag containing it modulo the remaining \(B\). Earlier quotient ranks do not detect it and later quotient ranks have already factored it out. This finishes the proof of (7).

All displayed length and generator charges are upper bounds on the prefix alone. The formulas require no hypothesis that the surviving prefix attains any prior bound.


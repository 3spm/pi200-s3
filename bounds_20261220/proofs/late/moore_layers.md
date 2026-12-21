# Simultaneous tests for split generators in the Goodwillie tower

Let \(X=\pi_{197}W(S^1)_{(2)}=\pi_{200}(S^3)_{(2)}\), \(W(Z)=\operatorname{fib}(Z\to\Omega^2\Sigma^2 Z)\). Use the supplied tower \(T_i=P_{2^i}W(S^1)\) with layers \(V_i=A,B,C,D,E,R\), in this order. The assumptions are the project’s actual-tower comparison and convergence, degree-support calculations, and filtered polynomial comparisons in **work/stabletails/later.md**, **work/lower_forced/c/second_high.md** and **work/lower_forced/c/aggregate.md**. Without the simultaneous comparison in the second reference replace the threshold 16 below by 17. The known split class at the first stage and the assertion that \(2X\subset\eta X_{199}\) are as in **work/lower_k1/tower.md** and **lower_20261215/LIFTS.md**. Here \(\eta\) denotes right composition by a suspended Hopf map.

The numerical result is a test. It grants no new credit merely for a nonzero Adams second page. The two highest rows of \(C\) and \(D\) and the single row of \(E\) offer \(7+6+1=14\) primary dimensions. Every ordinary survivor of those rows has an order-two lift through all later stages. Its contribution to generator rank is lost only to the incoming attachment. A further test below measures independence modulo doubles.

## Exact ranks

Set \(K_i=\ker(X\to\pi_{197}T_i)\), \(K_0=X\), \(K_5=0\). The latter follows from the sixth-layer vanishing in stems 196 and 197. With \(p_i:X\to\pi_{197}T_i\) put
\[
 H_i=p_i K_{i-1},\quad A_i=p_i(X[2]\cap K_{i-1}),\quad
 D_i=p_i(2X\cap K_{i-1}).
\]
All three sit in the image of \(j_i:\pi_{197}V_i\to\pi_{197}T_i\). The exponent-four assumption gives \(D_i\subset A_i\). Write \(\ell\) for log-order at two and \(d\) for dimension of an elementary abelian group. Filtering \(X,X[2]\) and \(2X\) by their intersections with the same \(K_i\) gives
\[
 L=\sum_i\ell H_i,\quad G=\sum_i d A_i,\quad b=\sum_i d D_i,\quad
 a=\sum_i d(A_i/D_i).
\]
This uses the actual images, allowing classes from any lower stage to become doubles in higher layers.

## High Moore classes lift through all remaining stages

Let \(P_j=S^j\cup_2 e^{j+1}\). For \(i=2,3,4,5\) take \(s_i=16,8,3,0\), respectively. Define
\[
 J_i=j_i(F^{s_i}\pi_{197}V_i),\quad
 U_i=j_i\big(\operatorname{res}_{S^{197}}F^{s_i}[P_{197},V_i]\big).
\]
Here \(F^s\) is the ordinary stable Adams filtration. Then
\[
 J_i\subset H_i,\qquad U_i\subset A_i,\qquad 2J_i\subset D_i.
\]
In particular all \(J_i\) have exponent at most four, even if the full stable layer has no such exponent bound.

For the proof, start with the same pulled-back filtered spaces and maps as for the sphere-source lifting theorem. At loss \(l\), the obstruction to lifting a Moore map of source filtration \(s\) is the image of a class under
\[
 [P_{197},\Sigma V_{s-l}]\longrightarrow [P_{197},\Sigma V_{s-l-1}]
\]
for the next layer \(V\), with the subscript denoting a universal stable Adams stage. This follows by applying the pointed mapping functor with source \(P_{197}\) to the filtered fiber diagrams. No compatibility between separate choices of bottom and top nullhomotopies is required. The same geometric factorizations work before choosing the source.

For \(h=s-l>0\) this image is zero if both ordinary second pages at \((196,f),(197,f)\) vanish for all \(f\ge h\). Indeed the universal tower smashed with \(\Sigma DP_{197}\) is the universal tower on \(\Sigma DP_{197}\wedge V\), where \(D\) here denotes Spanier–Whitehead duality. The cohomology of this last spectrum is an extension of shifts of the cohomology of \(V\) by \(-196,-197\). The Ext exact sequence bounds its stem-zero second page by the sum of the two displayed rows. Truncating the tower at index \(h-1\) can add classes only in that first row. The positive filtration image under consideration is therefore zero by convergence.

The following are the numerical inequalities used in that argument. The support ceilings are the maxima across both stems. They use **work/stabletails/later.md**, **work/package/data/layers.json**, **work/package/ledger.py** and the relative bar exclusions in **work/highvanish/main-audit.md**. The lower fourth-layer ceiling uses the new [relative-bar calculation](dtest/rows.md).

| Source | \(s\) | Next layer | Loss | \(s-l\) | Support ceiling |
|---|---:|---|---:|---:|---:|
| \(B\) | 16 | \(C\) | 1 | 15 | 14 |
| \(B\) | 16 | \(D\) | 3 | 13 | 6 |
| \(B\) | 16 | \(E\) | 11 | 5 | 1 |
| \(C\) | 8 | \(D\) | 1 | 7 | 6 |
| \(C\) | 8 | \(E\) | 5 | 3 | 1 |
| \(D\) | 3 | \(E\) | 1 | 2 | 1 |

In the alternative \(B\)-test at 17 the losses \(1,5,13\) give \(16,12,4\). The \(D\)-to-\(E\) calculation uses the same two-grade diagonal as the \(C\)-to-\(D\) calculation, now with positive grades 16 and 32. The last layer \(R\) has both ordinary groups zero. Alternatively stop at \(T_5\), where the bottom group agrees with \(X\). Restricting the resulting Moore lift to its bottom gives an element killed by two since the attaching map is 2. Using a sphere as source instead gives the assertion for \(J_i\).

## Automatic extensions for the last two rows

Suppose \(V\) has ordinary stable Adams second page zero in stem 197 above \(t+1\), and \(h_0:E_2(197,t)\to E_2(197,t+1)\) is zero. Then
\[
 \operatorname{res} F^t[P_{197},V]=F^t\pi_{197}V .
\]
In fact \(\pi_{197}V_t\) is killed by two. To check this, truncate the Adams tower at \(V_t\). Its first second-page row is the kernel of the first differential, with no preceding quotient. The next row and all subsequent rows agree with their ordinary second-page values. Multiplication by 2 raises filtration at least one and induces \(h_0\) into the next row. Even the extra first-row classes map to zero there, since the product of an ordinary first boundary with \(h_0\) is again an ordinary first boundary from row \(t\). Equivalently the first-row product factors through the ordinary quotient. There is no higher row where a hidden double could land. Thus every bottom class extends across \(P_{197}\) already in the truncated stage.

The inherited stem-197 dimension vectors and ranks of \(h_0\), starting in filtration zero, are

| Layer | Dimensions | Outgoing \(h_0\) ranks |
|---|---|---|
| \(C\) | \(0,0,2,5,9,5,10,7,13,15,14,6,5,5,2\) | \(0,0,0,2,1,0,0,1,1,2,0,1,0,0,0\) |
| \(D\) | \(0,1,4,0,3,4,2\) | \(0,1,0,0,0,0,0\) |
| \(E\) | \(1\) | \(0\) |

It follows that \(j_3(F^{13}\pi_{197}C)\subset U_3\), \(J_5=U_5\), and \(j_4(F^5\pi_{197}D)\subset U_4\). For the full \(D\)-tail, \(F^3=F^4\) by the empty third row. The same argument forces \(2\pi_{197}D_4\) into filtration 6, of length at most two. Taking the image of the two-torsion under any homomorphism has index at most the size of that doubling image. Therefore
\[
 dU_4\ \ge\ \max\{\ell j_4(F^5\pi_{197}D),\ \ell J_4-2\}.
\]


The extension cost can also use the number of actual images. For any threshold \(t\) to which the Moore lift applies let \(Z=\pi_{197}V_t\), \(J\) its image in the appropriate stage, and \(N=\sum_{s\ge t}\dim E_2(V;197,s)\). Then
\[
 d\,\operatorname{im}(Z[2]\longrightarrow J)
 \ \ge\ 2\ell J-N-\ell(2J).
\]
Indeed \(Z^+=\operatorname{im}(\pi_{197}V_{t+1}\to Z)\) contains \(2Z\) and has length at most \(N-\dim E_2(V;197,t)\). Its image in \(J\) has codimension in length at most \(\dim E_2(V;197,t)\), by the untruncated Adams sequence. Hence \(\ker(Z^+\to J)\) has length at most \(N-\ell J\). In particular \(\ell(2Z)\le N-\ell J+\ell(2J)\), proving the estimate by the index of \(Z[2]\) in \(Z\). This avoids charging the same missing dimension once as loss of an ordinary image and again as a hidden double in the truncated stage.


A general estimate covers any of the indicated \(t\) above the new threshold. Write \(J(t)=j_3(F^t\pi_{197}C)\), \(N_j=\dim E_2(C;197,j)\) and \(h_t=\operatorname{rank}(h_0:C_{197,t}\to C_{197,t+1})\) on the second page. The image of multiplication by two in the Adams stage \(C_t\) has length at most \(h_t+\sum_{j\ge t+2}N_j\). Indeed the first possible symbol factors through the indicated ordinary product and the rest lies in higher rows. Thus
\[
 d U_3\ge\max_{t\ge s_3}\big(\ell J(t)-h_t-\sum_{j\ge t+2}N_j\big).
\]
The costs for \(t=9,10,11,12,13\) are \(20,12,8,2,0\), respectively. The corresponding primary tails have capacities \(47,32,18,12,7\). A survivor in the uppermost tail needs no extension correction. Counting the capacities alone would overstate the conclusion.
At \(t=8\) the corresponding cost and capacity are \(33,60\).

## A test modulo all doubles with stable coefficient targets

Use \(Z_2=P_{196}\), \(Z_\eta=S^{195}\cup_\eta e^{197}\), with top pinches \(p_\lambda: Z_\lambda\to S^{197}\). For each of the four layers define the map on high Moore classes by
\[
 u\ \longmapsto\
 \left[
 (\operatorname{res}u)\,p_\lambda
 \right]_{\lambda=2,\eta}
 \ \in\ \bigoplus_{\lambda=2,\eta}
 \frac{[Z_\lambda,V_i]}
 {\operatorname{im}\big([Z_\lambda,\Omega T_{i-1}]\xrightarrow{\partial}[Z_\lambda,V_i]\big)} .
\]
The denominator uses the entire ordinary connecting map, including all possible earlier-stage sources. Let \(r_i\) be the dimension of its joint image. The pinch exact sequence says that the kernel of the 2-coordinate on \(U_i\) is \(U_i\cap2\pi_{197}T_i\). The other kernel is \(U_i\cap(\pi_{196}T_i)\eta\). Indeed the sphere maps in \(T_i\) land in the fiber image, and the displayed denominator gives exactly the ambiguity for mapping the two-cell source into that fiber by the homotopy exact sequence. All mapping groups used here are abelian since the sources are double suspensions. The full-group doubles lie in both kernels by the power-map factorization. Consequently
\[
 r_i=d\big(U_i/(U_i\cap2\pi_{197}T_i\cap(\pi_{196}T_i)\eta)\big)
 \le d(A_i/D_i).
\]
The right side is bounded below by this rank because the image of \(U_i\) in \(A_i/D_i\) has kernel \(U_i\cap D_i\), which is contained in the joint kernel. Using the two coordinates jointly avoids adding correlated ranks.

Set
\[
 a_*=\max\{3,1+\textstyle\sum_{i=2}^5 r_i\},\qquad
 b_*=\textstyle\sum_{i=2}^5 \ell(2J_i).
\]
The 1 is the known first-layer periodic split line. The two other established split classes may overlap the tests, so their contribution enters via the maximum. The resulting simultaneous inequalities are
\[
 \begin{aligned}
 a&\ge a_*,& b&\ge b_*,\\
 G&\ge G_*=\max\{a_*+b_*,1+\textstyle\sum_{i=2}^5d(U_i+2J_i)\},\\
 L&\ge \max\{G_*+b_*,1+\textstyle\sum_{i=2}^5\ell J_i\}.
 \end{aligned}
\]

Thus seven independent directions after the incoming and pinch tests would suffice for \(a\ge8\). In the 938-pair working ledger that would remove 120 pairs, whereas \(G\ge8\) alone would remove 15. These are conditional effects. The remaining bottleneck is a rank calculation of ordinary stable survivors modulo the full incoming images. The existing support and \(h_0\) data by themselves leave the zero-rank case open.

## The residual attaching rank

Write \(\mathcal K=\operatorname{fib}(T_5\to T_3)\) and \(w=d(\operatorname{im}(\pi_{198}T_3\to\pi_{197}\mathcal K)[2])\). The [fourth-layer calculation](dtest/rows.md) proves a lower bound \(k\) on \(d(\pi_{197}\mathcal K[2])\). Exactness sends at least \(k-w\) independent order-two directions into \(X\) over the zero element of \(\pi_{197}T_3\). Thus
\[
 G\ge 1+d(U_2+2J_2)+d(U_3+2J_3)
 +\max\{ k-w,\ d(U_4+2J_4)+d(U_5+2J_5)\}.
\]
The maximum prevents counting the same late images twice. Equivalently any proposed upper bound on \(G\) now imposes a lower bound on the incoming rank \(w\).

## One further filtration in the length test

The fourth-layer computation allows a simultaneous estimate even one row earlier on \(C\). Put
\[
 \epsilon=\operatorname{rank}(d_2:D(197,4)\to D(196,6)),\qquad
 J_C(7)=j_3(F^7\pi_{197}C).
\]
Here \(0\le\epsilon\le1\). The proof of the bound \(5-q\) in [the fourth-layer note](dtest/rows.md) uses \(q\) only to bound outgoing losses from filtration four and five. The only possible loss is exactly \(\epsilon\), hence
\[
 d(\pi_{197}\mathcal K[2])\ge 5-\epsilon .
\]
We claim that the image in \(J_C(7)\) of classes lifting through the two remaining stages has index at most \(2^{1-\epsilon}\). The two charges cannot both cost one.

To verify this under the stated filtered polynomial hypotheses, start the filtered lifting calculation at \(C\), through index 7. The first maps go from \(C_i\) to \(\Sigma D_{(i-1)_+}\). In forming the actual fibers use \(D_{(i-2)_+}\) as usual for \(i\le6\), but at \(i=7\) use \(D_4\) instead of \(D_5\). This is an arrow of towers since the target is then constant on the last transition. The first obstruction on the seventh source belongs to
\[
 \operatorname{im}(\pi_{196}D_6\to\pi_{196}D_4).
\]
This group has length at most \(1-\epsilon\). The only possible row at filtration six or higher is the one-dimensional row six. The second differential out of row four remains available after truncating at row four. More explicitly the map of the truncated sequence to the full sequence is surjective on that source and an isomorphism on the target on the second page. Naturality supplies the same boundary in the truncated sequence.

The last comparison still has loss five. In the terminal diagonal construction of **work/lower/criterion.md** §4 the positive grades, divided by eight, occur in order \(4,3,2,1\). For diagonal \(j\) their indices are \(j+2,j+3,j+4,j+5\) with \(j=0,1,2\). Thus the only transition that uses index 7 on a quotient is the grade-one transition \(7\to6\). On this grade the pulled-back fiber has exactly the \(C\) term since the \(D\) term starts at grade two. Its transition is therefore still homology-null. For the overlap with the higher grades in the pushout proof, moving the last piece down first is possible because the previous piece uses index 6. This step needs nullity only on the new quotient. The assembled previous part is killed by the second step of the factorization exactly as before. Hence the terminal obstruction uses the image of \(\pi_{196}E_2\to\pi_{196}E_1\), with subscripts here denoting tower stages. It vanishes because the last possible ordinary filtration is one.

Let \(w=d(\operatorname{im}(\pi_{198}T_3\to\pi_{197}\mathcal K)[2])\) as above. Passing from the fiber to the full group leaves at least \(5-\epsilon-w\) independent order-two directions in \(\ker(X\to\pi_{197}T_3)\). The projected \(C\) subgroup supplies at least \(\ell J_C(7)-(1-\epsilon)\) units of length outside this kernel. The earlier \(B\) and periodic directions are separate by filtration of the tower. In particular
\[
 \boxed{L\ \ge\ 1+\ell J_2+\ell J_C(7)+4-w .}
\]
This is a criterion on ordinary images. It uses a tail of 67 primary dimensions in \(C\) and counts no dimension for which survival or attachment has not been established.

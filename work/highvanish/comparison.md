# A bound on the upper unstable Adams filtrations of \(\pi_{200}(S^3)\)

Put \(U_r(n,f)=E_r(S^3)\) in relative stem \(n\) and Adams filtration \(f\), and \(V_r(n,f)=E_r(S/2)\) in stable stem \(n-1\) and filtration \(f-1\). Thus \(n=197\) gives the group of interest. Write \(F^s\) for the unstable Adams filtration on that group. The following are upper bounds on both \(\ell F^s\) and \(g F^s\). They use no filtered Goodwillie comparison.

| First filtration \(s\) | Upper bound | Inputs |
|---|---:|---|
| 47 | 1 | Mahowald, Baer and Chang |
| 46 | 1 | Also the sharper algebraic estimate below |
| 44 | 1 | Algebraic verification in ridge/proof.md and frozen stable sphere data interpreted as in first.md and eta_bound.md |
| 43 | 3 | Same, with the hidden-double calculation in high43.md |

A prefix estimate must include every filtration strictly below the indicated cut. For example, if the verified prefix through 45 costs \(L_{45},G_{45}\), the full costs are at most \(L_{45}+1,G_{45}+1\).

## The Moore map

[Baer, Theorem 2.5 and (2.5)](https://arxiv.org/pdf/2609.23984) give a morphism of spectral sequences \(U_r(n,f)\to V_r(n,f)\). On \(E_2\) the map factors through the double-suspension quotient
\[
W_1=\Lambda(3)/\Lambda(1)
\]
and then through the sequence \(W_1\hookrightarrow W_2\hookrightarrow\cdots\), with
\[
W_j^{f,t}=(\Lambda(2j+1)/\Lambda(2j-1))^{f,t+2j-2}.
\]
Here \(\Lambda(k)\) has admissible initial index strictly less than \(k\), and \(t=n+f\). The omitted subcomplex \(\Lambda(1)\) has stem zero only and makes no difference in the stems used here. The colimit is the Moore lambda complex \(T=e_1\Lambda\oplus e_2\Lambda\), assigning \(e_i\) bidegree \((1,i+1)\). Its cohomology in \((f,t)\) is \(V_2(t-f,f)\). The correction on transferring the top generator is exactly the one in [Mahowald, Chapter 5, Definition 5.2.2](https://sanathdevalapurkar.github.io/files/mahowald-unell-bott.pdf#page=66), namely the extra \(e_1\lambda_5\lambda_{I'}\) when the initial monomial is \(\lambda_2\lambda_4\lambda_{I'}\).

[Mahowald, The image of J in the EHP sequence, Proposition 4.4](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Mahowald-ImJ.pdf#page=15) and [the algebraic Theorem 5.1.1](https://sanathdevalapurkar.github.io/files/mahowald-unell-bott.pdf#page=66) give the isomorphism range \(6f>t+20-4j\) for \(W_j\to W_{j+1}\). In particular the full \(E_2\) comparison is an isomorphism at \(f\ge43\) in stems 197 and 198.

To see the effect on later pages, suppose the map is injective at \(n=197\) for \(f\ge u_r\) and surjective at \(n=198\) for \(f\ge v_r\). Injectivity on the next page follows by lifting any incoming \(d_r\) preimage and subtracting the corresponding boundary. Surjectivity follows by lifting the source and testing its differential by injectivity at its target. Therefore
\[
 u_{r+1}=\max(u_r,v_r+r),\qquad
 v_{r+1}=\max(v_r,u_r-r)
\]
are valid thresholds. Starting at \((43,43)\) gives \((45,43),(46,43),(47,43)\). Starting at \((43,42)\) gives \((44,42),(45,42),(46,42)\). Starting at \((42,41)\) gives \((43,41),(44,41),(45,41)\).

The Moore fifth page in stem 196 has at most one dimension altogether in filtrations at least 45. Indeed \(196/5+5=44.2\), so [Chang, Theorems 1 and 4](https://arxiv.org/pdf/2009.02834) identify this part of \(E_5\) with \(E_\infty\) and give detection of the high subgroup by \(K(1)\)-localization. Its local target has order two by the cofiber sequence and \(\pi_{196}L_{K(1)}S=0,\ \pi_{195}L_{K(1)}S=\mathbb Z/8\), as in first.md. The comparison thus proves the first two entries of the table, given the following refinement for the second entry.

## Sharper \(E_2\) range by the algebraic double suspension

Write \(Q=T/W_1\) and \(P_j=W_{j+1}/W_j\). In bidegree \((f,t)\), the dimension of \(H Q\) equals the sum of the cokernel at \((f,t)\) and kernel at \((f+1,t)\) of the \(W_1\to T\) cohomology map. The filtration of \(Q\) by the \(W_j/W_1\) has quotients \(P_j\), finite in every fixed internal degree. We will prove \(H^{42,240}Q=0\), which gives precisely surjectivity at \((198,42)\) and injectivity at \((197,43)\).

Use the two explicit filtered injections of [Mahowald, §§5.3–5.4, Lemma 5.3.1 and Proposition 5.4.3](https://sanathdevalapurkar.github.io/files/mahowald-unell-bott.pdf#page=66)
\[
 P_j\ \longleftarrow\ C_j\ \longrightarrow\ X_j.
\]
Here \(P_j\) is his \(\Lambda(F_j)\), and \(X_j\) denotes the stable \(A_1\) lambda complex in the grading whose bottom generator has \((f,t)=(2,4j+2)\). The eight generators have the differential in his Proposition 5.4.2. Only freeness of the cohomology module on one generator over \(\mathcal A(1)\) is needed.

For clarity, the four successive pairs of cells are listed below. The shift \((1,4j+d)\) is added to the bidegrees of every entry in that row. In the first column \(x_i\) represents the cell of degree \((1,i+1)\).

| Initial pair in \(P_j\) | \(d\) | graded \(C_j\) | graded \(P_j\) | graded \(X_j\) |
|---|---:|---|---|---|
| \(x_1(\lambda_{4j-1},\lambda_{4j})\) | 0 | \(W_{2j}\) | \(W_{2j}\) | \(T\) |
| \(x_1(\lambda_{4j+1},\lambda_{4j+2})\) | 2 | \(W_{2j}\) | \(W_{2j+1}\) | \(T\) |
| \(x_2(\lambda_{4j+1},\lambda_{4j+2})\) | 3 | \(W_{2j}\) | \(W_{2j+1}\) | \(T\) |
| \(x_2(\lambda_{4j+3},\lambda_{4j+4})\) | 5 | \(W_{2j}\) | \(W_{2j+2}\) | \(T\) |

The shifts follow by subtracting the bidegree \((1,2)\) of the bottom cell of each \(W\) from the bidegree of the first cell of that pair. On these subquotients the maps are the standard \(W\) inclusions or their composites, by the displayed formulas for \(g,\bar g\) in those sections. Consequently the graded cokernels have further filtrations by shifts of \(P_k\) for \(k\ge2j\).

At \((s,t)\) the two long exact sequences bound \(\dim H P_j\) by the sum of the dimensions of
\[
 H^{s,t} X_j,\qquad H^{s-1,t}(X_j/C_j),\qquad H^{s,t}(P_j/C_j).
\]
Thus to certify vanishing it suffices to check the stable term and the finitely many potentially contributing \(P_k\) terms at
\[
 (s-1-e,t-4j-d),\qquad k\ge2j,\quad d\in\{0,2,3,5\},\quad e\in\{0,1\}.
\]
This is a deliberate overestimate. It avoids any need for exactness of the functor of taking homology on a filtered object.

[Pham, Proposition 8](https://msp.org/agt/2023/23-1/agt-v23-n1-p07-p.pdf#page=11) gives vanishing for the stable term when
\[
 b-6a<
 \begin{cases}-4&a\le6,\\0&a>6,\end{cases}
 \qquad a=s-2,\quad b=t-4j-2.
\]
The check at \((42,240)\) can be done directly. At each node write \(z=t-6s\). The initial value is \(-12\), and a step to a child raises it by at most \(12-4j\). The successive worst upper bounds are \(-12,-4,0,-4,\ldots\), with \(j\) at least \(1,2,4,8,\ldots\). In the first three depths the stable vanishing tests are respectively \(z<-6,-2,6\). All later depths satisfy the weaker uniform test \(z<4j-14\). This proves vanishing. The same proof at \(t=239\) also works. The function qvan in high.py checks the finite recursion without using monotonicity.

### One further step

A finite comparison in ridge/proof.md proves the three vanishings
\[
            H^{41,239}Q=H^{42,239}Q=H^{42,240}Q=0 .
\]
Its verification requires no sphere chart and supplies an independent argument for the preceding two vanishings at filtration 42. Together with Mahowald’s range, this gives \(u_2=42,v_2=41\). In particular, the shift by one between unstable and Moore filtration is still in force. This improves the comparison range by one step but by itself gives no numerical gain when one uses only Chang’s fifth-page cutoff.

## A comparison with a truncated Moore tower

Let \(M_i=S_i\wedge M\) with the minimal sphere tower used in first.md. Recall that \(I_{m,h}\) is the length of the image of \(\pi_{196} M_h\to\pi_{196}M_m\). A useful feature of the argument below is that the Moore comparison can be used on the ordinary \(E_2\) and later pages. No identification of an unstable resolution with a truncated stable tower is required.

Write \(B^m_r(f)\subseteq V_2(197,f)\) for the raw Moore boundaries strictly before page \(r\) in the tower starting at \(m\), expressed in the original Moore coordinates. We use this only at \(f-1>m\), so the two \(E_2\) groups agree. Raw outgoing cycle tests are independent of truncation. Incoming boundaries in the truncated tower are the original tests with allowed sources restricted to Moore filtration at least \(m\), modulo the earlier allowed boundaries. These statements follow by lifting representatives in the exact couple. At the first row of a nonminimal truncation there may also be original \(d_1\) boundaries. Those lift through every stage by the cofiber connecting map and give no outgoing tests. The ordinary and truncated Adams spectral sequences are identified by the usual Adams comparison from \(E_2\) onward wherever their cycle and boundary tests agree.

Suppose \(s\ge m+2\), and the \(E_2\) comparison is injective on \(U_2(197,f)\) for \(f\ge s\). Suppose also that all of \(B^m_\infty(f)\) for \(f\ge s\) lifts to raw unstable boundaries. Then
\[
 \ell F^s\le I_{m,s-1}.
\]
Indeed raw unstable permanent cycles map into raw Moore permanent cycles. At each \(f\) the kernel of mapping the unstable permanent cycles into the truncated \(E_\infty\) is contained in the unstable boundaries by the stated lifting condition and injectivity. The resulting dimension inequality, summed over \(f\ge s\), proves the claim. If an exceptional source term prevents lifting, it suffices to add the total codimension of the lifted boundary subspaces inside the truncated ones, summed over all these target filtrations.

For \(m\ge40\), \(s\ge\max(42,m+2)\), the bounds \(u_2=42,v_2=41\) suffice. For an allowed Moore \(d_r\) source whose shifted filtration is \(a\ge m+1\), lift it on \(E_2\) by surjectivity in stem 198. All earlier outgoing tests have target filtration \(a+q\ge m+3\) at \(2\le q<r\). The Moore values of those tests are earlier truncated boundaries. By induction on \(r\), these lift to earlier unstable boundaries, so injectivity shows the lifted source survives those tests. If its unstable class has already become a boundary, its raw values still vanish modulo earlier unstable boundaries. Naturality gives the required incoming boundary modulo earlier ordinary boundaries. At a fixed target \(f=a+r\), every earlier \(d_q\) source has shifted filtration \(f-q>a\ge m+1\). Thus those ordinary boundaries coincide with the earlier truncated boundaries at that target. This also applies to the intermediate tests. The induction proves lifting at every target \(f\ge m+3\). Below that there are no allowed incoming \(d_r\) for \(r\ge2\).

For \(m=40\) this gives
\[
 \ell F^{43}\le I_{40,42}\le 3,\qquad
 \ell F^{44}\le I_{40,43}\le 1.
\]
The first estimate follows from the hidden-double calculation in high43.md. At this cut one can also use the argument in paired.md. The second estimate uses the following calculation.

Even without ridge/proof.md the same argument using \(m=41\), \(s\ge43\) and \(u_2=43,v_2=42\) gives \(\ell F^{44}\le I_{41,43}\le3\) by high43.md.

## A three-step Moore image

To prove \(I_{40,43}\le1\), factor \(M_{43}\to M_{40}\) through \(M_{41}\). Pinch the intermediate image to \((F^{43}\pi_{195}S_{41})[2]\). In stem 195 on the tower starting at 41 the entries in filtrations 43 and 44 vanish. The high argument in eta_bound.md then bounds that pinch image by one dimension.

Every element of the intermediate pinch kernel comes by bottom inclusion from some \(z\in\pi_{196}S_{41}\). Let \(R=S_{41}/S_{43}\). Since the element came from \(M_{43}\), the restriction of \(z\) to \(R\) belongs to \(2\pi_{196}R\). This is a two-stage quotient, so its doubles are exactly the image of \(h_0\) from filtration 41 to 42. The image is spanned by the single vector \(h_0(16783)=17046\) in the sphere chart. This vector supports \(d_2\) to 17270. Consequently it cannot be the leading vector of any actual class on \(S_{41}\), and the restriction of \(z\) is zero. Hence \(z\) comes from \(F^{43}\pi_{196}S_{41}\). Its projection to \(S_{40}\) belongs to \(F^{43}\pi_{196}S_{40}=F^{45}\pi_{196}S_{40}\), whose image modulo two is zero by first.md. This kills the entire pinch kernel on passage to \(M_{40}\).

The requisite row vanishings from first.py are

| Sphere stem | Starting filtration | Row | Dimension | Incoming | Outgoing |
|---|---:|---:|---:|---:|---:|
| 195 | 41 | 43 | 3 | 1 | 2 |
| 195 | 41 | 44 | 7 | 3 | 4 |
| 196 | 40 | 43 | 6 | 2 | 4 |
| 196 | 40 | 44 | 6 | 5 | 1 |

This proves \(I_{40,43}\le1\) and hence \(\ell F^{44}\le1\). The sphere data assertions for both cuts can be replayed with python3 high.py alongside high43.py, first.py and eta_bound.py. The additional algebraic comparison is checked separately by python3 ridge/verify.py.

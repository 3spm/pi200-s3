# Computing the first-layer charge by cancellation

Let \(M=S/2\) at the prime two. Use a minimal mod-2 Adams tower \(S_f\) of the 2-completed sphere, indexed absolutely, with \(S_0=S^\wedge_2\), and put \(M_f=S_f\wedge M\). All homotopy groups below have finite 2-primary order in the dimensions under consideration. Write \(\ell A=\log_2|A|\) and \(gA=\dim_{\mathbb F_2} A/2A=\dim_{\mathbb F_2} A[2]\).

## 1. An exact identity

For \(m\le h\) let \(Q=S_m/S_h\) denote the homotopy cofiber. Then
\[
\boxed{\ell\,\operatorname{im}(\pi_{196}M_h\to\pi_{196}M_m)
=g\pi_{196}S_m+g\pi_{195}S_h-g\pi_{196}Q.}
\]

Here is a proof independent of choices of Adams differentials. Write \(A=\pi_{196}S_m,\ B=\pi_{195}S_h,\ V=\pi_{196}Q\), and \(R=\operatorname{im}(A\to V)\). In the diagram of Moore exact sequences, the bottom subgroup of \(\pi_{196}M_h\) is \(\pi_{196}S_h/2\). Its image in \(A/2A\) has dimension \(gA-gR\), by right exactness of reduction modulo two applied to \(\pi_{196}S_h\to A\to R\to0\). The quotient of \(\pi_{196}M_h\) by its bottom subgroup is \(B[2]\). The kernel of \(\pi_{196}M_h\to\pi_{196}M_m\) is the image of \(\pi_{197}(Q\wedge M)\). Pinching this kernel to \(B[2]\) gives exactly \(\partial(V[2])\), by naturality of the cofiber sequence and surjectivity of the pinch onto \(V[2]\). Its dimension is \(gV-gR\), since the kernel of \(\partial:V\to B\) is \(R\). Adding the bottom image and the remaining quotient gives
\[
(gA-gR)+(gB-gV+gR)=gA+gB-gV.
\]
In particular this argument does not require separate choices of bottom lifts preserving Adams filtration.

For a gap \(h-m=1\), \(gV=\dim E_2^{m,196+m}(S)\). For gap two, use the sum of the two dimensions at \(m,m+1\) and subtract the rank of \(h_0\) between them. Indeed the minimal tower has \(d_1=0\) on these layers, and no higher differential fits within two layers. Multiplication by two has filtration at least one and induces \(h_0\). Here its image is measured exactly since a possible strictly higher term has nowhere to go. This also explains the choice of the tower \(S_j\wedge M\) in the comparison. The sphere tower is minimal. Its smash product with the Moore spectrum need not be minimal.

## 2. The high end in the two positive terms

Fix \(j\le41\). We bound \(g\pi_n S_j\) for \(n=195,196\). Filter this group using the original indices \(f\ge j\). The contribution of \(f\ge45\) to the generator estimate is at most one in stem 195 and zero in 196. Indeed the image of this high subgroup in \(\pi_n S_j/2\) injects by bottom inclusion into the filtration-45 image of \(\pi_n M_j\).

To see why this last calculation can be made in the ordinary Moore spectrum, use the tower \(S_f\wedge M\). It is an Adams tower, since the transitions are \(H\mathbb F_2\)-null and the quotients are \(H\mathbb F_2\)-modules. Truncating below \(j\) leaves the outgoing cycle tests at a fixed \(f\ge j\) unchanged. Possible incoming boundaries are a subset of the original ones and coincide through \(d_4\) when \(f-4\ge j\). These statements follow directly from the exact couple. Test an outgoing cycle by lifting from the quotient at \(f\) up the tower. A boundary by page \(q\) uses only the tower down to \(f-q\). Thus at \(f\ge45\) the two \(E_5\) pages agree. The ordinary one equals \(E_\infty\) by [Chang, Theorems 1 and 4](https://arxiv.org/pdf/2009.02834), as \(n/5+5\le44.2\). Later cycle and boundary tests then give the same answer in the truncated tower. Convergence and separatedness identify the map on these high groups as injective. The high ordinary group injects into \(\pi_n L_{K(1)}M\) by the band theorem. Its bottom classes factor through \((\pi_n L_{K(1)}S)/2\). The fiber description of \(L_{K(1)}S\) by \(1-\psi^5\) on 2-complete real K-theory in Chang §3.1 gives \(\pi_{195}L_{K(1)}S\cong\mathbb Z/8\) and \(\pi_{196}L_{K(1)}S=0\). Indeed in degree \(196=4\cdot49\), \(5^{98}-1\) has 2-adic valuation three, and degree 197 of real K-theory vanishes.

We charge this image in the quotient modulo two, then bound the generator number of the quotient by the high subgroup. Equivalently one can stop at 44 in the following interval calculation.

## 3. Low-filtration generator bound

Use stem \(n\) throughout one calculation. Let \(V_f\) be the sphere \(E_2\) row, \(Z_f\subset V_f\) its raw final cycles, and \(B_f^j\subset Z_f\) its boundaries for the tower starting at \(j\). The raw final cycles are unchanged by truncation. Write \(H_f:V_f\to V_{f+1}\) for multiplication by \(h_0\). The graded pieces are \(Z_f/B_f^j\). In an interval \([u,v]\), multiplication by two has rank at least the sum of the induced ranks on the internal links. Thus the charge is at most
\[
\sum_{f=u}^v\dim V_f-\dim B_u^j-\operatorname{codim} Z_v
-\sum_{f=u}^{v-1}\left(\operatorname{codim} Z_f+
        \dim(B_{f+1}^j+H_f Z_f)\right).
\]
Separate disjoint intervals can be added by subadditivity. The verifier minimizes over partitions. Its output contains the partition used, all endpoint costs and each internal loss.

For a single link abbreviate \(V=V_f,Z=Z_f,B=B_{f+1}^j,H=H_f\). We use the larger of two lower bounds on the parenthesis.

1. Add a lower bound on \(\operatorname{codim} Z\) to one on \(\dim B\).
2. Apply rank-nullity to write the parenthesis as
\[
\dim(B+HV)+\dim H^{-1}B-\dim(Z\cap H^{-1}B).
\]
For the first term take the larger of the two certified joint ranks, one in each coordinate system. For the difference use successive independent outgoing tests on \(H^{-1}B\).

The published \(d_2\) data provide a lower bound on the restricted \(d_2\) rank. Let \(D\) be outgoing \(d_2\) on \(V\), and let \(J\) be all incoming \(d_2\) columns at the next filtration if \(f+1-2\ge j\), otherwise empty. The bound is
\[
\operatorname{rank}\begin{pmatrix}H&J\\D&0\end{pmatrix}-\operatorname{rank}(H\;J).
\]
This computes the test on \(H^{-1}\operatorname{im}J\). For each \(q\ge3\) take the chart vectors \(x_i\) with certified outgoing \(d_q\) and independent differentials on that page. Let \(P\) be the span of the chart boundaries at \(f+1\) with deadline \(\le f+1-j\), together with \(H\) applied to all marked full-tower boundaries at \(f\). These latter vectors before multiplication are raw final cycles, even when their incoming arrows are outside the truncation. Add
\[
\#\{x_i\}-\dim(P+\langle Hx_i\rangle)+\dim P .
\]
In fact this many independent linear combinations of the \(x_i\) can be adjusted by final cycles so their \(H\)-images lie in \(B\). They pass all earlier tests and fail at \(q\). Hence these ranks add to the restricted \(d_2\) rank. All combined *vectors* here come from the same release and basis. Only basis-independent rank inequalities pass between the datasets.

## 4. Chart conventions and local checks

Use [Beauvais-Feisthauer, Chatham and Chua](https://zenodo.org/records/8021736) for the complete \(d_2\) and \(h_0\) data and the January 13, 2025 sphere chart of the supplied §217/§225 calculations for the staircase vectors. The conventions used here are those of the original project, including the independent staircase pivots, product columns and boundary deadlines in [Lin, Wang and Xu, Notation 3.5](https://arxiv.org/html/2412.10876v1). A low boundary level means a boundary **by** that page. At level \(10000-q\), use an outgoing arrow only when its differential is explicitly given, with the two local rank arguments below. In particular missing arrows do not count as zeros or as losses. The deductions are conditional on these chart inputs.

* At \((195,39)\), five independent boundaries by \(d_4\) at \((194,43)\) have only three \(d_2\) sources and a zero \(E_3\) group at \((195,40)\). There are therefore at least two \(d_4\) sources. Of six vectors at \((195,39)\), three are already boundaries by \(d_3\), one supports \(d_2\), and the two remaining staircase vectors 16119 and 16120 must account for both. Both have zero \(h_0\) product. This argument needs no independence assertion involving two different Moore cells.
* At \((196,43)\) the \(E_2\) dimension is six, the outgoing \(d_2\) rank three, the incoming rank zero. Two boundaries by \(d_3\) at \((195,46)\) and a single incoming \(d_2\) give an outgoing \(d_3\). For the two incoming \(d_3\)'s use the project's §220 check. At \((197,40)\), \(x=16775\) has \(h_0x=0\) and \(d_3x\ne0\). The \(d_2\)-cycle \(y=16776\) has \(h_0y=17043\) with nonzero \(d_3\) modulo the three incoming \(d_2\)'s at \((196,44)\). Leibniz proves independence. Use this incoming rank only when \(j\le40\).

## 5. Numerical example

For the cut \(s=20\), the one-step charge uses \(m=18,h=19\). On \([18,44]\) in stem 196 there are 126 dimensions, 99 internal losses and one last outgoing loss, leaving 26. On \([19,44]\) in stem 195 the numbers are \(117-91-4=22\), plus one high class. The single intervening sphere row has dimension 4. This gives \(26+23-4=45\). With \(m=17\), the corresponding result is \(31+23-9=45\). For \(s=13\) the two-step result is \(50+42-8=84\). These bounds replace the older charges 56 and 96 respectively. Each replacement applies once to both length and generator estimates. They do not require any of the previously selected pairs of Moore differential losses.


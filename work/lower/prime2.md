# A Moore lifting theorem at two

Let \(M=S/2\), \(X=\pi_{200}(S^3)_{(2)}\), and \(q:X\to\pi_{196}M\) be the homomorphism from Baer's resolution comparison. Write \(F^s\) for ordinary stable Adams filtration. Use the construction-level comparison hypotheses in [the tower argument](../highvanish/correction.md), the primary [Hecke calculation](../highvanish/hecke.md), the secondary calculations of the project, and the sphere and Moore inputs of [the stable calculation](../exponent/pre33.md).

Under these hypotheses
\[
 \boxed{F^{34}\pi_{196}M\ \subseteq\ qX.}
\]
More generally any class represented at Adams stage 33 whose second-page value is in the span of masks \(32,64,132\) in \(M_2(196,33)\) belongs to \(qX\). In particular this covers the proposed Moore lift with symbol 32 pinching to the sphere suspension product \(Ph_1\,x_{186,28}\) in \((195,33)\), if that lift survives. Here \(Ph_1\) denotes the stable Adams class of the degree-nine element \(\mu\).

This proves a kernel statement for all the higher obstructions on the comparison tower. No identification of the comparison homomorphism with a specific model of a Goodwillie projection is needed to obtain an element of \(X\). An identification would be needed to assert the corresponding statement about that particular projection.

## Why an independent survivor matters

At two the Moore exact sequence reads
\[
 0\to\pi_{196}S/2 \xrightarrow{i}\pi_{196}M
   \xrightarrow{p}\pi_{195}S[2]\to0.
\]
For a bottom product \(i(uv)\), nonvanishing modulo two is required. A top product pinching to a nonzero order-two sphere element is independent of every bottom element. To reduce a top product to a lower-dimensional attaching map by precomposition requires an actual desuspension of the right factor to the sphere used in that precomposition. In particular the degree-186 factor in a proposed \(\widetilde\mu\,x_{186,28}\) cannot be commuted formally through an attaching map from the 11-sphere. The filtered calculation below avoids that step.

The [split summand](../lower_ehp/filtration.md) of \(X\) has image in filtration at least 98 under the comparison. Consequently one nonzero Moore detector below filtration 98 satisfying the lifting criterion implies \(G=a+b\ge2\) and \(L=a+2b\ge2\). These implications use the existing direct factor of order two. Existence of another summand would not by itself imply \(a\ge2\) or \(b\ge1\).

## A two-step lift at filtration 33

Use \(U(n,s)\) for the unstable group in absolute stem \(n\), and \(M(n,f)\) for the Moore group. The second-page comparison has degree \((-4,-1)\). The checked columns in [prime2.py](prime2.py) are
\[
\begin{array}{c|l}
\text{map}&\text{columns}\\ \hline
 d_2^U(200,34)&0,\ 64,\ 64,\ 64\\
 \nu_2(200,34)&64,\ 32+4a'+128b',\ 128,\ 4\\
 d_2^M(196,33)&4,\ 0,\ 4,\ 0,\ 0,\ 0,\ 0,\ 4 .
\end{array}
\]
Here \(a',b'\in\mathbb F_2\) are two uncertain matrix entries, and additions of masks denote bitwise XOR. Also \(\nu_2(199,36)(64)=4\). Naturality gives \(a'+b'=1\). The unstable second-differential cycles \(1,\ 2+8a'+4b',\ 12\) therefore map to \(64,32,132\). The comparison \(\nu_2(200,35)\) is onto the six-dimensional Moore row. This last assertion disposes of the next possible obstruction, including corrections to the actual Moore representative that are invisible in the leading symbol.

In the indexing of [the correction lemma](../highvanish/correction.md) let \(G_a=\operatorname{fib}(U_a\to N_{a-1})\), where the tower \(U_a\) starts one filtration later on the sphere, and \(N\) resolves \(\Omega^\infty\Sigma M\). The lemma applied at \((m,s)=(197,33)\) now represents the obstruction in \(\pi_{196}G_1\) by an element of \(\pi_{196}G_{36}\). This also works for any class of filtration at least 34 by taking the leading symbol at stage 33 to be zero.

## The higher obstructions vanish

Write \(E_r(G;m,a)\) for the spectral sequence of \(G_a\) starting at \(a=1\). The natural map of towers
\[
 \Omega N_{a-1}\longrightarrow G_a
\]
gives maps \(j_r:M_r(m,a-1)\to E_r(G;m,a)\) commuting with all differentials. On the second page \(\ker j_2=\operatorname{im}\nu_2(m+4,a)\) by the [primary cone description](../highvanish/cone.md). The corresponding cokernel embeds in the kernel of the comparison at the next unstable term. The use of naturality here concerns these actual towers.

A raw incoming boundary in the Moore row maps to a raw incoming boundary in \(G\), possibly zero. Indeed, a representative is an actual connecting class from a finite interval of layers and naturality takes that connecting class to the corresponding connecting class. Alternatively follow the spectral sequence page by page. If its image becomes zero earlier, it has already been removed. Otherwise it is the image of the indicated differential.

By the primary cone calculation, in stem \(196\) and \(a\ge36\) the dimensions are bounded by those of the stable primary layer \(B(196,a-2)\). The latter are as follows, by [the primary strip](../stabletails/t21.dims) and [the high rows](hi2.dims), with the vanishing bound \(196+f\ge 3+4f\) for a nonzero row.
\[
\begin{array}{c|ccccc}
a&36&37&38&39&40\\\hline
\dim B_2(196,a-2)&0&2&0&1&1
\end{array}
\]
All later rows vanish. The primary calculations in [prime2.py](prime2.py) show that this upper bound is attained by the image of \(j_2\) alone at every one of these indices. The missing directions from \(\nu_2\) are
\[
 \begin{array}{c|c|l}
 m&a&\text{complement in }M_2(m,a-1)\\\hline
196&37&1,\ 8\\
196&39&1\\
196&40&8\\
195&40&1 .
 \end{array}
\]
In the first three rows these give bases of \(E_2(G;m,a)\) after applying \(j_2\). Only nonvanishing of \(j_2(1)\) is needed in the fourth row.

At \(a=39,40\) both lines are images of Moore raw boundaries by [the third-page computation, §2](../exponent/lower37.md). At \(a=39\) the bottom class of mask 1 is hit via \(g^7 Q_2\to g^8t\). At \(a=40\) the Moore source of mask 17 in \((197,36)\) gives a third-differential target with nonzero mask-8 coordinate. Thus both lines vanish by the fourth page.

At \(a=37\) there are independent incoming and outgoing losses.

1. The bottom Moore mask 1 at \((196,36)\) has third differential represented by mask 1 in \((195,39)\), by [the Moore calculation](../exponent/pre33.md) using the sphere arrow \(15683\to16118\). The \(j_2\) image of the target is nonzero, with no second-differential boundaries since the source row \(E_2(G;196,38)\) is zero. It is a second-differential cycle by naturality. Consequently \(j_2(1)\) at \((196,37)\) survives to support a nonzero third differential.

2. In \(M_3(196,36)\) the basis modulo ordinary second-differential boundaries is \(1,8,66,128\). On this third page the kernel of \(j_3\) is contained in the span of \(66,128\) if no incoming second differential has been charged in \(G\). Indeed \(j_2\) detects precisely the 1 and 8 coordinates and Moore second-differential boundaries have neither coordinate. If there is already a nonzero incoming second differential in \(G\), the requisite incoming loss is proved. Otherwise use the two independent incoming Moore lines by the fourth differential, from [the cone of \(\eta\)](proof_eta.md) and [the fourth-differential lift](../exponent/pre33.md). Their span in the third page consists of raw final cycles. It cannot contain 66, since by [the pinch test](../crosscheck/pair37.md) this class pinches to an explicit sphere fourth-differential source and therefore fails an outgoing test by that page. Hence at least one independent incoming direction has nonzero \(j_3\) image. It is removed in \(G\) by the fourth differential at the latest.

We have proved
\[
 E_5(G;196,a)=0\quad(a\ge36).
\]
The separation proof in [correction.md](../highvanish/correction.md) gives \(\operatorname{im}(\pi_{196}G_{36}\to\pi_{196}G_1)=0\). The fiber exact sequence at \(G_1\) then supplies the asserted lift. This argument uses no transfer of a third differential from the stable layer \(B\) to \(G\).

## Status

Run the numerical check from this directory with `python3 -B prime2.py`, along with the linked ordinary arrow verifiers. The result widens the verified lifting range. Survival in the ordinary Moore group of an independent detector below filtration 98 remains an additional requirement. The global lower bounds are still \(a\ge1,\ b\ge0,\ G\ge1,\ L\ge1\). No upper-bound saving is credited here.


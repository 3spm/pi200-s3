# A finite projective test for the degree-198 input

Write \(P_{-1}^m\) for the Thom spectrum of the negative tautological real line on \(\mathbb{RP}^{m+1}\). It has one cell in every degree from \(-1\) to \(m\). Set \(P=P_{-1}^6\), \(V=\Sigma^{191}P\) and write \(x_j\) for the mod-two class at cell \(j\) of \(P\). We use a space model of \(V\) obtained by realizing the attaching maps. All of them, and the maps into \(V\) below, are in the Freudenthal range.

**Sufficient condition.** Suppose there is an actual \(B:V\to S^3\) in Adams filtration at least 12 whose restriction to the bottom cell has a filtration-12 representative with bit 2 in \(U(190,12)\), compatible with that of \(B\). Write \(c\) for bit 2 of its raw symbol on cell 191. There is a fixed map \(F:S^{198}\to V\) for which
\[
                     BF\in F^{13} A_{198},\qquad
             \operatorname{gr}^{13}(BF)=2+4c.
\]
Thus the input in Hopf198.md exists under this hypothesis. The hypothesis has not been established. The result gives no automatic order condition on \(BF\).

## Constructing the right map

By the Thom identity the squares on \(P_{-1}^m\) are \(Sq^i x_j=\binom ji x_{j+i}\), with terms beyond the top omitted. Collapsing the bottom cell leaves \(\Sigma^\infty \mathbb{RP}^m_+\), compatibly with the skeleta. To see it, the complement of a point in \(\mathbb{RP}^{m+1}\) is the total space of the tautological line on \(\mathbb{RP}^m\). The original line pulls back from that same line, so the compactly supported Thom construction adds and subtracts the same bundle. Write \(p:P_{-1}^m\to S^0\) for the bottom collapse followed by the augmentation. It has degree one on cell 0.

The attaching map \(a:S^6\to P\) for cell 7 factors stably through the bottom \(S^{-1}\), say \(a=i t\). Indeed its projection to \(\Sigma^\infty\mathbb{RP}^6_+\) vanishes since the top cell of \(\mathbb{RP}^7_+\) splits stably. The seven octonion tangent fields \(v\mapsto e_i v\), for an orthonormal imaginary basis, descend to a framing on \(\mathbb{RP}^7\). The framed Pontryagin–Thom construction gives a stable map to \(\mathbb{RP}^7_+\) of degree one on its top cell. This proves the splitting and the claimed factorization. In the cone of \(t\), the square \(Sq^8\) from the bottom to the top is nonzero by the cone map to \(P_{-1}^7\) and \(\binom{-1}8=1\). Equivalently \(t\) has odd mod-two Hopf invariant.

The attaching map \(d:S^7\to P_{-1}^7\) for cell 8 has degree 2 on cell 7 after a choice of orientation. This follows on projecting to ordinary real projective space. Also \(pd=0\), since \(p\) extends across the next cell. Consider
\[
                 B'= (S^{-1}\cup_2 e^0)\cup_{i't} e^7
\]
where \(i'\) includes the bottom sphere. There is a map \(j:B'\to P_{-1}^7\) using the chosen factorization of \(a\), identical on the bottom pair and degree one on cell 7. Collapsing \(S^{-1}\) in \(B'\) gives \(S^0\vee S^7\), with connecting map \((2,t)\) to \(S^0\). Hence \((-t,2)\) lifts to \(d':S^7\to B'\). The map \(pj\) factors through this wedge with degree one on cell 0. Thus \(pjd'=-t+2u\) for some \(u\in\pi_7^S\).

The difference \(d-jd'\) has zero top degree, so it lifts to \(f:S^7\to P\). Now \(pf=t-2u\) has odd mod-two Hopf invariant by additivity. The map \(C f\to C(pf)\) shows that \(Sq^8 x_0\) hits the new degree-8 class in \(C f\). Meanwhile \(Sq^9 x_{-1}=Sq^1 Sq^8 x_{-1}=0\) since degree 7 is absent, and \(Sq^6 Sq^2 Sq^1 x_{-1}=Sq^6 Sq^2 x_0=0\). Take \(F=\Sigma^{191} f\).

## Applying the primary comparison

The map \(F\) is zero on reduced mod-two cohomology. Thus its right composition increases filtration by at least one. Its primary action is the connecting map for the cohomology short exact sequence of its cone, as in the project's primary detection calculation. In the ordinary minimal resolution, the only coefficients from the filtration-13 generators at 198 to filtration-12 generators of degree at least 190 are the following. Coordinate masks in this table label individual generators.

| Output mask | Cell | Input mask | Steenrod element |
|---:|---:|---:|---|
| 1 | 190 | 2 | \(Sq^6 Sq^2 Sq^1\) |
| 2 | 190 | 2 | \(Sq^8 Sq^1+Sq^9\) |
| 4 | 190 | 4 | \(Sq^9\) |
| 4 | 191 | 2 | \(Sq^8\) |

On evaluating these operations on the indicated cells of the suspended cone, the only nonzero values are on rows two and four. This gives \(2+4c\) regardless of the other cells. No source can hit the symbol, since \(U(199,s)=0\) for \(s<12\). The filtration is exact for the actual composite. Run **python3 -B projective.py PATH** with the supplied source tree as PATH to verify the primary entries and empty source range.

The map \(p\) also explains how to alter \(c\) if an actual class in filtration 12 of \(A_{191}\) with bit 2 is available. Add its pullback along \(\Sigma^{191}p\) to \(B\). This leaves the bottom unchanged and toggles the bit. In particular this would allow a choice whose leading \(R\) coefficient vanishes. This optional alteration does not prove any differential or order condition on \(B\).

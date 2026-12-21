# A common cost for all four split tests

Use the notation and hypotheses of plane16.md, jumps.md, the cutoff through filtration 18, and the vanishing \(\delta=0\) proved in delta.md. The additional restriction is
\[
  \sum_{s=15}^{17}(a_s+I_s)\ \ge\ 4-\min(1,p), \qquad p=I_{12}.
\]
The same protection applies to the cumulative count through 18.

## The fourth arrow from the second unit

Let \(K(N)\) be the Moore source with top dimension \(N\). As in hsigma/early.md, the unit 2 at \(Z_{12}=U(201,12)\) is obtained by applying the actual Moore lift \(\alpha\) of \(\sigma^2\) to pure bottom 1 at \(K(187)\) in filtration 11. The input is a second cycle. Its third obstruction at \(K(186)\) in 14 has zero bottom since the ordinary third differential on \(U(186,11)[1]\) vanishes with no second boundaries at the target. Its top lies in the second kernel since the obstruction lifts. On top units 1 and 2 the Moore second columns are both 8, so the only possible top line is 3. But 3 is the Moore second image of top 1 at \(K(187)\) in 12. Thus the input is a Moore third cycle.

Its image 2 at \(Z_{12}\) has zero second and third differentials and its fourth obstruction lies, modulo earlier incoming boundaries, in the image of \(H_{16}\) on \(U(185,15)\). The columns are \(0,0,12,4,0\). Since the earlier incoming space at \(X_{16}\) is the line 4 by delta.md, the obstruction lies in \(\langle4,8\rangle\). In particular the symbol cannot remove either tested unit 1 or 2.

## Keeping the cost when symbols move

Use the relative group \(A=\pi_{200}T_{13}/\operatorname{im}\pi_{200}T_{19}\), its absolute projection \(\pi\) through 18 and \(D=2A^\circ\) as in plane16.md. Write \(K=\ker\pi\), \(P=D+(K\cap F^{15}A)\). Let \(\kappa\) be the connecting image in \(A\) of the layer-12 symbol \(Z_{12}[2]\), and put \(D'=D+\langle\kappa\rangle\). This element starts at 16 or deeper, by the preceding calculation.

We have
\[
           \ell(P/D')\le\min(1,p).
\]
Indeed \(K\cap F^{15}A\) has length at most \(p\) by the endpoint argument. All its omitted sources in these grades are at 12. If \(\kappa\ne0\), adjoining it before taking the quotient uses at least one of the two possible dimensions of this kernel. If \(\kappa=0\), the unit 2 lasts through 18 and the total omitted rank through that endpoint is at most one. Equivalently the kernel in question is obtained from the two-dimensional layer-12 minimal source by taking its connecting images that start at 15 or later. First boundaries of this source have zero connecting image.

The bounds for \(D\) used in the cutoff calculation still apply to \(D'\).

* At 15 the first possible line is 256. At 16 both \(D\) and the possible added symbol lie in \(\langle4,8\rangle\), with 4 already a boundary in the interval. Since \(\kappa\) starts at 16, no cancellation in an earlier grade creates another symbol there.
* At 17 and 18 consider a symbol of \(d+\kappa\) starting at this grade, \(d\in D\), even when this comes from cancellation in an earlier grade. Its pinch in the relative tower agrees with the pinch of \(\kappa\), since pinch kills the relative double \(d\). Thus this pinched symbol is the obstruction of a lift of \(jZ_{12}[2]\) through the preceding layer, up to earlier incoming boundaries. To see this, restrict the connecting image of the layer-12 pinch below the proposed grade. It vanishes there. Exactness gives the partial lift, and changing that lift allows the earlier incoming images from 13 onward. These images pass the coextension tests.
* The protected-column argument of jumps.md puts the coextension of any such partial lift in filtration at least 15. For grade 17 its obstruction therefore lands among ordinary boundaries through page three, killed by bit 128. For grade 18 it lands among ordinary boundaries through page four, killed by bit 8 by the cutoff through filtration 18. The ordinary \(R\) tests at 17 also hold since \(\pi D'=\pi D\). This verifies the same tests on the enlarged subgroup even if a relation moves to the next grade.

The four raw candidates from the ordinary \(R\) image have symbols 40 at 15, 1 and 2 at 16, and 112 at 17. The first is outside 256, the next two are independent modulo \(\langle4,8\rangle\), and the last reads one in the bit-128 coextension test. Restriction to raw final cycles costs at most \(I_{15}+I_{16}+I_{17}\). The possible further loss in passing from \(D'\) to \(P\) is at most the sum of graded increments, bounded by \(\ell(P/D')\) with induced filtrations. This proves the stated split estimate. The same proof through 16 alone gives \(\sum_{s=15}^{16}(a_s+I_s)\ge 3-\min(1,p)\).

For the cumulative bound take the relative allowances \(1,1,1+y_{17},3\) at grades 15 through 18. At 17 and 18 subtract any extra incoming ranks already present at the cutoff. The absolute projection kernel in these grades accounts for the remaining incoming ranks. Adding the contribution \(1-z_{12}\) at 14 gives
\[
 \sum_{t\le18} c_t+z_{12}+\sum_{t=15}^{18}i_t
       \ \le\ 7+y_{17}+\min(1,p).
\]
The same inequality through 17 holds with constant 4 instead of 7. No rank at a later page is assumed zero.

Put \(m=\min(1,p)\), \(k=\sum_{s=13}^{17}I_s\) and \(O=64-L-p-k\). The split count and the cutoff through 18 give
\[
       a\ge11-m-k,\qquad G\ge41-m-2O.
\]
In particular \(3b-a=2L-G-2a\le65+3m-2p\le66\).

Run `python3 -B protect_check.py` for the Moore input, top kernel, incoming line and fourth-image calculation. The remaining tests are those of the cited cutoff and protected-column proofs.

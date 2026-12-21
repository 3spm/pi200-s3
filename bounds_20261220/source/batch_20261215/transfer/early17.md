# A separate obstruction at filtration 17

Use the hypotheses of [the joint test](../fiber/v17.md) and the two Moore third-differential calculations in [branch zero](ml0.log) and [branch one](ml1.log). Put \(p_{17}=c_{17}-e_{4,17}\). Then for a binary allowance \(q_*\) one has
\[
 p_{17}\le y_{17}+q_*,\qquad p_{17}\le1+q_*,
 \qquad q_*\le z_{14},\qquad q_*+y_{17}\le\sum_{s=12}^{15}z_s .
\]
The extra charge \(q_*\) can be included in every cumulative ordinary target charge through 18 or later.

## Isolating the source

Use raw Moore masks with top in the low bits. The second boundaries at \(W_{17}\) are spanned by \(10,1088\) and optionally \(1024\). The only third columns from \(V_{14}\) that matter are \(8,256,640,8320\). Column 8 is the pinch of the paid ordinary line \(64+c\,4\) modulo 10. In both branches the other three columns have identical coefficients on 34 and on 768, and their remaining entries lie in \(\langle4,64\rangle\). These are equalities of coefficients within the branch, including when the free parameters specialize. No second boundary can cancel the 256 bit of 768. Thus every pure hit lies in \(\langle10,64,4,34\rangle\). If a pure hit has a 34 component, column 256 itself has that component and no 768 component modulo second boundaries. By changing the lift by a second boundary and adding the top-only source 8 if necessary we obtain an obstruction with symbol \(ju\) for \(u=34+c'4+c''10\), from a Moore extension through 16 whose bottom symbol is 2. Second boundaries can be realized by changing the lift from 15. There is no top primary quotient at 17.

Set \(q_*=1\) if this 34 component occurs among pure hits, zero otherwise. Modulo the two paid ordinary lines there is at most the line 4 besides the possible 34. If a nonzero remaining class in the kernel of that component contributes to \(p_{17}\), then 4 itself belongs to the raw preimage of actual doubles after subtracting ordinary boundaries. Indeed the definition of \(e_{4,17}\) permits subtracting ordinary boundaries to obtain pure hits. The [hidden comparison on 4](../../bockstein_20261214/theory_agent/rank_bound.md) then loses one rank, counted in \(y_{17}\). This proves the first two inequalities.

## The correction from the next bottom layer

Let \(w\) be the connecting image of the above extension in Moore layers 17–18. Choose a two-layer ordinary lift \(x\) of \(u\), available since it only requires the first differential to vanish. Subtract \(jx\) from \(w\). The difference is supported on 18, with bottom \(a\in U(199,18)\) and top \(b\in U(200,18)\). Its bottom is an ordinary incoming boundary from the cutoff at 14, since restriction kills \(jx\). Work in the split coordinates of the joint test, removing first boundaries. The primary \(h_0\) from \(U(199,18)\) and into \(U(200,18)\) is zero.

Both tested outputs of \(w\) vanish. The proof in [v17](../fiber/v17.md) only uses the initial Moore extension through 16 for this part. The shifted comparison of its obstruction starts at 17 and its coextension starts at 19 because the first symbol is \(ju\) with \(u\) in the literal kernel. The same stable test \(T=[2]\mathrm{bottom}+[3]\mathrm{top}\) and ordinary bit 8 kill the two obstructions. On \(jx\) their sum is 1 by the joint hidden identity. On the difference the two contributions from \(b\) agree and cancel. For \(a\), the scalar and \(Sq^1\) parts of the shifted comparison give respectively \([14]a\) and \([2]a\) after applying \(T\). The bottom coextension columns are \(0,2,4,4,0,0,0\), all killed by bit 8. Consequently
\[
                         [12]a=1.
\]
This is a condition on the actual obstruction representative. No value of a fourth differential has been assumed.

If \(z_{14}=0\), bottom 2 has an actual lift. Its double vanishes through 16 at the cutoff by [v14](../fiber/v14.md), so take a Moore extension through 16 using that lift. Its symbol differs from the original one by a top-only second cycle. By pinch naturality this alters the third output only by the paid ordinary lines and second boundaries. Its obstruction is pure through 18 since the bottom lifts. The pure second boundaries at 17 are in \(\langle10,64\rangle\). Add a top-only lift of 8 if needed to remove the 64 bit, keeping the bottom unchanged. The joint test now gives a contradiction, since the bottom correction can be taken zero. Thus \(q_*\le z_{14}\).

## Independent accounting

The full next primary \(R\) image is \(\langle92\rangle\), killed by both \([12]\) and \([32]\). The hidden \(R\) symbol on 4 has \([32]=1\) by the previous calculation and \([12]=0\) by the XOR of the two [signed mixed rows](early17hidden.json). Thus loss of the hidden rank requires a boundary in \(\ker[12]\) with \([32]=1\). Measure the loss by quotienting by the full next primary image and actual boundaries, retaining the entire quotient for the hidden test. A boundary with just the correct bit 32 need not erase the rank. The boundary \(a\) with \([12]a=1\) therefore costs an independent dimension. There is no paid incoming boundary at 18. The primary losses at 17 use a different target. All these extra boundaries through 18 come from filtration at most 15 because all ordinary second ranks are already charged. This proves the final inequality and allows the same charge in every later cumulative count.

[early17.py](early17.py) checks the additional primary and hidden identities using the comparison inputs. The third columns are the separate [mlrun](mlrun.py) computations for both branches.

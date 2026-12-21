# A protected coordinate in relative stem 62 on the five-sphere

Here \(U_n(r,s)\) denotes the unstable Adams second page of \(S^n\) in **relative** stem \(r\), that is, absolute degree \(n+r\), and filtration \(s\). Use the principal mod-two Adams towers and the primary, secondary, finite-source and convergence assumptions of the project. Coordinates are binary masks written in decimal. A *bit 2* test means the coefficient of the second basis vector, not the second letter of a binary string. All linear calculations below are over \(\mathbb F_2\).

**Result.** No incoming Adams boundary at \(U_5(62,11)\) has bit 2. In particular, any actual map detected there by mask 2 has filtration exactly 11. This is a statement about incoming boundaries. It does not by itself prove realization.

The proof uses the natural suspension comparison \(E\), the right product by suspended sphere classes, and the coefficient sequence for a two-cell source. For the geometric composition and its filtration convention see [Baer, Proposition 2.2](https://arxiv.org/pdf/2609.23984#page=4). For a left class of filtration \(s\), the lambda expression uses the right class suspended by \(s\). On minimal resolutions, lift the scalar cochain of the left class into the shifted resolution of the right target. If the argument has first been suspended \(d\) times, the shift is \(s+d\), with the instability bound computed before shifting. The lambda-complex comparison is the one used in the original work on the right action. See [Bousfield and Curtis, §3](https://math.mit.edu/~hrm/palestine/bousfield-curtis-spectral-sequence.pdf#page=5). The project assumes compatibility with the principal tower comparisons.

## The missing third cycle on the seven-sphere

Let \(x=U_7(48,7)[1]\). It is the suspension of the unique generator in \(U_6(48,7)\), and both second differentials vanish. Every third image of the latter class is a second cycle at \(U_6(47,10)\). Its second columns are \((2,2,0)\), so the cycles are the plane \(\langle3,4\rangle\). The suspension columns to the seven-sphere are \((1,2,0)\). Thus \(d_3x\) lies in \(\langle3\rangle\). There is no incoming second boundary on this target since \(d_2 U_7(48,8)=0\).

Suspending to the 52-sphere has columns \((0,1)\) on \(U_7(47,10)\). The target is in the stable range. We use the [Lin–Wang–Xu stable chart](https://zenodo.org/records/14875701) in just this spot. In the sphere data, stem 47 and filtration 10 have one basis monomial with generator list \((9,1,23,1)\), and one spectral sequence record with base 0, no differential and level 9000. In particular this class is neither a second nor a third boundary. Alternatively the needed input can be stated simply as vanishing of the incoming stable second and third images there. Since mask 3 goes to that class, naturality implies \(d_3x=0\).

Apply the [Moore extension argument](h4.md). It gives
\[
 d_3(U_7(63,8)[2])\ \in\ \langle4\rangle
 \quad\text{at }U_7(62,11).
\]
The second differential from \(U_7(63,9)\) vanishes, so this inclusion is literal.

## Suspension and the other three inputs

The second differentials on \(U_5(63,8)\) and \(U_7(63,8)\) vanish. The columns of \(E^2\) are
\[
\begin{array}{c|c}
\text{source on }S^5&\text{columns on }S^7\\\hline
(63,8)&(1,0,2,0)\\
(62,11)&(4,2).
\end{array}
\]
There are no incoming second boundaries at either target. By naturality the required bit of \(d_3\) vanishes on the second and fourth units. The preceding Moore test deals with the third unit.

For the first unit use \(z=U_5(56,7)[3]\). Its two summands are second cycles. The columns of \(E^4\) on this row are \((12,12,8)\). Hence \(E^4 z=0\). At \((55,10)\) the comparison has columns \((0,3,4)\). The second differentials from \((56,8)\) vanish on both spheres. It follows that \(d_3 z\) has bit 2 zero. The columns of right multiplication by \(\sigma\) at \((56,7)\) and \((55,10)\) on the five-sphere are
\[
 (1,10,8)\quad\text{and}\quad(0,2,0).
\]
Thus \(d_3(z\sigma)=0\) by naturality for the filtration-one right action, and \(z\sigma\) has mask 11. Subtracting the two previously treated summands 2 and 8 proves the claim on the first unit. Since the first comparison onto \(U_7(63,8)\) is surjective, the entire incoming third image on \(S^7\) has bit 2 zero as well. Surjectivity here only requires lifts by second cycles. Some lifts may be boundaries.

## The fourth and later pages

The columns of \(d_2\) on \(U_5(63,7)\) are \((0,10)\), and its double suspension has columns \((0,2)\). Thus every possible fourth source is zero after double suspension. At \((62,11)\), bit 2 of the double suspension detects bit 2 of the input, even modulo all earlier boundaries by the preceding argument. Hence every fourth image also has bit 2 zero. The possible later sources at \(U_5(63,s)\) for \(s\le6\) vanish. In filtration zero this follows immediately from the sphere degree. This finishes the proof.

## A companion calculation for the square term

Suppose \(k\in F^5\pi_{28}S^3\) has initial symbol 1, and \(\zeta\in\pi_{65}S^{30}\) satisfies \(\zeta\eta=E\beta\), where \(\beta\in\pi_{65}S^{29}\). Then
\[
            (E^2k)\zeta\eta^2\in F^{12}\pi_{67}S^5.
\]
Indeed \(\beta\) begins in filtration at least 4 by the chart. The right \(\eta\) column at \(U_{29}(36,4)\) is zero, so \(\beta\eta\) begins in filtration at least 6. The left symbol of \(E^2 k\) in filtration 5 is 2. Its primary composition with the suspension of \(U_{29}(37,6)\) has columns \((0,0)\) at \(U_5(62,11)\). The asserted bound follows by the composition rule. This also works if the left factor begins in higher filtration.

## Verification

Run `python3 -B check.py --algebra` in this directory with C++20 and Python 3.11 or later. The program builds the primary charts, computes the comparisons, regenerates the Milnor operations, solves the necessary secondary equations and checks all the displayed local matrices. Omitting `--algebra` uses the supplied operation table. The secondary rows here have minimum absolute stem 35 and operation cutoff 28. Thus they meet the stable range condition in the signed solver. It checks only the required second columns, without choosing the free parameters of other columns.

The external stable input and the geometric comparisons are separate from this computation. To look up the stable input in the cited sphere database, use

```sql
SELECT mon FROM S0_AdamsE2_basis WHERE t-s=47 AND s=10;
SELECT base, diff, level FROM S0_AdamsE2_ss WHERE t-s=47 AND s=10;
```

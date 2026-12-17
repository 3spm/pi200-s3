# A second restriction at filtration 16

15 December 2026. Use the hypotheses of [the partial lifts](longer.md), [the jump calculation](jumps.md) and [the joint ranks](rankcuts.md), including their chart, exponent, convergence, signed and filtered comparison assumptions on the indicated ordinary and finite sources. In particular use the ordinary filtered \(R\) comparison also in degrees 184 and 185. For \(X=\pi_{200}(S^3)_{(2)}=C_2^a\oplus C_4^b\), the new bound is
\[
                       \boxed{3b-a\le68}.
\]
It removes \((3,24),(5,25),(6,25)\) from the previous outer region. The marginal maximum of \(b\) is still 25. There is no hypothesis on the values of later Moore ranks in this bound.

## The local matrix

Use \(X_s=U(200,s),Y_s=U(199,s),Z_s=U(201,s)\) for ordinary chart spaces, \(V_s,W_s\) for the Moore sources with top cell 201 and 200, and \(j\) for the pinch. Decimal masks have the top cell in the low bits. The [matrix program](plane16check.py) extends the common third-differential equations to source filtration 12, imposing no incoming second boundaries there. It uses common source cycles and allows the span of all possible second boundaries at each target. The operations include the lift of \(\sigma^2\), its dual and [its Moore extension](rankcuts.md#the-other-intervals). Only one additional ordinary \(R\) equation is needed.

At \(U(185,12)\) the five unit third columns are
\[
    8p_{1155},\quad 2p_{1156}+8p_{1158},\quad 0,\quad 0,\quad 0.
\]
The target has no second boundaries. At \(U(184,12)\) the two columns are \(0,16\) modulo \(\langle12\rangle\). In particular \(p_{1095}=0\) in the extended system. The two \(R\) matrices, on the first source and its third target, respectively, have columns
\[
      (0,1,0,0,0),\qquad (0,16,32,0,*).
\]
The unknown fifth column never occurs on the third image. On the second source unit of \(U(185,12)\), comparing \(R d_3\) and \(d_3R\) in bit 16 therefore gives **\(p_{1156}=0\)**. This bit kills the whole ambiguity \(\langle12\rangle\). Testing on the third image before discarding unknown columns is essential.

Let \(\delta\in\{0,1\}\) be the third rank from \(Z_{13}\). Modulo the ordinary second boundary 4 only the unit 1 can contribute, with value \(2\delta\). All twelve units of \(V_{13}\) are second cycles. The second boundaries in \(W_{16}\) span 4. In the third matrix the six top columns are the corresponding ordinary ones. For the bottom columns the program proves the following containments, uniformly in all remaining variables.

| Bottom mask | Moore input | Allowed third image modulo 4 |
|---|---|---|
| 1 | 64 | unused |
| 2, 4, 8, 16, 32 | 128, 256, 512, 1024, 2048 | \(\langle8,4096\rangle\) |

Before the comparison the column 128 also had \(2p_{1156}\). The pinch of \(X_{16}\) has its four ordinary coordinates unchanged, since \(h_0\) out of \(X_{15}\) vanishes. Consequently **a pure pinch obtained from such an input avoiding 64 lies in \(\langle4,8,2\delta\rangle\)**, including the second ambiguity. The ordinary incoming subspace at the cutoff starting at 13 is already \(\langle4,2\delta\rangle\).

## Passing to actual doubles

Use the groups and exact-couple description of [the cutoff at 13](bshort.md). Set
\[
 A=\pi_{200}T_{13}/\operatorname{im}\pi_{200}T_{18},
 \qquad \pi:A\twoheadrightarrow F^{13}X/F^{18}X.
\]
Write \(A^\circ\) for the subgroup whose first minimal symbol has bit 1 zero, and put \(D=2A^\circ\). The [actual order-two lift with symbol 1](../../lower_20261215/LIFTS.md) may be subtracted **in \(X\) before lifting**. Hence \(\pi D\) gives all the doubles from \(F^{13}X\) through 17. No order-two lift in \(A\) is required. Initial first boundaries can be removed by the exponent-two connecting images of the preceding layer. The quotient at 12 contributes just \(1-z_{12}\) doubles, all at 14, by the split 3 and [the symbol 68](../PROOF.md).

Use the filtrations induced on subgroups. The following are bounds for the relative group \(D\).

* The first possible grade is 15, with dimension at most one on the line 256 by [the primary and first hidden calculations](../../bockstein_20261214/theory_agent/transport.md).
* At 16, for \(2x\in F^{16}A\) with \(x\in A^\circ\), choose a representative of \(2x\) on the tail starting at 16. The equality with the double gives a null of the double through 15. Extend the half over the Moore source through 15 using this null. The obstruction at 16 is the pinch of the chosen symbol, up to incoming boundaries. Indeed the bottom already lifts, and the obstruction on the attached cell is the discrepancy between the chosen null and twice the lift. Its initial bottom is the symbol of \(x\), so the third source avoids 64. Changes of the initial top are allowed. The matrix result bounds this grade of \(D\) by one after removing the ordinary incoming space. In particular both bits 1 and 2 vanish before quotient if \(\delta=0\), and bit 1 vanishes in either case.
* At 17 use the [four joint tests](bshort.md#counting-inside-the-truncated-tower) on seven coordinates. Primary \(R\) modulo 8, the hidden test on 4 and bit 128 of \(Cj\) leave at most \(3+y_{17}\) raw directions. The ordinary tests apply after absolute projection, including to a zero image. The coextension applies at the cutoff itself. The two known boundaries from 14 and 15 are present, as are all further incoming ranks from 13 onward. Thus the relative dimension is at most \(1+y_{17}\) minus these further ranks.

Let \(c_t=\dim\operatorname{gr}^t(2X)\). Projection can move earlier symbols to later grades. Taking the length through each cutoff gives
\[
 c_{15}+c_{16}\le2,\qquad c_{16}\le1+i_{15},\qquad
 \sum_{t\le17}c_t+z_{12}\le4+y_{17}.
\]
Here \(i_t,z_t\) are the extra incoming and outgoing costs in the [ledger](jumps.md#global-matrix-for-actual-jumps). An earlier symbol can move from 15 only in the kernel of projection, of dimension at most \(i_{15}\) there.

For the sharper accounting put \(p=I_{12}\), the extra outgoing rank of \(Z_{12}\), and \(K=\ker\pi\). Enlarge \(D\) to
\[
                    P=D+(K\cap F^{15}A).
\]
This is the full preimage of \(\pi D\) inside \(F^{15}A\). In particular it handles both absolute boundaries and earlier symbols that disappear on projection. The graded dimension increments from \(D\) to \(P\) are nonnegative. Through 16 their sum is at most \(i_{15}+i_{16}-\delta\), and through 17 at most \(p\). Indeed by the [endpoint argument](../../bockstein_20261214/theory_agent/split_rank.md) the kernel in these grades is the incoming rank omitted at the cutoff. The only additional sources are at 12. The third rank \(\delta\) from 13 is already present. Equivalently take lengths of \(P/D\) after truncation. This counts a relation moved to a later grade only once.

At 16 the relative dimension of \(P\) is \(c_{16}+i_{16}-\delta\). At 17 each extra boundary present at the cutoff decreases the allowance for \(D\), while one omitted there contributes to the kernel. Consequently
\[
 \begin{split}
 c_{16}+i_{16}&\le1+p+\delta,\\
 \sum_{t\le17}c_t+z_{12}+i_{15}+i_{16}+i_{17}
      &\le4+y_{17}+p+\delta .
 \end{split}
\]

## Counting the order-two generators

As in [the earlier cut](../PROOF.md), restrict candidate sources to raw final cycles before taking their actual \(R\)-images. Such images have order dividing two. Write \(a_s\) for the grade of the quotient \(X[2]/2X\) with the induced filtrations. At 13 the third kernel still contains units 2 and 4, whose images are 16 and 4. Restriction therefore costs at most \(I_{13}-\delta\). Together with the independent 1 this gives \(a_{13}\ge3-I_{13}+\delta\).

The following candidates are independent modulo the indicated relative doubles and boundaries before restriction, except for the possible loss \(\delta\) at 16.

| Grade | Source units in \(Z_s\) | Images | Detection |
|---|---|---|---|
| 15 | 2 | 40 | outside 256 |
| 16 | 1, 4 | 1, 2 | outside \(\langle4,8,2\delta\rangle\) except for \(2\delta\) |
| 17 | 2 | 112 | bit 128 of \(Cj\) |

The unit at 15 is in the kernel of the already counted second differential. Restricting these candidates costs at most \(I_{15}+I_{16}+I_{17}\). The preimage \(P\) takes care of projection even if a linear combination becomes a double only after projection. The loss beyond \(D\) is bounded by the sum of the graded increments just proved. Thus
\[
\begin{split}
 a_{16}+I_{16}+i_{15}+i_{16}&\ge2,\\
 \sum_{s=15}^{16}(a_s+I_s)+\min(i_{15}+i_{16},p+\delta)&\ge3,\\
 \sum_{s=15}^{17}(a_s+I_s)+p+\delta&\ge4.
\end{split}
\]

Set \(k=\sum_{s=13}^{17}I_s,\ O=64-L-p-k,\ L=a+2b,\ G=a+b\). Adding the splits at 12, 14 and above 37 gives the first of the three estimates below. The second uses the [protected Moore column](jumps.md) with the stronger split at 13. For the third, the prefix has allowance 30 and the later tests including the high class give 14. The preceding prefix inequality charges \(p+\delta\) once. The remaining outgoing losses and test losses cost at most \(2O\) in total, since the \(y\)'s use the same outgoing budget and additional incoming ranks after 17 do not consume a later generator test.
\[
 a\ge11-p-k,\qquad a\ge10-k+\delta-v\quad(v\le1),\qquad
 G\ge40-p-\delta-2O.
\]
Subtracting the three estimates from \(2L=128-2p-2k-2O\) gives \(3b-a=2L-G-2a\le67+v\le68\).

## Simultaneous bounds

For \(D_d\) counting actual jumps of length at least \(d\), the bounds on \(b+D_d\) at \(d=6,7,9,13,15,16\) are now \(45,43,38,34,32,32\). Each decreases by one. For \(e_{d,t}\) and \(\mathcal E\) as defined in [the preceding calculation](rankcuts.md#the-remaining-ranks), the simultaneous calculation gives
\[
 b\le15+\mathcal E,\quad 3b\le64+\mathcal E,\quad
 a+3b\le76+\mathcal E,\quad 3b-a\le58+\mathcal E,\quad
 b\le24+\sum_{t=16}^{37}e_{5,t}.
\]
Using just the terms of \(\mathcal E\) at \(19,20,25,29,30,34,37\) gives \(3b\le68+\sum e_{d,t}\) on that set. At \(b=25\) these require \(\mathcal E\ge11\), at least seven on the smaller set and at least one direction beyond the fourth Moore differential. None of those later ranks is assumed zero.

Run `python3 -B plane16.py` for the 154 [integer certificates](plane16.json) and the four CSVs. It uses only standard Python. The search option `--generate` also needs C++. Run `python3 -B plane16check.py` with the project inputs for the new matrix argument. The certificates verify the stated linear consequences conditional on the geometric and ledger inputs.

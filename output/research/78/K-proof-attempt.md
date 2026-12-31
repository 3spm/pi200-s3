# Can a degree-202 lift force K to be positive?

**Result.** The calculation gives explicit lifts and sharply reduces the search for a witness. It leaves \(K>0\) open. All 22 integer pairs remain possible under the conditions established here.

This report uses the ordinary tower, chart and comparison hypotheses of [pi200-s3 at b2c61dc](https://github.com/3spm/pi200-s3/tree/b2c61dcc28d97ffba56cc5770a38c1502d3af753). References to steps point to the accompanying proof packet. The letters \(W,Z,X\) denote layers in degrees 202, 201 and 200. A bracketed integer specifies a binary mask, so 6 denotes the sum of units 2 and 4. All obstruction coordinates are binary.

## What would prove the claim

Write
\[
 j=i_{30}-1,\quad p=i_{32},\quad q=i_{34},\quad K=j+p+q.
\]
Let \(C_s(t)\) be the image of degree-202 classes through layer \(t\) in the group through layer \(s\). Step 1 identifies a sufficient condition
\[
 C_{18}(25)\ne C_{18}(34)\quad\Longrightarrow\quad K>0.
\]
Indeed, the same quotient at layer 22 has the same dimension, injects by the connecting map into the plane of [the comparison at 37](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/edge37.md), and maps by \(R\) into a kernel of dimension \(p+q\). Write its coordinates as \((b_*,d)\), reserving \(b\) for the group exponent. A value \(d=1\) forces \(p=1\). A value \((1,0)\) forces \(q=1\). Failure to find a witness here would still leave the possible contribution from \(j\).

The cutoff matters. A lift to 25 may be continued to 30 **with the prefix through 22 fixed**. We may change layers 23 and higher. The comparison gives an obstruction to continuing that prefix through 34. Failure to continue a particular arbitrary choice of the higher layers would not suffice.

## What was proved about the candidates

**For either starting layer 17 or starting layer 18 the exact set of initial masks admitting a lift through 30 is**
\[
 \langle2,4,8,16,32\rangle=\{0,2,4,\ldots,62\}.
\]
These are separate relative statements with all lower layers zero. They give 32 choices at each start, including zero. They do not count independent homotopy classes.

At 17 the test on \(Z_{21}[2]\) excludes unit 1. Units 16 and 32 come from connecting classes. A right product by \(\nu\) supplies 8. For the two remaining units, write \(D\) for a signed scalar entry, using the unshifted pair entry when the interval has height two. Put
\[
\begin{aligned}
x&=uW_{17}[2]+vW_{17}[4],\\
F&=x+u(W_{19}[1]+W_{19}[16]+W_{21}[2])+D(x,Z_{24}[2])W_{20}[1],\\
N&=F+D(F,Z_{25}[32])W_{21}[1].
\end{aligned}
\]
The remaining equations through 25 have matrix
\[
 \begin{pmatrix}A&0\\B&0\\C&D_4\end{pmatrix}.
\]
Each entry equals the difference between two expressions for a single signed label. These are exact polynomial identities. The two expressions agree in every solution of the recorded equations.

| Entry | Label in the verified run | Terms checked |
|---|---:|---:|
| \(A\) | 711937 | 24 |
| \(B\) | 1052375 | 1,068 |
| \(C\) | 1705763 | 7,184 |
| \(D_4\) | 1427929 | 175 |

Thus the matrix vanishes. At 18 the direct tests use 15 input coordinates. Step 3 gives the complete correction formulas and checks all 256 assignments of the eight free bits. Every lift from 18 to 25 extends to 26. Step 1 completes the assertion through 30 at both starts.

## Where a nonzero witness could still occur

**The second coordinate from layer 16 onward reduces to two bits.** Let \(N_2,N_4\) be the two columns of \(N\). The terminal test has equal intermediate rows at \(Z_{22}[2]\) and \(Z_{22}[8]\), with identical exits. The carries cancel. It remains to evaluate
\[
    d_2=D(N_2,Z_{33}[1]),\qquad d_4=D(N_4,Z_{33}[1]).
\]
Here the subscripts specify the input masks. All changes starting at 18 have second coordinate zero. The three generators at 16 are combinations of products and a connecting lift, and the product giving unit 8 at 17 also has second coordinate zero. Thus either displayed bit equal to one would prove \(p=1\). The four earlier polynomial identities alone do not determine these bits.

**The product giving unit 8 at 17 can be removed.** Step 6 reduces its first coordinate to \(cC_\eta\), with \(c\) a bit at layer 25. The signed polynomial for \(C_\eta\) has 5,581 terms. The check in `kappa/eta8.py` proves it equals the sum of the discrepancies for labels 3413547 and 1467492. Hence \(C_\eta=0\). Both coordinates of this product vanish. This concerns the particular product lift. Other lifts on the same starting unit can differ by a lift from 18.

**At 18 only the first tests on units 2, 4 and 32 remain.** Units 8 and 16 are connecting images. On unit 2, Step 5 gives the six-test formula
\[
 b_2=(v,w,1,1,1,1)\cdot\big(D(u)+P D(g)\big),
 \qquad u=W_{18}[2],\ g=W_{21}[1],\ P=D(u,Z_{25}[32]).
\]
Here the six targets in order are \(Z_{27}[2],Z_{28}[2],Z_{28}[4],Z_{30}[4],Z_{30}[16],Z_{31}[2]\), and \(v,w\) are the entries from \(W_{24}[2]\) and \(W_{26}[2]\) to targets four and five respectively.

The fourth entry of \(D(u)\) is a primitive scalar \(e\) with label 2931977. An exhaustive scan of the full tape found that label only in its singleton, its declaration and this entry. Thus \(b_2=e+F\) with \(F\) independent of \(e\). Flipping \(e\) preserves every stored relation. This proves a limitation of that presentation. It does not show that both values are geometrically realizable. The separate signed comparison in Step 7 gives \(b_2+b_4\leq\xi(X_{19}[16])\) with binary addition on the left.

## The remaining matrix

Let \(a_i\) be the first coordinate on the normalized grade-17 lift \(N_i\). The whole obstruction space from starts at 17 or later is the column space of
\[
 \begin{pmatrix}
 a_2&a_4&b_2&b_4&b_{32}\\
 d_2&d_4&0&0&0
 \end{pmatrix}.
\]
Indeed one can subtract the listed representatives in increasing order of their starting layer. The product on 8 and the connecting classes contribute zero, and any remainder starting at 19 vanishes by persistence. Conversely each column is realized by its prescribed lift. A nonzero entry suffices. Rank two would force \(p=q=1\), leaving 10 pairs. If the whole matrix vanishes, earlier starts could still contribute.

## Next calculation

1. Test the two terminal rows against the remaining signed product identities beyond the normalized rows through grade 26. The connecting class extends over the tail, so its two symbols at 26 vanish by [the second and third tests](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/h30r26.md). The check in `kappa/cornerseta.py` obtains all four formal pairs even after those grade-26 rows, the terminal equation on unit 8, and the extra product identity are imposed. These assignments need not satisfy the full system. A contradiction to \(d_2=d_4=0\) would force \(p=1\).
2. For the first coordinate, test the literal lift of \(Z_{18}[128]\) from 33 to 34, allowing all corrections. Step 7 proves that failure forces \(q=1\). Alternatively, an independent comparison involving \(e\) could decide the unit-2 test. Re-eliminating the same recorded equations cannot decide it.
3. Apply the rank implication before projecting the detailed integer rows to pairs. Vanishing on these particular sources has no converse implication for \(K\).

## Effect on the requested pairs

| Assumption | Detailed rows | Distinct pairs |
|---|---:|---:|
| Current constraints | 120 | 22 |
| \(K=0\) | 28 | 12 |
| \(K>0\) | 92 | 16 |
| \(p=1\) | 40 | 15 |
| \(q=1\) | 66 | 16 |
| \(p=q=1\) | 22 | 10 |

A proof of \(K>0\) would exclude \((25,4),(27,3),(28,3),(30,2),(32,1),(33,0)\). A proof of \(p=1\) would additionally exclude \((25,3)\). The audit regenerates all rows and compares them with the repository before deduplication. The \(K=0\) and \(K>0\) projections overlap in six pairs.

## How the work was divided

| Step and assignee | Output used by the next calculation |
|---|---|
| 1. Structural | Prove the implication from a failed extension to a positive incoming rank. |
| 2. Earlysource | Construct early products and connecting classes for layers 15–17. |
| 3. Alpha | Determine the allowable layer-18 inputs and all correction terms through 26. |
| 4. Joint22 | Check the shared signed diagram and make its entries available to the subsequent tests. |
| 5. Rho18 | Compute the six first-coordinate tests and account for carries. |
| 6. Theta19 | Compute the product obstructions, including the coefficient on the product giving unit 8. |
| 7. Xi | Use the comparison map to remove extendible images and constrain the remaining first coordinates. |
| 8. Kappa | Verify the polynomial identities, identify the free scalar and test simultaneous vanishing. |
| 9. Degree199 | Audit the rank implications and recompute the projection to pairs. |

The grade-17 calculation combines Steps 1–4, 6 and 8. The obstruction matrix then combines that result with Steps 5 and 7. Step 9 gives the conditional counts.

## Verification and scope

Nine agents worked on assigned stages of one argument. The shared diagram was a previously saved full signed solve. The input was matched byte for byte to the pinned generator, and the indexes, primary arrows and comparison checks were verified. A smaller signed diagram for Step 6 was regenerated. The packet includes mathematical notes, scripts, replay logs, the 120-row CSV and rebuild instructions. The large tape and public checkout are excluded. These are computational checks with accompanying mathematical arguments, without formal proof-assistant verification.

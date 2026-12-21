# A nine-cell test and the third incoming rank at filtration 26

**Claim.** Under the project's tower and comparison hypotheses, the third differential from \(U(201,23)\) to \(U(200,26)\) has rank at least three. Its image contains the independent directions with masks \(1,4,8\). The earlier ledger paid for two directions. Thus \(i_{26}\ge1\), which eliminates 24 of the previous 846 pairs.

Here \(U(n,s)\) denotes the ordinary second page for maps from the sphere of absolute dimension \(n\) to the three-sphere. All groups are at 2. For a finite spectrum \(K\) write \(K(n,s)\) for the analogous page with source \(\Sigma^n K\). For two-cell sources only, use the project's convention of indexing by **top degree**. Thus \(M(N,s)\) uses \(S^{N-1}\cup_2 e^N\) and \(C_\sigma(N,s)\) uses \(S^{N-8}\cup_\sigma e^N\). Masks represent binary vectors, starting at 1. For two cells the top bits come first. All vector additions are over \(\mathbb F_2\).

We use the [ordinary and mixed chart hypotheses](../source/batch_20261215/transfer/PROOF.md), the [finite-source comparison](../source/bockstein_20261214/right_agent/right_source.md) for the suspended sources studied below, and the stable chart data of [Lin, Wang and Xu](https://zenodo.org/records/14875701). In particular the minimized diagonal tensor presentation must compute the primary groups and satisfy the necessary secondary equations for these sources. The [finite-range pairing](pairing.md) applies to a Moore space in the intermediate position as explained in §4. All calculations have finite support in the listed ranges. The checks below verify the finite algebra. They do not certify those geometric comparison premises.

## 1. A general test on three consecutive pages

Let \(S^0\xrightarrow{i}W\xrightarrow{j}V\) be the cofiber sequence of a bottom cell, split on taking graded mod-two cohomology. Write \(A,B,C\) for the filtered mapping objects out of \(S^0,W,V\), respectively. Thus the direction is \(C\to B\to A\) and the first page gives a short exact sequence of complexes. Put \(D=d_2\), and let \(\delta\) denote the primary connecting homomorphism
\[
 A(n,s)\longrightarrow C(n-1,s+1).
\]
It is the map of the long exact sequence of the first-page complexes. Assume the ordinary first differential vanishes, as in the project's minimal ordinary tower. Suppose \(Dx=0\) and \(x\in A(n,s)\) lifts to \(w\in B(n,s)\) on the second page. Choose any \(v\in C(n-1,s+2)\) with \(j^*v=Dw\). Then
\[
                    Dv=\delta(d_3x) \pmod{\delta D A(n,s+1)}.       \tag{1}
\]
In our calculation the modulus is zero. In particular it is legitimate to choose one linear section of \(j^*\) on its image. An inverse of \(j^*\) is unnecessary.

**Proof.** Use relative intervals \([p,q]\) retaining layers \(p\) through \(q\). The cofiber sequence gives the mapping fiber sequence on every such interval. Homotopy groups in this proof are abelian and all connecting signs disappear on the displayed pages.

Choose a representative of \(x\) through \(s+2\) and of \(w\) through \(s+1\). Arrange agreement on \(A\) through \(s+1\). They agree on layer \(s\), and the difference comes from a single \(A\) layer at \(s+1\), which lifts to the corresponding \(B\) layer. Applying the mapping connecting map to the representative of \(x\) gives a class on \(C_{[s,s+2]}\) supported on \(s+2\). Its leading representative \(v_0\) maps to the obstruction of \(w\) at \(s+2\). Explicitly, take the boundary for the lifting problem with the prescribed \(B\) lift on \([s,s+1]\) and prescribed restriction to \(A\) on \([s,s+2]\). Its fiber is the single \(C\) layer at \(s+2\). Forgetting the restriction gives the usual \(B\) obstruction, and forgetting the lower lift gives the connecting map to \(C_{[s,s+2]}\).

Compute the obstruction to extending this latter connecting class through \(s+4\). By the two boundary maps of the diagram of fiber sequences it is the mapping connecting image of the obstruction of \(x\) in \(A_{[s+3,s+4]}\). The latter has leading symbol \(d_3x\). On any single layer the mapping connecting map is zero. On two layers its image is supported on the second layer and given modulo first boundaries by \(\delta\) of the leading symbol. This follows by lifting the first symbol to \(B\) and taking its first differential. Thus the obstruction on \(C\) vanishes at \(s+3\) and equals \(\delta(d_3x)\) at \(s+4\) modulo first boundaries. Computing the same obstruction on the representative supported at \(s+2\) gives \(d_1v_0=0\) and \(Dv_0\). These computations agree by the inclusion of the shorter relative interval, which is the identity on the two obstruction layers.

Finally \(v-v_0\in\operatorname{im}\delta\) by exactness on the second page. On a class at \(s+1\) the same two-layer argument, starting with a lift through \(s+2\), gives \(D\delta=\delta D\). This proves (1) and accounts also for the usual second-boundary ambiguity of \(d_3x\).

## 2. Construction of the finite spectrum

Use the stable cofibers \(M=S/2\) and \(C_\nu=S^0\cup_\nu e^4\), with inclusions and pinches \(i_M,p_M,i_\nu,p_\nu\). Suppress compatible suspensions in products. We construct \(W\) with a single cell in degrees
\[
                   0,\ 2,\ 3,\ 4,\ 5,\ 6,\ 7,\ 10,\ 11 .
\]
The nonzero squares of power-of-two degree are precisely the following edges, in the cohomological direction.
\[
\begin{array}{c|l}
 Sq^1 & 2\to3,\ 6\to7,\ 10\to11\\
 Sq^2 & 0\to2,\ 4\to6,\ 5\to7\\
 Sq^4 & 0\to4,\ 6\to10,\ 7\to11\\
 Sq^8 & 2\to10,\ 3\to11 .
\end{array}
\]
All further Steenrod operations follow from the Adem relations.

Use the classical brackets and their indeterminacies in [Isaksen, Stable stems, Table 19](https://arxiv.org/pdf/1407.8418#page=119), with the low stable groups and their products. In particular
\[
 \langle\nu,\eta,\nu\rangle=\{\epsilon+\eta\sigma\},\quad
 \langle\eta,2,\nu^2\rangle=\epsilon+\langle\eta\sigma\rangle,\quad
 \mu_9\in\langle\eta,2,8\sigma\rangle .
\]
The reversed brackets follow by stable duality. We use \(\pi_8^S=\langle\eta\sigma,\epsilon\rangle\) elementary, with the generators in Adams filtrations two and three, and \(\pi_9^S=\eta\pi_8^S+\langle\mu_9\rangle\). The degree-nine relation \(\nu^3=\eta^2\sigma+\eta\epsilon\) is also recorded in [Isaksen, Table 34](https://arxiv.org/pdf/1407.8418#page=130).

Choose \(\bar\eta:\Sigma M\to S^0\) extending \(\eta\). The coextensions \(t:S^7\to M\) of \(\nu^2\) differ by \(i_M\sigma\), since \(\pi_7^S/2\) has order two. Exactly one has nonzero \(Sq^8\) on its bottom attaching coefficient, by the Hopf invariant of \(\sigma\). Take this \(t\). The other coextension has Adams filtration at least two. Indeed both induce zero on ordinary mod-two cohomology and the possible primary extension from the 1-cell across a gap of seven is decomposable with no intermediate cell. If the bottom \(Sq^8\) is zero the entire module extension splits. Thus composing the other choice with \(\bar\eta\) gives the member of filtration at least three in the bracket. Consequently
\[
                     \bar\eta\,\Sigma t=\epsilon+\eta\sigma .
\]

Extend \(t\) to \(T:\Sigma^7 M\to M\), possible since \(2t=i_M\eta p_M t=0\). The top attaching coefficient of \(T\) also has nonzero \(Sq^8\). Here is the compatibility check. Write \(u=p_MT\), so \(u\) extends \(\nu^2\). The two composites with \(\eta_M=\eta\wedge 1_M\) have unique forms
\[
                     \eta_M t=i_M A,\qquad u\eta_M=Bp_M
\]
with \(A,B\in\pi_8^S\), because \(\eta\nu^2=0\) and \(2\pi_8^S=0\). Comparing \(2T\) on source and target gives \(i_M A p_M=i_M Bp_M\). The inclusion is injective on \(\pi_8^S\), and precomposition by \(p_M\) is injective on \(\pi_8 M\). For the latter, \(p_M z\in\langle 8\sigma\rangle\) for \(z\in\pi_8 M\), so \(2z=i_M\eta p_Mz=0\). Therefore \(A=B\). The suspended dual of \(t\) has precisely this value of \(B\). Changing that extension by \(\sigma p_M\) changes \(B\) by the nonzero \(\eta\sigma\). It follows that \(u\) agrees with the dual of \(t\). Duality preserves the coefficient of the indecomposable \(Sq^8\) here because the conjugate differs by decomposables acting trivially across this gap in the three-cell cone.

Set \(B_0=C_\nu\vee S^5\), \(L=\Sigma M\vee\Sigma^5M\). Define \(f:L\to B_0\) by the matrix
\[
                 f=\begin{pmatrix}i_\nu\bar\eta&b\\0&\eta p_M\end{pmatrix}.
\]
Here \(b:\Sigma^5M\to C_\nu\) lifts \(\bar\eta\) on the 4-cell. The obstruction is in \([\Sigma^5 M,S^1]\), zero by \(\pi_4^S=\pi_5^S=0\). Put \(g:\Sigma^8M\to L\) equal to the column with entries \(\Sigma T\) and \(\nu\wedge1_M\). On the bottom sphere of its domain the first component of \(fg\) is
\[
 i_\nu(\epsilon+\eta\sigma)+b i_M\nu=0 .
\]
Indeed \(b i_M\) lifts \(\eta\) to \(C_\nu\), so its product gives the inclusion of the unique bracket \(\langle\nu,\eta,\nu\rangle\). The second component vanishes by \(\eta\nu=0\). Thus \(fg\) factors through \(S^9\).

Every map \(S^9\to B_0\) factors through the first column of \(f\). The \(S^5\) component vanishes and \(i_\nu\) is onto in degree 9 because \(\pi_5^S=0\). The map \(\bar\eta:\pi_8 M\to\pi_9^S\) hits \(\eta\pi_8^S\) by restriction, and hits \(\mu_9\) modulo that subgroup by lifting \(8\sigma\) and using the third bracket. Correct \(g\) in the first column by such a map through the top pinch. This keeps the bottom restriction of \(T\), hence also its upper \(Sq^8\) by the compatibility check, and makes \(fg=0\).

Let \(E\) be the cofiber of \(f\). Lift \(\Sigma g\) to a map \(\Sigma^9 M\to E\) and take its cofiber \(W\). The first seven cells and their squares follow from \(f\). The quotient by \(B_0\) is the cofiber of \(\Sigma g\), giving both \(Sq^8\) edges and the two upper \(Sq^4\) edges. There are no additional power-of-two gaps from cells of \(B_0\) to the last two cells. The maps involved are stable maps on these small finite spectra. Their suspensions in the stated dimensions lie far inside the stable range.

## 3. The numerical test

Let \(V=W/S^0\), and take \(x=8\in U(171,21)\). It satisfies \(Dx=0\), and \(D U(171,22)=0\). In the raw first-page cochain of \(W(171,21)\), use masks \(8,2,20\) on the cells \(0,5,6\), respectively, with zero elsewhere. Its first differential vanishes. Denote the resulting lift \(w\) of \(x\) by its reduced mask 2120.

In the bases of [cells.py](grade26/cells.py) the columns of \(j^*:V(170,23)\to W(170,23)\) are
\[
       0,1,4096,0,2,4,8,16,32,64,128,256,512,1024,2048,4096,4096 .
\]
The connecting columns from \(U(170,24)\) into \(V(169,25)\) are
\[
                      16,32,16520,262208,524424,0,1.
\]
Let \(h\) read the coefficient of mask 1 in this target. Thus \(h\delta\) reads exactly the bit of weight 64.

The [secondary calculation](grade26/secondary.py) proves these statements, numbering coordinates from 0.

* In \(Dw\) coordinate 0 equals one and coordinates 3, 10 and 13 vanish.
* In \(hD\) on \(V(170,23)\) all coefficients vanish outside \(1,6,13,15,16\).

Each scalar statement is checked as a literal sum of the emitted equations. The two calculations use 580 and 1,398 distinct rows, respectively. They leave all free coefficients unassigned. The indicated projection allows a preimage \(v\) of \(Dw\) with coordinate 1 equal to one and coordinates \(6,13,15,16\) zero. Use coordinate 2 to supply the possible mask 4096. The only contribution to \(hDv\) is therefore \(hD\) on the second basis vector of \(V(170,23)\).

This vector is the cochain supported on cell 10 with ordinary mask 8. It comes from the quotient onto the top Moore pair. At \(M(181,23)\) it has raw mask 128. Its second differential is the pure top 4 at \(M(180,25)\). Pulling back to \(V\) gives mask 1, as that reduced vector is precisely the cochain on cell 11 with ordinary mask 4. Hence (1) gives
\[
                         [64]\,d_3 U(171,21)[8]=1.                \tag{2}
\]
Here the leftmost bracket denotes a coordinate functional. No bit of an unspecified second boundary has been fixed.

## 4. Carrying the sign to degree 200

In the finite pairing proof replace the sphere in the intermediate position by a suspended \(M\). Namely a representative of the left class on a layer is now a map out of that finite spectrum. Smash it with the indicated powers of the unit fiber \(I\) and compose with the right class. The shifts on the target tower are unchanged. Its primary comparison uses a free resolution of \(H^*M\) in place of the sphere resolution. This is the same lifting argument on free generators. The Cartan and primary identifications used here are the project's finite-source identifications. The cells and filtration shifts below are all inside the range of [the pairing proof](pairing.md). In particular a right class with zero second and third differential suffices. A permanent cycle is unnecessary.

Take the second cycle \(u=66\) at \(M(170,20)\). Precomposition with the coextension of \(\eta\) takes it to \(x\). In the raw basis \(1,2,4,8,16,64,128\) at \(M(169,23)\) the corresponding columns are \(0,64,32,0,8,16,0\). The incoming second boundaries have bit 2 zero. Equation (2) forces
\[
                         [2]\,d_3 u=1 .
\]

Use a right class of filtration 4 from the Moore source of top degree 203 to the Moore space of top degree 170. Its stable entry, by \(DM=\Sigma^{-1}M\), is \((34,4)\) for \(M\wedge M\). Both basis directions are third-page cycles. The chart levels are 9000 and 9987 with no differential value and there are no incoming second ranks here. The latter high level allows later uncertainty. The [independent product calculation](grade26/right.py) gives a basis with product columns on \(u\) equal to 64 and zero, respectively. On the seven target basis vectors above the first product has columns \(0,4,0,0,0,0,0\), and the second gives all zeroes. Use the first product. The result is
\[
                         d_3 M(203,24)[64]=[4]\quad \text{modulo second boundaries}.
\]
Bit 4 vanishes on every second boundary in \(M(202,27)\). Precomposition with the extension of \(\eta\) sends \(U(201,23)[4]\) to this source 64. Its columns out of \(U(200,26)\) are \(0,2,4,0\). Thus the new ordinary third image has bit 4 set.

## 5. Separating the two ranks already used

The [earlier transfer](../source/batch_20261215/transfer/PROOF.md) gives the paid columns on masks 1 and 16 in \(U(201,23)\). They are \(1\) and \(8+q\,4\) with \(q\in\mathbb F_2\). Indeed the finite chart has the second of these with the coefficient of 8 equal to \(p_{2257}\), which that proof sets to one. Therefore knowing only the newly forced coefficient of 4 would be insufficient.

Use the right class of filtration 3 from the \(\sigma\) cofiber with top 201 to the Moore space with top 174. Its stable entry is \((28,3)\) for \(M\wedge C_\sigma\), by dualizing the suspended \(\sigma\) cofiber. This entire entry is one-dimensional and permanent. Its cochain is on the bottom of the right source. The independent free resolution gives the following products.

| Left group | Input masks in order | Images in the \(\sigma\) cofiber |
|---|---|---|
| \(M(174,20)\) | \(1,2,8,16,32\) | \(0,4,0,0,0\) |
| \(M(173,23)\) | \(1,2,4,8,16,32,64,128,256\) | \(8,0,0,0,0,0,0,0,0\) |

The source 2 is a second cycle. All possible third images of this cycle in the unspecialized mixed chart have zero bit 1, including every allowed second-boundary change. The two product rows give \(d_3 C_\sigma(201,23)[4]=0\). The pinch takes \(U(201,23)[4]\) to this class. On \(U(200,26)\) the pinch columns are \(1,2,0,8\), and no second boundary on the cofiber has bit 8. Thus the new ordinary third image has zero bit 8. In the ordinary chart its only possible components have weights 4 and 8, and there are no incoming second boundaries.

The three columns, on \(1,4,16\), are now
\[
                      1,\quad 4,\quad 8+q\,4 .
\]
They have rank three for both values of \(q\). No fourth differential, hidden extension or extra loss from this same calculation is counted again. The [jump ledger](../source/batch_20261215/transfer/jumps.md) permits \(i_{26}\ge1\), reducing the remaining grade-26 allowance from two to at most one.

## 6. Verification

Run these commands from the root of the verification package.

    python3 -B proofs/grade26/secondary.py
    python3 -B proofs/grade26/transfer.py source
    python3 -B bounds.py

The secondary replay starts with the compressed ordinary resolution window in admissible words. The Cartan formula and the displayed squares of \(W\) give the cochain coefficients. For a word the algorithm sums over all ways to split the leftmost square between the free Steenrod algebra factor and the cell. In the dual diagonal tensor basis the contraction uses the original action on the source. Unit pairs are eliminated one at a time. The script checks the truncated square of the differential, the dimension and first-cycle conditions on the surviving cochains, and the displayed changes of coordinates. It uses operation degrees through 15 after contraction, and therefore needs at most 26 before contraction. It includes the adjacent degrees and levels needed to check both ends of the retained band. The ordinary differential window uses the same enumeration as the earlier admissible-word checks.

The product replay begins with the free resolution of the Moore cohomology module. In filtration zero the augmentation is an isomorphism in degrees zero and one. At every higher step it adds a basis of the kernel modulo the submodule generated in smaller degrees. It lifts the left cochain through these differentials. The operation on the upper cell is read from the coefficient of \(Sq^1\) or \(Sq^8\), respectively. All lifting equations are checked. The stable rows are read from the bundled reference databases, with only ranks and whole bidegrees used for the comparison.

The optional extraction check is **python3 -B proofs/grade26/regenerate.py PATH** where PATH contains the original dg17.bin through dg28.bin. This checks the archived words and the hashes of the larger original files.

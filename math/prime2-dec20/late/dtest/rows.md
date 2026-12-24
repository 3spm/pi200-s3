# Fourth-layer support and surviving subgroups

Use the ordinary Goodwillie layers and hypotheses of **moore_layers.md**. Write \(D=W^1(4)\), \(E=W^1(5)\). The finite calculation evaluates the normalized relative bar for \(H^*D\) over \(\mathcal A(3)\), following the supplied **work/higher/lower/perturb.md** and **stage.md**, §5. The common word degree is \(t=n+s+7\) at stem \(n\) and stable filtration \(s\). Each output has columns \(s,t,n,N,O,I,N-O-I\), with \(N\) the rank after the prefix cancellations and \(O,I\) the two reduced ranks. These are primary ranks.

## Reproduction

The implementation uses the originals **work/higher/fifth.cc**, **work/higher/lower/bar.cc**, **work/higher/lower/perturb.cc** from the historical work-log archive. The local copy increases the resource cap in the last file. The compressed-column variant in **bits.cc** uses the same prefix and transfer calculations with larger caches. **barbits.cc** includes **bitrank.inc** in place of the final sparse rank accumulator. Assign each encountered coordinate a distinct integer, maintain a pivot at the highest set coordinate, and store the pivot by indices when sparse or by packed words otherwise. Each reduction clears that coordinate without changing the column modulo prior columns. The two implementations agree on the overlapping filtration-eight row. An independent randomized comparison with a sparse reducer is in **testbits.cc**. From this directory, with **fifth.cc** one level above, run

~~~sh
clang++ -O3 -std=c++17 perturb.cc -o perturb
./perturb 4 2 3 207 2 208 3
./perturb 4 2 3 214 11 213 10 212 9 211 8
clang++ -O3 -std=c++17 bits.cc -o bits
./bits 4 2 3 211 8 210 7 209 6
clang++ -O2 -std=c++17 testbits.cc -o testbits
./testbits
python3 -B verify.py
~~~

Degree \(n=198\) has dimensions zero at \(s=2\), one at \(s=3\). The existing results in **work/higher/lower/aggregate.md** and **stage.md** give \(0,2,5\) for \(s=0,1,4\) respectively. These dimensions allow effective incoming losses to the tail \(F^5\pi_{197}D\) of at most five, even before considering the last layer, as follows.

The three-dimensional subspace of \(E_2(D;198,4)\) coming from \(E_2(B_4;199,3)\), \(B_4=\Sigma^{-2}S^3(4)\), has zero second differential. Here the map is induced by the connecting morphism \(\Sigma^{-1}B_4\to D\) with filtration shift one from the short exact cohomology sequence in the aggregate calculation. The source's second target \(E_2(B_4;198,5)\) is zero by **stage.md** §7. Equivalently lift the connecting morphism once in the stable Adams tower, then smash with each successive Adams stage. Its effect on the primary page is the Ext connecting homomorphism because the cofiber exhibits the module extension. Naturality gives the claimed zero differential. No later differential from row four can hit the stem-197 diagonal, which stops at six. The other two independent row-four directions cost at most two. The earlier sources in rows one and three cost at most \(2+1\).

One of these losses is unavailable if the next attaching map from \(\pi_{198}D\) onto \(\pi_{197}E\) is nonzero. Let \(u\) be its rank, zero or one. The map kills \(F^2\), by the two-grade argument in **work/higher/lower/aggregate.md** §2, or by naturality with the circle attachment since \(E_{197}\to(A_5)_{197}\) is injective. Hence \(u\) linearly independent filtration-one sources must survive. The total incoming loss to the tail is at most \(5-u\).

## Consequence for the aggregate fiber

Let \(\mathcal K=\operatorname{fib}(T_5\to T_3)\), and \(r\) the rank of the ordinary stable second differential from \(D(197,5)\) to \(D(196,7)\). The computation above eliminates rows 8 through 11 of \(D(196)\). Larger rows are excluded by \(196+s\ge23+16s\) on a possible generator. Thus there is only this one outgoing differential on the last two rows of \(D(197)\). It has rank at most one, since three of the four classes in row five come by the shifted connecting morphism from the three permanent \(B_4(198,4)\) classes, by the same primary exact sequence and the sphere-layer calculation in **stage.md** §7.

The two rows have total dimension six. Subtracting incoming and outgoing ranks gives
\[
 \ell F^5\pi_{197}D\ \ge\ 6-(5-u)-r =1+u-r.
\]
All these elements admit order-two lifts in \(\pi_{197}\mathcal K\) by the high Moore extension argument. Indeed the lift through the fifth stage takes place over the pullback to the fourth layer. The subgroup in \(\pi_{197}\mathcal K\) coming from \(\pi_{197}E\) independently has rank \(1-u\). Consequently
\[
 \dim\pi_{197}\mathcal K[2]\ \ge\ 2-r.
\]
The class group after projection to \(X\) is subject to the entire incoming image of \(\pi_{198}T_3\). If that image has elementary rank \(w\), this argument alone guarantees at least \(\max(0,2-r-w)\) independent order-two directions in \(X\) with zero projection to \(T_3\). In general \(w\) is not known. No assumption that the earlier attaching maps vanish is used.

## An independent count using the first two rows of a truncated tower

Set \(q=\sum_{f\ge6}\dim E_2(D;196,f)\). There is a second estimate
\[
             \dim \pi_{197}\mathcal K[2]\ \ge\ 5-q.
\]
Take a minimal stable Adams tower for \(D\), with stages \(D_j\), and put \(Z=\pi_{197}D_4\). The group is finite by convergence and finite support. The first page of the minimal tower is already the ordinary second page, with zero first differential. This follows by realizing the successive minimal free covers of the cohomology modules by maps into products of shifts of \(H\mathbb F_2\). Passing to fibers realizes the kernels up to shift, and minimality gives zero scalar differential. A map of this tower to the universal stable Adams tower over \(D\) exists by successive lifts along the homology-null transitions. In particular an extension at the minimal fourth stage supplies an extension in the universal fourth stage.

The two first rows in the truncated sequence at stem 197 have dimensions 3 and 4 by the archived layer table. No incoming differential reaches these two rows within the truncated sequence. Their outgoing targets have aggregate capacity \(q\). Consequently the quotient of \(Z\) by its filtration-six subgroup has length at least \(7-q\). It is elementary since the product \(h_0\) out of row four vanishes and doubling always raises filtration. Hence \(d Z[2]=d(Z/2Z)\ge 7-q\).

The kernel of \(Z\to\pi_{197}D\) has length at most \(3-u\). Indeed extend the minimal tower one stage at a time toward index zero. At a step \(D_{j+1}\to D_j\) the kernel is an image of the layer group \(\pi_{198}(D_j/D_{j+1})\). For \(j=0,1,2,3\) those source dimensions are \(0,2,0,1\). In the second row \(u\) independent symbols already lift to \(D_1\) by the nonzero-attachment criterion above, so these cannot enter the kernel. This counts all differentials that cross the truncation, including hidden cancellations.

It follows that the images of \(Z[2]\) in the ordinary layer have rank at least \(4+u-q\). Each admits a Moore extension at stage four, so they all lift to order-two classes in \(\pi_{197}\mathcal K\). The independent image from \(E\) contributes \(1-u\), proving the estimate.

## Checked effect

The filtration-seven fourth-layer rank is zero. The reduced counts were \(25{,}371-22{,}891-2{,}480=0\) across \(415{,}796\) prefixes. Thus \(r=0\), and **the aggregate fiber contains at least two independent order-two classes**. This raises the aggregate rank floor from one in **work/higher/lower/aggregate.md**. The required lifting filtration at the preceding layer \(C\) drops from 13 to 8, since the support ceilings at stems 196 and 197 of \(D\) are now both at most six. This exposes 60 primary dimensions at \(C\) to the lifting test. The order-two extension and incoming-image tests remain necessary.

The filtration-six dimension is one, with \(27{,}996-24{,}860-3{,}135=1\) across 440,151 prefixes. Reversing the order of prefix enumeration gives the identical reduced ranks. Thus \(q=1\), so the stronger estimate yields
\[
 \boxed{(\mathbb Z/2)^4\ \subseteq\ \pi_{197}\mathcal K.}
\]
In particular \(G\ge 5-w\) where \(w=d(\operatorname{im}(\pi_{198}T_3\to\pi_{197}\mathcal K)[2])\), using the separate height-one summand. To improve \(G\ge3\) by this last inequality alone needs \(w\le1\). The simultaneous formula in **moore_layers.md** also allows contributions at stages two and three.

For the check in reverse order run

~~~sh
clang++ -O3 -std=c++17 reverse.cc -o reverse
./reverse 4 2 3 209 6 210 7 210 6 209 5 208 4
~~~

## Product check by a two-dimensional coefficient module

The sharper bound uses \(h_0:E_2(D;197,4)\to E_2(D;197,5)\). The coefficient calculation is a second way to verify the input. Work on the homological relative bar. Give the trivial right module a two-cell extension with basis \(e,b\) in degrees zero and one, where \(eSq^1=b\) and all other positive generator actions vanish. The associated connecting homomorphism on Tor is dual to the \(h_0\) product. At fixed word degree \(t\) the augmented differential in homological degree \(s\) is a block matrix
\[
 \begin{pmatrix}d_{s,t}&0\\ \lambda&d_{s,t-1}\end{pmatrix}.
\]
Subtracting the two diagonal ranks from its rank gives the rank of \(\lambda\) on the first kernel modulo the second image. It annihilates the primary boundaries because the block differential squares to zero, so this is exactly the product rank.

The implementation takes the right-coefficient transfer of the supplied **hbar.cc** and applies the triangular prefix elimination used in the ordinary calculation. Order the primary prefixes first, followed by the coefficient-shifted prefixes. Thus the extra terms from \(e\) to \(b\) are strictly off the diagonal, even when the prefix itself is unchanged. Pure suffix blocks are identical to the ordinary ones in their respective degrees. Their pivot-rank corrections cancel in the subtraction. The program eliminates complete lifted columns, including the off-diagonal entries, before taking ranks of the two residual blocks. For a control in filtration two the same procedure must recover the nonzero known product.

~~~sh
clang++ -O3 -std=c++17 colored.cc -o colored
./colored 1 2 3 206 2 209 5
~~~

The output columns are the target filtration, total word degree, degree of the operation, the two reduced diagonal ranks, the reduced full rank and their difference.

At \((s,t)=(2,206)\) this gives \(170-80-89=1\) for the control. At \((5,209)\) it gives \(42{,}613-22{,}034-20{,}579=0\), verifying the required zero product. The reverse run gives the expected fourth-layer dimensions \(3,4,2\) in stem 197 and filtrations four through six.

## Incoming rows zero and one

The first two rows can be read without running the long prefix calculation. **early.cc** evaluates the pure suffix complexes of lengths zero and one in word degrees \(204,205,206\). It prints each word degree, the two dimensions and the two adjacent bar ranks. The zero filtration row in stem 198 uses degree 205 and is zero. Filtration one in stem 198 uses degree 206 and has dimension two. The degree-205 first row has dimension one, as used in the product control.

~~~sh
clang++ -O3 -std=c++17 early.cc -o early
./early
~~~

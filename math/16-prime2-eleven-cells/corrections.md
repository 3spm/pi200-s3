# Secondary operations on the eleven-cell detector

Use the basis and subcomplexes of [the geometric construction](geometry.md). For the stable Moore target write $D_2$ for the actual second differential. This note computes
$$
 \lambda D_2: E_2(V;193,15)\longrightarrow\mathbb F_2,\qquad
 \lambda=(f[9],I[15],J[44])
$$
on the five cochains below. Bracketed numbers are decimal masks. The signed secondary matrix alone needs a correction on one of these cochains.

## Comparing the two nullhomotopies

Use the stable matrix track equivalence, binary lift $\sigma$, and right-linear section $u$ of the project's signed model (archive files `work/differentials/tracks.md`, §§2–5, and `bockstein_20261214/R_secondary.md`). Write
$$
 \mathcal A(b,z)=b\,u(z)-u(bz),\qquad \pi z=0,
$$
where $\pi:D_0\to\mathcal A_2$ is reduction to the Steenrod algebra. This expression is an operation in the shifted Steenrod algebra.

Let $x:X\to H_0$ be a map of a finite spectrum to a finite product of shifted mod-two Eilenberg–Mac Lane spectra. Fix a linear test $L$ on loops of maps from $X$ to another such product $H_2$. Take a column $A=(a_i)$ and row $B=(b_i)$ of lifted matrices through a product of intermediate factors. Suppose
$$
  \pi(BA)=0,\qquad A x\simeq 0,\qquad L B_*=0\text{ on loops}.
$$
The last two conditions can be tested factor by factor. Write $F(\sum_i b_i\mid a_i)$ for the tested difference of the two null tracks
$$
  u(BA)x \quad\text{and}\quad B N,
$$
where $N$ is any null track of $Ax$. The loop condition makes the result independent of $N$. The notation means that the lifted matrices and tracks are first realized by the track equivalence on products of shifted Eilenberg–Mac Lane spectra. The first null includes the composition track from the realized composite to the realization of $BA$. Only then do we precompose with $x$. Thus no algebraic model of tracks out of $X$ is needed.

Here are the rules used in the calculation.

1. A change of intermediate factorization $(B G)\mid A\leftrightarrow B\mid(G A)$ preserves $F$ when both expressions meet the hypotheses. In a larger sum apply the change on just that block, with the identity on the others. Choose $G N$ for the new null, including the composition track on $GA$. The null from $u(BGA)$ is the same on both sides by coherence of composition, and the other null is the same by associativity of pasting. In particular use a diagonal or fold at the intermediate object to combine terms with the same right or left factor, respectively. A term with a literal zero on either side may be dropped, using zero normalization and the constant null for a zero first arrow.
2. Values add on complete relations. First send the two outputs to separate summands and then fold them. The section commutes with this fold by additivity, and both nulls project to the corresponding ones for the individual relations. The induced map on loops adds their values. This argument uses only structural matrices and their composition tracks.
3. Changing a left factor by $z$ of reduction zero has no effect. Indeed the extra relation $z\mid a$ has zero value by pasting $u(z)$ along the chosen null of $a x$, using $u(z)a=u(za)$. Changing a right factor by $z$ of reduction zero adds $L\mathcal A(b,z)x$, since for $b\mid z$ we may use $u(z)x$ as null. In particular two identical terms cancel by combining their **left** factors.
4. For binary lifts $b,c,a$ with $a x\simeq0$ and $L b_*=0$ on loops,
$$
 F\left(b\mid\sigma(\pi(ca))+\sigma(\pi(bc))\mid a\right)
 = L\mathcal A(b,ca-\sigma(\pi(ca)))x.                 \tag{1}
$$
Before replacing products by binary lifts the relation $b\mid ca+(-bc)\mid a$ gives zero. Apply rule 1 to the column $(c,1)^t$ and row $(b,-bc)$ whose product is literally zero in $D_0$. Then use rule 3. This accounts for the minus sign before reduction, and loops have exponent two.

These rules work for columns with several outputs. When adding rows of (1), expand a sum on the right only into distinct, individually null Milnor terms, so that their sum is already the binary lift. Then **group by common right factors and add the full left columns**. This uses the loop condition on each whole column throughout. In particular the components of $U$ in the last table need not separately annihilate loops.

## From a cochain to paths

Use the two primary arrows $b_1,b_2$ and two-step track $u(b_2 b_1)+\mathsf V$ in the same coordinates. Write the cochain as $C x$, where $x$ lists its cohomology generators and the scalar matrix $C$ inserts them into all their indicated factors. The two-null formula for the second differential gives
$$
 L D_2(Cx)=L\mathsf V C x+F\left(\sum_i (b_2)_{-,i}\mid (b_1 C)_{i,-}\right).
$$
Indeed the starting null of the two-step composite is whiskered by $C$, and $u(b_2b_1)C=u(b_2 b_1 C)$. The other null comes from the first lift. The cycle condition is $b_1 Cx\simeq0$, and the loop condition says exactly that the test kills first boundaries. This formula allows repeated scalar entries in $C$. At the contributing intermediate factors below no two equal Milnor terms on the same input cell are added in $b_1 C$.

If an output has no two-arrow paths from any of the selected input factors, its correction vanishes. We can choose the first null on the support of the first arrow and the constant null elsewhere. The composite of the restricted row and column is literally zero. This proves in particular that the single-coordinate tests on $Y,S^{-1}_t$ and $f[1],f[8]$ on $W$ in `detector.py` use just the signed entries. The same null can be used before separating the output tests for $\lambda$.

For the remaining paths, project a chosen difference of nulls to a tested output, then restrict to the subcomplex supporting its cohomology test. This computes the original scalar by naturality. On the restriction we may choose the representative for $x$ with absent cohomology classes literally zero, since a homotopy of $x$ pastes into both nulls. Factor through the supported input coordinates using the scalar inclusion and right-linearity of $u$. The restricted loop condition is checked below before choosing a different null. Thus there is no need to assume that the separated tests kill every first boundary on the full source.

## Which rows need a correction

Write $1,2,3,64,65,66$ for the Milnor operations dual to $\xi_1,\xi_1^2,\xi_1^3,\xi_2,\xi_1\xi_2,\xi_1^2\xi_2$, respectively. The symbol $0$ in an operation slot is the unit, dual to the constant monomial. A missing term denotes zero. For the three relations
$$
 R_P=64\mid 2+2\mid64,\qquad
 R_Q=64\mid 3+2\mid65,\qquad
 R'_Q=64\mid64
$$
use respectively $(x,L)=(D,I^*),(c,J^*),(c,J^*)$ on the indicated subcomplexes. A superscript star denotes the test on the top cohomology, after the one-degree loop shift.

The primary matrices in the stable Moore calculation give the following paths. The only relevant intermediate rows, in unshifted Moore coordinates as in `detector.py`, are
$$
 p=(197,16,6),\quad p'=(197,16,7),\quad
 q=(198,16,1),\quad q'=(198,16,5).
$$
For the base input below, output mask 4 on either $I$ or $J$ has paths through $p,q$ with left factors $64,2$, respectively. The right factors are the rows $((3+64)c+2D)$ and $(65c+64D)$. For the last input below keep just the terms on $D$. For the penultimate input the paths at output mask 4 on either top cell are through $p,p'$ with identical factors $64\mid3$ on $c$, and at mask 2 on $I$ through $p',q'$ with factors $64\mid3,2\mid65$ on $c$. All other tested paths are empty. Restricting to $P_0$ for $I$ and $Q_0$ for $J$ discards the terms involving the opposite branch. The left factors 64 and 2 annihilate the one-lower loops on both restrictions, as there are no cells in degrees 4 and 5 there.

| Input on $V$ | Signed value | Contributing relation after restriction | Correction | Actual value |
|---|---:|---|---:|---:|
| $A[8]+c[1344]+D[18]+E[2]+h[100]$ | 1 | $R_P+R_Q+R'_Q$ | 0 | 1 |
| $f[2]$ | 0 | none | 0 | 0 |
| $D[2]$ | 0 | none | 0 | 0 |
| $c[2]+h[2]$ | 0 | identical terms twice | 0 | 0 |
| $D[16]+I[64]$ | 1 | $R_P$ | 1 | 0 |

The signed column is the scalar obtained by evaluating $\mathsf V$ on the indicated cohomology classes and pairing with $\lambda$. The remaining columns follow from the explicit reductions below. In particular the actual value on the entire affine space is 1.

## Small operation calculations

Each row of the next tables represents (1). The middle columns give the reduced products in the order $ca,bc$, to make the cancellations directly visible. A dash is zero. The final bit is the right side of (1), calculable by the Nassau correction on the Milnor lifts. In computing it, $ca-\sigma(\pi(ca))$ consists of the double coefficients and the $Y$-terms of the product. For each triple on a single output use the indicated top-cell pairing. The operations evaluating nontrivially on $D$ to $I$, $c$ to $h$ and $c$ to $J$ are respectively the Milnor operations numbered $4,4,5$.

For $R_P$ on $P_0$ the five rows sum to the relation, with value 1.

| $b$ | $c$ | $a$ | $ca$ | $bc$ | bit |
|---:|---:|---:|---|---|---:|
|3|1|1|–|65|0|
|2|2|1|64+3|65|0|
|1|3|1|65|–|0|
|2|1|2|3|64+3|0|
|1|2|2|65|3|1|

For $R_Q$ on $Q_0$ two rows suffice and again the value is 1.

| $b$ | $c$ | $a$ | $ca$ | $bc$ | bit |
|---:|---:|---:|---|---|---:|
|64|1|2|3|65|0|
|2|2|2|65|65|1|

For $R'_Q$ allow both outputs $h,J$, writing $h_k,J_k$ for a column with operation $k$ on that output. In particular $U=J_1+h_0$ kills the tested loops since $Sq^1 h=J$. The right input remains $c$. Each row still has null first evaluation and annihilates the tested loops. Their sum is $R'_Q+h_2\mid(3+64)$ with value zero.

| $b$ | $c$ | $a$ | $ca$ | $bc$ | bit |
|---|---:|---:|---|---|---:|
|$h_2$|1|2|3|$h_{64}+h_3$|0|
|$J_2$|2|2|65|$J_{65}$|1|
|$U$|3|2|–|$h_3$|1|
|$U$|64|2|66|$h_{64}+J_{65}$|0|
|$J_2$|1|64|65|$J_{64}+J_3$|0|
|$U$|2|64|66|$h_2+J_3$|0|

It remains to evaluate $h_2\mid(3+64)$. This test is on $h$ only and restricts to $C_\nu(c,h)\subset Q_0$. Now $Sq^1 c=0$, so the first two rows of the $R_P$ table apply, summing to the desired relation with value zero. This gives $F(R'_Q)=0$ and finishes the correction calculation.

The module coefficients used here follow from the displayed squares in [the construction](geometry.md). In particular $Sq^1Sq^4 c=Sq^4Sq^1 c=J$. Since $Sq^1Sq^4=5$ and $Sq^4Sq^1=5+66$ in Milnor notation, only 5 evaluates nontrivially across this gap. Across either gap of four the second Milnor operation 65 is $Sq^2 Sq^2$, zero there. In the first table every intermediate loop is in degree at least three, so the lower cell $A$ in $P_0$ plays no role.

Run `python3 -B checks.py PATH` with the unpacked project archive as PATH. It verifies the short products, the action on the relevant cells, both hypotheses on each term of (1), the correction bits and the row sums. The independent calculation in `detector.py` supplies the signed column and path enumeration.

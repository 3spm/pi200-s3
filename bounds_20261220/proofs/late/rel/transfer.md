# All direct primary transfers vanish on the fourth-layer test

Write \(A_i=S^1(i)\), \(B_i=\Sigma^{-2}S^3(i)\), \(D=W^1(4)\), and use the maps \(D\xrightarrow{\gamma_4}A_4\xrightarrow{s_4}\Sigma^{-1}A_3\xrightarrow{f_3}\Sigma^{-1}B_3\). The middle arrow is the stable reverse Whitehead map and has Adams filtration at least one. We use the consecutive-length extension for its effect on the second page as in the fourth-layer comparison. At stem \(n\) and filtration \(r\) of \(D\) the common word degree is \(t=n+r+7\) and the target has stem \(n+1\), filtration \(s=r+1\) in \(B_3\).

## Primary ranks

At stem 197 the primary map \(f_3s_4\gamma_4\) vanishes in every filtration. The separate checks of the nontrivial source and target pairs are

| Stem of \(D\) | Filtration of \(D\) | Degree | Source | Target | Nonempty Tor cycles | Rank |
|---:|---:|---:|---:|---:|---:|---:|
| 197 | 2 | 206 | 4 | 2 | 2 | 0 |
| 197 | 4 | 208 | 3 | 8 | 7 | 0 |
| 197 | 5 | 209 | 4 | 5 | 4 | 0 |
| 197 | 6 | 210 | 2 | 8 | 3 | 0 |
| 198 | 1 | 206 | 2 | 1 | 1 | 0 |
| 198 | 3 | 208 | 1 | 4 | 3 | 0 |
| 198 | 4 | 209 | 5 | 3 | 3 | 0 |

At stem 197 the other source terms vanish except for filtration one, whose target is zero. At stem 198 the result is through filtration four, with sources zero at zero and two. These source assertions use the preceding fourth-layer chart. The calculation uses dual cycles, one for each *target* generator.

The following are ordinary second-page dimensions for \(B_3\) in stem \(n\), where the word degree is \(n+s+5\).

| \(n\) | \(s=0\) | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 197 | 0 | 0 | 4 | 0 | 4 | 4 | 7 | 7 |
| 198 | 0 | 2 | 0 | 2 | 4 | 8 | 5 | 8 |
| 199 | 0 | 0 | 1 | 3 | 4 | 3 | 7 | — |

## Filtered consequence

The zero on the ordinary second page implies
\[
      f_3s_4\gamma_4(F^r\pi_{197}D)
           \subset F^{r+2}\pi_{198}B_3
\]
for every \(r\ge0\). Indeed the shifted stable Adams tower map has zero effect on the associated graded in that stem by naturality. In the fourth-stage comparison the primary map \(\gamma_4\) is surjective at \(r=4,5,6\), so the corresponding primary maps \(f_3s_4\) vanish there before any quotient. In particular \(R_r\) for \(r=4,5,6\) lies in the image of \(F^{r+2}\pi_{198}B_3\) modulo \(P\). A nonzero element of \(R_r\) may still be detected in a later row. The result proves no additional surviving split direction by itself.

## Primary products

The programs **aops.cc** and **hop.cc** compute multiplication by the sphere classes \(h_i\). A record gives target filtration, word degree, square degree \(2^i\), source and target multiplicities, then one decimal row mask per target coordinate. Bits start at zero.

In a minimal free resolution the action of \(h_i\) is dual to the coefficient of \(Sq^{2^i}\) modulo decomposables in the differential. Indeed represent \(h_i\) by the two-dimensional extension of trivial modules on which the only positive action is this square from the lower to the higher class. Lifting a source basis functional into the lower cell and applying the differential gives the indicated coefficient. An admissible word of length at least two is already decomposable. For \(i\ge3\) the coefficient is visible even in the projection modulo \(A(2)^+\), since every adjustment by this ideal in degree \(2^i\) is decomposable. This gives **hop.cc**.

For \(i\le2\), take the uncorrected projected relation \(x\) of **minimal.md** and write its actual residual as
\[
                d_Fx=Sq^1u_1+Sq^2u_2+Sq^4u_4 .
\]
Modulo the square of the ideal of \(B=A(2)\) the three \(\bar u_j\)'s are uniquely specified by freeness. Solve \(\bar d_F\bar p_j=\bar u_j\) in the projected pivot table, now including the new generator columns of that lower degree. Then the required row consists of the unit coefficients of \(\bar p_j\) in that degree. Indeed the correction to \(x\) modulo the square of the left ideal is \(\sum Sq^j p_j\). Further changes by the square of the ideal are decomposable, and any ambiguity in the projected solutions has zero unit components by minimality. This argument requires no actual lifts in the final eight degrees. The program checks the resulting coefficients against the actual raw differentials at seven earlier bidegrees.

For \(B_3(198,6)\), the incoming products by \(h_0,h_1,h_2\) have one-dimensional images generated respectively by the masks \(24,16,24\) in a five-dimensional basis. The other incoming \(h_i\) are zero. The outgoing \(h_0\) has rank two and kernel spanned by \(2,4,16\). For \(B_3(199,5)\) the only nonzero incoming \(h_i\) have \(i=3,5,7\) and their images have masks \(4,7,4\) respectively. The outgoing \(h_0\) has rank one. The data concern ordinary primary products only.

## Reproduction

From this directory, use **check.py** for an immediate check of the rank records, or run **sh replay.sh** to rebuild from the Steenrod modules, compute all the transfers and products and compare to the archived ranks. The second option requires a C++17 compiler and Python 3. The large serialized resolution is created as an intermediate and is omitted from the package. **minimal.md** proves the resolution algorithm. **method.md** explains the transfer and the independent sphere-resolution checks, including five positive controls in filtrations two through four.

The archived run used **bv.out** through degree 164 and resumed in **bp.out**. Multiplicities agree on the overlap through 168 and with two earlier calculations through degrees 154 and 145. The checksum tests of the serialized intermediate use native little-endian 32-bit integers and 64-bit words. The fresh run does not need the earlier intermediate. The fourth-layer dimension records are included in **dtest/reverse.out**.

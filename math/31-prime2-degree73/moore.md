# Transport from degree 73 to degree 136

Use the [degree-73 EHP comparison](ehp.md) and the finite-source signed secondary and pairing hypotheses of the project. Here the sphere is $S^3$, and $U(a,f)$ has absolute stem $a$ and filtration $f$. The only numerical signed inputs for the transport are the following.

- The ordinary $d_2 U(73,12)$ vanishes.
- The degree-one secondary column from $U(73,11)[1]$ to $U(73,13)$ vanishes in the placement used for the two-cell source. The degree-zero column has zero target because $U(72,13)=0$.
- To read a weight-8 coordinate at the endpoint, that functional must annihilate $d_2 U(136,13)$.

The desired endpoint is
$$
 d_3 U(136,12)[5]=U(135,15)[8]\pmod{\operatorname{im}d_2}.
$$

## Two-cell extension

Let $M=S^{73}\cup_2 e^{74}$. Put the cochain $x=U(73,11)[1]$ on the bottom cell and zero on the top. Its primary differential vanishes because the ordinary $Sq^1$ column is zero. The only possible two-arrow path from this input to $U(73,13)$ would use two $Sq^1$ entries by minimality and internal degree. Its first entry vanishes. In particular the two placements of the secondary coefficient agree. In the signed comparison the binary primary entry already vanishes before reduction and the input is a single bit. Thus there is no correction from the primary lift or from a sum of entries on the Moore pair. Equivalently, all nonzero first arrows have degree at least two and all second arrows have positive degree, so none of their composites can enter the two-arrow comparison of total degree two. The secondary differential on the top cell is just the indicated degree-one secondary column evaluated on the bottom by $Sq^1$. The signed input makes it zero.

We therefore have a second cycle $x_M$. By naturality of restriction and the degree-73 result, the bottom restriction of $d_3 x_M$ is $U(72,14)[1]$. The first signed input removes any second-boundary indeterminacy there.

## Partial right lift

Write $i_M$ for inclusion of the bottom cell. As for the degree-116 Moore transport, use the stable right symbol $q=i_M h_6$ in relative stem 63 and filtration 1. It is nonzero by the Ext exact sequence since the preceding sphere term in filtration zero at positive stem vanishes. In the [Lin–Wang–Xu stable data](https://zenodo.org/records/14875701) the Moore term at (62,3) is zero, and the sole generator at (62,4) supports a nonzero second differential. Thus the second and third targets for $q$ vanish on their respective pages.

Apply the partial right lift of [the transfer argument](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/batch_20261215/transfer/PROOF.md) with $j=1$ and absolute right degree 136. To specify the range, take a connective stable Adams resolution $T_i$ beginning at 73 with $T_0=\Sigma^\infty M$. Use skeleta cut off at $142-i$ for $0\le i\le5$ with cellular transitions. These retain the zero cohomology maps since each target cutoff exceeds its source cutoff. The minimal cutoff is 137. In $T_1/T_4$ and $T_1/T_5$ the suspended lower terms have cutoffs 139 and 138, so the lifts and projections through degree 136 are unchanged. The cellular realization, maps and homotopies through degree 144 are within the Freudenthal isomorphism range $2\cdot73-2=144$. In fact $T_0$ has just two cells and each subsequent cutoff is at most 141.

In detail the first cohomologically zero transition shifts the three-layer representative of $x_M$ by one filtration on $T_1$. The composite of the next three shifts is zero across that window, permitting extension over $T_1/T_4$. The right symbol lifts through $T_1/T_5$ and projects to $T_1/T_4$. Its composite into $\Sigma T_4$ factors through $\Sigma T_5$, so pulls back reduced cohomology to zero. Thus pulling back the leading class and its obstruction is independent of the extension at those layers. Dimension shifting gives the primary Yoneda products on both representatives and
$$
 d_3(x_M q)=(d_3 x_M)q
$$
on the third page. Only the indicated partial lift of $q$ is needed.

## Reading the columns

By associativity, right multiplication by $q$ first restricts to the bottom cell and then reads the indecomposable $Sq^{64}$ coefficient. Its degree is below both shifted input degrees 84 and 86. The columns are

| Input | Output | Columns |
|---|---|---|
| $U(73,11)$ | $U(136,12)$ | 5, 0 |
| $U(72,14)$ | $U(135,15)$ | 8, 2 |

The equality on the third page gives the claimed endpoint. Run `python3 -B moore.py ARCHIVE` for the two columns, the $Sq^1$ test and the stable Moore entries. The [signed calculation](README.md#the-signed-equations) establishes the three inputs.

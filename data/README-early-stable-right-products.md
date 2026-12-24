# A stable right-product screen in the three adjacent degrees

**754 candidate pairs remain.** A right-product construction of a
class at filtration 12 would need a nonzero leading product. In the
project's adopted comparison, the stable chart's designated
permanent classes yield **no such primary product in the
Freudenthal range** in degrees 199, 200, or 201.

For a target of absolute degree \(N\) and filtration \(s\), scan
stable chart classes of stem \(w>0\) and filtration \(r\) with
\(0<r<s\), retaining only those with \(U(N-w,s-r)\ne0\) and
\(N\le 2(N-w)-2\). The latter is a sufficient stable-range bound
for the sphere-to-sphere right composition. Every retained
filtration-12 class in this scan is a Hopf monomial, not an
uncomputed non-Hopf generator. Replaying successive primary
Hopf columns gives:

| Target \(U(N,12)\) | Stable permanent monomials with nonempty input | Nonzero products |
| --- | ---: | ---: |
| Degree 199 | 12 | 0 |
| Degree 200 | 8 | 0 |
| Degree 201 | 11 | 0 |

The computation is about the primary product of the specified
associated-graded classes. It does not exclude hidden products,
secondary operations, coextension constructions, or products
outside the checked range. The known Moore-source construction
of \(U(201,12)[2]\) is not one of these ordinary right products.

For filtration 13, several primary Hopf products do give
nonzero symbols. Among the remaining non-Hopf products, every
listed class with an \(h_6\) factor vanishes already at the
intermediate ordinary row: put the \(h_6\) factor first on the
primary page and that row is empty.

The only remaining non-Hopf candidate in each of these three
filtration-13 rows is \(p'\) (stable chart class 565, stem 69,
filtration 4). Computing the full right-product chain lift on
\(U(N-69,9)\) gives **zero in all three degrees**. The independent
calibrations are the primary \(\eta\) column into degree 200 and the
two successive \(\sigma\) columns into degrees 200 and 201.

The small stable slice in lin-resolution-through73-f4.csv is
derived from Weinan Lin, [*Cohomology of the Mod 2 Steenrod algebra*](https://doi.org/10.5281/zenodo.7841275),
S0_Adams_resolution.csv.zip (CC BY 4.0). It retains filtrations
through four, internal degree through 73, and the first
higher-degree sentinel. Internal degrees are recovered from the
homogeneous differential, rather than trusting the CSV t field.
The replay checks every stable differential square in the slice
and agrees with all 311 overlapping operation coefficients of
degree at most 21 in the pinned checkout's Lin table.

Run both replay scripts in this folder by absolute path from the
[pinned full-source checkout](https://github.com/3spm/pi200-s3/tree/13a79fb).
The stable chart conventions are those of
[Lin–Wang–Xu](https://arxiv.org/html/2412.10876v2#S3).

# A joint third-differential identity

Under the filtered comparison hypotheses below,

$$
\boxed{p_{2099}=p_{2315}} .
$$

Here the labels refer to the original unspecialized chart in [chartcalc.py](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/chartcalc.py). The first bit is the coefficient of mask 128 in $d_3 U(198,14)[1]$. The second bit is the dot product with mask 3 of $d_3 U(200,14)[65]$. All masks encode binary vectors with low bit first. The equality eliminates two assignments of these coefficients. The equal-zero case is still allowed by this test. This identity accounts for **zero** of the ten exclusions in [the new endpoint count](latecharges.md).

## The source and the two simultaneous inputs

Write $D=d_2$, and use the [three-page connecting formula](grade26.md) with a wedge of spheres in place of its first sphere. The proof uses the same exact couple because the first differential on the wedge vanishes. We assume the same minimal unstable tower, convergence, naturality, ordinary and mixed chart comparisons, and finite-source comparison for the particular spectra below. In particular their minimized diagonal presentations must compute their primary groups and satisfy the necessary secondary equations. This is conditional on those geometric hypotheses.

Take $P=\Sigma^{-1}\widetilde{\mathbb{RP}}^8$, with cells numbered 0 through 7, and let $E=C_\eta$ have cells 0 and 2. Use the sequence

$$
S^0\vee S^2\xrightarrow{i} W=E\vee P\longrightarrow V .
$$

The first sphere maps diagonally to the two bottom cells. The second sphere maps only to the desuspended top class of $\mathbb{RP}^3$ inside P. It exists stably by the framing of $\mathbb{RP}^3$. For both $\mathbb{RP}^3$ and $\mathbb{RP}^7$, multiplication by a basis of imaginary unit quaternions or octonions gives tangent frames on the covering sphere equivariant under the antipodal action. Frame the stable normal bundle and use the collapse onto its Thom space. After desuspension this gives a stable map from the top sphere of mod-two degree one on the top cell. In these orientable dimensions the top pinch has degree one up to sign by the fundamental class. See also the [parallelizability argument in Chapter 6](https://pi.math.cornell.edu/~zakh/book.pdf#page=96). All sources are suspended into the stable range for the cell maps.

The map i is surjective on cohomology by restriction to these two generators. Thus the cohomology of V identifies with its kernel. In degree 0 take the sum of the two cohomology generators. In degree 2 retain the E generator. Retain all other cells.

Use suspension index 198 and filtration 14. A cocycle on W has mask 20 on the bottom of E and zero on its top. On P its masks on cells 0 to 7 are

$$
(21,1,65,0,2,0,2,0).
$$

The top entry is zero, so its presence requires no choice of data in absolute degree 205. The primary differential is zero by [the direct calculation](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/resolve24/check.py), which uses the coefficient of the dual Steenrod monomial in $(1+\xi_1+\xi_2+\cdots)^{u+1}$ at the cell u. Its restriction has masks $(1,65)$. Both are second cycles.

On the target of the primary connecting map, in V at suspension index 196 and filtration 18, let h be the sum of bit 8 on the E cell 2 and bit 4 on the P cell 7. The direct calculation shows that h kills primary boundaries. On the connecting image of the wedge at index 197 and filtration 17 it reads masks 128 and 3, respectively. Both functionals kill the preceding second images. By the connecting formula, for any v mapping to the second image of the displayed cocycle on W,

$$
p_{2099}+p_{2315}=hDv.
$$

## Evaluating the right side

On E the second image is a pure top with mask $64+p_{215}\,144$. Both plain spherical components 64 and 144 have second image zero. The pinch to this E cell extends across V since the composite with i is null. Its contribution therefore has zero second image.

On the desuspended $\mathbb{RP}^3$ the second image vanishes. In the stable splitting into a Moore source and the top sphere, restriction to the Moore source uses top 1 and bottom 21. Its second differential is zero in the unspecialized chart. The top-sphere input is 65 with zero second differential. Exactness of the primary complexes now permits lifting the remaining second image from

$$
T=\Sigma^{-1}(\mathbb{RP}^8/\mathbb{RP}^3).
$$

The projection onto T also factors over V. Thus it suffices to evaluate bit 4 on the last cell of D applied to T at suspension index 197 and filtration 16.

The skeleton through cell 6 splits stably as a sphere in degree 3, a Moore source on 4 and 5, and a sphere in degree 6. Indeed the last sphere splits by the framed top map of $\mathbb{RP}^7$. The attachment of cell 4 has degree zero. The attachment of cell 5 has degree two on cell 4, and its possible component to cell 3 is zero since $Sq^2$ on the fourth power is zero. Projecting the top attachment to each summand gives quotient maps from T to three cofibers, each preserving the top cell. On the sphere summands the cofibers are the nu and Moore sources at 2. The gap four has nonzero $Sq^4$, hence its stable component is an odd multiple of the generator $\nu$. The consecutive cells have degree two. The third quotient Q has cells 4, 5 and 7 with $Sq^1$ from 4 to 5 and $Sq^2$ from 5 to 7.

The raw basis of T in this bidegree consists of the following single-cell masks.

| Cell | Masks | Quotient supplying the cochains |
|---|---|---|
| 3 | 2, 4, 8 | Nu cofiber |
| 4 | 4, 16 | Q |
| 5 | 1, 2, 4, 8 | Q |
| 6 | 1, 2, 4, 8, 16 | Moore source |

The 14 classes span modulo the full primary boundaries. On the nu and Moore inputs D is zero by the ordinary two-cell comparison. On Q the six second images all have top bit 4 zero. This is the essential additional calculation. [The Cartan verifier](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/resolve24/triad.py) uses the extracted admissible words from levels 10 through 22, contracts to 2,181 minimal generators, and works at width 22. It checks the six equations by summing subsets of the secondary rows. The six derivations together use 4,040 distinct rows of 16,317. Only the stated coordinate is needed.

The upper suspension index in that finite band is 197, so all its cells occur through degree 204. The omitted top coordinate at index 198 cannot supply a primary boundary at 197 since a top-cell cochain has no outgoing primary action. In the original minimal resolution the differential only uses nonincreasing absolute stems before tensoring. The part through absolute degree 204 is a subcomplex. Its omitted generators after tensoring have suspension index at least 198. The contraction on the smaller subcomplex therefore suffices through index 197. The band equations omit triples crossing its ends.

By naturality each of the 14 inputs has zero tested second image, giving the equality.

## Files for later use

From the unpacked verification directory the independent commands are

    python3 -B proofs/resolve24/check.py
    python3 -B proofs/resolve24/triad.py

The latter uses a C++17 compiler and the supplied secondary engine. For optional comparison against the original dg10.bin through dg22.bin use

    python3 -B proofs/resolve24/regenerate.py PATH_TO_PRIMARY_DIRECTORY

The preliminary joint search used 14 finite windows in the ordinary, Moore, eta, nu and sigma charts. In that search the two independent invisible variations were flipping the 2330 coordinate and flipping 2099 and 2315 together. This sensitivity statement concerns those projected linear tests. It is not a statement about the existence of four different topological solutions. The proof above uses the unspecialized chart directly.

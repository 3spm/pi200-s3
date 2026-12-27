# Counting targets in degree 199

We work at two under the [grade model](../../data/baseline_787/transfer/jumps.py),
the [signed comparison on ideals](../42-two-obstructions/#longer-signed-equations)
and the [comparison and convergence assumptions at the high cut](../41-incoming37/#a-relative-endpoint-at-34).
In the stable calculation we use the project's independent staircase
convention for the sphere chart and the
[positive-gap comparison](../32-prime2-dec26-cut37-lemmas/#3-status-of-stable-target)
also in the adjacent degree. Write $X_s=U(200,s)$ and $Y_s=U(199,s)$.
All masks are binary vectors in the ordered project bases.

We bound the *total* rank of ordinary outgoing differentials from
$X_{13},\ldots,X_{35}$. A target at $Y_t$ costs one dimension of the
space of raw final cycles there. Indeed one can lift a connecting
class as a boundary, and the exact couple quotients by the earlier
images at the same target. Thus the ranks at a given target add.
They must also fit in the raw cycles when we count only some sources.

| Targets | Maximum rank |
|---|---:|
| 15 through 19 | 6 |
| 20 through 31 | 32 |
| 32 through 37 | 20 |
| 38 and above | 2 |
| **Total** | **60** |

The [original ledger](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/batch_20261215/transfer/jumpinput.py)
already subtracts 35 outgoing dimensions on these sources. Consequently
$$
                  \sum_{s=13}^{35}z_s\le25 .
$$
The [integer certificates](../../data/duals_targets.json) give $a+b\ge18$,
leaving **158 pairs** from the [212-pair calculation](../../data/duals_grade18.json).
The restriction to sources starting at 13 matters at the low end,
and the restriction through 35 matters at the high end.

## Grades 15 through 19

Project to the predecessors of each test, using only source grades
from 13 up to the grade preceding the target. The [low check](early.hpp)
gives the following possible supports. Absence of a predecessor of
stem 200 suffices to make a coordinate zero by the layer exact sequences.

| $t$ | Possible bits before the additional tests | Rank bound after the tests |
|---:|---|---:|
| 15 | none | 0 |
| 16 | 256 | 1 |
| 17 | 2, 4, 8 | 2 |
| 18 | 8, 16, 32, 64 | 2 |
| 19 | 2, 8 | 1 |

For a lift to the preceding grade, earlier obstruction coordinates
are zero. The following sets of output coordinates each sum to zero
as rows on **all** source cells from 13. The first entry in each
pair is the grade and the second is a bit.
$$
 \{(17,2),(17,4)\},\quad \{(17,2),(18,8)\},\quad
 \{(17,8),(18,16),(18,32)\}.
$$
For each set the contributing stem-200 inputs and the outputs are
antichains and every interval between them is direct or empty.
The [common correction argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
therefore applies to each sum. This gives equality of bits 2 and 4 at
17. At 18, bit 8 vanishes and bits 16 and 32 agree. Finally the
literal unit 2 at 19 fails to lift through grade 22 by the single
output $U(198,22)[2]$. A two-dimensional incoming image at 19 would
contain this unit.

## Grades 20 through 37

The following are upper bounds on *raw* cycle dimensions. Each
listed plane meets the actual cycles only in zero. A list of bits
means the coordinate plane they span. At grade 28 use the single
vector $2+4$, of mask 6.

| Grade | Dimension | Excluded plane | Bound |
|---:|---:|---|---:|
| 20 | 3 | 2 | 2 |
| 21 | 5 | 1, 2 | 3 |
| 22 | 5 | 1, 2, 4, 16 | 1 |
| 23 | 1 | none | 1 |
| 24 | 5 | 1, 2 | 3 |
| 25 | 4 | 4 | 3 |
| 26 | 6 | 1, 2, 8 | 3 |
| 27 | 5 | 8 | 4 |
| 28 | 5 | $2+4$ | 4 |
| 29 | 4 | 1, 2 | 2 |
| 30 | 5 | 1, 4, 8 | 2 |
| 31 | 7 | 1, 4, 16 | 4 |
| 32 | 4 | 2 | 3 |
| 33 | 6 | 1, 4, 16, 32 | 2 |
| 34 | 7 | 2, 16 | 5 |
| 35 | 5 | 1, 8 | 3 |
| 36 | 8 | 1, 2, 8, 16 | 4 |
| 37 | 8 | 1, 2, 8, 32, 64 | 3 |

Here is how to verify the [finite tests](ranks.hpp). Fix one nonzero
vector of the plane. For a proposed output set in stem 198 take the
downward closure. Keep the selected inputs at the initial grade and
**all** later cells of stem 199 in this closure. The checker verifies
that they form an antichain, as do the outputs, and that all relevant
intervals are direct or empty. Project a putative lift and take the
fiber removing the complement of the upward closure of these inputs.
The discarded coordinates are zero initially and have no later
stem-199 corrections. This gives the same binary coordinates on the
input antichain for every row of the test. For each assignment of
later coordinates the checker exhibits a sum of output rows equal
to the constant one after signed reduction. Hence a lift is impossible.
The test may depend on the initial vector. There is no assumption
that the unknown entries of the matrix have independently chosen values.

For instance at 28 the two direct entries to $U(198,33)[1]$ add
to one and no later correction reaches it. At 36, after the second
tests, the remaining vector of the plane has mask 3. It fails on
$U(198,39)[1]$. These arguments need no values of the separate
unknown coefficients.

## The high targets

Use the notation $U_i,N_i,C_i$ of the
[relative endpoint proof](../41-incoming37/#a-relative-endpoint-at-34),
now in homotopy degree 196, corresponding to absolute stem 199.
In particular $C_i=\operatorname{fib}(U_i\to N_{i-1})$. The total
rank into grades at least 38 from sources at most 35 is
$$
 \ell\ker\left(\operatorname{im}(\pi_{196}U_{37}\to\pi_{196}U_{35})
                   \longrightarrow \pi_{196}U_0\right)
$$
by the [same exact-couple calculation](../41-incoming37/#what-the-length-counts).
Here $\ell$ denotes log-order at two. This kernel maps into the
corresponding kernel for $N$. We bound the latter by one and the
kernel of the comparison on the displayed group by one.

### Stable contribution

Put $M=S/2$ and let $S_j$ be the minimal sphere Adams tower starting
at $j$. Set $M_j=S_j\wedge M$ and $gA=\dim(A/2A)$. By the
[gap identity](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/work/package/first.md)
shifted down one degree,
$$
 \ell\operatorname{im}(\pi_{195}M_{37}\to\pi_{195}M_{35})
 =g\pi_{195}S_{35}+g\pi_{194}S_{37}-g\pi_{195}(S_{35}/S_{37}).
$$
The two layers of the quotient have dimensions 4 and 5 and the
$h_0$ matrix between them is zero, so the subtracted term is 9.

The [sphere check](replay.py) reads the same chart and primary basis as
[the cut calculation](../32-prime2-dec26-cut37-lemmas/). It removes
the independent outgoing ranks and exactly the known incoming
staircase ranks with source at or above the truncation. The remaining
upper bounds through filtration 44 are as follows.

| Stem, start | 35 | 36 | 37 | 38 | 39 | 40 | 41 | 42 | 43 | 44 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 195, 35 | 1 | 3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 194, 37 | | | 2 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |

In particular the two fourth images at $(194,43)$ come from
$(195,39)$, inside both truncations. The argument from the cut
applies verbatim. There are five independent boundaries by page five,
at most three second sources, and no third source since
$E_3(195,40)=0$. The other four places at $(195,39)$ are already
accounted for by three incoming dimensions and one second loss.

The contribution from filtration 45 onward to each generator count
is at most one. Use [the high generator argument](../32-prime2-dec26-cut37-lemmas/#the-high-generators)
in both degrees. The bottom inclusion embeds the reduction modulo two
in the Moore group. At 45 and above the truncated Moore tower agrees
with the full one through page five, since the last four possible
source grades are retained. By [Chang, Definition 6 and Theorems 1 and 4](https://arxiv.org/pdf/2009.02834#page=8)
the full Moore page has stabilized there and the high image injects
into the local group. Indeed the high truncated groups inject into
the full groups by the same page comparison and separatedness.
Bottom images factor through the local sphere modulo two, of rank
one in each of stems 194 and 195 by [Chang, §3.1](https://arxiv.org/pdf/2009.02834#page=10).

Thus the gap image has length at most $6+6-9=3$. Its image at $M_0$
has length **at least two**. It contains $F^{96}\pi_{195}M$, which
maps isomorphically onto the local Moore group of order four by the
same band theorem and the local calculation in §3.1. Subtracting
the two positive-gap image lengths, using the inherited identification
for $N_{37}\to N_{35}$ and $N_{37}\to N_0$, gives the required bound
of one on the kernel for $N$.

### Comparison fiber

If a representative at $U_{37}$ projects to zero at $N_{35}$,
its image at $U_{36}$ lifts from $C_{36}$. Thus it suffices to bound
the length of the image from $C_{36}$ at $C_{35}$. Truncate the cone
at $a=35$. As in the
[previous truncation argument](../41-incoming37/#keeping-the-incoming-ranks-on-the-cone),
the second pages agree for $a>35$ and the third pages for $a\ge37$.

Use the [primary comparison strip](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/work/highvanish/cone.md)
with index $f=a-2$. In degree 196 the full second-page dimensions
at $f=34,\ldots,39$ are $0,2,0,1,1,0$. The later ones vanish by
[the comparison range](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/work/highvanish/comparison.md),
using $H^{42,239}Q=0$ at the endpoint. The [signed tests](cone.hpp)
use this minimal primary strip on the comparison fiber itself.

* From degree 196 at $f=35$ the unit 2 fails to lift through 38.
* From degree 197 at $f=35$ the first unit hits the line at 37 by
  the second differential. The second unit passes that test and
  hits the line at 38 by the third differential. There is no
  second source at 36.

All three losses persist in the stated truncation. For the second
source of the third differential the target cannot be a second
boundary, and for the outgoing test at 35 only the raw lift rank
is used. At most one dimension remains on $a\ge36$, proving the
fiber bound by separatedness. This completes the count of two for
the high targets.

## Verification

Use the same archive directory as in [the low replay](../45-no15/).
The first three commands separately check the early, middle and high
rows. The last reads the numerical certificates with the standard
library.

    python3 -B math/45-no15/replay.py --archive ARCHIVE
    python3 -B math/44-doubling/through28.py --archive ARCHIVE
    python3 -B math/49-targets/replay.py --archive ARCHIVE
    python3 -B data/bounds_current.py

Omit the archive flag for the bundled inputs. The last signed replay
also accepts **--from-dg DIR** for the ordinary primary columns through
42 or **--recompute ARCHIVE** to reconstruct those columns.

## Consequence for the provisional image

The [longer gap and earlier cone truncation](../51-tail/) now remove the final uncertainty in this estimate.

In the notation of [the provisional-image calculation](../03-structural-adams/03-application.md),
$$
                        0\le c_{41}\le1 .
$$
Indeed the high-target bound of two includes the already charged fourth
image from grade 35 to grade 39. This leaves at most one rank from
sources through 35 with target at least 41. There is no room for
another from grade 36, whose remaining allowance in the grade model
is zero, or from grade 37, whose fourth page is exhausted by the
[incoming fourth differential](../41-incoming37/). Thus the image
of actual classes has index at most two in $Q_{41}$. This conclusion
uses the indicated fourth image at 39 in the same chart convention
as the ledger. It does not determine the invariant factors of $Q_{41}$.

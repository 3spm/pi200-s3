# §77. A finite calculation of the doubling rank

[Roadmap](../../B.md) · [Layer dimensions](layers.csv) · [Initial data](through17.json) ·
[Linear algebra](decision.py) · [Tests](test_decision.py)

The algorithm below decides the exact $b$ under the hypotheses of
[§51](../51-tail/#consequences) and [§73](../73-doubles/#candidate-list).
The [rank at 18](../75-h/i18.md) is one. The starting file leaves the
individual columns of this row open. Their values are needed to
continue the kernel calculation. This directory supplies
a calculation plan, a proved reduction and a checker for the resulting
tables. It does not contain the missing geometric lifts.

## The two lifting tables

Put $A_s=\pi_{200}T_s$, $C_s=\pi_{201}T_s$ for inclusive stages, with
$A_{-1}=C_{-1}=0$. Each step uses the exact sequence

$$
 Z_s\longrightarrow C_s\longrightarrow C_{s-1}
 \xrightarrow{D_s} X_s\longrightarrow A_s\longrightarrow A_{s-1}
 \xrightarrow{O_s}Y_s .
$$

Here $Z_s,X_s,Y_s$ are the elementary fibre groups in degrees 201, 200,
199. In the ordinary minimal tower their dimensions are the three columns
of [layers.csv](layers.csv), read in the order 199, 200, 201. Each column
of a matrix is an integer encoding a binary vector, beginning at bit 1.
The order of operations is the following.

| Stages | Matrix to evaluate | Source list | New vertical generators to append after lifting |
|---|---|---|---|
| 11–33 | $D_s$ | Current $C_{s-1}$ | All units of $Z_s$ |
| 34 | $D_{34}$ | Current $C_{33}$ | None, keep only the boundary image and witnesses |
| 11–34 | $O_s$ | Current $A_{s-1}$ | Greedy complement of $\operatorname{im}D_s$ in $X_s$ |
| 35 | $O_{35}$ | Current $A_{34}$ | All units of $X_{35}$ |
| 36 | $O_{36}$ | Current $A_{35}$ | None, retain the kernel projected through 34 |

At each stage do $D_s$ before $O_s$. Stages below 11 have no relevant
generators. For each matrix $M$ scan its columns in reverse input order.
When column $i$ is independent of the pivots so far, save it as a pivot.
Otherwise write $M_i=\sum_{k>i}p_k M_k$ using those pivots and record
$e_i+\sum_{k>i}p_k e_k$. For each recorded word, **sum the actual
representatives** and choose a null of the connecting map. Use the
resulting lift as the next representative with the old label $i$.
Append the vertical generators in ascending bit order. Store generator
labels, lifts and nulls, including any change of a lift by a vertical
class. The label records birth, not the current representative.

Only the three targets at 30, 32 and 34 enter the final quotient tests directly.
The other $D_s$ are useful for constructing representatives, for removing
earlier residues and for compressing the lists. We can retain all $Z_s$
without deciding any incoming map from degree 202. They may represent
zero or satisfy relations. They still generate the required kernel.

## Why the compression is exact

For either source group $L$ at a fixed stage $s-1$, let
$L^j=\ker(L\to\pi_*T_{j-1})$. A list ordered by birth has the
**suffix property** if the entries born at or after $j$ generate $L^j$
for every $j$. The successive quotients are elementary, so
$2L^j\subseteq L^{j+1}$. This also holds at finite stages for which no
bound of four on the exponent has been used.

Suppose the old list has this property. For $u\in L^j\cap\ker M$,
write $u$ as an integral combination of entries in that suffix.
Modulo two the coefficients lie in the kernel of the column matrix on
the suffix. The recorded words there are a basis of this binary kernel,
since the later pivots were chosen first. Subtract the corresponding
integral sums from $u$. The remainder belongs to $2L^j$ and still lies
in $\ker M$. Now repeat with $j+1$. This proves by descending induction
that the recorded words generate every kernel suffix. In particular
twice a removed pivot has been accounted for, including when it is a
nonzero hidden extension.

After choosing lifts, the difference between any two lifts is vertical.
Appending generators for the vertical image restores the suffix property
at the next stage. Through 34 the degree-200 list is also a basis on
each associated grade. This follows by induction from the distinct
leading entries of the retained words in each old grade and the
independent complement in the new grade. At 35 the extra units need
only generate. At 36, discard entries with birth 35 after projection.
The rest are still independent on associated grades and have length
$\log_2 |B|$, for $B=\operatorname{im}(A_{36}\to A_{34})$.

This reasoning needs a generating list for **every suffix**. Removing
pivots from an arbitrary list of abelian-group generators on the strength
of a binary matrix alone can lose doubles.

## Constructing the starting file

The [file](through17.json) specifies normalizations, with no choices of the
open parameters. Here are the details needed to reproduce the entries.

* By [§74](../74-outgoing/finite20.md#length-and-the-low-symbols) there
  are no incoming images before 16. At 16 the only contributing $D$
  column in [§60](../60-grade18/#the-incoming-ranks) is $Z_{14}[16]$
  with value 4. Use the actual lift of $Z_{12}[1]$. When lifting
  $Z_{12}[2]$ at 15, include $\ell Z_{15}[1]$ where $\ell$ is its
  uncorrected bit 2 at 17. This makes its $D_{17}$ value 68, independent
  of $\ell$. In the same coordinates the four other nonzero columns,
  on $Z_{13}[1], Z_{13}[8], Z_{14}[8], Z_{15}[1]$, are $10,68,78,10$.
  The pivots are the last two. The resulting words give exactly the
  [eight remaining positions at 18](../../B.md#1-decide-whether-the-line-at-18-is-hit).
  In particular, label `12.1` now adds both `14.3` and `15.0`.
* In $O_{13}$ the sole old column from $X_{11}$ is nonzero by
  [§45](../45-no15/). Normalize it to 16. The actual column has bit 16
  set in the [chart](../71-unit2/ordinary.txt). An invertible change in
  $Y_{13}$ removes the other entries. Such output changes in $Y$ preserve
  every kernel. $O_{14},O_{15}$ vanish. In $O_{16}$ only
  $X_{14}[1],X_{14}[4],X_{14}[64]$ contribute, each with mask 256.
  Choose the earlier lifts to remove any component along this image.
* In $O_{17}$ the new second columns on $X_{15}[1],X_{15}[64]$ are 8
  and the rest on $X_{15}$ vanish, using the [§69 substitutions](../69-incoming/replay.py).
  The retained $X_{14}$ symbols are $65,2,68,8,16,32$. The
  [third columns](../71-unit2/ordinary.txt) on the first two are 6 modulo
  8 and the others vanish modulo 8, using [$p_{2315}=1$](../15-prime2-comparison/).
  Choose the lifts at 15 to remove multiples of 8. The [fifth loss](../57-moore/first.md)
  on $X_{12}[2]$ is independent of 6 and 8. Use a basis in $Y_{17}$
  fixing both and sending this image to 1. The surviving unit at 12
  and all inputs at 13 can be chosen with zero column through 17 by
  the [low loss count](../74-outgoing/finite20.md#length-and-the-low-symbols).

The two normalized $Y$ entries 16 and 1 specify kernels, not claims
of raw signed coefficients. Keep $X$ in the published coordinates. The
trace records changes of kernel generators. It cannot reconstruct an
unrecorded nullhomotopy. When constructing the actual lifts, impose
the preceding normalizations in those choices, or restart from
[empty.json](empty.json) with your own consistently computed columns.

## Number of tests

Before any compression the two matrices at $s$ have dimensions
$x_s\times\sum_{j<s} z_j$ and $y_s\times\sum_{j<s}x_j$, where lowercase
letters here mean the layer dimensions. Summing gives upper bounds of
6,710 and 8,782 binary entries respectively. The adjacent vertical
blocks are zero by minimality. Removing them gives 6,089 and 8,009
before any other savings.

There is a second bound for final testing. Use the [grade capacities](../../data/baseline_787/transfer/jumps.py)
and subtract the [compulsory losses](../74-global/inverse.py). For births
12 through 23 the resulting upper bounds on **actual** dimensions are

| Grade | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bound | 1 | 5 | 5 | 7 | 2 | 3 | 3 | 2 | 0 | 1 | 0 | 1 |

There is no surviving birth at 11. The projected list through 34 has the
actual filtration by [§51](../51-tail/#consequences). Thus there are at
most 18, 28 and 30 independent associated-grade entries born through
15, 19 and 23, respectively. The [bounds on halves](../73-doubles/)
give the following final schedule.

| $t$ | $u_t$ | $\dim X_t$ | Maximum $D_t$ columns before compression | Active words at most |
|---:|---:|---:|---:|---:|
| 18 | 8 | 5 | 28 | 0 residuals |
| 30 | 3 | 7 | 85 | 28 |
| 32 | 1 | 9 | 95 | 30 |
| 34 | 6 | 4 | 109 | 30 |

Grade 21 is fixed to S by [the incoming calculation](../75-h/in21.md)
and [the double calculation](../75-h/erjoint.md). Retain $D_{21}$ for
lifting. Grade 18 is fixed to I. The final schedule requires at most 88 masks, or 586 bits,
before positive pivots and hits.
These are bounds on output sizes. Producing one mask may require
computing many intermediate extensions.

## The residual table

At target $t$, let $v$ be a word in the projected generators with
$2v=0$ through $t-1$. Choose a nullhomotopy of that restriction. Its
obstruction to extending over the next layer is $R_t(v)\in X_t$.
Equivalently, lift the double back to the fibre using the chosen null.
Two choices differ by the connecting image of the sphere obtained by
gluing the nulls, so the invariant is

$$
 \overline R_t(v)\in X_t/\operatorname{im}D_t .
$$

Exactness identifies this quotient with the vertical subgroup of $A_t$.
When an obstruction is in $\operatorname{im}D_t$, change the chosen
null below by the corresponding degree-201 sphere and extend it. Perform
this operation also at every skipped grade if the raw obstruction there
is nonzero. The [list of possible leading symbols](../73-doubles/)
ensures that the skipped grades contribute zero in the quotient.

Every projected generator has an actual lift in $G$, by §51. On binary
labels the double is well-defined because changing the integral sum by
twice a word changes the double by a multiple of four in $B$. Thus the
residual on the surviving kernel is linear in the quotient. Its image
is exactly the kernel of $2B_t\to2B_{t-1}$, where
$B_j=\operatorname{im}(A_{36}\to A_j)$. The map is onto by construction.
If $u_t$ is hit, this kernel is zero. Otherwise choose a row $\lambda$
annihilating $D_t$ with $\lambda u_t=1$ and verify
$R_t(v)+(\lambda R_t(v))u_t\in\operatorname{im}D_t$ on the active basis.
The bits $\lambda R_t(v)$ give the next row to eliminate.

At the first nonzero bit save that word, add it to every other word with
bit one and discard the pivot. The surviving binary words span exactly
the kernel. New generators introduced later are already in that kernel
by the bounds on halves. After 34 the sum of all pivot counts is
$\log_2|2B|$. No assertion about the exponent of the whole $A_{34}$ is
needed.

## Computing a column

A signed calculation can be used whenever it proves the required value
in the same coordinates, including the effects of all allowed earlier
corrections. Keep a change of coordinates with each such calculation.
A scalar on an arbitrary representative does not determine the value
on a different lift. Here is a finite specification of the actual
geometric computation when a signed reduction is inconclusive.

Use the [ordinary resolution](../62-lambda/postcomposition.md#lifting-the-map-of-towers)
and [archived description of its layers](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/work/differentials/tracks.md#1-primary-matrices-in-the-actual-tower).
Start with the pointed simplicial sphere $S=\Delta^3/\partial\Delta^3$.
Let $R$ be reduced free simplicial $\mathbb F_2$-vector space,
$C^q=R^{q+1}S$ and $W_q$ the intersection of the kernels of its
codegeneracies. The cofaces insert the unit and the codegeneracies
multiply consecutive copies of $R$. Use the partial totalization
$T_s=\operatorname{Tot}_s C^\bullet$ from $s=0$ through 36.
Its fibre is $\Omega^s W_s$. Write $N$ for normalized simplicial chains.
For the uncompressed model use

$$
 \pi_k K_s=H_{s+k}(N W_s).
$$

These are **raw** coordinates. The first differential need not vanish.
Do not substitute their dimensions for [layers.csv](layers.csv), or
interpret an untransferred raw vector as a published mask. To use the
small tables one needs compatible identifications of the chosen lifts,
boundary maps and vertical bases with the minimal tower. If those are
unavailable, use the direct computation below, or run the same lifting
procedure on all raw grades with all generators, testing the full
quotient rank at every grade and retaining the actual adjacent maps.

Here is a specific extension procedure. For simplicial background see
Goerss–Jardine on [Kan homotopy groups](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Goerss-Jardine2.pdf#page=42),
[normalized chains](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Goerss-Jardine2.pdf#page=160)
and [totalization](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Goerss-Jardine2.pdf#page=402).

1. A $k$-simplex in $T_{s-1}$ is a compatible family of simplicial maps
   $\Delta^q\times\Delta^k\to C^q$, $0\le q<s$. Store values on
   nondegenerate simplices. Recover the others by degeneracies. For a
   spherical class all $k$-direction faces are the basepoint.
2. To extend, set $P=\Delta^s\times\Delta^k$ and
   $L=(\partial\Delta^s\times\Delta^k)\cup(\Delta^s\times\partial\Delta^k)$.
   Prescribe the first part by the cofaces of the given family and
   the second by the chosen faces at level $s$. Check agreement on
   intersections. Use the actual unit on each lower simplex in the
   outermost coface. In general $[v+w]\ne[v]+[w]$.
3. On all of $P$ the codegeneracies prescribe the matching object.
   Subtract a simplicial section of this matching map, obtained from
   the positive-index cofaces. Explicitly, correct the codegeneracies
   in order $i=0,\ldots,s-1$, adding $d^{i+1}$ of the discrepancy
   at $i$. The cosimplicial identities preserve earlier corrections.
   These cofaces and the codegeneracies are linear. The remaining
   prescribed map $L\to W_s$ has zero matching data.
4. Push the mod-two fundamental cycle of $L$ into $N W_s$. It is the
   boundary of the sum of the top shuffle simplices of $P$. Reduce the
   result modulo chain boundaries in degree $s+k-1$. This homology
   class is exactly the extension obstruction since $L$ is a sphere,
   $P$ a ball, and $W_s$ a simplicial vector space. For $k=200$ it is
   $O_s$, and for a spherical $k=201$ it is $D_s$.
5. For $R_s$ use $k=201$ with the chosen null below as the given family.
   Prescribe a single 200-face at level $s$ equal to the double, all
   others basepoint. This is the same relative extension problem. Reduce
   the resulting $X_s$ class by $D_s$.
6. For a vanishing obstruction, solve for a map $P\to W_s$ extending
   the residual boundary. Use one vector per nondegenerate simplex and
   impose all face equations and the boundary values. These are linear
   equations. Add back the section and save the resulting extension.
   For vertical units take based maps $P/L\to W_s$ representing a
   homology basis. These can also be obtained by linear solution, imposing
   the required image of the top chain modulo boundaries.

All additions of spherical homotopy classes must be realized in the
stage, for instance by the Kan horn rule below. Addition in the fibre
alone does not implement addition in the whole tower.

## Direct finite decision

This also gives a complete, though extremely large, implementation
specification independent of a successful compression.

1. Form the simplices in dimensions 200 and 201 in $T_{36}$ and
   $T_{34}$ by the compatible-family rule above. Include all lower
   faces and degeneracies needed to verify the simplicial maps.
   Only simplicial dimensions through $36+201=237$ of the resolution
   occur. Each set involved is finite. A reduced free vector space on
   a finite pointed set has one bit per nonbasepoint, and this
   construction is iterated only finitely many times.
2. List all 200-simplices with every face the basepoint in $T_{36}$.
   Restrict each family through 34. For spherical $n$-simplices in
   $T_{34}$ identify $x,y$ if an $(n+1)$-simplex has last two faces
   $x,y$ and all earlier faces the basepoint. This computes the image
   $B$ as a set. The partial totalizations are Kan by the split matching
   maps and the fibrant simplicial vector-space fibres.
3. For each representative $x$ in this image, fill the $(n+1)$-horn
   with faces $n-1,n+1$ both equal to $x$, all other prescribed faces
   basepoint and face $n$ missing. Its missing face represents $2x$.
   Using $x,y$ in place of $x,x$ similarly gives the sum. Compare the
   resulting classes by the same equivalence test. Count the distinct
   doubles **including zero**.
4. Return the integer $\log_2$ of that count. The minimal and raw
   stages need not be isomorphic. Under the stated comparison of the
   actual filtrations and pages from $E_2$ on, [Theorem 3](../03-structural-adams/03-application.md#4-the-part-that-transfers-exactly)
   applies separately to this tower with $j=35,n=37$. The crossing
   terms all have $r\ge3$, so a raw $d_1$ cannot contribute. The
   [vanishing sum](../51-tail/) identifies this image with $G/F^{35}G$.

This proves termination even if a primary or signed comparison is
inconclusive. Direct enumeration is a logical upper bound on the work,
far beyond a practical run. The checker below implements the reduced
linear algebra only.

## Audit

For $s\le34$ the exact sequence gives the independent length check

$$
 L_{-1}=0,\qquad L_s=L_{s-1}+\dim X_s-\operatorname{rank}D_s
                                   -\operatorname{rank}O_s .
$$

Passing from $A_{34}$ to the image of $A_{35}$ costs
$\operatorname{rank}O_{35}$. At 36 the obstruction to extending one
of these lifts is defined modulo the effect of the vertical $X_{35}$.
Hence

$$
 \log_2|B|=L_{34}-\operatorname{rank}O_{35}
 -\operatorname{rank}O_{36}
 +\operatorname{rank}(O_{36}|_{X_{35}}).
$$

The final term vanishes in the minimal tower by $d_1=0$. Check
$L_{20}=33-i_{18}$ and the length $28-i_{18}$ of the image from 27
through 20 using [§74](../74-outgoing/finite20.md). Add one split
involution to the length of $B$ and subtract twice the doubling rank to
obtain $a$. The letter at each target is `I` for hit, `C` for a
double and `S` for neither. Compare the five letters, including I at 18 and S at 21, and $(a,b)$
with the [refined endpoint enumeration](../75-h/w.py). This last comparison is a
consistency check. Membership in the enumeration cannot establish an
actual class or boundary.

### File format and execution

Use Python 3.11 or newer. No external modules are needed for §77.

    python3 -B math/77-decision/decision.py --plan
    python3 -B math/77-decision/test_decision.py
    python3 -B math/77-decision/decision.py --verify-archive ARCHIVE
    python3 -B math/77-decision/decision.py --next math/77-decision/through17.json --trace

The optional archive check reads the unpacked
[archive branch](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify)
at `bounds_20261220/source/bockstein_20261214/left/full21.res`.
It checks the hash, header, basis order and counts. The tests include
exhaustive small binary examples and two deliberately artificial
completions in memory with opposite choices of pivot at 18. The checker rejects an empty incoming image at 18 and requires the two columns of the supplied basis to sum to 8.

A working file has exactly three objects `D`, `O` and `R` keyed by
decimal grade. Each value is an array of integer **columns**, in the
order printed by `--next`. An absent row is requested automatically
unless empty or forced zero by minimality. An explicit `null` always
means unfinished. For example the slot `D["18"][10]` in the supplied
file takes the integer $8(1+d)$ with $1+d$ calculated in $\mathbb F_2$.
The companion entry at index 9 is $8d$ in this same placement.
The sum of the two is known. Neither individual value is supplied
by the rank proof. Do not put a coefficient 1 in place of mask 8.

* In `D` and `O`, `s.i` is the label born at grade $s$ with unit $2^i$.
  Read `lift201` and `lift200` as lists of **previous-stage** labels to
  add before lifting. Append all new $Z_s$ as prescribed above and the
  listed `vertical200` indices. Preserve the order of the printed list.
  The `coset` field gives either `lift_word` on previous labels, or
  `loss_row` on $Y_s$. On inputs born in 15 or later the latter applied
  to $O_s$ is exactly bit 1 of the old $X_{15}$ projection. Thus it
  certifies that no word in the kernel can retain this bit.
* In `R` omit the row at 21 or leave it empty. The checker also audits a supplied legacy row there and requires state S. Each input integer is a subset of `ordered_labels`, again
  starting at the low bit. Compute the obstruction on the indicated
  sum. A hit target requires no residuals. The trace gives either a
  boundary word, or a dual row and pairs $[\epsilon,w]$ with
  $R_t(v)=\epsilon u_t+D_t w$. Bits of $w$ index columns in that row
  of `D`. A non-null `pivot` is a combination of final labels.
* Use `--next FILE --trace` while filling the rows. Save intermediate
  maps, nulls and identifiers for the basis comparisons alongside the
  file. If any earlier choice changes, recompute its dependents.
  Run `--check FILE --trace` for the complete arithmetic audit.
  A successful result is conditional on the supplied columns. A proof
  also requires independent verification of the geometric data.

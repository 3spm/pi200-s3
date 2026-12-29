# Signed stable window through stem 205

The [driver](estables.py) uses the signed hypotheses of
[the sphere calculation](../41-incoming37/stable.md).
The window has stems 172 through 205 and grades 17 through 36.
The three elementary basis changes are exactly those of
[the Moore calculation](moore.py). Within each grade order the
cells by stem and then by Lin index. Use primary degree through
21, the pair algebra through degree 22 and widths
$17,16,14,12,10,8,6,4,2$ in the
[extended solver](../42-two-obstructions/). No chart equations
are inserted. All scalar and higher-operation identities compared
within this window must use the same run.

## Primary input and reconstruction

The [extra columns](lin-e.json.gz) extend
[the existing resolution](../../data/resolutions/lin38.res)
by 620 generators in stems 199 through 205, grades 17 through 36.
There are 90 additional columns in stems 195 through 198 used only
for checking the overlap.

The data are a truncated re-encoding of Weinan Lin's
[Adams resolution data](https://zenodo.org/records/7865526),
licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
The public [sphere archive](https://zenodo.org/records/7865526/files/S0_Adams_resolution.csv.zip?download=1)
is the source for both the low and high grades. The extraction used
selected byte ranges of the compressed archive. The following
description also reconstructs the columns by reading the full CSV.

Each CSV row gives the generator ID, filtration $s$, internal
degree $t$, index at fixed filtration and a differential in
Milnor coordinates. Write $n=t-s$. In each bidegree number
the rows from zero in CSV order, giving index $i$. Each term in
the differential is an exponent tuple followed by the index
of the target at filtration $s-1$. Resolve that index to a stem
$m$ and index $j$ in its bidegree. Retain all terms with
$d=n+1-m\le21$. For each such term use
`Algebra(22).code(parse(exponents))` in
[the Milnor implementation](../../data/resolutions/secondary/milnor.py).
Combine masks by binary addition on each pair $(d,j)$.

The gzip file contains one JSON array in increasing generator ID
order. Each row gives that ID, index at fixed filtration,
$n,s,i$, then the ordered triples of $d,j$ and mask.
The 90 calibration IDs are listed in the same file. The grade-17
columns keep terms to grade 16 for checking the primary square.
These terms disappear when restricting to the signed window.

The driver checks all 90 calibration columns against the earlier
resolution. It also matches 320 overlapping rows in
[the high strip](lin-high.json.gz), including the filtration indices.
On that strip grade 27 has empty columns and later columns have
only terms landing in stems at least 193. It checks continuity of
the fixed-filtration indices and the primary square through degree
22 on added generators of grades 18 through 36, including the join
of the two extracts at 28. As in the other stable tests, identifying
the resolution with the sphere resolution is an input assumption.

## The common third coefficient

Let $q_W$ denote the coefficient of $Sq^1$ from $S(194,27)[1]$
to $S(194,30)[4]$. The [joint check](ninth_four.hpp) verifies that the second column from
$S(188,27)[4]$ is zero and its third column is $q_W$
on $S(187,30)[1]$, with all other entries zero.
The [multiplication test](sigma3.md) proves that
$S(188,27)[4]$ supports a nonzero third differential.
Consequently $q_W=1$. This specializes the coefficient in
this window by a page-three invariant.

## Replay

For the input checks alone run

    python3 -B math/75-h/estables.py

The signed check also uses the following two runs.

    python3 -B math/75-h/sigma3.py
    python3 -B math/75-h/ninth_four.py

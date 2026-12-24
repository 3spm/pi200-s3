# Auditing the shifted projective route against the existing ledger

**754 candidate pairs remain.** The two-cell construction and its
[secondary obstruction](README-projective-shift170-secondary-gate.md)
are unchanged. What changes is the interpretation of the two
ordinary third coefficients mentioned in the
[original shifted-projective note](README-projective-shift170-top-split.md):
they are **already zero** in the project's adopted calculation.

## What is already known in filtration 12

The [Moore-source comparison](https://github.com/3spm/pi200-s3/blob/13a79fb/bounds_20261220/proofs/protect.md)
proves that \(Z_{12}[2]\) is a third cycle, where \(Z_s=U(201,s)\).
The raw chart before that comparison writes its third differential
as \(p_{2384}[40]+p_{2388}[256]\), with two independent targets
and no incoming second boundaries. The comparison therefore sets
both labels to zero, without requiring a projective lift. The
[follow-up fifth-differential proof](https://github.com/3spm/pi200-s3/blob/13a79fb/bounds_20261220/proofs/sigma17.md)
takes that same class through the fifth differential. The other
unit, \(Z_{12}[1]\), already has an
[actual order-two lift](https://github.com/3spm/pi200-s3/blob/13a79fb/bounds_20261220/proofs/low/corrected201.md).
In particular \(I_{12}\le 1\), and any positive \(I_{12}\) would
require a differential of length at least six from the second unit.
The new projective route would give permanence, not a new third-page
vanishing.

As a separate numerical test, imposing \(I_{12}\ge1\) excludes
19 of the 754 pairs in the current ledger: the 17 with \(a+2b=59\),
and \((6,20),(9,21)\). The certificate below verifies just those
exclusions by exact integer combinations. Neither \(I_{12}\ge1\)
nor any of those exclusions is asserted unconditionally.

## Consequences one row higher

The second cycles of \(Z_{15}\) are masks \(2,4,8,16\);
the known second boundary is 8. The third out of mask 2 is
\(p_{2409}[8]\); the thirds out of the other three masks vanish.
The incoming third columns modulo the second boundary now both
lie on mask 20: they are \(p_{2487}[20]\) and \(p_{2490}[20]\),
since the previously formal \(p_{2384}\) and \(p_{2388}\) are zero.
Thus on page four:
- If \(p_{2409}=0\), the dimension is **two or three**.
- If \(p_{2409}=1\), the dimension is **one or two**.

In either case the class of mask 4 is nonzero. No later incoming
differential can hit this row: its source would lie in \(U(202,s)\)
with \(s\le11\), and all those rows vanish. This still does not
prove permanence, because there are outgoing fourth and later tests.

A fourth from mask 4, 16, or their sum also has a simple \(R\) test.
Their images under \(R\) are respectively 256, 256, and 0 in
\(U(200,15)\). Mask 256 is the right \(\eta\) image of the ordinary
third cycle \(U(199,14)[128]\); every primary \(\eta\) column on its
fourth target \(U(198,18)\) vanishes. Thus these images have zero
fourth. On masks \(1,2,4,8\) of \(U(200,19)\), the \(R\) columns
are respectively \(8,8,0,0\). The omitted raw component 16 is
already excluded by the right Moore extension test. In \(U(199,19)\)
there is no incoming second boundary, and the only possible incoming
third is \(p_{2330}[8]\). Consequently **if \(p_{2330}=0\), the
raw 1 and 2 coefficients of these fourths must agree.**

Run `python3 -B /absolute/path/to/replay-projective-shift170-ledger-audit.py` from the
[pinned full-source checkout](https://github.com/3spm/pi200-s3/tree/13a79fb).
It checks the chart identities, page-four ranks, and the 19
conditional exclusion certificates. It is not a claim of new
permanent homotopy classes.

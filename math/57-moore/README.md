# Moore comparisons and the fifth differential from grade 12

The [fifth differential](first.md) on $X_{12}[2]$ has nonzero
image at grade 17. This accounts for one more outgoing rank before
the tests at grades 29 and 30. The number of candidate pairs falls
from **98 to 86**, with $b\le6$.

## Two coefficients from the Moore comparison

We use the [filtered Moore comparison](../prime2-dec20/powerlift/),
the [ordinary and signed equations](../45-no15/) and the same tower
hypotheses as [the Moore comparison at 21](../55-joint21/power.md).
Write $U(n,s)$ for the ordinary second page in absolute degree $n$
and filtration $s$, and $M(n,s)$ for the analogous group with
Moore source $P_{n-1}=S^{n-1}\cup_2 e^n$. Give its symbols as
**(top, bottom)**, with masks in $U(n,s)$ and $U(n-1,s)$ respectively.
We first prove
$$
                      q_5=p_{2409}=0.
$$
The [comparison in degree 190](moore190.md) then gives $q_2=1$,
$r=0$ and $p_{2499}=e$. Applying the comparison on a
[second Moore source](w12.md) gives $e=1$. The sum
$p_{2409}+p_{2499}=1$ is the [test at grade 17](first.md).

For the order-four question, the last open third column into $X_{18}=U(200,18)$
vanishes. The only possible sources of an incoming boundary there
are now in grades 12 through 14. The [grade-15 half](../52-first/)
[lifts through grade 27](survival.md). To obtain a nonzero double
by this route, it would suffice to eliminate incoming boundaries
at 18 and prove that the half survives the remaining pages.
The current bounds still allow $b=0$.

## The comparison on two units

Take $x=U(198,14)[4]$ and $y=U(197,17)[4]$. The [filtered
map](../prime2-dec20/powerlift/#a-moore-parameter-on-the-input)
induces a morphism $L:U(n,s)\to M(n,s)$ of Adams pages from page
two, commuting with the differentials. Apply it in homotopy degree
$n-2$ to the tower map from the loop of the accelerated tower on
$S^3$ to the mapping tower out of $P_1$. Transfer by the ordinary
and two-cell tower comparisons, as in the [mixed third
tests](../prime2-dec20/powerlift/mixed.md).

The [primary calculation](comparison.py) gives representatives
$$
                     Lx=(4t,4),\qquad Ly=(4t,0)
$$
for the same unknown $t\in\mathbb F_2$. More explicitly, in the
[necessary matrix equations](../prime2-dec20/powerlift/#necessary-matrix-equations)
the ordinary columns on these units are $4,0$ and the extra columns
are each $4t$. The input is in stems through 211 and grades through
20. The checks use operation degrees through 12 on the ordinary copy
and 11 on the extra copy, without homotopy normalization. All solutions
of the comparison equations satisfy the two column assertions.
In particular no calibration of the chosen nullhomotopy is required.
The replay checks the overlapping primary matrices in the signed and
comparison calculations through degree 12.

These are the minimal ordinary coordinates also used for the signed
test. Transferring to those coordinates uses the two-cell Cartan
rule on the ordinary changes of basis as well as on the primary
differential. The same rule sends an eliminated scalar pair to a
contractible complex. Thus the two copies used to represent $M$
still have the primary operation from the lower to the upper copy,
given by the $Sq^1$ coefficient. Taking that homology gives page two.
A choice of ordinary coordinates in the signed calculation is
permitted here because the comparison equations test all compatible
comparison matrices. No comparison of splittings in different
relative intervals is needed.

## One top coordinate

Write $p=p_{2409}$. The [signed check](check.hpp) gives the following
entries, each on the indicated unit. The last row reads the coefficient
of $Sq^1$ on the Moore source.

| Input | Output | Entry |
|---|---|---|
| $U(201,15)[2]$ | $U(200,18)[8]$ | $p$ |
| $U(198,14)[4]$ | $U(197,17)[4]$ | $p$ |
| $U(197,14)[4]$ | $U(197,17)[4]$ | $p$ |

The two scalar columns have vanishing second obstruction and no
other third entries. In particular $d_3 x=p y$. The primary and
second obstructions from the bottom unit of $Lx$ also vanish,
on both cells. The top input of $Lx$ has no primary indeterminacy
since $Sq^1$ from $U(198,13)$ to $U(198,14)$ vanishes.

Use the test of bit 4 on the top of $M(197,17)$. Its downward
closure has no cells in stems 197 or 198 at grades 15 and 16.
Thus it kills all primary changes and all mixed second boundaries.
This also allows changes used to cancel earlier images on the
lower cell. On the test all intervals from the two initial units
are direct. By projection to the downward closure as in
[the Moore obstruction](../52-first/), summing their two entries
reads the top coordinate of the third differential, independently
of all later corrections. Indeed the chosen units lie in a
single layer, and the strict intermediate factors admit no maps
from $P_{197}$ in this projection. The ordinary scalar tests use
the same argument with spheres.

Naturality on page three now gives
$$
          (1+t)p=[4]_{\rm top}\,d_3 Lx
             =[4]_{\rm top}\, L d_3x=t p.
$$
Consequently $p=0$. The remaining second cycles in $U(201,15)$
are generated by $4,8,16$, whose third columns are already zero
in the [ordinary chart](../45-no15/ordinary.txt). The second
columns into $X_{18}$ all vanish as well.

## The second coefficient on the grade-14 source

Take $V,W,Z$ to be stems 203, 202 and 201. In the chart of §45 the second column on $V_{14}[1]$ is $q_5 W_{16}[6]$. The other second columns out of $V_{14}$ vanish. The same coefficient occurs on $Y_{14}[1]$ in §15. Under the Moore parameter comparison of [powerlift](../prime2-dec20/powerlift/) we have
$$
                                  q_5=0.
$$

Use that comparison from a sphere to the Moore source in the same grading. It has bottom component $R$. Normalize its top component by adding the natural morphism induced by the pinch, if necessary. In the resulting comparison $G$ the primary column on $W_{16}[6]$ vanishes in both components. On $V_{14}[1]$ the primary column has bottom $W_{14}[3]$ or $W_{14}[7]$ and top with bit 1 set in $V_{14}$. More precisely use the same $t$ as above and add $t$ times the map induced by pinching to the top sphere. This kills the top of $W_{16}[6]$ and changes the top bit 1 of $V_{14}[1]$ from $1+t$ to 1. The [comparison replay](comparison.py) uses the original solver and extends the ordinary resolution using the §45 primary columns through absolute degree 212. Only operation degrees through 12 are used here. All predecessors of appended rows in that range belong to the supplied primary window.

By naturality on page two the differential on the specified image under $G$ is zero at 16, since $G$ kills the specified second image there. There is no primary ambiguity on the top at grade 14 because $h_0$ from $V_{13}$ is zero. The primary operation $h_0$ out of $W_{14}$ is also zero. Choose a two-layer lift of this Moore symbol within the ordinary minimal replacement. Evaluate its second obstruction on the top cell. The inputs from $W_{14}$ contribute the secondary degree-one rows, since $Sq^1$ takes the lower cohomology generator of the Moore space to the upper. On units 1 and 2 these both give $W_{16}[6]$, and on unit 4 the contribution vanishes. They cancel for both possible bottom symbols. The top input contributes its ordinary second column, namely $q_5 W_{16}[6]$. There is no primary ambiguity from $W_{15}$ since its entire primary doubling matrix vanishes. These are direct intervals or empty ones, as checked by [the signed test](q5.hpp) in the §45 window. Hence the projected obstruction gives $q_5=0$.

## Replay

    python3 -B math/57-moore/replay.py
    python3 -B data/bounds_current.py

To check the bundled input against [the project archive](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify),
add `--archive /path/to/archive`. The file `lower.res.gz` retains grades
0 through 21 of `bounds_20261220/source/bockstein_20261214/left/full21.res`,
omitting operations above degree 12. The replay checks the full overlapping
band with [the primary resolution](../45-no15/primary.json.gz) before
adjoining its higher stems. The [comparison code](compare.cc) adapts the
archived `bounds_20261220/proofs/powerlift/compare.cc`. It retains the degree-one
coefficients on both components for the second Moore factor. It uses the
shared [matrix solver](../../data/resolutions/baer/matrix.inc).
Its matrix products use only ordinary Milnor multiplication. The
secondary parts of this input format are unused and filled with zeros.

The signed part uses the full seven-grade span, widths and chart of
[the early calculation](../45-no15/replay.py). It checks all entries
in one common calculation before specializing the new coefficients.
The second command verifies the integer certificates and both lists of pairs.

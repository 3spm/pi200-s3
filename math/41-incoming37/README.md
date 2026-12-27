# A fourth differential exhausts filtration 37

In absolute unstable coordinates let $Z_s=U(201,s)$, $X_s=U(200,s)$,
$Y_s=U(199,s)$. Brackets on an input give a vector in the ordered
minimal basis. A mask on an output acts by binary dot product.

Under the project's Adams tower, signed track and primary identification
hypotheses we obtain
$$
 \boxed{d_4 Z_{33}[7]=[32]\ \text{in}\ E_4(X_{37}),\qquad E_5(X_{37})=0.}
$$
The [unstable calculation](verify.py) uses only primary columns and the
signed identities. A [separate stable calculation](stable.md) shows why
the pinch used in [the December 23 argument](../01-prime2-dec23-f37.md)
is itself a boundary. Neither calculation assumes a chart class survives.

Under the additional comparison, convergence and tail estimates used
in the [grade model](../../data/baseline_787/transfer/jumps.py),
$F^{37}X=F^{38}X=\langle w\rangle$ for the known high split involution.
The count falls from [430](../40-checkpoint.md) to **406**.

## Two classes on page three, one on page four

In increasing order of input bit, the second columns are

| Source | Columns |
|---|---|
| $Z_{33}$ | $74,2,72,8,8,0$ |
| $Z_{34}$ | $4,0,16,0,0,0$ |
| $Z_{35}$ | $0,0,18,0,4,0,0,0,0$ |
| $X_{37}$ | $108,32,0,32,32,0$ |
| $X_{38}$ | $0,2,2,48,16,0,0$ |

Thus $E_3(X_{37})$ has representatives 10 and 32, modulo
$\langle4,18\rangle$. The third columns from the kernel at $Z_{34}$
are in this boundary space. To verify this the [checker](check.hpp)
tests each of $2,8,16,32$ against the four annihilating functionals
$1,8,18,32$. The columns at $X_{37}$ give
$$
 [64]d_3 X_{37}[10]=1,\qquad
 D_3 X_{37}[32]=32\in\langle2,16,32\rangle=\operatorname{im}(d_2 X_{38}).
$$
Here $D_j$ denotes the raw scalar operation across $j$ grades.
The two third calculations have no carry since both final $Sq^1$
matrices are zero. They use the [spherical evaluation](../23-prime2-compression/compression.md#spherical-evaluation)
modulo the second images. All their scalar intervals are direct or
empty. This leaves exactly $[32]$ on page four.

## A sum of two tests removes every correction

Take $x=Z_{33}[7]$. It passes the second differential since
$74+2+72=0$ in binary vector notation. Set $q=[16]D_3x$ and let
$u_j$ be the coefficient on bit $j$ of a grade-34 correction $u$.
The verified scalar entries are

| Test | Contribution of $x$ | Contribution of $u$ |
|---|---|---|
| Full $X_{36}$ | $4+16q$ | $4u_1+16u_4$ |
| Bit 32 of $X_{37}$ | $1+q$ | $u_4$ |

The first row is always in the second image from $Z_{34}$. A lift
through grade 36 therefore exists by the exact couple. For any such
lift, $u_1=1$ and $u_4=q$. Adding the bit-16 test of the first row
to the second row cancels both $u_4$ and $q$. The resulting test
is **one**. This forces a nonzero fourth differential on $x$, and
excludes an earlier boundary at the source since a connecting class
lifts through every later stage. There is no other direction in the
target. In particular the raw boundary space through this page at
$X_{37}$ is $\langle4,18,32\rangle$.

### Why both tests use the same correction

Use the [finite stable replacement](../23-prime2-compression/compression.md#stable-layers)
with grades 27 through 43, $D_s=235-(s-27)$ and $T^{44}=0$.
The last cutoff is 219, so the inspected cells of stems 187 through 214
and grades 29 through 41 lie in the interior, with room for the primary
changes of basis and adjacent cancellations. Refine the diagram of
ideals by the [order used in the six-grade calculation](../27-prime2-fifth/).
An interval is direct if its endpoints are comparable with no
intermediate cell. Its scalar operation is independent of placement.

In the relative tower starting at 33 take the sets of coordinate cells
$$
 S=Z_{33}\cup Z_{34},\qquad T=X_{36}\cup\{X_{37}[32]\}.
$$
Each set is an antichain since the same-stem adjacent arrows between
its grades vanish. The checker verifies that each interval from $S$
to $T$ is direct or empty. Thus $\uparrow S\cap\downarrow T$ consists
only of the two sets of endpoints, deleting unused coordinates.

Project a partial lift to the downward closure of $T$ and null its
projection outside the upward closure of $S$. The null extends through
the intervening layers because the removed factors have zero
$\pi_{201}$. All stem-201 cells in grades 33 and 34 are retained if
in the downward closure. No cell of $Z_{35}$ reaches the last tested
coordinate in two grades. Indeed the relevant second entries vanish
and a primary path cannot lower the stem. Nor can a single primary
arrow go from stem 201 to stem 200.

Restrict this relative null to each earlier stage. Projection to
the input antichain gives $x,u$, filling unused coordinates by zero.
In this two-layer diagram the obstruction is the matrix of direct
entries on these coordinates. Naturality of the relative connecting
maps gives the two indicated tests with that same $u$. There are no
middle nulls or section terms in this diagram. This is why cancellation
of the three nonzero second columns of $x$ introduces no hidden carry
in either test.

## Reproducing the signed computation

Run the following at the repository root with Python 3.11 or later
and a C++20 compiler.

    python3 -B math/41-incoming37/verify.py
    python3 -B math/41-incoming37/stable.py
    python3 -B math/32-prime2-dec26-cut37-lemmas/verify_cut37.py
    python3 -B data/bounds_current.py

The [primary strip](primary.json.gz) consists of 2,424 generators and
25,351 nonzero primary arrows. Each record is an output stem,
filtration, basis index and list of triples giving operation degree,
input index and Milnor mask. The input stem for degree $d$ and output
stem $n$ is $n+1-d$. The replay checks all two-step composites of
total degree at most 21. To reconstruct the strip from the
[extended compact calculation](../33-secondary/primary214.py), pass
the verifier `--from-dg DIR` with grades 28 through 41, or
`--recompute ARCHIVE` with an extraction of the
[pre-simplification archive](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify).
The latter rebuilds the resolution through stem 214 from the start.

The [driver](high_driver.py) runs the [signed equations](../33-secondary/#signed-relations-used-in-the-computation)
with empty lists of prescribed second and third columns. It retains
the secondary entries through degree 15, normalizing through 16
and taking equations through 17. The four-grade equations through
degree 13 are imposed at placements 0 and 1. The five-grade
equations through degree 9 are imposed at placement 0. The retained
three- and four-grade entries go through degrees 12 and 8.
For either placement the second factor of a two-step product starting
with a direct step of span $a$ has the extra shift $a-1$. The two
homogeneous secondary differences are kept separately. The gauge
calculation and signed section with carries are the ones in
[the fourth-differential proof](../25-prime2-filtration24/).

The margins of one stem in a four-grade equation and two in a
five-grade equation cover all effective two- and three-step paths,
since a step lowering the stem needs at least two grades. A possible
four-step path at these spans consists only of primaries or three
primaries and one two-grade step. The order test is therefore
unaffected by the omitted exterior. The same conclusion holds for
the scalar tests, where an intermediate stem would be one of the
two endpoint stems. No endpoint pair was dropped for computational
size in either signed replay.

## A relative endpoint at 34

Work under the hypotheses of the
[cut at 37](../03-structural-adams/evidence/cut37.md) and its
[positive-gap comparison and projected bound](../32-prime2-dec26-cut37-lemmas/).
Write $U_i$ for the double-suspension fiber tower, $N_i$ for its
stable comparison tower and $K_i$ for the layer in
$U_{i+1}\to U_i\to K_i$. Absolute spherical filtration $t$ starts
at $U_{t-1}$. Absolute stems 200 and 201 give homotopy degrees 197
and 198 here. We use the
[shifted endpoint argument](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bockstein_20261214/theory_agent/split_rank.md#recovering-the-cost-of-late-incoming-arrows)
also for the identification of the spherical and fiber pages in these
degrees. In Step 1 of Baer’s comparison the primary quotient removes
$\Lambda(1)$, which accounts only for the bottom diagonal. This gives
the isomorphism above it on page two and then on successive pages,
since the degree tower on the diagonal survives.

We claim
$$
 \ell\operatorname{im}(\pi_{197}U_{36}\longrightarrow\pi_{197}U_{34})
 \le 2 .
$$
As in the cut, the projected group
$P=\operatorname{im}(\pi_{197}U_{36}\to\pi_{197}N_{34})$
has length at most two. The kernel of the map to $P$ projects at $U_{35}$
into the image from $C_{35}=\operatorname{fib}(U_{35}\to N_{34})$
by exactness. To obtain the claim it suffices to show
$\pi_{197}C_{35}\to\pi_{197}C_{34}$ is zero, since the projections
$C_a\to U_a$ commute with the transitions.

### Keeping the incoming ranks on the cone

Truncate the **cone** tower $C_a=\operatorname{fib}(U_a\to N_{a-1})$
to start at $a=34$. Its map to the full tower (extend constantly
below 34) induces an isomorphism at page one in every degree at
$a\ge34$. Thus at page two it is an isomorphism for $a>34$ and
a surjection at $34$. Omitting the incoming primary boundaries
there may add classes, but every full primary cycle can still be
used. In particular all the incoming $d_2$ images at $36$ are
unchanged by naturality and surjectivity. At every $a\ge36$
the third pages are isomorphic, since incoming second differentials
also have unchanged images at all the larger indices.

In degree 197 the full second-page dimensions at $a=35,36,37,38,39$
are $0,2,2,0,1$ and all later ones vanish. The
[cone calculation, §§1 and 5](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/work/highvanish/cone.md)
gives two second boundaries at 36, one at 39 and one outgoing second
rank at 37. The remaining third-page line at 37 supports the nonzero
third differential to degree 196 at 40 by the cut. Both its source
and its target are in the isomorphism range just proved. It follows
that in the truncated cone the fourth page in degree 197 vanishes
at every $a\ge35$.

Hence the image from $C_{35}$ at $C_{34}$ lies in every deeper
image. These images are separated under the same convergence
hypotheses as in the cone calculation. In detail, a point of the
intersection has a compatible system of lifts by finiteness.
It lifts from the homotopy inverse limit, which is trivial in the
degrees used. Thus the image is zero. This proves the claim by
factorization through $P$.

### What the length counts

Set
$$
 L_j=\ell\operatorname{im}(\pi_{197}U_{36}\to\pi_{197}U_j),
 \qquad 0\le j\le34.
$$
For $t\ge37$ let $A_t$ be the image of $\pi_{197}U_{t-1}$ in
$\pi_{197}K_{t-1}$. Write $B_{t,j}$ for the image there of the kernel
of $\pi_{197}U_{t-1}\to\pi_{197}U_j$. The corresponding quotient
of successive images from $U_{t-1}$ and $U_t$ at $U_j$ is
$A_t/B_{t,j}$, by exactness. In particular no identification of
a first layer of a truncated fiber tower with its full second page
is needed.

When $j\ge1$, passage from $U_j$ to $U_{j-1}$ adds to $B_{t,j}$
precisely the symbols of lifts to $U_{t-1}$ of connecting classes
from $\pi_{198}K_{j-1}$. Indeed the class at $U_j$ must lie in
the kernel of the map to $U_{j-1}$, and this condition suffices.
Existence of such a lift says the source passes all tests before
$d_{t-j}$. Its symbol modulo $B_{t,j}$ is that differential by
the exact couple. Thus
$$
 L_{34}-L_0=\sum_{t\ge37}\sum_{j=1}^{34}
 \operatorname{rank}(d_{t-j}\colon Z_j\longrightarrow X_t).
$$
The sums of successive lengths terminate by finiteness and
separatedness at each fixed endpoint.

The [split involution](../03-structural-adams/evidence/seed.md)
$w\in F^{93}X$ has
[the required filtration](../03-structural-adams/evidence/independence.md).
It lifts from $U_{92}$ and stays nonzero at $U_0$, so $L_0\ge1$.
The nonzero fourth differential from $Z_{33}$ to $X_{37}$ supplies
a term of rank at least one in the sum. Since $L_{34}\le2$ we
obtain $L_0=1$, $L_{34}=2$ and
$$
 F^{37}X=F^{38}X=\langle w\rangle.
$$
The fourth differential has rank one. Every other incoming rank
with source $j\le34$ and target $t\ge37$ is zero, including all
such arrows to $t\ge38$. This proof needs only the length bound on
$P$, with no choice of a stable representative of the fourth image.

### Allocation to the grade model

Consequently all the extra outgoing dimensions $I_j$ for
$12\le j\le17$ have targets at most 36. The
[five late images](../38-prime2-counts.md#five-late-incoming-dimensions)
are already independent of these dimensions there. In the
[grade model](../../data/baseline_787/transfer/jumps.py) grade 37
carries one allowance beyond the high split involution. Its loss
is incoming, so $i_{37}=1$ and $a_{37}=z_{37}=c_{37}=0$.
For every $12\le s\le17$ we therefore have
$$
 5+\sum_{j=s}^{17} I_j\le\sum_{t=s+2}^{36}i_t,
 \qquad
 6+\sum_{j=s}^{17} I_j\le\sum_{t=s+2}^{37}i_t .
$$
These two forms count the same losses. The rank at 37 occurs only
once in the grade sum.

## Numerical result

The [integer certificates](../../data/duals_incoming37.json) applied without
the superseded row $a_{37}\ge1$ give
$$
 a+b\le42,\qquad a+2b\le43,\qquad a+3b\le55,\qquad 3b-a\le39 .
$$
Together with $a\ge3$, $b\ge0$ these describe exactly the
[406 listed pairs](../../data/incoming37_406.csv). At $b=15$, $6\le a\le10$.
There is no positive lower bound on $b$ from these inequalities.

The old [split calculation](../../data/conditional_406.csv) also had
406 pairs. Its list differs in both directions. The corrected list
includes $(3,b)$ for $0\le b\le14$ and $(6,15)$. It drops $(43,0)$,
$(44-2b,b)$ for $1\le b\le12$, and $(56-3b,b)$ for $13\le b\le15$.
The checker verifies these set differences as well as the 24
exclusions from the 430-pair checkpoint.

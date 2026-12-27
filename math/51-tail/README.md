# The last correction vanishes

Under the [tower, chart, signed and stable comparison hypotheses of the
target count](../49-targets/), including the Baer comparison and the
positive-gap identification in degree 196, we obtain
$$
                       \boxed{c_{41}=0,\quad Q_{41}=B.}
$$
Here $c_n$ denotes the **finite-stage correction** in
[Theorem 3](../03-structural-adams/03-application.md), distinct from
the ledger's count of doubles. Write $X_s,Y_s,Z_s$ for the ordinary
layers of stems 200, 199 and 201. The stronger statement is
$$
              \sum_{s\le34,\ t\ge37}
              \operatorname{rank}(d_{t-s}:X_s\longrightarrow Y_t)=0.
              \tag{1}
$$
We bound the entire infinite tail first. We then check the three
remaining target grades separately.

## No crossing from 34 or below to 40 or above

Use $U_i,N_i$ and $C_i=\operatorname{fib}(U_i\to N_{i-1})$ as in the
[relative endpoint argument](../41-incoming37/#a-relative-endpoint-at-34).
The rank in question is the length of
$$
 \ker\big(\operatorname{im}(\pi_{196}U_{39}\to\pi_{196}U_{34})
                       \longrightarrow \pi_{196}U_0\big).
$$
Take a representative at $U_{39}$ with zero image at $U_0$.
Its stable projection is zero at $N_{35}$ by the next calculation.
Its image at $U_{36}$ therefore lifts from $C_{36}$. We prove that
$\pi_{196}C_{36}\to\pi_{196}C_{34}$ is zero, so its image at $U_{34}$
is zero as well. The two intermediate indices 35 and 36 are important.

### The stable image

As in [the shorter gap](../49-targets/#stable-contribution), write $S_j$
for the sphere Adams tower, $M_j=S_j\wedge S/2$ and $gA=\dim(A/2A)$.
Use the [exact gap identity](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/work/package/first.md)
with $V=S_{35}/S_{39}$.
$$
\begin{aligned}
 \ell\operatorname{im}(\pi_{195}M_{39}\to\pi_{195}M_{35})
   &=g\pi_{195}S_{35}+g\pi_{194}S_{39}-g\pi_{195}V\\
   &\le 6+7-11=2 .
\end{aligned}
$$
The first term is unchanged from the shorter gap. For the second,
the [sphere check](replay.py) gives at most $2,4,0,0,0,0$ classes
in filtrations 39 through 44, respectively, after the internal
incoming and outgoing losses. The same high generator bound adds
at most one since $39\le41$. The image at $M_0$ has length at
least two, as it contains $F^{96}\pi_{195}(S/2)$, by the
[high-band calculation](../49-targets/#stable-contribution).
Thus the map from the image at $M_{35}$ to the image at $M_0$
has zero kernel. The positive-gap identification for the two
images gives the same conclusion for $N_{39}\to N_{35}\to N_0$.

### Eleven generators in the quotient

For clarity, the subtracted term needs **generators**, not just
length. Use the [signed sphere calculation](sphere.hpp) in the Lin
basis. On the four layers the second columns are as follows.

| Stem | Start | Outputs in unit order |
|---:|---:|---|
| 195 | 35 | $1,4,0,0$ |
| 195 | 36 | $0,1,0,0,0$ |
| 196 | 35 | $1,0,0$ |
| 196 | 36 | $0,8,8$ |

The only remaining possible third columns are from 35. In stem 195
the columns on 4 and 8 vanish. In stem 196 the columns on 2 and 4
are 0 and 8, hence zero modulo the second image. These are direct
tests, with no intervening same-stem change to the input or output
one grade away. Thus the dimensions in stem 195 are
$$
                      (4,5,2,5)-(2,1,1,1)=(2,4,1,4).
$$

For each of the surviving input units 4 and 8 at 35, units 1, 4, 8
and 16 at 36, and both units at 37, take its upward closure in
this quotient. All reachable stem-194 cells have direct intervals
with zero scalar. Hence the input lifts there. Indeed the only
obstruction factors are in stem 194, and in the closure each such
factor has only the input as strict predecessor. The only additional
stem-195 cells occur at the terminal grade 38. Each interval to
one of them is direct and its degree-one operation is zero except
possibly at bit 8. The double vanishes on the input, so it is
supported at the terminal grade on the additional stem-195 cells.
Projecting to each input-terminal pair with zero operation gives
a split two-cell diagram. This forces the corresponding coordinate
of the double to vanish. Equivalently, remove the terminal
stem-195 cells from the closure first. The rest has just the
initial stem-195 factor, so the double restricts to zero, and the
two-cell projections read the terminal coordinates without ambiguity.

In the full quotient the remaining bit 8 vanishes by the second
column from stem 196 at 36. The terminal layer itself is killed by
two. We have therefore lifted generators of every graded quotient
by elements of order at most two. This proves $g\pi_{195}V=11$.

### The comparison fiber

Truncate the cone at $a=34$, using $f=a-2$ as in the
[previous truncation](../41-incoming37/#keeping-the-incoming-ranks-on-the-cone).
We need only the image from $a=36$, hence the rows with $f\ge34$.
The [earlier signed checks](../49-targets/cone.hpp) leave at most
the line on 1 at $f=35$ in degree 196. In detail, the rows at
34 and 36 vanish, unit 2 at 35 fails through 38, the rows at
37 and 38 are hit from 35, and there are no later rows.

At this earlier truncation a further third differential is available.
The [additional test](cone.hpp) gives
$$
                    d_3(197,32)[6]=(196,35)[1]
$$
in cone coordinates. Indeed the second target at 34 and second
source at 33 are zero, and the two direct columns on 2 and 4 sum
to 1. On truncating at $f=32$ the second page there surjects
onto the full second page. The input lifts and is still a second
cycle. The target is unchanged on page three. Thus the differential
persists in the truncation and exhausts the row at 35. Separatedness
gives the claimed zero map from $C_{36}$ to $C_{34}$.

## Targets at 37, 38 and 39

Use the [ordinary signed columns](ordinary.hpp) and the
[raw cycle bounds](../49-targets/#grades-20-through-37). At each
grade we count all earlier images at that grade only once.

* At 37 the raw cycle dimension is at most three. The second
  image from $X_{35}$ already has rank three, on $20,4,144$.
* At 38 the second kernel is $\langle1,2,16,40\rangle$. The
  first three units are hit from $X_{36}$ by the second columns
  $19,2,16$. The remaining direction fails the pinch test below.
* At 39 the second kernel is $\langle12,32,64,128\rangle$.
  The third column on 128 is 16, nonzero modulo the earlier
  image $\langle1,22,4\rangle$. Thus the raw cycle dimension is
  at most three. The second image from $X_{37}$ has rank two
  on $108,32$. The fourth image from $X_{35}$ supplies the third
  dimension, as proved below.

For the **pinch test**, apply the same morphism of spectral
sequences as in the [stable pinch calculation](../41-incoming37/stable.md),
now from $Y_{38}$ to the stable Moore term at $(195,37)$ and then
to the sphere term at $(194,37)$. In the [comparison rows](replay.py)
the top Moore coordinate numbered 5 is the sphere bit 8 by the
generator IDs. It reads $[32]+p[4]$ on $Y_{38}$. Since bit 4 is
zero on the second kernel, this reads bit 32. At $(194,37)$ the
stable second image is exactly $\langle1,4\rangle$ by the columns
from $(195,35)$ above. The sphere staircase has two other losses,
one outgoing second and one outgoing fourth, with both arrows
recorded. Thus a raw cycle in the sphere must belong to that
second image. Naturality rules out bit 32 at $Y_{38}$. Indeed an
earlier boundary maps to zero on the corresponding later page,
and a class surviving to the fourth page must map into the fourth
kernel. Here we use only recorded losses, with no assertion that an
unresolved stable symbol is permanent.

### The two fourth differentials

At $X_{35}$ the second kernel is $\langle2,8,32,64\rangle$.
The second image from $Z_{33}$ is $\langle2,8,64\rangle$.
The remaining unit 32 has no target in stem 199 above it through
grade 38 in the order of the signed calculation. It therefore
lifts that far. It fails through 39 on the three outputs
$$
                    Y_{38}[1],\quad Y_{39}[4],\quad Y_{39}[64].
$$
The [common-correction test](../49-targets/ranks.hpp) checks the
input and output antichains and all later corrections. Explicitly
the first test forces the coefficient on $X_{36}[1]$ to be zero.
The second then forces the coefficient on $X_{37}[1]$ to be
zero. The third is one. Since a boundary lifts over the entire
tail, this proves the nonzero fourth differential.

At $X_{36}$ the second kernel is $\langle4,16,32,64\rangle$.
The second image from $Z_{34}$ is $\langle4,16\rangle$ and
$Z_{33}[32]$ has third column 48, independent of it.
The remaining unit 64 has zero second column and third column
in the line $\langle32\rangle$ from $X_{37}[2]$.
It lifts through 39. The single output $Y_{40}[128]$ reads one
with all corrections allowed, proving the second fourth loss.
In both third-column calculations there is no intervening
stem-lowering scalar on the input. The direct columns give the
specified representative modulo second boundaries.

This exhausts both source grades on page five. Together with the
previous [exhaustion of grade 37](../41-incoming37/), all three
source grades have zero limiting group. The counts at 37, 38 and
39 complete (1).

## Consequences

With the cut at 38, (1) and exhaustion of the three source grades
give $c_{41}=0$ by Theorem 3. In fact the corrections are
$$
                       c_{39}=5,\qquad c_{40}=2,\qquad c_{41}=0 .
$$
At 39 the two second images and one fourth image above all cross
the cut. At 40 the [third image from 37](../41-incoming37/) and
the fourth from 36 cross it. No other source below 38 remains.
This recovers the [two finite losses](../03-structural-adams/03-application.md#6-two-explicit-finite-stage-losses-on-the-supplied-chart)
directly under the signed hypotheses. Thus $Q_{41}=B$, and
projection induces an isomorphism
$$
 Q_{41}\ \cong\
 \operatorname{im}(\pi_{200}P_{<37}\longrightarrow\pi_{200}P_{<35}).
$$
Indeed $\mathcal F^{35}=\mathcal F^{38}$ and (1) is exactly the
vanishing correction for $j=35,n=37$. Measuring the invariant
factors of this smaller image would determine $a$ and $b$.

The [target bound](../49-targets/) allowed two images in grades
38 and above from sources 13 through 35. Exactly one occurs, the
fourth from 35 to 39. Hence
$$
                     \sum_{s=13}^{35}z_s\le58+1-35=24 .
$$
Together with [the absolute test at 21](../50-grade21/), this
raises $a+b$ to at least 20, leaving [142 pairs](../../data/duals_tail.json)
from [150](../../data/duals_grade21.json). These are necessary bounds.

## Verification

    python3 -B math/49-targets/replay.py
    python3 -B math/51-tail/replay.py
    python3 -B data/bounds_current.py

The first command also runs the new cone and ordinary tests on the
same primary inputs as §49. The second checks the sphere chart,
comparison row and four-layer quotient on the bundled data.
The sphere calculation uses the Lin resolution in stems 179
through 198 and filtrations 22 through 38, with widths
$16,15,12,9$ and the [signed sphere conventions](../41-incoming37/stable.md).
The two resolution slices agree by generator ID on the rows used
for the quotient and the pinch. These checks do not construct the
comparison of towers or prove convergence.

# The coefficient at grade 33 is one

Use the same tower and chart assumptions as in
[§52](../52-high/#targets-through-grade-36). In its notation we get
$$
 \boxed{\lambda=1,\qquad d_3 X_{33}[2]=7\bmod\langle64\rangle
                 \quad\text{at }Y_{36}.}
$$
Consequently there is **no additional incoming rank at $Y_{31}$**
from grades at least 13, by [the test on bit 1](../60-targets15/).
This settles one obstruction to continued lifting. It leaves both
possibilities for the rank of doubling.

The proof uses three overlaps in the ordinary signed calculation.
The key input is already available in the project. It is the
[nonzero third differential in absolute stem 73](../31-prime2-degree73/ehp.md)
proved using $S^9$. In particular the proof requires no choice of
a free coefficient from an unstable chart. This argument also
determines a third differential in absolute stem 58.

## Reduction to a rank on the 3-sphere

Write $U(m,s)$ for the $S^3$ second page in absolute stem $m$ and
filtration $s$. Let $\rho(m,s)$ be the rank of its outgoing third
differential, measured on page three. We claim
$$
           \lambda=\rho(136,22)=\rho(88,14)=\rho(73,11)=\rho(58,8).
$$
For each equality we use one of three runs of the signed equations
[through the stated span](../42-two-obstructions/#longer-signed-equations).
The following are all the inputs to the three runs. Widths use
the convention of [§41](../41-incoming37/high_driver.py) with
primary degree limit 21. There are no chart equations.

| Run | Absolute stems | Grades | Widths | Cover |
|---|---|---|---|---|
| High | 125–204 | 18–37 | 16,15,13,11,9 | 123 |
| Middle | 84–140 | 12–26 | 16,15,13,11,9 | 82 |
| Low | 55–88 | 6–17 | 16,15,13,11,9 | 53 |
| Small spheres below | 42–62 | 2–13 | 17,16,14 | 40 |

For the [finite stable replacement](../23-prime2-compression/compression.md#stable-layers)
kill homotopy below the indicated cover $c$. Use the comparison
through $2c-4$ and take $D_s=2c-5-(s-s_{\min})$. In every case
the last cutoff is above the top of the strip and $c$ is two
below its bottom. Scalar cancellation between adjacent layers
preserves the displayed band. For the small spheres the same
primary identification applies with bottom module
$\Sigma^n\mathbb F_2$ in place of $\Sigma^3\mathbb F_2$.

At the four rank tests all second columns into and out of the
source vanish. The second columns into the target vanish as well.
The [checks](ranks.hpp) give the following matrices of direct
third entries, specified by the only possibly nonzero position.
Each target is in stem $m-1$ and grade $s+3$.

| $(m,s)$ | Source dimension | Target dimension | Position in binary masks |
|---|---|---|---|
| $(136,22)$ | 4 | 3 | $1\to1$ |
| $(88,14)$ | 2 | 2 | $1\to1$ |
| $(73,11)$ | 2 | 2 | $1\to1$ |
| $(58,8)$ | 1 | 2 | $1\to1$ |

Indeed on each source unit there is no carry, and the scalar
entries on the indicated tests from all grade-$s+1$ corrections
are zero. All tested intervals are direct or empty. Thus the
entry in the last column equals the intrinsic rank. The high run
equates its entry with the direct scalar from $X_{33}[2]$ to
$Y_{36}[1]$. Here again the second column and every correction on
the test vanish. The other runs equate the successive entries.
In particular no identification of free parameters between runs
or of bases between the signed calculation and the lambda algebra
is needed.

By [§31](../31-prime2-degree73/ehp.md) the first unit in
$U(73,11)$ has nonzero third differential. This is the comparison
of the stable $d_3 C''=nm$ with the maps on the nine-sphere in
absolute degrees 76 and 75. Hence $\rho(73,11)=1$, proving the
displayed result.

An [independent check in stem 58](small.md) uses a zero second
differential on $S^6$ and postcomposition with the Hopf map. The
argument via §31 and the pair bounds do not require this check.

## Consequences for the bounds

In [§60's count of targets](../60-targets15/) use $A_{31}=0$,
$A_{29}\le i_{32}$ and $A_{32}\le i_{34}$. The other three
additional ranks are at most one each. Set
$Z_j=\sum_{s=j}^{35} z_s$. The same count, with the
[shared ranks through 21](../60-grade18/), gives
$$
\begin{aligned}
 Z_{13} &\le 21+i_{32}+i_{34},\\
 Z_{15} &\le 17+i_{32}+i_{34},\\
 Z_{13}+c_{21} &\le 19+i_{32}+i_{34}+i_{18}+i_{19},\\
 Z_{13}+c_{19}+c_{21} &\le 19+i_{32}+i_{34}+2i_{18}+i_{19}.
\end{aligned}
$$
For the first two inequalities deduct three unavailable places
at grades 29, 31, 32 from the earlier bounds 24 and 20, restoring
at most $i_{32}+i_{34}$ of them. For the last two also deduct
$3-r$ for the incoming rank $r$ at 21 and apply the bounds on
$r+c_{21}$ and $r+c_{19}+c_{21}$. The [integer checker](../../data/bounds_current.py)
removes $(19,4),(19,5),(20,6)$ from the [62 pairs](../61-unit32/),
leaving 59 at this step.

## Replay

    python3 -B math/62-lambda/signed.py
    python3 -B math/31-prime2-degree73/run.py ARCHIVE
    python3 -B data/bounds_current.py

The first command uses the [bundled primary columns](primary.json.gz).
Use `--window high`, `middle`, `low`, `small` or a sphere dimension
to isolate a run. With `--archive ARCHIVE` it regenerates all
inputs from [the pre-simplification archive](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify).
For the small runs it changes only the sphere dimension in
`work/src/compact.cpp`, calculates through absolute stem 75
and grade 15, and extracts the degree-21 bands as in
[§33](../33-secondary/primary214.py). It checks agreement with
`full21.res` on $S^3$. The second command checks the inputs of the
degree-73 EHP comparison including the archived nonzero stable
third differential. The third checks the integer deductions.

# A sixth differential into grade 28 and a fourth incoming image at 30

Under the hypotheses and in the notation of the
[calculation through 27](../42-two-obstructions/), we have
$$
  \boxed{[16]\,d_6 X_{22}[8]=1\text{ at }Y_{28},\qquad E_7(X_{22})=0.}
$$
In particular $z_{22}\ge1$. We also find $i_{30}\ge1$ and, with
the [incoming cutoff](../41-incoming37/), $I_{30}=0$.

## A lift through 27

Use the relative tower starting at 22. Consider the two input cells
$S=\{X_{22}[8], X_{23}[8]\}$. They form an antichain in the
[order of the extended signed calculation](../42-two-obstructions/#longer-signed-equations).
Up to grade 27 every interval from these inputs to a stem-199 cell
is direct or empty. Both scalar columns have value one on $Y_{26}[32]$
and $Y_{27}[16]$ and zero on all other stem-199 cells.

To realize the correction, work in the upward closure of $S$ through
grade 27. All stem-199 cells there are in an antichain. Their downward
closure in this subdiagram consists of just the two layers of endpoints
by the interval check. The sum of the two input units has zero
connecting image in this diagram since the columns agree. It lifts
over the remaining layers of the upward closure because none of those
layers has nonzero $\pi_{199}$. Mapping to the original relative tower
gives a lift of the indicated grade-22 unit through grade 27.

## The next obstruction

For **any** such lift, consider the two tests
$A=Y_{26}[16]$ and $B=Y_{28}[16]$. The only possible correction reaching
either test is $X_{24}[2]$. This factor is incomparable with the initial
unit, the two outputs are incomparable with each other, and the four
input-to-output intervals are direct or empty. The
[verified columns](through28.hpp) give
$$
\begin{array}{c|cc}
 & A & B\\ \hline
 X_{22}[8]&0&1\\
 X_{24}[2]&1&1
\end{array}
$$
As in the [two-antichain argument](README.md#a-common-set-of-corrections),
project to the downward closure of the outputs and null the projection
outside the upward closure of these inputs. All omitted stem-200
factors in this projection have been prescribed zero at the first
grade. This gives a single coordinate $u$ at $X_{24}[2]$ for the two
tests. As the lift extends over grade 26, $A$ gives $u=0$. Thus $B$
gives one. On an initial zero symbol the same calculation gives zero
on $B$, so the functional annihilates the earlier boundary ambiguity.
This proves the displayed sixth differential. A noncycle cannot have
been an earlier incoming boundary.

The third kernel at $X_{22}$ has basis 4 and 8, and 4 is a
[third boundary from $Z_{19}$](../34-doubling/#which-symbols-pass-a-test).
The sixth differential removes the last direction. It increases the
outgoing rank by one beyond the original allowance, and its target
$Y_{28}$ occurs in none of the
[joint tests on doubles](../42-two-obstructions/#counting-dimensions-only-once).
Thus this rank can be reserved in addition to those counted there.

The same replay also checks [the raw cycle bounds in degree 199](../49-targets/#grades-20-through-37) from grades 20 through 31.

## The two lifts from 30

The second differential from the five-dimensional $Z_{30}$ has three
independent columns on 1, 2 and 8. The matrix with rows given by
tests 1, 8 and 64 at $X_{32}$ and these three input columns is lower
triangular with unit diagonal. There are **no** comparisons from
either $Z_{30}[4]$ or $Z_{30}[16]$ to any stem-200 cell through grade
34 in the computed order. Each therefore lifts through grade 34 by
the same upward closure argument. These two units exhaust the second
kernel. This proves that no outgoing differential from 30 is possible
on pages three and four.

At 35 and 36 the [length calculation](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bockstein_20261214/inputs/work/sub60/audit/current_budget.json)
exhausts the targets with second images and outgoing losses. The
[relative endpoint at 34](../41-incoming37/#a-relative-endpoint-at-34)
rules out every arrow from 30 into grades at least 37. Hence
$I_{30}=0$. In particular the [primary test at 30](README.md#other-primary-images-and-incoming-ranks)
gives $a_{30}+c_{30}+i_{30}\ge1$.

## A fourth incoming direction at 30

Work first with the relative tower starting at 23. Use each of
$Z_{27}[8]$, $Z_{27}[4]$, $Z_{28}[8]$ separately, then the sum
$$
                   Z_{23}[8]+Z_{26}[2]+Z_{27}[1].
$$
The three summands are incomparable. For these six units all intervals
to stem 200 through grade 30 are direct or empty, and the stem-200
outputs in the upward closure are an antichain. The
[signed columns](through28.hpp) vanish through 29 for each of the four
choices, after summing in the last case. At 30 the columns are
$$
                    16,\quad32,\quad64,\quad4+64\epsilon
                     \qquad (\epsilon\in\mathbb F_2).
$$
Here the addition in the last expression denotes mask addition.
The upward closure argument used for the lift through 27 realizes all
four lifts through 29. To read the connecting images at 30, include
the stem-200 outputs at 30 in the two-layer diagram, then lift only
through 29. Naturality gives the displayed obstruction coordinates.

Consequently four independent raw directions at $X_{30}$ are incoming
boundaries, including mask 4. The
[original allowance](../34-doubling/#which-symbols-pass-a-test)
charges just $16,32,64$, so $i_{30}\ge1$. The first three directions
arise already on pages three, three and two. The fourth arises on
some page through seven in the relative tower. Its raw representative
is all that is needed, even if an earlier differential already accounts
for it. Every raw incoming image from the tower beginning at 23 lies
in the boundary space through page seven of the full tower. Indeed the
page filtration of that space is by the starting grade of the lift,
with the earlier pages using later starts. Thus this additional rank
is independent of every incoming rank from grades at most 19.

This gives a seventh reservation in the
[incoming inequalities](README.md#other-primary-images-and-incoming-ranks).
For $12\le s\le19$,
$$
             7+\sum_{j=s}^{19} I_j \ \le\ \sum_{t=r(s)}^{37} i_t,
       \qquad r(s)=\begin{cases}s+2&s\le17,\\s+4&s\ge18.\end{cases}
$$
The six other reservations have different targets and $I_{30}=0$.

## Computation

Use the [finite stable replacement](../23-prime2-compression/compression.md#stable-layers)
on grades 16 through 36 with $D_s=235-(s-16)$ and $T^{37}=0$.
The smallest truncation degree is 215. Stems 183 through 211 in grades
18 through 34 lie in the interior. The [signed calculation](through28.py)
uses the spans and degree limits of the larger
[grade-27 test](../42-two-obstructions/#longer-signed-equations), including
the equations across eight grades. It checks 2,343 primary columns
and 37,823 arrows and uses 1,390 second and 869 third columns, with
independent earlier-boundary coefficients and the ordinary free
parameters left unspecialized. The last targets included in the second
and third charts are in grades 34 and 32 respectively.

Run the following with Python 3.11 or later and a C++20 compiler.

    python3 -B math/44-doubling/through28.py

The [ordinary input](ordinary28.txt) can be rebuilt with
**--archive ARCHIVE** from the extracted
[archive/pre-simplify](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify)
tree. For the [primary input](primary28.json.gz), use **--from-dg DIR**
with the compact resolution files for grades 17 through 34. To rebuild
both from scratch use **--recompute ARCHIVE**. The grade inequalities are
in **add28** and **add30** in [verify.py](verify.py).

# A forced incoming boundary at 18 or 19

Under the [signed tower hypotheses](../42-two-obstructions/) and the
[Moore comparison hypotheses](../60-grade18/) of the previous calculations,
we obtain
$$
                       i_{18}+i_{19}\ge 3.
$$
The two known third images at 19 are already included in $i_{19}$.
There is at least one further independent boundary across these two
grades. This lowers the maximum of $b$ to five.

## Three entries in the same coordinates

Use $Z_s=U(201,s)$ and $X_s=U(200,s)$. A bracket on a symbol is a
binary mask. For a direct interval write $D(x,y)$ for its scalar
entry, taking zero for an empty interval. In the numbering of the
[eight incoming columns](../60-grade18/#the-incoming-ranks) put
$$
\begin{aligned}
 A_3 &= D(Z_{14}[4], X_{18}[8]),\\
 B_1 &= D(Z_{14}[1], X_{19}[8]),\\
 B_6 &= D(Z_{13}[4], X_{19}[8]).
\end{aligned}
$$
The [signed check](check.hpp) gives the following identity over
$\mathbb F_2$ in one choice of coordinates.
$$
                    \boxed{A_3+B_1+B_6=1.}
$$

For each of the three sources the check includes **every** cell of
stem 200 in the subsequent grades through 18. All intervals to these
cells are direct or empty. The scalar entries vanish except possibly
at $X_{18}[8]$. The interval from each source to $X_{19}[8]$ is
also direct or empty, and the two tested outputs are incomparable.

If any source has a nonzero entry at $X_{18}[8]$, use its lift
through 17 in its upward closure. Its connecting symbol at 18 is
exactly 8, giving $i_{18}=1$. Otherwise all three sources lift through
18, and $A_3=0$. The identity gives $B_1+B_6=1$. At least one of the
last two sources therefore has a connecting representative with bit
8 set at 19. This is independent of the
[two known images](../34-doubling/#which-symbols-pass-a-test)
on 2 and 4, giving $i_{19}=3$.

Here the lifts use the [upward closure argument](../52-middle/#two-products-with-the-same-leading-symbol)
separately for each source. In its closure each tested obstruction
cell has only that source as a strict predecessor. Extend over the
zero obstructions first and then over the remaining cells below
the terminal grade, where the obstruction groups vanish. Projection
to the tested terminal cell therefore reads exactly the indicated
entry. A connecting symbol counts as an incoming boundary even if
the same direction can be hit on an earlier page. The proof never
requires that all three entries be intrinsic individually.

## How the relation is checked

Use the [finite stable replacement](../23-prime2-compression/compression.md#stable-layers)
in stems 163 through 214 and grades 9 through 20. The
[driver](replay.py) checks 1,771 primary columns and 62,896 arrows,
including all two-step composites through degree 27. There are
1,153 second and 621 third chart columns. The third chart starts
at stem 173. No third column is imposed in the omitted stems.
The second-chart substitutions are $q_2=1$ and $q_5=q_6=0$ by
[§57](../57-moore/), [its degree-190 comparison](../57-moore/moore190.md)
and [§33](../33-secondary/).

The secondary gauge uses degree 24, with equations through degree
25 and retained entries through 22. The signed equations of spans
four through seven use degrees through 21, 19, 17 and 15 respectively.
Only scalar entries of the last operation are needed.

The [additional equations](stage.hpp) use the primary tables of
[§58](../58-grade15/) and [§60](../60-grade18/#four-additional-double-moore-tests).
The order and obstruction checks are repeated in this window **before**
using each comparison. In particular the two tests at 192 and 193
at span three give $w=v=0$. The top tests at 191, 185 and 186
then have zero obstruction, with the two inputs $2$ and $1+a\,8$
at 186 as in §60. At span four both inputs at 193 have zero tested
obstruction. All possible later corrections to those tests are
included. The first test at 192 uses the same bottom correction
in both readings. These equations are followed at each stage by
the [parameter values and Boolean reductions of §67](../67-chi/#replay).
The final check adds three reduced rows and requires the singleton
constant one.

## Numerical consequence and replay

The [integer certificates](../../data/duals.json) give $b\le5$,
$a+2b\le34$, $a+3b\le38$, $3b-a\le-6$ and $b-a\le-16$.
The [56-pair list at §68](../../data/duals_rank21.json) loses
$$
 (31,2),\ (29,3),\ (27,4),\ (24,5),\ (25,5),\ (21,6),\ (22,6).
$$
This leaves **49 pairs**. Their exact description in the model is
$$
 0\le b\le5,\qquad
 \max(23-b,21)\le a\le\min(33-b,34-2b,38-3b).
$$
The calculation permits either value of $i_{18}$ and leaves all
eleven pairs at $b=0$.

    python3 -B math/69-incoming/replay.py
    python3 -B data/bounds_current.py

Use `--archive ARCHIVE` to compare the chart with the extracted
[archive tree](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify),
`--from-dg DIR` to verify the primary columns from compact resolution
files, or `--recompute ARCHIVE` to regenerate both inputs.

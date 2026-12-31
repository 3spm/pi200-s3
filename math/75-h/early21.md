# An early double at 21 requires an incoming direction at 18

Use the [standing hypotheses](../74-global/) and the ordinary minimal
tower with inclusive endpoints. Write $A_j$ for the degree-200 group
through $j$. The letters $X,Y,Z$ denote the ordinary cells in stems
200, 199 and 201. An input mask specifies a vector and an output mask a
dot product, in the original coordinates unless specified otherwise.
Put $d=i_{18}$.

We prove the following restriction on **finite** doubles.
$$
 d=0\quad\Longrightarrow\quad
 \ker\big(2A_{27}\longrightarrow A_{18}\big)
       =\ker\big(2A_{27}\longrightarrow A_{21}\big).               \tag{1}
$$
In particular $c_{21}\le i_{18}$. Together with the three remaining
candidate layers at 30, 32 and 34 this gives $b+h\le4$.

The proof uses the two missing normalizations on $X_{13}$. Both
only need to work through 21. For mask 38 we use
[the Moore coextension argument](x38.md). The other normalization is
proved below. Assume $d=0$ throughout the proof of (1).

## Prescribing the first two bottom entries

There is an ordinary relative lift from 13 through 27 whose restriction
through 15 is the lift supported on $X_{13}[32],X_{15}[64]$ in
[the common signed placement](../../A_28.md#a28double13).
Indeed the two prescribed ordinary inputs extend through 18.
In their upward closure all reached scalar obstruction cells through
that layer have only direct entries with sum zero, as checked in
[the first projection](check32.hpp). Neither input precedes a
different input cell in the bottom stem through 15.

For the longer lift start from the [five-dimensional kernel at
13](../74-outgoing/finite20.md). Compare its lift on 32 to the
prescription through 18. The difference can be taken starting at 14
and hence its symbol there is a third cycle. Every such symbol lifts
through 27. Indeed the two losses at 14 through 20 are the second and
third losses, the one arrival at 21 is already supplied from 18, and
the [saturation from 22 through 27](../60-targets15/#saturation-through-grade-27)
leaves no further loss. Subtract a lift of that symbol. The remaining
difference can be taken from 15 through 18 and its third cycle
[lifts through 27](../57-moore/survival.md). Subtract once more.
This matches the given bottom through 15 without assuming the
existence of a homotopy class with that prescribed start.

## Four tests for the Moore extension on 32

Use the Moore source $P_{200}=S^{200}\cup_2 e^{201}$.
On top take $Z_{14}[8],Z_{15}[1]$. Write
$$
 M=\{X_{13}[32],X_{15}[64],Z_{14}[8],Z_{15}[1]\},\qquad
 N=\{Z_{13}[4],Z_{14}[1]\}.
$$
We also allow the two pinches in $N$, with a common coefficient.
In addition include $Z_{14}[64]$, the only possible successor of
the six specified inputs in the two input stems through 15, and all
bottom and top corrections from 16 on. The displayed members of
$M\cup N$ form an antichain. In constructing the top, the successor
at 14 is harmless in all the following projections. The single-layer
restriction to the bottom is onto, so at each step we can use the
specified bottom extension.

For the top tests through 18, every reached output has only direct
intervals from the possible inputs. The reached outputs form an
antichain as do the contributing inputs. The sum on $M$ is zero on
each output. All remaining inputs give zero separately, except for the
possible entries on $X_{18}[8]$ from $N$. For each of the two sources
in $N$ and also $Z_{14}[4]$, the only possible ordinary obstruction
through 18 is on this same cell. Each entry there must be zero, since
a nonzero entry would give an incoming symbol at 18. Thus these
choices give a Moore lift through 18.

For a direct or empty interval let $D$ be the scalar or $Sq^1$ entry
according to the degree, extended by summing over sets of cells.
The [relation of §69](../69-incoming/) is checked again here.
$$
 D(N,X_{19}[8])+D(Z_{14}[4],X_{18}[8])=1.
$$
Thus the common coefficient of the two pinches can be chosen to
cancel bit 8 at 19. To justify the change, add the ordinary partial
lifts of each of the two pinches through 18 in its upward closure.
Their entries on the indicated bit at 19 are direct and this test
is incomparable with the only possible earlier obstruction.
By the [finite double restrictions](../74-rank/joint.md#finite-doubles-through-27)
the top obstruction at 19 belongs to $\langle2,4,8\rangle$.
Remove 2 and 4 by $Z_{16}[1,16]$. At 20 the only possibility is
8, removed by $Z_{17}[2]$. Indeed the double lifts through 27, and
[the kernel at 20](../74-outgoing/finite20.md) meets the image from
27 trivially, with 8 the unique incoming direction. These three
pinch columns are included in the check.

The decisive projection uses four outputs in the same diagram.
$$
             O=\{X_{21}[48],X_{19}[8],Y_{21}[16],Y_{19}[8]\}.
$$
In the signed basis of §67 the first test is the new coordinate 32.
We include the last test because in this placement the $X_{16}[1]$
correction contributes both to that coordinate and to $Y_{19}[8]$.
The outputs and contributing inputs form separate antichains and
all intervals across are direct or empty. Hence the
[common projection](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
reads all four tests with the same choice of corrections.
Each allowed input outside $M$ gives sum zero, including both
pinches in $N$. For the remaining sum put $Q_s=U(197,s)$ and
$T_s=U(198,s)$. The checked identity is
$$
\begin{aligned}
 D(M,O)={}&D(\{T_{12}[1],T_{14}[16]\},\{Q_{18}[16],Q_{20}[2]\})\\
 &+ D(\{T_{12}[1],T_{14}[16],Y_{12}[1]\},\{T_{17}[4],T_{18}[2]\}).
\end{aligned}
$$
These are the [two readings of the same obstruction](../../A_28.md#a28double13)
in this very placement. The equality of those readings uses rank one
at $Y_{21}$. Their individual values are unnecessary.

The last three tests on $O$ vanish because the Moore lift reaches
20 and the bottom reaches 21. The top obstruction at 21 thus has
zero dot product with 48. With this null it represents the double
of a class through 27, so the symbol itself lifts through 27 by
lifting the double off the earlier layers. The
[only possible line](../55-joint21/power.md) is 18, using also
[the failure of 8](../42-two-obstructions/). Since $[48]18=1$,
the obstruction vanishes. We have produced a lift on 32 with
zero double through 21.

## Applying the two normalizations

Take any $x\in A_{27}$ with $2x|_{18}=0$. The [finite splitting
through 20](../74-outgoing/finite20.md) already gives $2x|_{20}=0$.
Work now through 21, retaining the original double there.
Remove the actual involution at 12 if needed. The symbol at 13 is
in the kernel of $[8]$. The following five vectors form a basis.
$$
                          1,\ 4,\ 16,\ 32,\ 38.
$$
The first three have the [normalizations through 21](../68-rank21/).
Use the lift just constructed on 32 and [the second lift](x38.md)
on 38. Each has zero double in the absolute group through 21.
Subtracting them leaves a representative from 14 with the same
absolute double as $x$. Remove the two Moore lifts on 67 and 56
at 14 as in §68. The remaining symbol belongs to
$\langle68,8,32\rangle$.

Apply the [chosen null of §60](../60-grade18/#choosing-a-null-of-the-double)
to this prescribed bottom through 21. Its obstruction at 18
represents the zero absolute double, so it is zero as $d=0$.
The second test there removes bit 8 at 19. The remaining pinches
through 20 are as above, and [§67](../67-chi/) gives zero on
$[48]$ of the obstruction at 21. This is still a representative of
the original double through 21. Hence it lifts through 27, even
though the subtracted halves need only exist through 21. More
explicitly the representative supplied by a null of the original
double lifts over the longer interval, and a different representative
differs by an incoming symbol with a connecting lift over the tail.
Again only the line on 18 is possible, proving (1).

## Rank consequences

The [projection of finite doubles](../74-rank/joint.md#finite-doubles-through-27)
through 23 has no further direction beyond the two at 18 and 21.
When $d=0$ the half on 65 realizes the direction at 18. Thus the
projection has rank exactly one in this case. In the notation of
[the integer projection](../74-rank/joint.md#integer-projection)
we have
$$
 d=0\quad\Longrightarrow\quad c_{21}=0,\qquad u=S_{18}.
$$
Here $u$ is the excess of the finite rank over $c_{18}+c_{21}$.
For $d=1$ the early actual rank is at most one because the
direction at 18 is incoming. Consequently the early actual rank
is always at most one. Each of the three high slots contributes
at most one to the sum of the doubling and pinch ranks there,
which gives $b+h\le4$.

## Replay

Run from the repository root with assertions enabled.

    python3 -B math/75-h/low21.py
    python3 -B math/75-h/primary21.py
    python3 -B math/75-h/w.py
    python3 -B math/75-h/count.py

The first driver reuses the signed input, equations and basis of
[the degree-198 calculation](a28T14.py) and reruns its checks before
the two additional projections. The second computes the primary
comparison on the original basis. The two counts use the same
integer model as the exclusion at 28 with the two finite restrictions
above.

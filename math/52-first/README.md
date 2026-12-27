# A jump from grade 15 or another loss

Under the [signed comparison and finite-source hypotheses](../45-no15/)
with the [grade model](../../data/baseline_787/transfer/jumps.py), we obtain
$$
                \boxed{m_{15,18}+z_{15}+i_{18}\ \ge\ 2.}
$$
Here $X_s,Y_s,Z_s$ are the ordinary second-page groups of stems
200, 199 and 201. Brackets give binary masks, added by XOR. As in the
[grade-18 projection](../48-grade18/), the incoming rank $i_{18}$
has no prepaid part. One outgoing rank at 15 has
[already been proved](../15-prime2-comparison/).

## The Moore obstruction

Take $P=S^{200}\cup_2 e^{201}$ with pinch onto the top cell.
Use the relative tower on grades 15 through 18. The class to test on
the initial layer has bottom $X_{15}[69]$ and top $Z_{15}[3]$.
The three units in the bottom mask are $1,4,64$. The two top units
are $1,2$.

The [signed check](check.hpp) gives the following direct entries.
The first two rows are ordinary scalar entries. The third row gives
the coefficients contributing on the Moore top, namely the
$Sq^1$ coefficient from stem 200 and the scalar from stem 201.

| Output | Bottom 1 | Bottom 4 | Bottom 64 | Top 1 | Top 2 |
|---|---:|---:|---:|---:|---:|
| $Y_{17}$ | 8 | 0 | 8 | | |
| $Y_{18}$ | 32 | 0 | 32 | | |
| $X_{17}$ | 64 | 10 | 64 | 10 | 0 |

The grade-16 sums vanish. Write $h(x)$ for the direct $Sq^1$ column
from $X_{15}[x]$ to $X_{18}$ and $d(z)$ for the direct scalar column
from $Z_{15}[z]$ to $X_{18}$. On the five units the test gives
$$
          h(1)+h(4)+h(64)+d(1)+d(2)=8(p_{1011}+p_{1012})=8.
$$
The first equality comes from the same signed equations with the
third chart, the second from the
[degree-73 comparison](../31-prime2-degree73/). No individual
column in this sum needs to be specialized.

Here are the details of the evaluation. On the bottom sphere the
only possible obstruction cells are in stem 199. On $P$ the possible
obstruction cells are in stems 199 and 200. Indeed maps to the
suspended layer are read in reduced cohomology of $P$. The bottom
obstruction is unchanged by restriction, and on top the operation
of degree one acts by $Sq^1$ of the bottom generator.

For each output take its downward closure as in the
[common correction argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
In the bottom calculation no later stem-200 input precedes any of
the outputs through 18. This uses the absence of primary scalars
and the order check on grade 16. In the top calculation no stem-200 or
stem-201 input after grade 15 precedes any output through 18.
Every relevant interval from the chosen initial units is direct or
empty. Thus the other initial coordinates can be nulled, with the
null extended off the upward closure of the chosen units since the
discarded factors after grade 15 admit no maps from the source. The resulting
obstruction on each output is exactly the sum of the direct entries,
independent of all higher corrections.

The ordinary input therefore lifts through 18. The Moore input lifts
through 17 and its obstruction at grade 18 is pure top $X_{18}[8]$.

## Passing to an actual double

The ordinary third differential at 15 accounts for
[at least one rank](../15-prime2-comparison/) in $z_{15}$.
Indeed $X_{15}[128]$ is a [second cycle](../33-secondary/) and
its third image has bit 64 at $Y_{18}$, where the second image
is zero. If $z_{15}=1$, the third cycle $X_{15}[69]$ therefore
lifts through the entire tail. Write $x$ for such a lift and
restrict it through 18.

Choose the Moore lift through 17 to have bottom precisely this
restriction of $x$ through 17. Indeed the difference on the bottom
starts at 16 and is killed by two through 17, since the primary
doubling on $X_{16}$ is zero. It extends over $P$ on that interval.
Add this extension without changing the initial Moore symbol or the
calculation of the obstruction.

The extension gives a null of $2x$ through grade 17. With this null
the grade-18 representative of $2x$ equals the top obstruction just
computed. To see this, fix the bottom lift $x$ through 18. Extending
over the top disk amounts to extending the chosen null of the degree-two
composite. Its obstruction in the fiber of grade 18 is exactly that
composite with its grade-17 null, up to sign, which is immaterial on
the layer. This is the same comparison of the two fibers as in the
[Moore argument at 15](../prime2-dec20/jump15.md).

If $i_{18}=0$ the symbol 8 is nonzero on passage to the absolute
group, so this is an actual double starting at 18. No half starting
at 16 or later can give this symbol. Indeed the downward closure of
this output on grades 16 through 18 has no stem-200 or stem-201 cell
among its strict predecessors. Its degree-200 group is therefore a
single copy of $\mathbb F_2$, as in the [grade-18 projection](../48-grade18/).
Every double from that interval projects to zero, and there is no
incoming boundary on the last layer to change the symbol. Thus
$m_{15,18}\ge1$. This proves the inequality in all cases.

## Verification

Run `python3 -B math/52-first/replay.py` from the repository root.
It uses the [ordinary columns and primary resolution](../45-no15/)
and the [signed solver](../33-secondary/) through span four.

## Further test at 19

An open test is to distinguish the two summands $4$ and $65$ of
the bottom mask $69$. Track the obstruction on bit 8 at $X_{19}$
after imposing the ordinary conditions on bit 8 at $Y_{19}$ and
bit 1 at $Y_{20}$. In this calculation retain the correction on bit
4 at $X_{18}$ and the top input on bit 1 at $Z_{15}$ simultaneously.
The latter also enters the cancellation at $X_{17}$. A candidate
for a separate comparison on the $65$ summand is the $Sq^1$ entry
from bit 1 at $U(202,13)$ to bit 32 at $U(202,15)$. This is a
search suggestion only. No result at 19 is used here.

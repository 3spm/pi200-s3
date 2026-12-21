# Using actual lifts to constrain both ranks

15 December 2026. Let \(X=\pi_{200}(S^3)_{(2)}=C_2^a\oplus C_4^b\),
\(L=a+2b,\ G=a+b\). We use the assumptions of the
[ordinary ledger and mixed comparison](../bockstein_20261214/joint_bound.md)
and the [three split classes](../lower_20261215/LIFTS.md).
All matrix coordinates below are binary bit masks.

## Simultaneous quotient and capacity calculation

Given filtered maps determining order-two classes, let \(P_t\) be
linear tests on their symbols in increasing filtration, factoring through
the quotient by doubles and the next filtration after incoming
boundaries are removed. Tests can be taken in different comparison
towers. Give the already allowed ambiguity \(D_t\) and candidates \(Y_t\)
as columns. Include actual lifts already known. Set
\[
 h_t=\operatorname{rank}P_t[D_t\mid Y_t]-\operatorname{rank}P_tD_t .
\]
The total certified dimension in \(X[2]/2X\) is at least the sum of these
increments minus losses from restricting the candidate sources to actual
cycles and the maximum possible boundary loss in the remaining tests.
For the latter, create one vertex per possible boundary source \(V_s\)
of capacity
\[
 \dim V_s-\dim Z_s^{\rm known}-\text{earlier outgoing rank}.
\]
Here \(Z_s^{\rm known}\) is a subspace of raw final cycles. A lift
over a Moore source with prescribed nonzero restriction supplies an
extra such cycle, independent of all top-cell images. For several
possible choices use the least joint rank over the allowed choices.
Connect an input vertex to each reachable target, with the appropriate
rank cap. Give a target capacity \(h_t\).

Proof. After restriction to cycles, take the actual decrease of
candidate rank on quotienting by each successive page of boundaries.
These decreases sum to at most \(h_t\) at the target and consume at
most the successive outgoing ranks at the source. Those ranks
telescope to at most its stated capacity. The decreases thus give a
feasible flow. This proves the claim by taking the minimum cut. For
a fixed choice of source vertices on the near side of the cut, put
each target on the cheaper side. This yields the finite algorithm in
[split.py](driver/split.py). Images in different filtrations of
\(X/2X\) are independent by taking the first nonzero filtration of
a proposed relation. This is the relevant filtration even when an
image is computed using a different comparison tower.
See also [rank transport](../bockstein_20261214/theory_agent/transport.md).

## A loss that is no longer possible

Use \(I_s\) for the outgoing rank in \(U(201,s)\) beyond the already
paid counts \(0,0,2,1,0\) for \(s=12,\ldots,16\).
Put \(I=\sum I_s\), \(O=67-L-I\). Nonnegativity and the precise
scope of these charges follow from the
[shifted endpoint](../bockstein_20261214/theory_agent/split_rank.md)
and [transport](../bockstein_20261214/theory_agent/transport.md).
Let \(V_s=M(200,s)\), \(W_t=M(199,t)\) use a mod-two Moore **source**.
Restriction is \(k\), pinch on the source induces \(j\).

An actual order-two element at filtration 12 with symbol 3 exists
by [the product construction](../lower_20261215/LOWER.md), even
if \(I_{12}>0\). Exactness gives an extension over \(P_{200}\).
It must start at 12 since earlier Moore rows vanish or die and its
restriction starts exactly at 12.

At \(V_{12}\) the matrices are \(k=(1,2,0,0)\), \(j=(4,8)\), and
the 512 coordinate of \(d_2\) is \((1,1,0,0)\). Thus a symbol of
the extension is one of \(3,7,11,15\). Each is independent of
every subspace of \(\langle4,8\rangle\). In particular
\(2-I_{12}\) pinched raw final cycles plus this one leave at most
\(4-(2-I_{12})-1-1=I_{12}\) dimensions for higher outgoing
differentials. The last subtraction is for \(d_2\). All 20 cases
are checked, allowing even subspaces that may fail other tests.

| Filtration | Input classes or images of \(R\) | Tests | Rank before further losses |
|---|---|---|---:|
| 12 | actual 3 | no incoming or doubles | 1 |
| 13 | actual 1 and \(16,4\) | \(1,4,16\) | 3 |
| 14 | \(67,56\) | \(1,16\) | 2 |
| 15 | \(40\) | 2048 after \(j\) | 1 |
| 16 | \(1\) | 4 after \(Cj\) | 1 |
| high | actual split class in \(F^{93}\) | high nondivisibility | 1 |

Here \(R\) is the James–Hopf composite with the loop of the adjoint
of \(\eta_3\), and \(C\) is the coextension of \(\eta\).
The [13–14](../bockstein_20261214/theory_agent/split_rank.md)
and [15–16](../bockstein_20261214/theory_agent/transport.md) tests
use the original geometric and filtered comparisons.

In filtration 13 the [new class](../lower_20261215/LIFTS.md) is
independent of the full \(R\) image and there are no doubles since
\(h_0\) out of 12 vanishes. At 14 the two tests kill the allowed
second boundaries and the possible hidden doubles on actual cycles.
The two already paid noncycles at source 14 lie in the kernel of
\(R\). At 15 use the kernel of the paid \(d_2\). Among the Moore
sources only \(V_{12}\) can affect the last two low tests. Thus
restricting and taking the cut costs at most
\(\sum_{s=13}^{16} I_s+I_{12}=I\).

For generators, the double subgroup through 16 contributed by
\(F^{13}\) has dimension at most three by the truncated-tower
argument in transport. The quotient \(X/F^{13}\) contributes at
most one further double, since it has dimension at most two and
has a nonzero representative killed by two. The prefix therefore
gives \(25-4=21\) before losses. Including the one high class,
17 primary tests, two paid boundary deductions and three signed
mixed tests gives \(G_0=40\), or 37 using only primary \(R\).
Consequently
\[
 a\ge 9-I,\quad G\ge40-I-2O,\qquad 3b=2L-G-a\le85 .
\]
This first step alone gives \(b\le28\). The test does not assert
that \(I\) is small.

## Adding filtration 17

The [secondary \(\sigma\) proof](c17/proof.md) gives \(p_{2506}=0\)
in the actual third-differential chart under the same ordinary
track and finite-source assumptions. In particular the weight-128
functional is zero on the full incoming \(d_3\) from \(U(202,15)\)
and kills the earlier boundary 64. This discharges the additional
hypothesis of [the filtration-17 calculation](../bockstein_20261214/theory_agent/c17.md).

Write \(J\) for total outgoing rank from \(U(201,17)\). The shifted
endpoint gives \(0\le J\le O\). Test the image of
\(R_{201,17}(2)=112\) by weight 128 of \(Cj\). The test vanishes on
incoming \(d_2,d_3,d_4\) in \(W_{17}\). The only remaining edge
is \(d_5\) from the same \(V_{12}\) as before. Its shared capacity
stays at most \(I_{12}\). Restricting the new source costs at most
\(J\).

The same test gains one generator through filtration 17 by the
truncated argument in the linked calculation. The vector 112 is
killed by the primary \(R\) test there, and 4 is killed by both
primary and coextension tests but passes the signed hidden test.
Thus the three types of tests are independent. The \(J\) arrows
all land past this prefix and cannot consume a later generator
test, since the latter use outgoing ranks from stem 200 and
boundaries in stem 199. These charges are already separated from
the loss of ordinary length. Therefore
\[
 a\ge10-I-J,\quad
 G\ge41-I-2O+2J,\quad
 L=67-I-O .
\]

Eliminating the losses gives
\[
 3b\le83-J,\qquad a+3b\le93-I-2J,\qquad
 \boxed{b\le27,\quad a+3b\le93}.
\]
At the endpoint \(L=67\), \(a\ge15\). This last statement is
conditional on attaining the endpoint and does not change the
global floor \(a\ge3\). With only the primary \(R\) tests replace
41 by 38 in the displayed generator inequality, giving \(b\le28\).

Run `python3 -B batch_20261215/driver/split.py` and
`python3 -B batch_20261215/driver/split17.py` from the project root.
The second program recomputes the secondary witnesses and the
filtration-17 matrices before taking the new cut. The JSON outputs
are finite relaxations, with no claim of attainability.

## Moving the start to filtration 14

The [next calculation](fiber/v14.md) rules out one more double
at filtration 18 in the tower starting at 14. It does not need
the unknown fifth differential from \(V_{13}\).

Take \(A=\pi_{200}T_{14}/\mathrm{im}\,\pi_{200}T_{19}\) in the
absolute sphere tower. Its image is \(F^{14}X/F^{19}X\).
Use the initial-layer convention in
[transport](../bockstein_20261214/theory_agent/transport.md).
Any extra first-layer directions coming from the preceding GEM are
killed by 2 and may be subtracted before doubling. The ordinary
and first hidden matrices on the second cycles at 14, together
with \(h_0\) at 15, show \(2A\) has zero symbols through 16.

* At 17 the two paid incoming dimensions from 14 and 15 still apply.
The primary \(R\) tests have rank two modulo the paid boundary 8
in stem 199. The \(Cj\) test adds one and the hidden test on 4 adds
one as above. There is at most \(7-2-4=1\) double dimension,
before charging further boundary losses. As before, \(R\) tests
apply to the image of the actual doubled lift in the original group.
* At 18 the ordinary second-cycle space has dimension four.
The new bit-8 coextension test reads bit 2 on that space and
kills every possible incoming Moore boundary at this cutoff.
Thus \(2A\) has at most three dimensions there. In particular
the combined bound on leading symbols of \(2A\) through 18 is four
before additional loss charges.

The quotient \(F^{13}X/F^{14}X\) has dimension at most six. Its
map by doubling to \(2F^{13}X/2F^{14}X\) kills the three independent
order-two directions from the filtration-13 calculation apart from
at most \(I_{13}\) losses. Its contribution is at most \(3+I_{13}\).
The quotient at 12 contributes at most one. This bounds the doubles
through 18 by \(1+(3+I_{13})+1+3=8+I_{13}\) before further charges.
The corresponding prefix length allowance is 34. The rest contributes
one high generator, \(17-2\) primary tests, \(3-1\) hidden tests
and two deductions for paid boundaries. Thus
\[
 G\ge 42-I-I_{13}-2O+2J.
\]
Here extra losses from \(I\) reduce the prefix length at most once.
Loss of a test at 17 due to an extra boundary in stem 199 is charged
as in the prior generator count, at most once besides the ordinary
length loss at its source. Arrows counted by \(J\) still land after
the entire prefix. All extra ordinary losses are thereby covered.

Together with the previous cut this proves
\[
 \boxed{a+3b\le93-\max(1,I)-2J\le92},\qquad b\le27 .
\]
At \(L=67\) this strengthens \(a\ge15\) to \(a\ge17\). Equivalently
the new constraint is \(3L-a\le184\). The individual global
floor on \(a\) remains three. The [last replay](driver/split18.py)
uses the [cut at 17](driver/split17.py) and recomputes the raw
secondary witnesses for the new test.

## Joint next symbols at 17

Under the additional signed comparison on Moore sources described in
[the joint calculation](fiber/v17.md), the hidden symbols of \(q\)
and right \(\eta\) have one common change of lift. Its contributions
to the two tested coordinates are equal. Their sum is independent of
the choice and excludes one more possible double.

Here is the projection step. In \(F^{14}X\) use the actual order-two
images with masks 67 and 56 as available. Their subspace in that plane
has codimension at most \(I_{14}\). If both dimensions at 12 survive,
double the class with mask 2 to supply 68. The first hidden column is
68, there is no primary carry from 13, and the incoming second rank
from 12 is zero. Indeed \(R_{201,12}\) lands in the actual cycle line
3, and \(R_{200,14}\) is injective on the possible second outputs
\(2,8,32\). Thus 68 survives as an actual order-two symbol by the
exponent hypothesis. If only one dimension survives at 12, the
allowance of one double there becomes zero. This pays for missing 68.

After choosing a complement to the available order-two symbols, at
most \(I_{14}\) dimensions plus this possible one are needed outside
\(D=\langle2,8,16\rangle\). For the remaining classes take lifts in
the tower starting at 14 with first symbol in \(D\), subtracting any
initial GEM boundary as above. Use the subgroup of all these lifts.
Its doubles map onto the remaining doubles in \(X/F^{19}X\).
This avoids assuming that the chosen order-two normalizations have
order-two lifts to the truncated tower.

The joint test and the earlier hidden test on the literal kernel
add two independent ranks at 17. There are at most \(7-3-2-2=0\)
double dimensions there before additional charges. The bound at 18
stays three. Thus the double allowance through 18 falls to
\(7+I_{13}+I_{14}\) before target losses. Exactly as in the preceding
calculation this gives
\[
 G\ge 43-I-I_{13}-I_{14}-2O+2J,\qquad
 a+3b=2L-G\le91-(I-I_{13}-I_{14})-2J\le91.
\]
At \(L=67\) this forces \(a\ge19\).
The [combined driver](driver/split_joint.py) counts 1,052 integer
pairs remaining after this inequality, versus 1,055 after the cut at 18.
This is a count of the outer region. It makes no assertion that
each pair occurs for an admissible choice of matrices.


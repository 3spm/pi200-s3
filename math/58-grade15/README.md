# The doubling test on the full third kernel at 15

Use the [tower and signed hypotheses of §57](../57-moore/) and write
$X_s=U(200,s)$, $Y_s=U(199,s)$, $Z_s=U(201,s)$. Masks on inputs
specify binary vectors. A mask in an output test acts by dot product.
Let $K$ be the space of raw third cycles at $X_{15}$. We obtain
$$
     K=\langle65,2,4,8,16,32,256\rangle,\qquad
     2x\ \text{has representative}\ [1](x)\,X_{18}[8]
     \ \text{through grade 18}.
$$
Here $x$ denotes a lift of the indicated symbol. The formula holds
for every lift, including after arbitrary changes starting at 16.
The representative specifies the absolute double modulo incoming
boundaries. In particular **all 64** masks in
$65+\langle2,4,8,16,32,256\rangle$ give the same test. All lift
through 27 by the [rank count](../57-moore/survival.md).
These are choices of representatives for one test. They need not
remain distinct after dividing out boundaries.

## Two tests on a smash of Moore spaces

Use the [double Moore transfer](../57-moore/w12.md). We order the
four components as bottom, two middles, top. For a two-cell input
with degrees $n,n+1$, their degrees are $n-1,n,n,n+1$. Normalize
the comparison by adding $t$ times the pinch on the new Moore
factor, using the same scalar as in [§57](../57-moore/).
On symbols this replaces the upper matrix by its sum with $tI$.
Indeed the pinch copies the input to one middle and the top,
with no cross term. Denote the normalized morphism by $F$.

### First test

Take the two-cell input $(U(192,15)[29],0)$. The [primary rows](verify.py)
give
$$
                F(29,0)=(0,0,29,0).
$$
Test the third image at grade 18 by adding mask 8 on the bottom
$U(190,18)$ and mask 24 on the top $U(192,18)$. The test kills
$F$ of every possible two-cell output except possibly bottom unit 1
at $U(191,18)$. That unit has no scalar predecessor in the chosen
input or in either correction grade, so its coefficient is zero.

Here and below the [signed and order checks](check.hpp) use the same
coordinates. On the four units $1,4,8,16$ in the input the scalar
and $Sq^1$ columns at 16 vanish. At 17 the scalar columns are
$16,0,16,0$ and the $Sq^1$ columns are $2,6,6,2$. Their sums
vanish. These are direct or empty intervals, so both the two-cell
input and its middle-cell image pass their second obstructions.

Let $w$ be the sum of the direct $Sq^1$ entries from the four
middle units to mask 24 at $U(192,18)$. This is the entire tested
contribution of the initial symbol. The possible corrections in
the downward closure of the outputs are all at 16, incomparable
with the chosen units at 15. For a bottom correction the scalar
entry to 8 at $U(190,18)$ equals the $Sq^2$ entry tested by 24
at $U(192,18)$. The latter is the Cartan term on the smash.
A middle correction has zero tested $Sq^1$ entry and a top
correction has zero tested scalar entry. Every interval used
is direct or empty. The [common projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
therefore uses the same bottom correction in both readings.
The test vanishes on all earlier boundaries. Naturality on page
three gives $w=0$.

### Second test

On $(U(193,14)[1],0)$ we have
$$
                  F(1,0)=(2,4,1,1).
$$
Use bit 1 of the top $U(193,17)$. This test kills the image under
$F$ of the whole two-cell output at 17. No obstruction factor at
15 or 16 lies above a selected unit on either source. No possible correction at 15 or 16 precedes the
tested output. Thus the test reads the sum $v$ of the direct
$Sq^2$ entry on 2, the $Sq^1$ entries on 4 and 1, and the scalar
entry on 1. Again naturality gives $v=0$.

## Reading the double

The [ordinary rows](kernel.hpp) show that the second obstruction
on $X_{15}$ is bit 8 at $Y_{17}$ times the sum of bits 1 and 64.
At $Y_{18}$ these two units have the same entry 32, and unit 128
has entry 64. There is no later scalar correction to these outputs.
This gives the stated kernel.

For $x\in K$ take the Moore source with bottom $x$ and with
$Z_{15}[1]$ on top if bit 4 of $x$ is set, zero otherwise.
The bottom units 1 and 64 have equal $Sq^1$ entries at 17.
The entry on unit 4 is 10, cancelled by the scalar entry on
the chosen top unit. These are all the possible contributions
through grade 17. At 18 only bit 8 of $X_{18}$ can occur.
No later bottom or top correction precedes these outputs.
Write $h(j)$ for the $Sq^1$ entry at this bit from $X_{15}[j]$
and $d(j)$ for the scalar entry from $Z_{15}[j]$. Set
$p=p_{2409}=0$ by [§57](../57-moore/). In the common signed
calculation, the entries on the kernel basis are as follows.

| Input | Tested entry | Value |
|---|---|---|
| 65 | $h(1)+h(64)=w+p_{1011}+p_{1012}$ | 1 |
| 2 | $h(2)=v$ | 0 |
| 4 | $h(4)+d(1)=w+p$ | 0 |
| 8 | $h(8)=d(2)=p$ | 0 |
| 16, 32, 256 | Each $h(j)=0$ | 0 |

The first value uses the [degree-73 comparison](../31-prime2-degree73/).
The [null and restriction argument at 15](../52-first/#passing-to-an-actual-double)
applies verbatim. A change on the bottom starting at 16 is killed
by two through 17, so the Moore lift can be matched to the chosen
ordinary lift. The top obstruction through 18 represents its double.

In particular $i_{18}=0$ and survival of **any** mask in the indicated
coset would imply $b>0$. If $i_{18}=0$ and $b=0$, the subspace of
symbols lifting to the limit must be annihilated by bit 1. This is
stronger than the failure of a single specified mask.

## Replay

Run `python3 -B math/58-grade15/verify.py`. The calculation reuses
the comparison input in [§57](../57-moore/) and the first four widths
of its signed window. The optional `--archive` argument cross-checks
the comparison input with the archived resolution.

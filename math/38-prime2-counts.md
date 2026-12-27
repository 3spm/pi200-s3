# Combining the new losses with the doubling tests

> The pair counts here use the superseded split assumption at grade 37. See the [current count without that assumption](41-incoming37/).

Work under the chart, filtered comparison and convergence hypotheses of
the [seven tests](34-doubling/). Write $X_s=U(200,s)$, $Y_s=U(199,s)$
and $Z_s=U(201,s)$. The variables $c_t,i_t,z_s,I_s$ use the
[original grade allowances](../data/baseline_787/transfer/jumps.py).
The argument below counts distinct dimensions. It does not assume that
all surviving pairs occur as homotopy groups.

## An eleventh reserved outgoing rank

The [filtration-13 calculation](33-secondary/) gives $z_{13}\ge1$.
We first locate this loss. The ordinary third column on $X_{13}[8]$
is zero modulo the second image $\langle256\rangle$ in $Y_{16}$.
On $Y_{17}$ the two tests with masks 1 and 6 vanish on the obstruction
of any such lift. Their simultaneous kernel in the four-dimensional
target is $\langle6,8\rangle$. Both generators are earlier boundaries,
by the [comparison at grades 14 and 15](15-prime2-comparison/).
Consequently the class lifts through 17. Its obstruction at 18 is
nonzero by the same filtration-13 calculation. This is a fifth
differential, independent of the ten outgoing ranks reserved in the
[seven-test argument](34-doubling/).

To reserve it we must show that a new boundary in $Y_{18}$ cannot
invalidate the bound on $c_{17}$. In fact only the primary test at
$Y_{17}$ is now needed for that bound.

Assume first that the primary test loses no rank. In the
[coextension proof](13-prime2-filtration17.md#application-to-the-double)
the bit-128 test and the primary comparison put a possible double in
$\langle4,10,34,64\rangle$. Subtract the incoming line
$64+4p_{1251}$ as there. The coextension test at $Z_{19}$ removes
the 34 coefficient, without any use of a hidden test at $Y_{18}$.
The line 10 is already a boundary. The [obstruction through 22](27-prime2-fifth/)
excludes 64 from the raw final cycles. Since $64+4p_{1251}$ is a
boundary modulo 10, this forces $p_{1251}=1$ and excludes 4 from those
cycles as well. Here one uses the connecting representative of a
boundary, which lifts along the whole tail. This proves $c_{17}=0$.
If a further boundary reduces the primary rank at $Y_{17}$, charge
at most one dimension as in the seven-test argument.

Thus $Y_{18}$ has dropped out of the list of targets for this joint
bound. With $T=\{17,19,21,22,26,29,30\}$ the strengthened inequality is
$$
 \sum_{t\in T} c_t+\sum_{t\in T\setminus\{17\}} i_t
 \le \sum_{s=12}^{27} z_s-2 .
$$
This change is specific to this inequality. The old ordinary generator
estimates still allow a loss of the hidden comparison at $Y_{18}$.

The [integer certificates](../data/duals_grade13.json) give
$$
 a+b\le44,\qquad a+2b\le45,\qquad a+3b\le60,\qquad 3b-a\le40 .
$$
Adding the last two inequalities gives $6b\le100$, hence $b\le16$.
The excluded pairs are $(46-2b,b)$ for $2\le b\le15$ and
$(4,15),(7,16),(13,16),(10,17)$. There are 435 candidates left
from the 453-pair stage.

Run `python3 -B data/bounds_current.py` at the repository root to check
the row combinations and the exact set differences. The chart replays
are described in the linked proofs.

## Five late incoming dimensions

The [second fifth image in filtration 25](35-comparisons/) gives
$i_{25}\ge2$. These two dimensions exhaust the space left at that grade
by the original outgoing third differential. In particular
$a_{25}=z_{25}=c_{25}=0$ and no order-four summand starts there.

In the [four-image argument](30-prime2-four-images.md) replace the
single fifth image at 25 by this two-dimensional image. Together with
the fourth image from 20 to 24 and the third images from 23 to 26 and
from 26 to 29, all five are disjoint from the images with sources
through 17. The two going into 25 are independent on the same page,
and the other three have different targets. Any contribution from a
source at or below 17 to one of these four targets has strictly higher
page number, so it is counted in the quotient by the indicated image.
Thus for each $12\le s\le17$,
$$
 5+\sum_{j=s}^{17}I_j\le\sum_{t=s+2}^{37}i_t.
$$
This inequality and the grade-25 bound refer to the same losses.

The [integer certificates](../data/duals_five_late.json) now give
$$
 a+b\le43,\qquad a+2b\le44,\qquad a+3b\le58,\qquad 3b-a\le38.
$$
At $b=16$ the last two bounds agree at $a=10$. The 23 pairs removed are
$(44,0)$, the pairs $(45-2b,b)$ for $1\le b\le14$, the four with
$b=15$ and $a\in\{5,6,14,15\}$, and the four with $b=16$ and
$a\in\{8,9,11,12\}$. This leaves 412.

# Common tests on a half through grades 18 and 19

Use the tower, signed equations and finite-source comparisons of
[§57](../57-moore/) and [§59](../59-mask68/). Write $X_s,Y_s,Z_s,W_s$
for the ordinary layers in stems $200,199,201,202$ respectively.
Write $G=\pi_{200}(S^3)_{(2)}$, with filtration $F^sG$. Use the
[grade model](../../data/baseline_787/transfer/jumps.py). In particular
$c_j$ counts the jumps ending at grade $j$. Let $r$ denote the incoming
rank at $Y_{21}$ from grades 13 through 19. We prove
$$
 \begin{aligned}
 2F^{16}G &\subseteq F^{30}G,\\
 m_{15,18}+m_{15,19}+m_{15,21} &\le 1,\\
 r+c_{19}+c_{21}&\le 3+2i_{18}+(i_{19}-2).
 \end{aligned}
$$
We also give a [two-row test](#the-incoming-ranks) for the alternatives
$i_{18}=0,1$ and $i_{19}=2,3$. The two rows have to be read in the
same coordinates. Their entries are not all determined here.

## Four additional double Moore tests

Use the normalized comparison $F$ of [§58](../58-grade15/), with
the middle factors in its order. On a two-cell input supported on
the lower cell the [primary calculation](verify.py) gives the table
below. In the second column we suppress the zero top. In the third
column we give the fixed ones. To each component add an unspecified
subset of the corresponding mask in the fourth column. The last
column is the bit tested on the **top** output of the smash.

| $(n,s)$ | Input | Fixed | Variable support | Test |
|---|---:|---|---|---|
| $(191,14)$ | 1 | $(1,7,6,0)$ | zero | $U(191,17)[4]$ |
| $(193,13)$ | 1 | $(12,0,1,1)$ | zero | $U(193,17)[1]$ |
| $(193,13)$ | 2 | $(8,0,2,0)$ | zero | $U(193,17)[1]$ |
| $(185,13)$ | 3 | $(8,0,3,1)$ | $(0,0,0,2)$ | $U(185,16)[2]$ |
| $(186,12)$ | 1 | $(28,0,1,1)$ | $(0,4,4,2)$ | $U(186,15)[1]$ |
| $(186,12)$ | 2 | $(24,0,2,0)$ | $(0,4,4,2)$ | $U(186,15)[1]$ |
| $(186,12)$ | 8 | $(16,0,8,1)$ | $(0,0,4,2)$ | $U(186,15)[1]$ |

Each test annihilates the comparison of every two-cell output, with
one exception. At 185 it reads the bottom coordinate $U(184,16)[64]$.
No scalar predecessor from stem 185 in grades 13 through 15 reaches
that coordinate. Thus in all cases the test gives zero on the
comparison of the obstruction.

Here are the lift and boundary details in the
[signed calculation](check.hpp). On the two-cell input, for every
row except the last three there are no intervening obstruction cells
above the input. At 186 use unit 2 and the combination $1+a\,8$,
where $a$ is the $Sq^1$ entry on unit 1 to $U(186,14)[1]$.
The only possible earlier entries are to $U(186,14)[1,2]$.
They are $a$ on both for unit 1, one on both for unit 8,
zero for unit 2. Both chosen combinations therefore lift as required.

For the smash test sum the $Sq^2$ entry from the bottom, the two
$Sq^1$ entries from the middles and the scalar from the top. The
$Sq^2$ term is the product of the two $Sq^1$ terms by Cartan.
For each projection the possible contributing inputs and corrections
form an antichain, with direct or empty intervals to the test.
Use the [common projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
In the following reductions use $p=p_{2409}=0$ and $v=w=0$ from
[§57](../57-moore/) and [§58](../58-grade15/).

* At 191 no correction contributes. The sum reduces to
  $h=Sq^1(W_{13}[1],W_{15}[32])$. Thus $h=0$.
* At 193 the corrections have entries among $p,v,w+p$.
  Denote the two initial sums by $A,B$. Both vanish.
* At 185 the only correction has entry $h$. The variable bit in the
  top has zero scalar. Call the fixed sum $D$. It vanishes.
* At 186 all possible bottom entries and all variable entries in the
  table vanish. The $Sq^1$ entry on middle unit 8 and the scalar
  on top unit 1 both equal $h$. No correction contributes. Thus the
  $Sq^1$ entries $E,F'$ on middle units 1 and 2 are both zero.

In each step we use naturality on the indicated page. The test kills
all earlier boundaries by the calculation with arbitrary corrections.
A symbol that was hit previously can also be used, since it lifts over
the tail with obstruction zero modulo those boundaries.

## Choosing a null of the double

Consider a bottom lift through 20 starting at grade 14 with symbol
$$
             X_{14}[68\alpha+8\beta+32\gamma].
$$
Write $u_j$ for its coordinates at 15. By [§59](../59-mask68/) the
coordinates used here satisfy $u_1=u_{64}$ and $u_{128}=0$. Use the
Moore source with a top choice of $\beta Z_{14}[6]$ and $u_4 Z_{15}[1]$.
The additional pinch of 6 extends through 17 since neither selected
unit precedes any obstruction in stem 200 through 17. As in §59 all
possible successors in the input stems at 15 are among $X_{15}[256]$
and $Z_{15}[16]$, invisible in the tests. The extension through 17
can therefore be made with these choices and the prescribed bottom.

Use two tests
$$
 \Phi = X_{18}[8],\qquad
 \Psi = X_{19}[8]+Y_{19}[8]+Y_{20}[1].
$$
Here the brackets indicate dot products and addition means the sum
of obstruction coordinates. Use $\Psi$ once a Moore lift through 18
exists. In particular, it can read the top obstruction at 19 together
with the two vanishing ordinary obstructions of the prescribed bottom.
There is no contributing input from grade 19 to the latter test.

For each list the outputs and the contributing inputs are separate
antichains. Every interval between them is direct or empty except
from $X_{14}[4,64]$ to $X_{19}[8]$. Both intervals have the same
middle $Y_{17}[2],Y_{18}[8]$. Their first scalar matrix consists
of ones and the last row is $(Sq^2,Sq^2)$. The
[equal-column calculation of §59](../59-mask68/#the-middle-cells)
applies verbatim on the equal coefficients of 4 and 64. Thus the
sum uses precisely the two unshifted residual entries there.
Restricting the Moore lift to the bottom in the common projection
uses the same corrections in the two lists of cells of $\Psi$.
For example a change on $X_{18}[4]$ affects both $X_{19}[8]$
and $Y_{20}[1]$ by one.

Write $e=p_{1011}+p_{1012}=1$ by [§31](../31-prime2-degree73/).
In the following table $j$ in the first column denotes the whole
choice for coefficient $j$, including the pinches just specified.
The [checker](check.hpp) verifies the rows in one signed calculation.

| Input | $\Phi$ | $\Psi$ |
|---|---|---|
| $u_1$ (the pair 65) | $e+w$ | $h$ |
| $u_2$ | $v$ | 0 |
| $u_4$ | $w+p$ | 0 |
| $u_8$ | $p$ | 0 |
| $u_{16},u_{32},u_{256}$ and each later correction | 0 | 0 |
| $\alpha$ plus the pair 65 | a multiple of $v$ | 0 |
| $\beta$ plus the pair 65 | $A$ | $D+E+p+h$ |
| $\gamma$ | $B$ | $F'$ |

For the multiple of $v$, the Boolean product of the residual with $v$
equals that residual. This avoids any choice of a free parameter. Hence
$$
                   \Phi=\alpha+\beta+u_1,\qquad \Psi=0.             \tag{1}
$$

Suppose the double of the prescribed bottom agrees in the absolute
tower through 20 with an actual double starting at 18 or later.
Its symbol at 18 with our null is a representative of that double,
so it lies on the [line of 8](../48-grade18/). If $\Phi=0$ we may
continue the Moore lift through 18. At 19 the symbol is now in
$\langle2,4,8\rangle$ by [the absolute restriction](../44-doubling/sigma12.md).
Equation (1) removes 8. Cancel 2 and 4 by the pinches from
$Z_{16}[1,16]$. The only possible obstruction at 20 is 8, canceled
by the pinch from $Z_{17}[2]$, as in [§55](../55-joint21/).
These uses of the absolute restrictions allow the zero double,
including any of its incoming representatives.

## Consequences for jumps

For an actual half starting at 15 with $u_1=0$ we have $\Phi=0$.
The Moore lift just constructed uses zero top at 14. The
[four-output test at 21](../59-mask68/#sharing-the-rank) now gives
equal bits 16 and 32 at $X_{21}$. A representative of an actual
double there lies in $\langle18,8\rangle$ by the
[absolute test](../50-grade21/) and the [third kernel](../53-joint/).
The equality leaves only 8, which [fails by 27](../42-two-obstructions/).
The representative itself extends over the tail by using the chosen
null on the actual double. Thus the double vanishes through 21.
The [grade exclusions](../58-open-doubles/) through 28 and the
[seventh differential at 29](../60-stable29/) put it in $F^{30}G$.

This includes every half starting at 16. On halves starting at 15,
the double modulo $F^{30}G$ therefore factors through a single bit,
proving the first two assertions. If $i_{18}=0$ and the bit is one
then the double already starts at 18, by [§58](../58-grade15/).

## Sharing a rank with the two later doubles

The only case needing proof has $i_{18}=0,i_{19}=2$, since $r\le3$,
$c_{19},c_{21}\le1$, and $c_{19}=0$ if $i_{19}=3$. Use the
[normalization of §55](../55-joint21/#classes-for-the-normalization)
on $Z_{13}[2,4]$ and $Z_{14}[1,2]$. These symbols lift through 20.
They give ordinary lifts with symbols $16,4$ at $X_{13}$ and
$67,56$ at $X_{14}$ with doubles zero through 20. If $i_{21}=0$
we also have this through 21.

If $i_{21}=1$ we only need the ordinary lifts through 21, since then
$c_{21}=0$. Indeed any obstruction of the four $Z$ symbols at 21 is
a raw incoming boundary, so belongs to $\langle18,8\rangle$ at
$X_{21}$. The [primary comparison $R$](../55-joint21/power.md)
takes this subspace to $\langle20\rangle$ at $Y_{21}$.
This is already the [third image](../23-prime2-compression/), using
the [cycle test $[30]$](../55-joint21/#cost-of-three-incoming-directions)
to fix its remaining bit. Naturality gives ordinary lifts through
21 with the required initial symbols.

We only require the ordinary lifts through 21 for the **rank
count**. By [§59](../59-mask68/#sharing-the-rank), after subtracting
the two ordinary lifts at 14, the entire image at $Y_{21}$ from
grades 14 and up lies on the line of 20. Thus at least $r-1$ directions
at 13 are lost on page eight. At least one of six was
[already lost through 18](../45-no15/). At most $6-r$ independent
symbols at 13 lift through 21. These include the three independent
directions $1,4,16$, using also the actual involution at 13.

For the **double test** use the Moore normalizations through 20
when $i_{21}=1$, or through 21 when $i_{21}=0$. No compatibility
with an ordinary extension one grade farther is necessary. Take a
half whose double starts at 19 or 21. Remove the actual involution
at grade 12, using [§57](../57-moore/first.md). If its grade-13
symbol lies in the three indicated directions, subtract the three
normalizing lifts and then normalize at 14 by the two lifts there.
This preserves its absolute double through the required grade.
Since $i_{18}=0$, (1) forces $\Phi=0$ and the double vanishes
through 20. If it starts at 21, use the zero top at 14 of §59
afresh. The grade-18 obstruction is zero since $i_{18}=0$, and the
obstructions at 19 and 20 can be canceled as above since $i_{19}=2$.
The test at 21 again leaves only zero.

Choose halves for a basis of the doubles starting at 19 and 21
modulo the next filtration after 21. Every nonzero combination has
leading double at 19 or 21. Their symbols at 13 must therefore be
independent modulo the three normalizing directions. This gives
$c_{19}+c_{21}\le(6-r)-3$, as asserted.

## The incoming ranks

All incoming representatives at 18 and 19 are also representatives
of the zero double. By [§48](../48-grade18/) and
[§44](../44-doubling/sigma12.md) it suffices to test bit 8 at each
grade, with the two known third images 2 and 4 at 19.

Remove $Z_{12}[1]$ by its [actual lift](../prime2-dec20/low/).
There is no lower source. Project simultaneously to all obstruction
cells in $X_{13},\ldots,X_{18}$ and $X_{19}[8]$, keeping all possible
stem-201 corrections. After removing the forbidden initial input,
the [order and signed check](incoming.hpp) gives only direct or empty
intervals and separate antichains of contributing inputs and outputs.
In particular the same columns also suffice to **construct** lifts
through 17 or 18. In the upward closure of the chosen inputs,
every relevant obstruction cell has only input cells as predecessors.
Extend first over these outputs and then over the remaining cells,
whose obstruction groups vanish.

The only constraint before 17 is zero coefficient on $Z_{14}[16]$.
At 17 the nonzero columns are among the following, with
$\ell$ the bit 2 entry of the first column.

| Input | $Z_{12}[2]$ | $Z_{13}[1]$ | $Z_{13}[8]$ | $Z_{14}[8]$ | $Z_{15}[1]$ |
|---|---|---|---|---|---|
| $X_{17}$ | $68+\ell\,10$ | 10 | 68 | 78 | 10 |

Solve the two equations at 17 using $Z_{14}[8],Z_{15}[1]$.
In the remaining columns the two tests at 18 and 19 are supported
on the following eight combinations.

| Column | Choice of input |
|---|---|
| 1–3 | $Z_{14}[1],Z_{14}[2],Z_{14}[4]$ |
| 4 | $Z_{13}[1]+Z_{15}[1]$ |
| 5–6 | $Z_{13}[2],Z_{13}[4]$ |
| 7 | $Z_{13}[8]+Z_{14}[8]+Z_{15}[1]$ |
| 8 | $Z_{12}[2]+Z_{14}[8]+(1+\ell) Z_{15}[1]$ |

Let $a,b'$ be the two rows of scalar entries on this table,
to $X_{18}[8],X_{19}[8]$ respectively. The entry of $b'$ on
column 3 is zero. The unused coordinate $X_{18}[16]$ is zero
on every lift through 17 by the absolute restriction on incoming
classes. Thus
$$
 i_{18}=\operatorname{rank} a,\qquad
 i_{19}=2+\operatorname{rank}\binom{a}{b'}-\operatorname{rank} a .
$$
Indeed the bit 8 test at 19 uses the restriction of $b'$ to the
kernel of $a$. The two third images at 19 are independent of it.
No assumption that the eight columns are independent on a later
page is required.

## Replay

Run the following from the repository root.

    python3 -B math/60-grade18/verify.py

The [driver](verify.py) checks the normalized primary columns of
[§57](../57-moore/) and the full signed window of [§45](../45-no15/).
For the comparison with the archived input, pass the extracted archive
directory with the optional archive argument as in §57.

# A forced sixth differential if the Moore extension fails

Use the [standing hypotheses](../74-global/), the ordinary minimal tower,
the [common signed placement](compat.md) and inclusive endpoints. Write
$X,Z$ for the ordinary layers in degrees 200 and 201. The short
[Moore test](paircut.md) fails precisely when $i_{18}=0$.

Here is a necessary condition involving only ordinary lifts. On the
five-dimensional subspace of $Z_{13}$ spanned by units $2,4,8,16,32$,
let $K_t$ be the subspace of symbols which lift on $[13,t]$. Then
$$
 i_{18}=0\quad\Longrightarrow\quad
 K_{18}=\mathbb F_2^5,\qquad
 K_{19}=K_{29}=\ker([2]+[4]+[8]).
$$
The three brackets in this functional read separate bits of the input.
In particular **any** lift through 19 with bit 1 clear and odd parity
on bits 2, 4, 8 would give $i_{18}=1$. The same follows from failure of
any even-parity symbol in this subspace through 29. These are tests
on literal symbols. No survival to actual homotopy is assumed.

## A Moore calculation in degree 201

Number the sources as in [the incoming table](../73-doubles/#two-fourth-columns).
For the single inputs
$$
 z_1=Z_{14}[1],\quad z_2=Z_{14}[2],\quad z_3=Z_{14}[4],
 \quad z_5=Z_{13}[2],\quad z_6=Z_{13}[4]
$$
write $A_j,B_j$ for the scalar entries on $X_{18}[8],X_{19}[8]$.
The [joint checker](moore18.hpp) includes every intervening ordinary
obstruction through 18. For each source the only possible one is
$A_j$. Thus if $i_{18}=0$ all five $A_j$ vanish. Indeed a nonzero
one would already realize an incoming 8 by the
[upward closure construction](../69-incoming/).

Apply the same test to $z_1$ as bottom on
$S^{201}\cup_2 e^{202}$, with zero initial top. Include the ordinary
outputs through 18 and all upper outputs through 18 except
$Z_{18}[64]$. Within the upward closure of this one input all the
reached tests are incomparable direct successors. The upper entries
through 17 vanish. At 18 they are
$$
\begin{array}{c|rrrrrrrr}
 \text{unit}&1&2&4&8&16&32&64&128\\ \hline
 \text{entry}&0&0&r&r&*&A_1&*&0
\end{array}
\qquad r=A_1+A_3+B_1 .
$$
Here the entries from the bottom to the top use $Sq^1$.
The omitted unit 64 occurs only at the final layer and cannot
precede any test. We need no formula for it or for 16.
By [common projection](../42-two-obstructions/) this constructs a
Moore lift through 17 with ordinary bottom extending through 18.
As in [the null and restriction argument](../58-grade15/#reading-the-double),
the top obstruction represents the double of this bottom through 18.
Indeed a change in the last ordinary layer is killed by two.

Pass to the absolute stage through 18. The double belongs to the
one-step image and $R$ kills it. In detail, [comparison identifies
the subgroups of doubles](../74-theory/finite.md#what-passes-through-the-ordinary-comparisons),
so this is the image of a double at the accelerated stage, where
[$2R=0$](../74-rank/correction.md). It is unnecessary to lift the
half through 19. On a terminal symbol $R$ uses its primary column
as in [the calculation at 18](h30sigma.md). In increasing unit order
the columns are $17,0,24,16,0,0,0,0$. The resulting absolute class
is therefore represented by $r X_{18}[8]$. When $i_{18}=0$ this
terminal unit is nonzero absolutely. Hence $r=0$ and $B_1=0$.

## Recovering the ordinary obstruction

The same signed check, using Boolean expansion, gives
$$
 B_2=B_3=0,\quad A_3+B_1+B_6=1,\quad
 \beta=1+A_2+A_3,\quad (1+B_1)(B_5+\beta)=0,
$$
where $\beta=D(U(186,12)[1],U(185,16)[2])$.
This rechecks the needed [product identity](pureconnect.md) without
assuming a value of $\theta$. It follows that
$$
                  (B_1,B_2,B_3,B_5,B_6)=(0,0,0,1,1).
$$

To see why this gives an invariant statement, compare any two lifts
through 18 of the same symbol at 13. Their difference comes from
$[14,18]$. On this interval the tests at $X_{16}[4],X_{17}[4]$,
then $X_{17}[2]$ successively force the coefficients at
$Z_{14}[16],Z_{14}[8],Z_{15}[1]$ to vanish.
The only remaining possible contributions to bit 8 at 19 are
$B_1,B_2,B_3$, all zero. The checker includes all these changes.
Consequently the bit at 19 is independent of the chosen lift.

Units 16 and 32 at 13 have zero tests through 18 and zero bit 8
at 19. The [specific lift on 40](../72-incoming19/) through 18
has bit 8 set at 19. Only its initial symbol and connecting bit
are used, so subtracting the lift on 32 gives the value one on 8.
Together with the two values on 2 and 4 this proves the assertion
about $K_{18}$ and gives the functional at 19. Other possible bits
there are 2 and 4 by the [absolute restriction](../44-doubling/sigma12.md).
They can be removed by the third columns from $Z_{16}[1,16]$.
At 20 remove the sole possible bit 8 with $Z_{17}[2]$.
Use [vanishing at 21](in21.md) and [extension through 29](a28z15.md#extending-through-29)
to finish without changing the symbol at 13.

Run `python3 -B math/75-h/moore18.py` from the repository root.
The [pair replay](paircut.py) still gives 20 pairs. This argument
supplies a necessary condition for one branch and does not exclude it.

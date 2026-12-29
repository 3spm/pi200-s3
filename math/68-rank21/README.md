# The two late doubles and the loss at 21

Use the hypotheses and notation of
[§60](../60-grade18/), [§66](../66-hidden19/) and [§67](../67-chi/).
Let $r$ be the rank at $Y_{21}$ of incoming boundaries from
$X_{13},\ldots,X_{19}$. We prove
$$
                 \boxed{r+c_{19}+c_{21}\ \le\ 3+i_{18}.}
$$
In particular $i_{19}=3$ costs no extra term in this estimate.

## Normalization through 21

The symbols $Z_{13}[2,4]$, $Z_{14}[1,2]$ lift through 17 by
[the early part of §55](../55-joint21/#classes-for-the-normalization).
Here and below a comma in brackets lists separate units.
Use [the four-layer comparison](../66-hidden19/sigma.md).
We get Moore classes with bottom symbols
$$
            X_{13}[16,4],\qquad X_{14}[67],\qquad X_{14}[56]
$$
through 21 in their respective relative intervals. Consequently
we can subtract these bottom classes preserving the double through
21 in the absolute tower. Together with the actual involution on
$X_{13}[1]$ they give three independent normalizing directions at
grade 13 and two at grade 14.

By the [ordinary tests of §59](../59-mask68/#sharing-the-rank)
the image at $Y_{21}$ from grades 14 through 19 lies on the line
of 20. Indeed we can subtract those two grade-14 lifts before
applying the tests, leaving $\langle68,8,32\rangle$ at grade 14.
So the rank from 13 at page eight is at least $r-1$.
One [earlier loss](../45-no15/) in the six-dimensional space at
13 leaves at most $6-r$ independent symbols lifting through 21,
of which three are available for normalization.

## One obstruction coordinate

Choose actual halves for a basis of doubles starting at 19 or 21,
taken modulo $F^{22}G$ as in
[§60](../60-grade18/#sharing-a-rank-with-the-two-later-doubles).
Every nonempty sum has a nonzero double through 21. Remove the
[actual involution at grade 12](../57-moore/first.md) as necessary.
Send the coefficient space of these sums to the grade-13 symbol
modulo the three normalizing directions. This linear map has rank
at most $3-r$. On its kernel choose a basis of sums. For each
basis member subtract the normalizing lifts, first at 13, then
at 14. We now have a prescribed bottom on $[14,21]$ starting at
$$
                     X_{14}[68\alpha+8\beta+32\gamma],
$$
with the original absolute double through 21.

Choose the [partial Moore extension of §60](../60-grade18/#choosing-a-null-of-the-double)
through 17, using $\beta Z_{14}[6]$ on top and $u_4 Z_{15}[1]$
in the next grade. Its obstruction at 18 is
$\Phi X_{18}[8]$. Since the absolute double vanishes through 18,
this symbol is incoming. Thus it is zero if $i_{18}=0$ and there
is at most one bit to record if $i_{18}=1$.

If two basis members give the same nonzero bit, take their sum
with the chosen partial extensions. The sum is again an extension
of the required kind. Indeed the grade-14 coordinates add, as do
the chosen grade-15 restrictions off the successors of those inputs.
One can add the two lifts in the common diagram of §59 through
grade 15, where the only exceptional successors in the input stems
are $X_{15}[256],Z_{15}[16]$, irrelevant to the tests. In particular
the relation on $u_4$ is preserved. The obstruction to extending
at 18 adds by naturality and additivity of the connecting map.
The absolute double still agrees with that of the corresponding
nonempty combination since $4G=0$.

Suppose then that we have a nonempty combination with $\Phi=0$.
Extend through 18. By the [second test $\Psi$](../60-grade18/#choosing-a-null-of-the-double)
the obstruction at 19 has bit 8 zero. The remaining possibilities
at 19 and 20 are canceled by pinches from $Z_{16}[1,16]$ and
$Z_{17}[2]$ as there. We now have the prescribed bottom through
21 with its Moore extension through 20. With the same grade-14
and grade-15 top choices, [§67](../67-chi/) gives
$$
       X_{21}[16]+X_{21}[32]+X_{19}[8]+Y_{21}[16]=0
$$
on obstruction coordinates. The last two terms vanish. Thus
the top obstruction at 21 has equal bits 16 and 32. It is a
representative of the original actual double and lifts over
the tail, since the chosen null through 20 can be used on
that double. The [absolute restriction](../50-grade21/) and
[third kernel](../53-joint/#counting-the-loss) leave
$\langle18,8\rangle$, where equality of the two bits leaves only
$\langle8\rangle$. As [8 fails by 27](../42-two-obstructions/),
the symbol is zero. This contradicts the choice of the halves.

The kernel thus has dimension at most $i_{18}$. The initial
coefficient space had dimension $c_{19}+c_{21}$, proving the
assertion. The case $\Phi=1$ when $i_{18}=1$ has been allowed
throughout. The proof places no additional condition on how a
null might then change at the lower grades.

## Numerical consequence

Deduct $3-r$ from the [target count of §62](../62-lambda/#consequences-for-the-bounds).
We obtain
$$
       \sum_{s=13}^{35}z_s+c_{19}+c_{21}\le21+i_{32}+i_{34}+i_{18}.
$$
The integer model also includes $z_{21}+z_{23}\le4$ by
[§65](../65-incoming34/).
The [certificates](../../data/duals_rank21.json) give $a\ge21$,
removing $(20,3),(20,4),(20,5)$ from the
[previous 59](../../data/duals_lambda.json). The remaining
**56 pairs** are exactly
$$
 0\le b\le6,\qquad
 \max(23-b,21)\le a\le\min(33-b,35-2b,40-3b).
$$

Run the checks of [§66](../66-hidden19/#replay) and [§67](../67-chi/),
then `python3 -B data/bounds_current.py` for the integer projection.

# The right Hopf product of the symbol 38

Use the ordinary tower and the signed placement of the
[common test](compat.md), with $D[i,j]$ the interval including both
endpoints. The [finite splitting](../74-outgoing/finite20.md) shows
that $X_{13}[38]$ lifts through 27, since its bit 8 is zero.
For any such lift $x$ on $D[13,27]$,
$$
 x\eta|_{D[13,16]}=0,\qquad
 x\eta\ \text{has a representative }z\text{ on }D[17,27]
 \text{ with }z_{17}\in Z_{17}\langle 1,4\rangle .
$$
In fact one can remove unit 4 at grade 17, keeping the lower endpoint 13.

Use the [diagram of ideals](../41-incoming37/#why-both-tests-use-the-same-correction)
on $D[13,18]$. Let $S$ consist of units $2,4,32$ at $X_{13}$
and all degree-200 cells in the remaining grades. The restriction of
$x$ lifts into the upward closure of $S$. Indeed in the complementary
quotient its initial symbol is zero and no later layer has homotopy
in degree 200.

The [signed check](erinput.hpp) finds the following predecessors
among $S$. Each displayed interval is direct and has entry one.
The contributing inputs and reached outputs separately form antichains.

| Output | Predecessor |
|---|---|
| $Y_{16}[256]$ | $u=X_{14}[64]$ |
| $Y_{18}[64]$ | $v=X_{15}[128]$ |

Neither $u$ nor $v$ has a predecessor in $S$. Thus they are minimal
in its upward closure. Projecting to the two tests there reads the
two coordinates of this same lift by the
[common projection rule](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
Both coordinates vanish. The lift therefore factors further through
the upward closure of $S\setminus\{u,v\}$. In the quotient discarded
at this step the only degree-200 factors are $u,v$. They are minimal,
so after choosing their nulls the null extends through all other
factors.

In this smaller upward closure the only degree-201 cell through 16
is $Z_{14}[64]$. Its only predecessors in the remaining input list
are $X_{13}[2]$ and $X_{13}[32]$, both with primary $Sq^2$ entry
one. Hence the right product with $\eta$ vanishes through 14 there.
Indeed this is the primary column on the two consecutive layers,
independent of the lift at 14 since precomposition by $\eta$ is zero
on a single GEM. The null extends through 16 as there are no further
degree-201 factors. In grade 17 only units 1 and 4 of $Z_{17}$ can
occur in this closure.

Map this null back to $D[13,16]$ and use it on $x\eta$ through 27.
It gives $z$ by the fibre sequence for restriction. By naturality
its initial symbol agrees with the one obtained in the smaller
closure. No extension of the signed window to grade 27 is needed.

To clear unit 4 at grade 17, use $W_s=U(202,s)$.
In the upward closure of $W_{14}[2]$ the only degree-201 output
through 17 is $Z_{17}[4]$, with direct entry one. Thus $W_{14}[2]$
lifts through 16. Its connecting image in $D[17,27]$ starts on
$Z_{17}[4]$. Adding this image if needed leaves the class on
$D[13,27]$ unchanged.

From the repository root run with assertions enabled.

    python3 -B math/75-h/erinput.py

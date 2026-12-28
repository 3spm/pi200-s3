# The bottom class in stem 185 lifts through grade 20

Use the ordinary, signed and convergence hypotheses of
[§60 on right products](../60-products15/). The mask
$$
                        U(185,14)[25]
$$
admits an ordinary lift through grade **20**. In particular its
obstructions on pages four, five and six can all be removed. The
[joint lift through 17](../60-products15/#a-joint-lift-through-17)
was already known. Here we extend the ordinary bottom restriction.
The corrections below need not preserve the other two components of
that joint lift.

This is one of the four masks for which an actual lift in stem 185,
together with $i_{18}=0$, would give $b>0$ by
[§60](../60-products15/#an-actual-bottom-restriction-suffices).
The calculation ends before the obstruction at grade 21. It gives
no exclusion in the pair list by itself.

## Simultaneous corrections

Write $L_s=U(185,s)$ and $N_s=U(184,s)$. Replace the first basis
vector of $L_{14}$ by the old mask 25. In all displays we still
label this vector by its old mask. The inputs in the following
order form an antichain.
$$
 L_{14}[25],\quad L_{16}[1],\quad L_{17}[4],\quad
 L_{17}[16],\quad L_{16}[4],\quad L_{15}[1].
$$
In their upward closure all stem-184 cells through grade 20 also
form an antichain. Every interval across these two sets is direct or
empty. Hence the [direct lift argument](../60-incoming32/#direct-columns-and-partial-lifts)
applies. Put the desired coordinates on the inputs, extend over the
downward closure of the obstruction cells within this upward closure,
and then add the remaining cells, which have zero obstruction group.
It suffices to make every scalar row vanish on a single choice of
input coordinates.

The [signed check](check.hpp) gives the entire list of possibly
nonzero rows. Each letter denotes the same bit at every occurrence.

| Output | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| $N_{18}[32]$ | $A$ | 1 | 0 | 0 | 0 | 0 |
| $N_{19}[2]$ | $B$ | 0 | 1 | 1 | 1 | 0 |
| $N_{19}[4]$ | $H$ | 0 | 0 | 1 | 1 | 0 |
| $N_{19}[8]$ | $A$ | 1 | 0 | 0 | 0 | 0 |
| $N_{19}[16]$ | $A+B$ | 1 | 1 | 1 | 1 | 0 |
| $N_{20}[2]$ | $A+B$ | 1 | 1 | 1 | 1 | 0 |
| $N_{20}[4]$ | $F$ | 1 | 1 | 0 | 1 | 0 |
| $N_{20}[8]$ | $G$ | $K$ | 1 | 0 | 0 | 1 |

Take the input vector $(1,U,V,D,W,E)$ over $\mathbb F_2$, where
$$
 U=A,\quad V=B+H,\quad W=F+U+V,\quad D=H+W,\quad E=G+KU+V .
$$
Substitution gives zero on all eight rows. This works for every
value of the six bits, so no choice of the undetermined chart
parameters is required.

## Replay

Run the following command from the repository root.

    python3 -B math/63-lift185/verify.py

The [driver](verify.py) uses 1,213 primary columns with 17,676 arrows
after the basis change, in stems 170 through 197 and grades 12
through 22. Use the [stable layers](../23-prime2-compression/compression.md#stable-layers)
with cover 168, $D_s=331-(s-12)$ and terminal stage 23. The
[longer signed equations](../42-two-obstructions/#longer-signed-equations)
use primary degree limit 17 and widths $14,13,11,9,7,5$.

The [basis change](change.py) acts on both ends of every primary
matrix and on the inputs, targets and earlier boundaries of the
ordinary charts. The driver checks the exact round trip, both
antichains, every direct row and all 64 substitutions. With
**--archive ARCHIVE** it also compares the original columns and charts
with the primary resolution used in [§62](../62-lambda/) and the
available second and third chart columns of [§42](../42-two-obstructions/).

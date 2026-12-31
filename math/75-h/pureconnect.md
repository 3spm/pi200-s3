# Three equal entries on the pure connecting inputs

Use the signed diagram of [the common Moore lift](compat.md).
Here $X,Z$ are the ordinary layers of degrees 200 and 201.
An input mask is a vector. An output mask is a dot product in
the original basis, so $[48]$ at 21 is coordinate 32 in this
signed basis. Assume $\theta=1$. In particular
$$
 D(Z_{14}[4],X_{18}[8])=1,\qquad
 \beta=D(U(186,12)[1],U(185,16)[2])=1
$$
by [the degree-192 calculation](m38.md) and
[the additional marked comparison](thetab.md).
Write $D$ for the scalar on a direct interval and zero if empty.

Take **any binary column** on $Z_{12}[2]$ and all the units at
13 through 20. Read its pure ordinary scalar entries on
$$
 X_{16}[4],\quad X_{17}[2],\quad X_{17}[4],\qquad
 P=X_{19}[8],\quad Q=X_{20}[4],\quad T=X_{21}[48].
$$
If its first three readings are zero, then its last three
readings are equal. No condition on its reading at $X_{18}[8]$
is required. In the starred subobject of a marked calculation,
the omitted $Z_{12}[1]$ can first be removed by subtracting its
[actual lift](../prime2-dec20/low/). This does not change the
quotient or the obstruction.

## Reduction to connecting classes

The [check](pureconnect.hpp) uses all the above inputs and all
outputs in degree 200 through 18 together with $P,Q,T$.
Contributing inputs and reached outputs separately form
antichains, and all intervals across are direct or empty.
The first test reads exactly the coefficient of $Z_{14}[16]$.
After omitting that unit, bits 8 and 64 at 17 repeat bits
2 and 4 respectively. All other entries through 18 vanish
except possibly bit 8 at 18. Clear this bit with $Z_{14}[4]$,
which does not affect any of the six readings above.

These choices give an ordinary class through 18 with connecting
class on $[19,21]$ having the prescribed last three readings.
Indeed retain the contributing inputs with the corrected
coefficients, and lift in their upward closure. On the projection
to the downward closure of the tested outputs there are only
the two antichains with direct arrows across. Thus the
[common projection argument](../42-two-obstructions/) reads all
the specified coordinates with the same choices. Every ordinary
obstruction through 18 has been included, and no additional
input is needed off that projection. On $[19,21]$ the readings
$P,Q,T$ are additive coordinates of a relative degree-200 class.
No $X$ at 19 precedes $Q$, and no $X$ at 19 or 20 precedes $T$.
No $Z$ at 19 or 20 precedes any of the three tests, so there
is no ambiguity from changing an earlier null.
Hence on the downward closure of each reading there is no
earlier possible input, and its projection is a single-layer
homomorphism. Equivalently, at each of the three output cells
read the connecting representative with the earlier null just
constructed. There is no ambiguity from an earlier $X$ in this
relative interval.

## Generating the possibilities

Take $u=Z_{14}[1]$ and $v=Z_{13}[2]$ separately.
Both pass the three preliminary tests. Their columns at
$(P,Q,T)$ are respectively $(A,A,A)$ and $(D_0,D_0,D_0)$, with
$$
             (1+A)(D_0+\beta)=0.
$$
The checker uses the [Boolean expansion](a28value13.hpp)
on the ordinary signed rows. For the equality between $P$ and
$T$ on $v$ the sum of the two rows expands to precisely the
difference of the pivot and defining expression for label
551195. Its defining expression is the scalar row of $v$ at
$X_{18}[8]$. This is a zero relation without specializing any
undetermined label. Since $\beta=1$, either $A=1$ or $D_0=1$.
After the correction at 18 this supplies a connecting class with
all three readings one.

From an arbitrary connecting class as above subtract that class
if $P$ is one. Its remaining initial symbol lies in
$\langle 2,4\rangle$ by the [absolute incoming bound](../44-doubling/sigma12.md).
The third columns from $Z_{16}[1,16]$ remove these units
individually and miss both $Q$ and $T$. The difference now
starts at 20. Its symbol there lies on the
[incoming line on 8](../55-joint21/#applying-the-same-normalization-to-a-half),
so $Q=0$ on this difference. Remove that unit by the third image
of $Z_{17}[2]$, also missing $T$. The remaining symbol at 21
is zero by [the absolute incoming theorem](in21.md). These last
bounds concern incoming subspaces in the graded groups. No free
signed entry of the proof of the absolute theorem is used here.
This proves the three equalities.

Run the [ordinary checker](pureconnect.py) from the repository
root with assertions enabled.

    python3 -B math/75-h/pureconnect.py

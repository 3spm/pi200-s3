# A two-layer calculation on the obstruction of the sphere input

Use the signed mixed comparison of
[§15](../15-prime2-comparison/) and the finite image groups of
[§66](../66-hidden19/#retaining-three-layers). Denote the map to
the stable Moore target by $B$ and right multiplication by $\eta$
by $e$. Put $T_s=U(198,s)$, $Y_s=U(199,s)$, $X_s=U(200,s)$.
As in §15, $M(n,s)$ refers to the stable Moore **target**.

Let $y$ be the chosen input on $Y_{12}[1]$ through 15 and $z$
a lift of $By$ through 15, retained through 13 as in
[the first restriction](../74-theory/b14.md). Then its obstruction
at the next layer satisfies
$$
            \boxed{o(z)=[1024]\,\delta z=0\quad\text{in the test on }M(194,16).}
$$

## The two measurements

Take the connecting class of $y$ in ordinary layers 16 and 17,
written $w$. Its leading symbol is $T_{16}[1152]$. On these two
layers compare the first possible nonzero symbols of $Bw$ and
$e^2 w$. Their expected starts are at 15 and 18 respectively,
and the primary classes vanish at both starts. We test them at
16 and 19 by $[1024]$ and $[4]$ respectively. Both measurements
are well defined. The first boundaries on these sphere sources
vanish in the minimal resolutions. When used as obstructions,
the second boundaries into the first target are supported on
12 and into the second target they vanish, as in §15.

On a change at $T_{17}$ both measurements read exactly $[16]$.
On the stable side this is the primary comparison. On the ordinary
side $e:T_{17}\to Y_{18}$ has only the column $16\mapsto64$,
and $[4]e$ on $Y_{18}$ is $[70]$. We show the measurements
agree also on **every two-layer lift of each of 128 and 1024** at
$T_{16}$. Thus they agree on $w$, by additivity.

## Five signed equations

For $u=128,1024$ write $H_B(u)$ for the mixed secondary entry
and $V_e(u)$ for the ordinary secondary $Sq^2$ entry. The identity
is
$$
 [1024]H_B(u) + [70]V_e(u)
      + [1024]u\,[4]V_e(Y_{17}[8])=0.
$$
The calculation on 1024 is also in §15. The unit 128 is needed
here in place of the other input in that section.

In the shifted indexing of the signed mixed comparison, use the
following equations. All generator and operation indices in
this table are zero-based. The operation index selects one
Milnor coefficient in the equation.

| Input | Target | Source | Operation index |
|---:|---|---|---:|
| 128 | $(196,17,1)$ | $(193,15,1)$ | 0 |
| 128 | $(196,17,2)$ | $(193,15,1)$ | 0 |
| 128 | $(198,17,10)$ | $(193,15,1)$ | 2 |
| 1024 | $(198,17,10)$ | $(197,15,3)$ | 0 |
| 1024 | $(201,17,6)$ | $(197,15,3)$ | 0 |

Sum separately for each input. Adding the claimed identity to
the corresponding sum cancels all mixed secondary entries.
Grouping by the monomials of the primary comparison gives
ordinary and stable secondary relations. The [replay](bridge.py)
reduces the coefficient of **each** primary monomial to zero
using 7,118 triangular equations in total. No value needs to be
assigned to any free primary parameter in these reductions.

For the interpretation of the signed entries use the same
two-layer argument as [§15](../15-prime2-comparison/).
The scalar $B$ columns vanish and neither of the two types of
intermediate mixed path reaches the measured target. On the
ordinary side the first $e$ is zero on 128 and is 8 on 1024.
The next primary $e$ vanishes on all of $Y_{17}$. No two-arrow
path reaches any of the three tested units of $Y_{18}$, or
reaches $X_{19}[4]$ from $Y_{17}[8]$. Thus the comparison of
nulls adds no further entry. A change of the last input layer
contributes the same bit to both sides. This proves equality
of the two measurements on actual lifts.

## Evaluating the ordinary measurement

Use the [ordinary signed calculation](lift.hpp) on the chosen
$y$. In its upward closure the only scalar outputs through 16
are 128 and 1024 at 16. There is no incidence to $T_{17}[16]$.
Thus one may take the connecting representative with zero
there, using the two-layer lifts supported on the indicated
initial factors. The columns from both initial units to the
three tested units of $Y_{18}$ vanish, as does the column from
$Y_{17}[8]$ to $X_{19}[4]$. This gives $[4]e^2w=0$ at 19.
This step evaluates the ordinary measurement in a single signed
model. We compare the resulting operation on the two-layer group,
without equating free signed coordinates of different runs.

Finally the connecting operation
$$
        Q(11;12,14;15)\longrightarrow Q(15;16,17;18)
$$
commutes with $B$ with all indices shifted down by one. A change
of the last lift of the source adds a connecting representative
from 15, already quotiented out. On the stable side the zero
leading symbol permits a lift of $By$ through 15. Its next
obstruction is the measured $Bw$ modulo second images, all
annihilated by $[1024]$. A different lift retained through 13
changes exactly this same ambiguity. This proves $o(z)=0$.

## Reproduction

Use the same [archive tree](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify)
as in §15. The first command reads the archived signed primary
and secondary inputs, with member hashes checked by the archived
`v17.py` input reader. The second checks the ordinary
columns, the new cone comparison and the stable tests.

    python3 -B math/74-global/bridge.py ARCHIVE
    python3 -B math/74-global/lift.py

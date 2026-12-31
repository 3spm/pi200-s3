# The eleventh incoming differential at 34 vanishes

Use the signed tower and ordinary chart hypotheses of
[the test at 34](u.md), together with the
[common placement comparison](../../A_28.md#a28translation).
Write $X,Z$ for stems 200 and 201. Then
$$
   \boxed{d_{11}\colon Z_{23}\longrightarrow X_{34}
                  \text{ is zero},\qquad \chi=0.}
$$
In particular $D=1$ and $f=0$ in the
[Moore factorization](factor.md). The identification between
calculations is by the differential, without identifying individual
entries of the two diagrams.

## A lift through grade 31

Use the window specified below. Write $M(x,y)$ for the scalar in
a direct interval, with value zero for an empty interval. Put
$$
\begin{gathered}
 a=Z_{23}[32],\quad b=Z_{27}[4],\quad f_0=Z_{26}[2],\quad
 d=Z_{28}[8],\quad e=Z_{29}[1],\\
 t=M(a,X_{29}[16]),\qquad v=M(a,X_{30}[64]),\qquad
 H=a+b+t f_0+v d+e .
\end{gathered}
$$
Use $H$ as an assignment on five input cells. They are incomparable,
and their upward closure misses $Z_{24}$ and $Z_{25}$. Within the
closure every stem-200 cell through 31 is a direct successor of
an input, and these outputs form an antichain. The
[checker](chi_zero.hpp) gives the following complete columns
in masks. All omitted grades through 31 have zero column.

| Input | $X_{29}$ | $X_{30}$ | $X_{31}$ |
|---|---:|---:|---:|
| $a$ | $16t$ | $32+64v$ | $6$ |
| $b$ | $0$ | $32$ | $0$ |
| $f_0$ | $16$ | $0$ | $0$ |
| $d$ | $0$ | $64$ | $0$ |
| $e$ | $0$ | $0$ | $6$ |

The sums on $H$ vanish. Lift first on the downward closure of the
outputs inside this upward closure, including any unused input.
The remaining factors through 31 have zero obstruction group, so
the lift extends there. This is the
[upward closure construction](../52-middle/#two-products-with-the-same-leading-symbol).
Its restriction through 25 is supported on the upward closure of
$a$, with the indicated zero choices at 24 and 25.

## The two corrections and the final obstruction

Take the ten tests
$$
 T=(X_{28}[2],X_{29}[8],X_{29}[16],X_{30}[16],X_{30}[32],
 X_{30}[64],X_{31}[2],X_{32}[1],X_{32}[4],X_{34}[2]).
$$
Allow $a$ and every stem-201 input at grades 26 through 33.
The contributing inputs and the outputs are antichains, with all
intervals across direct or empty. Thus a lift with the prescribed
restriction through 25 uses a single set of coordinates on this
projection. Indeed, in the downward closure of the available tests
null the part outside the upward closure of the inputs, starting
with the chosen null through 25. All remaining discarded cells have
zero $\pi_{201}$. The intersection of the two closures has only
the endpoints. Hence [naturality](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
reads the same matrix on the already vanished obstructions and the
current obstruction, with no intervening track or carry. For a lift
through 31 use the first nine tests and inputs through 31.

The reference assignment $H$ gives zero on **all ten** tests.
At the final test $u=X_{34}[2]$ set $p_0=M(f_0,u)$. The signed
equations give $M(d,u)=1$ and
$$
           M(a,u)+M(b,u)+M(e,u)+v=p_0t .
$$
For this equality the checker reduces the left side to a single
monomial and compares its entire factor list with the two labels
abbreviating the sums $p_0,t$. Each abbreviation denotes its defining
sum, so the term from $t f_0$ cancels the monomial.

Subtract the reference coordinates from those of the actual lift.
Only the following eight changes can affect the tests, in the
given order.
$$
 (Z_{26}[1],Z_{27}[1],f_0,Z_{27}[8],b,d,e,Z_{30}[1]).
$$
Change $j$ gives 1 on test $j$ and zero on each earlier test. The
last change gives 1 also on test nine. Thus the first seven changes
vanish for a lift through 31 and the tests at 32 agree. The
obstruction at 32 is a raw cycle, since the connecting class
extends over the tail. Its bit sum $[5]$ vanishes, so it can be
cleared by the [second and third images](../52-middle/#passing-to-the-grade-model)
from grades 30 and 29. At 33 the
[incoming calculation](../74-theory/a29.md#retaining-the-correction)
clears every raw cycle by corrections starting at 29 or later.
Both steps preserve the restriction through 25.

For the resulting lift through 33 read the ten tests together.
The first eight now vanish, forcing all eight changes to vanish.
Thus bit 2 of the obstruction at 34 is zero. The
[second kernel and earlier images](../65-incoming34/) are
$\langle 1,12,6\rangle$ and $\langle 1,12\rangle$, respectively,
so this last obstruction is removed by second images. This proves
that $a$ lifts through 34. By
[the list of sources](../60-incoming32/#remaining-possibilities-at-grades-21-through-23)
any nonzero eleventh image admits a representative with literal
symbol 32 at grade 23. Indeed the reductions of the initial symbol
there use connecting classes or exclude lifting even through 31.
Thus the eleventh image vanishes, giving $\chi=0$ by
[the original test](u.md).

## Replay

    python3 -B math/75-h/chi_zero.py

Use the [finite stable replacement](../23-prime2-compression/compression.md#stable-layers)
on grades 17 through 38, with the cover retaining degrees from 126
up, initial truncation 247 and cutoffs $246-(s-17)$ as in
[§71](../71-unit2/). The last cutoff is 225, with room for the
primary changes and adjacent cancellations. The [driver](chi_zero.py)
uses stems 173 through 214 and grades 19 through 36. It joins primary
columns of [§71](../71-unit2/), [§70](../70-grade21/) and
[§73](../73-doubles/) at grades 21 and 34, checking the overlap at
21. The ordinary charts of §§71 and 70 are supplemented from
[§44](../44-doubling/through28.md) and [§63](../63-lift185/).
There are 1,730 second and 1,116 third columns. Apply the
[§69 substitutions](../69-incoming/) and the three [basis changes](u.py)
replacing $X_{21}[16],X_{23}[4],Y_{28}[4]$ by the original masks
$18,12,6$. The inverse transformation is checked on the primary
columns and charts. The 3,722 primary columns have 103,322 arrows
after these changes. The primary composite check uses degree 27.

Use the [longer signed equations](../42-two-obstructions/#longer-signed-equations)
with the [same placement and margin rules](../../A_28.md#test19),
now keeping the lower margin from stem 173. Take each operation at
the original placement, transporting the loop normalizations to all
translates. The signed section acts on the sum for each last arrow,
including carries. The secondary gauge uses degree 24 and retains
degree 22. At spans four through fourteen use equations through
degrees $21,19,17,15,13,11,9,7,5,4,3$ respectively. Only scalars
are stored for the final gap. At gap three use the
[comparison for $\lambda$](../73-doubles/last-stage.hpp) and at gap
four the [three-cell Moore comparison](../70-grade21/stage.hpp),
including their order and obstruction checks in this diagram.
Use the [§67 parameters and Boolean reductions](../67-chi/#replay)
as in those comparisons.

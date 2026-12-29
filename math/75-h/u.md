# An incoming test for the terminal symbol at 34

Work with the signed tower hypotheses of [§70](../70-grade21/).
Use $V,T,Y,X,Z$ for stems 197 to 201. In the window below let
$D$ denote a direct scalar entry, including zero for an empty
interval. Put
$$
 p=D(T_{21}[1],V_{31}[2]),\qquad
 q=D(Y_{26}[1],Y_{32}[2]),\qquad \chi=p+q .
$$
Here $q$ is the $Sq^1$ entry between equal stems. In this **same**
window, the test of the eleventh differential into $X_{34}$ on
$Z_{23}[32]$ is $\chi$. In particular
$$
             \chi\le i_{34},\qquad \chi+S_{34}\le1 .
$$
The conclusion uses the joint value. The two summands separately
may depend on choices.

## A simultaneous lift

Use the inputs $a=Z_{23}[32]$ and $b=Z_{27}[4]$. They are
incomparable and their joint upward closure misses all of $Z_{24}$
and $Z_{25}$. Within this closure all stem-200 outputs through 31
are incomparable and the intervals across are direct or empty.
Both scalar columns have exactly one nonzero coordinate, namely
$X_{30}[32]$. Thus $a+b$ lifts through 31 in that closure by the
[upward closure argument](../52-middle/#two-products-with-the-same-leading-symbol).

For a lift beginning with $a$ and zero at grades 24 and 25, project
to the outputs in the following table. Include **every** stem-201
correction from 26 onward. The [signed check](u.hpp) shows that
the contributing inputs form an antichain, the outputs do too,
and all intervals across are direct or empty. The
[common projection](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
therefore uses the same coordinates for all the rows. The asterisks
are unused. Every omitted input has zero column.

| Input | $28[2]$ | $29[8]$ | $29[16]$ | $30[16]$ | $30[32]$ | $30[64]$ | $31[2]$ | $32[1]$ | $32[4]$ | $34[2]$ |
|---|---|---|---|---|---|---|---|---|---|---|
| $a$ | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | $1+p$ |
| $26[1]$ | 1 | 0 | 0 | 0 | 0 | * | * | 0 | * | * |
| $26[2]$ | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | * |
| $27[1]$ | 0 | 1 | 0 | * | 1 | 0 | * | 0 | 1 | * |
| $b$ | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | $1+q$ |
| $27[8]$ | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | * |
| $28[8]$ | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 |
| $29[1]$ | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 |
| $30[1]$ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | * |

The first seven tests force every displayed input except $a,b$
and the final input to be zero. They also force the coefficient
on $b$ to be one. The two tests at 32 consequently agree. Thus
the obstruction at 32 has $[5]=0$. It is a raw cycle, so all of it
can be cleared by the [second and third images](../52-middle/#passing-to-the-grade-model)
from grades 29 and 30. At 33 every raw obstruction can likewise
be cleared from grade 29 onward by the [incoming calculation](../74-theory/a29.md#retaining-the-correction).
In particular these corrections preserve the zero conditions at
grades 24 and 25. Now $32[1]$ also vanishes, forcing the last
input to be zero, and $34[2]$ reads $1+p+1+q=\chi$.

The earlier incoming space at 34 is precisely $\langle1,12\rangle$
by [§65](../65-incoming34/), and bit 2 detects the quotient inside
the second kernel. By [§60](../60-incoming32/) every possible
nonzero eleventh incoming differential here has a representative
with symbol 32 at grade 23. The calculation applies even if that
symbol has become a boundary, in which case it forces $\chi=0$.
It does not address longer incoming differentials.

## Equivalent entries and replay

The signed equations in this window also give
$$
\begin{aligned}
p&=D(X_{22}[8],Y_{32}[2])=D(Y_{22}[16],Y_{32}[2])\\
 &=1+D(X_{23}[16],Y_{34}[32])=1+D(Y_{22}[16],T_{33}[4]),\\
q&=D(Y_{26}[2],Y_{32}[2])=D(X_{24}[2],Y_{32}[2])=D(X_{27}[2],X_{34}[2]).
\end{aligned}
$$

    python3 -B math/75-h/u.py

The [driver](u.py) takes the [§70](../70-grade21/) window,
removes grade 20, and appends grade 34 from [§73](../73-doubles/).
It uses the same three changes of basis as §70, including the
replacements at $X_{21},X_{23},Y_{28}$. The inputs consist of
2,789 primary columns and 75,346 arrows in stems 173 through 214.
The primary degree limit is 27, the secondary degree limit is 24,
and the retained widths from gap two decrease by two from 22 to 4.
Use the finite stable replacement of §70 shifted to these grades
and the [same Moore comparison at span four](../70-grade21/stage.hpp).

## A product removing the mask 12 at 18

Use the hypotheses of [the comparison through 29](../../A_28.md#a28z15)
and the [signed test](h30invol.md). Write $A_s=U(194,s)$,
$B_s=U(193,s)$, $Z_s=U(201,s)$ and $X_s=U(200,s)$.
There exists a relative lift of $Z_{18}[12]$ through 30.
Consequently there is a relative lift of $X_{18}[8]$ through
29 with $D=\xi=0$ in the notation of [the two tests](xi.md).

### The degree-194 lift

In the common upward closure take
$$
               A_{17}[2],\qquad A_{19}[5],\qquad
               a A_{23}[1],\qquad b A_{24}[4].
$$
Through 26 the first three units, added together, have possible
scalar output only in $B_{25}[8]$ and $B_{26}[2,8]$, where
a list in brackets denotes separate units. The two remaining
columns are respectively
$$
            (B_{25}[8],B_{26}[2]),\qquad B_{26}[8].
$$
The inputs and reached outputs are separate antichains with
direct or empty intervals across. Choose $a,b$ to clear
$B_{25}[8]$ and $B_{26}[8]$. This gives a map $u$ on $[17,25]$
whose connecting class $c$ on $[26,\infty)$ has initial symbol
zero or $B_{26}[2]$. Moreover none of the five units reaches
$B_{27}[8]$. Hence $c$ has a representative with that input
zero. The connecting construction is taken inside the same
upward closure.

### The cone of $\sigma$

Precompose $u$ with $\sigma$. Its symbol at 18 after lifting off
17 is $Z_{18}[12]$ by the primary coefficient of $Sq^8$ on
$A_{17}[2]$. The obstruction over $[26,30]$ is $c\sigma$ by
naturality, with $\sigma$ desuspended once. Use the cone on the
latter map. The bottom inputs are as above, with every later
input allowed. The auxiliary inputs are in $Z$ from 26 on.

In the projection through 29 and to bit 1 of $X_{30}$, omit
the outputs
$$
                 X_{28}[2],\qquad X_{29}[2,8,16].
$$
The contributing inputs and reached tested outputs are separate
antichains, with direct or empty intervals across. Every tested
entry vanishes, using the $Sq^8$ coefficient from the bottom
and the scalar from the auxiliary inputs. No omitted output
precedes the test at 30.

In particular the product vanishes through 27. Clear $X_{28}[2]$
by $Z_{26}[1]$. The symbol at 29 lifts over the tail, so its
bit 2 vanishes by the $Y_{32}[1]$ test of
[the involution calculation](h30invol.md). Clear bits 8 and
16 at 29 by $Z_{27}[1]$ and $Z_{26}[2]$. Thus $c\sigma$ has a
representative supported at 30 with bit 1 zero. Equivalently the
lift of $u\sigma$ through 29 has terminal obstruction with bit 1
zero. Remove the four remaining possibilities by
[the known incoming symbols](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30).
All changes start after 18.

Take $R$ of the resulting lift on $Z_{18}[12]$ on the relative
image through 29 of lifts through 30. The primary column gives
$X_{18}[8]$ by [the comparison at 18](h30B.md), and the image
lifts through 30. Its second test vanishes by the
[relative exponent calculation](h30xi.md) and $eR=2$.

Run `python3 -B math/75-h/h30sigma.py` for the [signed checks](h30sigma.hpp).
The window uses [the common placement](../../A_28.md#a28translation)
with the ordinary scalar chart, in stems 173 through 214 and
grades 17 through 36. The primary limit is 27. The retained widths
are $24,22,20,18,16,14,12,10,8,7,6,5,4,3,2,1$. The stage
equations are the same as in the [calculation of $\chi$](chi_zero.md).

# No doubles in grades 15 and 17

Work at two under the ordinary chart, signed comparison, finite-source
and convergence hypotheses of the [filtration-17 calculation](../13-prime2-filtration17.md).
Put $X=\pi_{200}(S^3)_{(2)}$, $c_t=\dim\mathrm{gr}^t(2X)$ for the
induced filtration, and write $Y_s,X_s,Z_s,W_s$ for the ordinary
second-page groups in stems 199 through 202. On a vector, $[m]$
means binary dot product with the mask $m$.

We prove $c_{15}=c_{17}=0$. In particular, with
[the previous vanishing at 16](../prime2-dec20/no16.md),
$$
                    2X\cap F^{15}X=2X\cap F^{18}X .
$$

## The same functional detects the obstruction and the jump

Let $S$ be the actual symbols at $X_{13}$ with bit 1 zero, including
the zero symbol. In the [rank formula for a jump to 15](../prime2-dec20/jump15.md),
$$
 c_{15}=\operatorname{rank}(\ell|_S),\qquad
 \ell(x)=p_{1158}[2]x+p_{1155}[8]x.
$$
Here $p_{1155},p_{1158}$ are the coefficients on bit 8 of the ordinary
third differentials on the units 1 and 2 at $U(185,12)$, with no second
ambiguity. The first equals one by the [signed comparison](../24-prime2-jump15/).

Consider the single output $Y_{18}[16]$. Every interval from $X_{13}$
is direct or empty and **no** stem-200 cell in grades 14 through 17
precedes this output. The scalar row from the six units at $X_{13}$ is
$$
                       (0,p_{1158},0,1,0,0).
$$
The [checker](check.hpp) verifies the equality with the *same affine
parameter* as in the third chart. It also verifies $p_{1155}=1$.
There is no need to choose $p_{1158}$.

Any lift through 18 must give zero on this row. Indeed, as in the
[common-correction proof](../42-two-obstructions/#why-the-tests-apply-to-a-lift),
project to the downward closure of the output, then take the fiber
removing cells outside the upward closure of the input grade. At all
later grades those discarded factors have zero $\pi_{200}$. This gives
a relative diagram with just the input and output antichains and with
no further stem-200 corrections. Thus $\ell$ is zero on every actual
symbol in $S$. The rank formula gives the first vanishing.

## Retaining two tests on the coextension

The [earlier test at 17](../13-prime2-filtration17.md#application-to-the-double)
used the primary $R$ test modulo the known incoming lines and allowed
a payment if those lines grew. We retain one coordinate of that test
in every case and use one more coordinate of the coextension obstruction.

First, bit 1 at $Y_{17}$ vanishes on **every** incoming boundary.
No cell of stem 200 at grades 12 through 16 precedes that output.
Project to its downward closure. In grades 12 through 16 the projection
of a relative class in degree 200 is zero, by the layer exact sequences.
Its connecting obstruction has zero projection to this bit. There is
no earlier source on the required pages, since $X_s=0$ below 11 and
the single unit in $X_{11}$ has a nonzero second differential. These
are the same source conventions as in the
[grade-12 construction](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/lower_20261215/LOWER.md#2-reaching-degree-200).

Take a raw representative $a$ of a grade-17 double. The primary $R$
columns on $X_{17}$ are $(11,4,0,4,12,4,8)$ and $R$ kills the double.
The first test therefore gives $[1]a=0$.

Now use the [normalization of a half](../13-prime2-filtration17.md#application-to-the-double)
through the point where the coextension of its Moore lift starts at
grade 15 in
$$
                  B=\langle2,4,8,16,32\rangle\subset W_{15}.
$$
This part of the argument applies to every normalized half. The
assumption that the primary test has full rank enters only afterwards.
The leading obstruction of that coextension on $Z_{18}$ is the primary
$\eta$-product of $a$. It belongs to the third images of $B$ modulo
the second images from $W_{16}$. The five third columns in order are
$$
                     0,\quad 16p_{1966},\quad 0,\quad 0,\quad 0
                          \pmod{\langle64\rangle}.
$$
In particular **both** bits 32 and 128 vanish. The checker verifies
this on all coefficients and all boundary directions. The primary
$\eta$ columns on $X_{17}$ are $(0,32,0,32,224,32,64)$. Bit 128
removes the input 16. Bit 32 then requires the sum of the coefficients
on 2, 8 and 32 to vanish. With the first test this leaves exactly
$$
                          a\in\langle4,10,34,64\rangle .
$$

This is precisely the starting point of the last part of the earlier
[coextension proof](../13-prime2-filtration17.md#application-to-the-double).
Subtract the incoming line $68$ modulo 10 by the pinch on $Z_{14}[8]$.
The change to the coextension is 32, which stays in $B$. On the resulting
span $\langle4,10,34\rangle$ the primary $\eta$-product vanishes.
The [five-column test](../13-prime2-filtration17.md#a-test-on-five-columns-of-degree-202)
and hidden $\eta$ bit 4 at $Z_{19}$ exclude the coefficient of 34.
The line 10 is a boundary. Finally the remaining 4 cannot occur even
as a raw final cycle. Adding the actual boundary 68 would give a
lift of 64, contradicting the [obstruction through 22](../27-prime2-fifth/).
The value of the incoming line is justified by the
[third image from grade 14](../34-doubling/#which-symbols-pass-a-test).
This proves $c_{17}=0$ without charging any new boundary in $Y_{17}$.

## Reproduction and count

    python3 -B math/45-no15/replay.py
    python3 -B data/bounds_current.py

The [driver](replay.py) uses stems 182 through 212 and grades 9
through 22 in the [finite stable replacement](../23-prime2-compression/compression.md#stable-layers).
The input gives 1,432 primary columns and 37,014 arrows through
operation degree 27. Every two-step primary composite in that range
is checked. The secondary normalizations go through degree 22, with
equations through 23 and retained entries through 20. The equations on
spans four through eight go through degrees 19, 17, 15, 12 and 9.
The [longer signed rules](../42-two-obstructions/#longer-signed-equations)
apply with maximum operation span seven. This also checks the
[additional ν test](../44-doubling/nu20.hpp) and the
[Moore lifts at 14](../46-nu/) and [12](../44-doubling/sigma12.md),
[the longer comparison through 22](../47-nu22/),
[the grade-18 projection](../48-grade18/),
[the early target bounds](../49-targets/#grades-15-through-19) and
[the earlier lifts for the grade-21 test](../50-grade21/). The 962 second and
725 third chart columns are [stored here](ordinary.txt), with all
affine coefficients retained.

Use **--archive ARCHIVE** to compare these columns with the extracted
[archive/pre-simplify](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify)
tree, **--from-dg DIR** to recover the primary input from compact
resolution files, or **--recompute ARCHIVE** to rebuild both.

Starting from the [sixth differential](../44-doubling/through28.md)
and its [321-pair bounds](../../data/duals_through28.json), impose the
two zero sums of jumps ending at 15 and 17 in turn.
The [first certificates](../../data/duals_no15.json) give $b\le12$
and $b-a\le5$, leaving 311 pairs. The [second step](../../data/duals_no17.json) sharpens this to
$b-a\le4$, removing $(b-5,b)$ for $8\le b\le12$. There are 306 pairs.

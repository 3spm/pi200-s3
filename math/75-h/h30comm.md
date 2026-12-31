## The second test on an arbitrary Moore extension

Use the hypotheses and notation of [the two incoming tests](xi.md),
[the coevaluation](h30B.md) and [the relative exponent calculation](h30xi.md).
Let $x$ be any involution through 29 in degree 200 and $m$ a Moore
extension on $P_{200}$. Take $Nm$ through 28 with any lift through 29.
Then
$$
                         \boxed{\xi(Nm)=0}.
$$
Here the operation is normalized by $N=L+(1+t)i^*$ as in
[the top test](h30B.md). In particular
$\xi(Lm)=(1+t)\xi(x)$. There is no condition on either incoming test
of $x$ or on the incoming rank at $X_{30}$.

### The product of the relative class at 30

Let $w$ start at $X_{30}[3]$ with a lift through 37 as in
[the test through 35](../74-theory/cuts.md). Its product $ew$
by right composition with $\eta$ is zero on $[30,34]$ for a
representative of the same class in $Q(29;30,36;37)$.

Indeed remove $X_{31}[6]$ if present by the connecting lift from
$Z_{29}[1]$, using [the relative calculation](h30xi.md).
The scalar tests at $Y_{34}[1,4,8,64]$ now read the four
functionals on $X_{32}$
$$
                [2],\quad[16],\quad[32],\quad[32]+[128].
$$
Remove the four forbidden inputs from the list. On the cone of
$\eta$ take zero top inputs at first. The top obstruction vanishes
through 33. At 34 the only possible outputs and their readings are

| Output | Input coefficients |
|---|---|
| $Z_{34}[2]$ | $[1]+[8]$ at $X_{32}$ |
| $Z_{34}[8]$ | $[1]+[64]+[256]$ at $X_{32}$ |
| $Z_{34}[16]$ | $[1]$ at $X_{33}$ |
| $Z_{34}[32]$ | $[8]$ at $X_{33}$ |

The scalar columns from $W_{32}[4]$ and $W_{31}[8,16,32]$
in degree 202 are respectively $2,8,32,48$ at $Z_{34}$ and
zero earlier. They supply the full null on this interval.

Take the image $Q(29;30,33;34)$ of the class above.
The shifted product takes values in $Q(30;31,34;35)$, where
the computed null applies. In particular
$$
      e N\widehat R w=\pm N\widehat R(ew)=0
              \quad\text{on }[30,34].
$$
Here $\widehat R$ takes a sphere source to a Moore source one
degree lower, and $N$ takes that Moore source back to a sphere
of the same bottom degree. Both preserve cutoffs and commute
with right composition on the suspension parameter.
Explicitly, in the [construction of $L$](w.md#dualizing-the-moore-comparison-on-its-parameter)
one can suspend the coevaluation far enough to put the
representative of $\eta$ on the remaining sphere parameter.
Precomposition on this parameter commutes with the filtered
map defining $\widehat R$, the coevaluation and the bottom
inclusion. This proves the commutation on accelerated intervals,
with the same shift for the right product on both sides.
Use the indicated positive gaps for transfer. In particular
one does not need a null before adjoining layer 30.
The bottom of $\widehat Rw$ also has zero right product on
$[27,34]$, since $eRw=2w=0$ there by the relative exponent
calculation.

### Changing the connecting representative

Take the connecting class $c$ of $m$ on $P_{199}$, retaining
$Q(29;30,36;37)$ with this source. Write $y=i^*c$.
On adjoining layers down to 24 and restricting through 34 the
products $ey,eNc$ detect $\xi(x),\xi(Nm)$ respectively by
[the intrinsic product formula](xi.md). For the second
identification take the natural connecting map from the image
through 28 of lifts through 29 as in
[the earlier connecting argument](h30xi.md). A change on the
final layer 29 contributes zero after adjoining that layer.


Subtract $D(x)$ times $\widehat R w$ from $c$. By the preceding
paragraph neither product changes on $[24,34]$. The bottom
symbol at 30 now has only bit 16 left, since $R X_{30}[3]$
has mask 3 modulo 16. Here and below choose ordinary
representatives on $[30,37]$ of the indicated image classes.
At 30 the sphere symbol is unaffected by first boundaries.

Use also the connecting representatives of the four bottom
corrections
$$
                 X_{28}[4],\quad X_{27}[2],\quad
                 X_{27}[64],\quad X_{29}[1].
$$
Each has a Moore extension through 29 on $[27,29]$, with zero
top inputs, by the zero scalar and $Sq^1$ columns through 29.
Subtract the connecting classes of these Moore extensions as
needed. They vanish on adjoining 27, so both products on
$[24,34]$ are unchanged by naturality. In the indicated order
their bottom columns at 30 and on bits $8,32,64$ at 31 are
$$
                     (16,64),\quad(0,32),\quad
                     (0,64),\quad(0,8).
$$
Consequently the bottom can be made zero through 31. Indeed
after clearing the symbol at 30, use the last three corrections
and [the tests through 36](xi.md#the-two-tests) on a leading
symbol at 31. The remaining bits 4 and 16 vanish by the tests
at 33 and 34, bit 1 by the test at 36 and bit 2 by its equality
with bit 1. All these are relative tests on the lift.

The bottom now starts at $Y_{32}$. Its right product is zero
through 33 with zero auxiliary inputs and has symbol at 34
reading bits $2,4,8$ at 32 into the corresponding three bits.
In the second kernel at $Y_{32}$ the mask lies in
$\langle1,12,6\rangle$. Of the corresponding output masks,
12 is incoming internally and 6 remains nonzero after adjoining
24 by [the same intrinsic test](xi.md). Thus bit 2 of the bottom at 32 equals $\xi(x)$.

### The residual top

Use the chosen bottom null through 31. On the Moore source
the top tests $Y_{32}[4],Y_{33}[2]$ give bit 8 at $X_{30}$
and the sum of bits 1 and 2 there. Both vanish. Subtract
pure pinches from lifts of $3,4,16,32,64$ at $X_{30}$ to
clear the entire top at 30. These lifts exist through 37 by
the choice of $w$ and [the four incoming directions](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30).
This leaves a Moore representative starting at 31 whose initial
symbol is entirely on the top. Write $a,b,d$ for its three bits
at $X_{31}$. The two top tests $Y_{33}[8],Y_{34}[32]$ give
$$
                    a+b+d=0,\qquad a+\xi(x)=0 .
$$
In the second test the extra term comes from $Sq^1$ on $Y_{32}[2]$.
We will only use the first equation. In particular we do not have
to assume that the top by itself lifts through 34.

We can still add the pure pinch from the connecting lift on
$Z_{29}[1]$, changing the top by $X_{31}[6]$. Every pure pinch
$p^*v$ used here preserves the second product on $[24,34]$, since
$$
                 eNp^*v=eRv=2v=0
$$
on $[27,34]$ by [the relative calculation](h30xi.md).
These changes preserve the bottom.

### The next symbol in the marked comparison

Retain the resulting Moore class $c'$ on $Q(30;31,35;36)$.
Consider the primary map $N_0$ to $Y_{31}$. The columns on
the three top units are $8j+16r,8,0$ for two bits $j,r$.
Thus $Nc'$ starts at 31 on $8(ja+b)+16ra$, using mask notation
with the coefficients added modulo two. Its scalar test at
$T_{34}[32]$ is precisely $ra$, even allowing all later inputs.
It follows that
$$
                             ra=0 .
$$
Add the last pure pinch if necessary, so that $ja+b=0$ as well.
This changes $b,d$ together and leaves $a$ fixed.

Now use [the marked comparison with Moore source](h30N.md#the-next-symbol)
at physical grade 31. The three top units are unchanged under the
scalar cancellations. In the marked fibre the source is at its
original grade and the ordinary sphere target has grade increased
by two and stem decreased by one. Start the fibre with our top
symbol and zero starred inputs. The source lifts through 34,
and $N_0$ vanishes on our symbol, so by
[the mixed third test](mixed_scalar.md#the-scalar-test) the
starred part of the third obstruction computes the next symbol of
$Nc'$ modulo second images. The crucial point is to use the
**whole Moore source**, including its possible bottom from 32.

The [signed marked calculation](h31N.hpp) gives the following
table for that third obstruction on $Y_{32}[2]^*$.
There are bits $v,k$ such that the three columns have the form
$$
                      v+rk,\qquad v,\qquad v.
$$
Indeed the computation checks that the second and third columns
agree and that every monomial in the sum of the first two
contains the same primary factor $r$ as above. All second
columns from physical grade 32 vanish at this coordinate, including
those from the ordinary starred block. No starred output at
ordinary grade 31 precedes it. Thus the symbol at $Y_{32}$ of
$Nc'$ reads
$$
              v(a+b+d)+k(ra)=0
$$
on bit 2. No individual value of $j,r,v,k$ is needed.

The class starts at 32, so its right product is zero on
$[24,34]$ by the same cone table for the second kernel at 32.
All the changes made to $c$ preserve this product there.
This proves the claim.

### Replay

Run the joint signed replay in [the calculation of $\chi$](chi_zero.md)
and the marked Moore replay with the upper window. The
[ordinary signed check](h30comm.hpp) uses all later inputs in each
projection, with separate antichains of contributing inputs and
reached outputs and all cross intervals direct or empty.
The [marked replay](h30N.py) uses the primary rows of §§70 and
73, the second rows of §§44 and 70 and the comparison of §70
through 36. The window consists of stems 190 through 203 and
physical grades 27 through 35. It has 1,965 columns after 25
scalar cancellations, with the same widths as in the lower window.

    python3 -B math/75-h/chi_zero.py
    python3 -B math/75-h/h30N.py --tail

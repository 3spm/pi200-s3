## Two Moore products at grade 18

Use the hypotheses and notation of [the two tests](xi.md).
There are relative lifts of $Z_{18}[53]$ and $Z_{18}[9]$ through
30. Hence both $X_{18}[1]$ and $X_{18}[8]$ have relative lifts
through 29 with
$$
                            D=\xi=0 .
$$
In fact the two primary $R$ images are $9$ and $1$.

### The Moore lifts

Write $A,B,C,F$ for the ordinary cells in stems $186,185,187,184$
respectively. Let $P_n=S^n\cup_2 e^{n+1}$, and use
$\kappa:S^{201}\to P_{186}$ for the
[coextension of $\sigma^2$](../60-products15/) and also for
its desuspension. Its primary column on a map of Moore source
is the $Sq^{16}$ column on the bottom. We construct two maps
$m$ of source $P_{186}$ through grade 24, beginning with the
following bottom units. Use zero initial top.
$$
\begin{array}{c|c|c}
 A_{17}&A_{18}&(m\kappa)_{18}\\ \hline
 7&8&53\\
 66&8k+16l&9
\end{array}
$$
The bits $k,l$ are the top $A_{21}[16]$ and bottom $B_{21}[16]$
entries on $A_{17}[66]$, respectively. The last column follows
from the primary masks $12,9,48,0$ on $1,2,4,64$ at 17. Use
the lift off 17 supplied by this one-step product.

Here and below the [signed checks](h30alpha.hpp) are on full
intervals. In each direct test the contributing inputs and
reached outputs are separate antichains, with direct or empty
intervals between them. For the maps just specified, begin in
the upward closure of the six possible input units. The tests
through 21 vanish. At 22 the only possible outputs are
$B_{22}[8]$ and $A_{22}[4,8]$. Also $B_{24}[2]$ and $A_{26}[1]$
are zero and no input reaches $B_{27}[1]$. For the identities
that involve products of unknown coefficients, expand by the
signed pivots and defining sums and products in the binary
Boolean ring, as in [the scalar calculation at 18](../../A_28.md#a28value13).

The following table pairs changes of input with the outputs
they clear. In the displayed order the matrix of corrections
has diagonal 1 and vanishes on all earlier rows. These
corrections have no other reached outputs through 24.
A bracket with a list specifies the units separately.

| Changes of input | Output rows in order |
|---|---|
| $A_{19}[1,8]$ | $B_{23}[1],B_{24}[4]$ |
| $A_{20}[1],A_{21}[2]$ | $B_{22}[8],B_{24}[1]$ |
| $A_{19}[16]$ | $A_{22}[4]$ |
| $A_{20}[8,4],A_{21}[64,16]$ | $B_{23}[4,2],B_{24}[8],B_{23}[8]$ |
| $C_{20}[1],C_{21}[4]$ | $A_{24}[2],A_{23}[2]$ |
| $C_{20}[4,16,8],C_{21}[1]$ | $A_{23}[1,4,8],A_{24}[1]$ |
| $A_{21}[8]$ | $A_{22}[8]$ |

At each grade through 24 prescribe the correction to have zero
output in lower grades and the desired output at that grade.
This gives an actual change of lift by the
[upward closure argument](../60-incoming32/#direct-columns-and-partial-lifts).
The two reserved tests $A_{26}[1],B_{27}[1]$ have no predecessors
among the changes or in any of the three stems $185,186,187$
from 22 on. Thus we keep their values in the connecting
representative. More explicitly, use the same projection onto
the predecessors of the reserved cells while extending the
lift. On this projection the original inputs give the only
columns. All newly required nulls and changes outside it may be
taken in its complementary upward closure.

### Normalizing the connecting map

Take the connecting map $c$ from $P_{185}$ on $[25,\infty)$.
Its bottom is in $B$ and its top in $A$. In this paragraph a
test on $c$ has bottom in $F$ and top in $B$. The following
tests allow all intervening inputs after the indicated initial
zeros.

* $F_{28}[4]$ reads $B_{25}[2]$. The two top tests at
  $B_{27}[2],B_{28}[1]$ read $A_{25}[1]$ and
  $A_{25}[1]+B_{25}[8]$. All three coefficients therefore vanish.
* The changes $A_{21}[4],A_{22}[1]$ of the original $m$ vanish
  through 24 and give $1,5$ on $B_{25}$. Use these to clear
  the remaining two bottom units. They preserve the reserved
  zeros and have zero $A_{25}[1]$ by the same top test.
* Now $F_{29}[1]$ reads $B_{26}[2]$. The top test $B_{29}[16]$
  reads $B_{26}[1]+B_{27}[1]+A_{26}[1]$. This leaves just $4,8$
  on $B_{26}$.

Both remaining units can be cleared independently. The following
input has zero outputs through 24, zero bottom at 25 and bottom
4 at 26.
$$
 A_{19}[104]+A_{21}[69]+A_{22}[1]+C_{19}[20]+C_{20}[16]+C_{21}[1].
$$
For bottom 8 at 26 start with $A_{20}[7]$. Use $A_{21}[2,16]$
and $A_{22}[1]$ to clear $B_{24}[1],B_{23}[8],B_{25}[1]$ in
order. These changes also clear $B_{25}[4],B_{26}[2]$ and leave
no other bottom output through 26 except the desired 8.
The six top inputs from the table clear all remaining top tests
through 24. The two reserved zeros are preserved.

The bottom now starts at 27. The tests $F_{30}[2,32]$ read
$B_{27}[1]+B_{27}[4]$ and $B_{27}[16]$. Thus only $2,8$ are
possible. Change the representative by the null from
$A_{25}[1]$ to clear 2. On the bottom this gives $B_{27}[2]$
and on the top at 26 it contributes only 32. This change takes
place inside the relative interval.

### Removing the unit 8 at 27

There is a map $v$ of source $P_{186}$ on $[27,31]$ with bottom
$b$ beginning at $A_{27}[2]$. Indeed take that single input and
$C_{29}[2]$. Their only outputs through 31 are equal top entries
$A_{31}[4]$. The [Moore lift of the comparison](w.md#dualizing-the-moore-comparison-on-its-parameter)
$\widehat R b$ has bottom $B_{27}[8]$ by the
[primary calculation](h30alpha.py). Take the comparison in
$Q(26;27,30;31)$, so the image has a representative beginning at
27 through 31. Its bottom is as stated since on a sphere the
first differential is zero. We can subtract this representative
to clear $B_{27}[8]$. We show that its product with $\kappa$
has zero contribution after adjoining 23.

Write $M$ for the Moore spectrum, $i$ for bottom inclusion,
$p$ for pinch, and $u:S^1\to M\wedge M$ for the coevaluation
of the above comparison, suppressing suspensions. In the stable
range there is an identity, up to signs,
$$
           i\wedge\kappa\ \pm\ \kappa\wedge i
              = u\sigma^2+(i\wedge i)w,\qquad w\in\pi_{15}^S.
$$
Indeed after subtracting $u\sigma^2$ both pinches vanish, since
the two pinches of $u$ are bottom inclusions. The difference
first factors as $(i\wedge1)q$. Now $ipq=0$ implies $pq=0$ since
$2\pi_{14}^S=0$ at two. For this last fact the
[stable chart](../60-products15/#ordinary-sphere-products)
has only $h_3^2,d_0$ surviving there, and $\sigma^2$ of order
two represents the first. Exactness gives $q=iw$.

Apply this identity to $\widehat R v$, with its old and new
Moore parameters. Its two restrictions are $\widehat R b$
and $Rv$ in the parameterized sense. Naturality in the old
parameter and the definition of the coevaluation operation $L$
give, up to signs,
$$
                 (\widehat R b)\kappa
                  = R(v\kappa)\ \pm\ (Lv)\sigma^2\ \pm\ R(bw).
$$
This uses the high suspensions realizing all parameter maps and
the ordinary transfer on the indicated image groups. All
precompositions in this equality preserve the cutoffs. The
products $v\kappa,bw$ lift through 32, since their obstructions
to that layer pull back trivially on mod-two cohomology.
Their $R$ terms vanish after adjoining 23 by
[the late comparison](h30r26.md). The remaining square product
is covered by the following cone test since $Lv$ starts at 27.

### The square product and the residual bottom

For a sphere map $y$ in stem 186 on $[25,29]$ with symbol at
25 in the span of 2 and with $A_{26}[1]$ zero, the product
$y\sigma$ can start at 28. The $Sq^8$ columns into stem 193
through 27 vanish. In the next $\sigma$ cone one can extend
through 29 with the top bit 1 of the obstruction at 30 zero.
Indeed with all stem-193 inputs at 28 and 29 the only reached
nonzero entry through 29 or at this test is
$$
                U(193,28)[2]\longrightarrow X_{29}[16].
$$
The auxiliary input $Z_{26}[2]$ clears it with no other entry.

For clarity the same statement on the top obstruction holds for
the cone of $\sigma^2$ even when $y$ itself is defined only
through 29. The product $y\sigma^2$ is zero through 29 by the
preceding test, so an extension onto the cone exists there.
Pull it back along $C_\sigma\to C_{\sigma^2}$, given by the
identity on the attaching sphere and $\sigma$ on the lower
sphere. Its new restriction is $y\sigma$. Two extensions on
this cone differ by the top pinch of a class in stem 201 on
$[25,29]$. The [test at 30](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30)
is zero on every such class. The map of cones reads the top
cohomology generator identically, proving the assertion.

Apply this first to $Lv$. Its square product through 30 has a
representative at 30 with bit 1 zero, hence vanishes after
adjoining the [known incoming sources from 23](../44-doubling/through28.md#a-fourth-incoming-direction-at-30).
Now use the modified $c$ on $[25,31]$. Its bottom starts at
28. The two tests at $B_{30}[4],B_{31}[8]$ read
$B_{28}[4]+A_{28}[8]$ and $A_{28}[8]$, so $B_{28}[4]=0$.
Through 29 split off a Moore map starting at 28 with this bottom
and zero top inputs. This is possible since the $Sq^1$ columns
on $B_{28}[1,2]$ at 29 are zero. Its extension across the
$\kappa$ cone through 29 has zero bit 1 of the top obstruction
at 30 by the $Sq^{16}$ tests on $B_{28}[1,2]$ and all inputs at
29. The residual class through 29 is the pinch of a $y$ as
above. Use the pinch first through 27, keeping the specified
top representative on the initial layers. It extends as a
pinch through 29 by exactness on the bottom, or successively
by injectivity of pinch on each obstruction GEM. Pull back the
square product calculation along $C_\kappa\to C_{\sigma^2}$
given by $p$ on the Moore cells and identity at the top.

Thus $c\kappa$ through 30 is represented at 30 with bit 1
zero after adjoining 23. On the top cone cell we have computed
an obstruction to extending the product null. Its identification
with the original product uses the given extension of $c$
through 30, and changes on that final layer have zero product.
The remaining possibilities $4,16,32,64$ at $X_{30}$ are
[incoming](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30).
By naturality of the connecting map we obtain lifts of both
initial products through 30 with unchanged symbol at 18.

Finally the primary $R$ columns on $1,4,8,16,32$ at $Z_{18}$
are $17,24,16,0,0$. In particular the two images have masks
$9,1$. Their difference gives $8$. Both tests vanish by the
lift through 30 and by [the relative exponent calculation](h30xi.md)
with $eR=2$.

Run `python3 -B math/75-h/h30alpha.py`. This uses the
[same signed window](h30sigma.md) as the degree-194 product
and includes [the late comparison](h30r26.hpp).

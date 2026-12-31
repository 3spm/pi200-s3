# The ν test on the two earlier η sources

Use exactly the common coordinates and columns $a,b$ of
[the eta projections](a32eta20.md). Write $X,Y,D$ for stable
stems $200,199,198$, leaving $B,T,U,V$ as there. Write $L[i,j]$
for the stable interval with both endpoints included. For $j=a,b$
let $c_j$ denote bit 4 of the bottom obstruction at $B_{30}$,
computed by the direct scalar row on the chosen column. There are
two tests on partial classes in stem 200 through 30 giving
$$
      e_a=c_a+\lambda(X_{22}[8]),\qquad
      e_b=c_b+\lambda(X_{22}[2]).
$$
All the other free inputs in the tests, including bit 1 at 24, are
set to zero in these formulas. Thus for any combination of these
columns lifting through 30 the two $c$ terms cancel in the same
combination. The formulas below determine the incoming quotient
in terms of signed entries. They do not by themselves assign
numerical values to these entries.

## The complete incoming calculation

Let $I_s$ be the space of incoming symbols on $Y_{31}$ from a class in
stem 200 on $L[s,30]$. The following calculation gives
$$
 I_s=\langle4,192\rangle+18\operatorname{im}\lambda_s,
                    \qquad s=21,22.
$$
Here a mask denotes the corresponding vector at $Y_{31}$.
Use these free binary coefficients.
$$
     X_{21}[1]\ (s=21\text{ only}),\quad
     X_{22}[1,2,8],\quad X_{24}[1].
$$
Start all other inputs at zero. For each row in order choose the
input to cancel the test.

| Input | Test |
|---|---|
| $X_{23}[4]$ | $Y_{25}[4]$ |
| $X_{23}[2]$ | $Y_{26}[1]$ |
| $X_{25}[1]$ | $Y_{29}[2]$ |
| $X_{24}[2]$ | $Y_{27}[4]$ |
| $X_{25}[2]$ | $Y_{27}[1]$ |
| $X_{25}[4]$ | $Y_{29}[1]$ |
| $X_{28}[1]$ | $Y_{30}[4]$ |

Use direct scalar entries and, only in the last test, the unshifted
scalar pair entries at height two. Define $\lambda_s$ to be the
direct scalar test $Y_{31}[2]$ on the resulting column. Its
restriction to the common free coefficients is the same at the two
cutoffs. In particular if the free coefficients below grade 24 are
zero, a unit at $X_{24}[1]$ requires mask 3 at 24.

Here and below all the stated signed checks use
[the checker](nuarrival.hpp) in the placement of $a,b$.
The scalar
$$
 p=D(S(166,21)[2],S(165,24)[1])
$$
is 1. Indeed the second columns on the source group and into the
target group vanish. The only possible nonzero third entry is
this one, and the chart has arrow $7899\to8114$. This uses a
specified arrow, without inferring an absence of incoming from
a chart level.

To prove the formula, exclude $X_{22}[4],X_{21}[2],X_{24}[4]$
and $X_{26}[1]$ by the direct tests $Y_{24}[4],Y_{26}[2],
Y_{26}[4],Y_{28}[2]$ in that order. First allow in addition a free
input on $X_{23}[1]$. The triangular choices in the first six
rows solve all direct tests through 29 apart from
$Y_{29}[8,32]$. More precisely, use the upward closure of the
inputs there, the free inputs, and $X_{23}[1]$. The reached
outputs through 29 apart from those two are an antichain, and
the cross intervals are direct or empty. The extra rows
$Y_{28}[2]$ and $Y_{29}[16]$ vanish, and the extra rows
$Y_{28}[16]$ and $Y_{29}[4]$ repeat $Y_{25}[4]$ and $Y_{29}[2]$.
Thus [joint projection](../42-two-obstructions/) gives the lift
through 28 with at most those two obstructed bits at 29.
They are equal by the second-cycle test at $D_{31}[4]$ and
may be cleared with $X_{27}[1]$. At 30 the second-cycle tests
$D_{32}[8,128]$ force bit 1 zero and bits 2 and 8 equal.
Clear the common bit with $X_{28}[16]$ and bit 4 with $X_{28}[1]$.
This proves existence through 30 for every set of free inputs.

For necessity and the final test, apply the
[height-two rule](h2.md) to the seven displayed tests and
$Y_{31}[2]$. Every contributing source after the exclusions
is in the table, is free, is $X_{23}[1]$, or is one of the
middle cells. The only middle cells are $X_{26}[2]$,
$X_{27}[1,2]$ and $Y_{29}[16]$, all under $Y_{30}[4]$.
The first three have zero scalar exits and the last has zero
scalar first entries. There is no carry term. Consequently all
eight tests use exactly the indicated scalar entries irrespective
of the intervening choices. In particular $X_{28}[1]$ contributes
1 to $Y_{30}[4]$ and $p$ to $Y_{31}[2]$.

The extra free input $X_{23}[1]$ contributes zero after elimination.
Indeed the third connecting symbol on $S(201,20)[2]$ contains
unit 1 at 23 and possibly unit 2, and its direct projection on
$X_{24}[1]$ is zero. The latter projection has no predecessor in
stem 200 from 21 on. This connecting class lifts over the whole
tail. Its use in this calculation concerns a zero obstruction,
including for cutoff 22, without any assertion that the class
itself is zero on the indicated relative interval.

Finally the second-cycle tests at $D_{33}[1,8,32]$ force
bits 1 and 8 at 31 zero and bits 64 and 128 equal. The direct
tests at $D_{34}[16]$ and $D_{35}[16]$ now force bit 32 zero and
bits 2 and 16 equal. These apply since every connecting class
extends through the tail. The masks 4 and 192 are the second
images of $X_{29}[1,4]$ respectively. This proves the claim.

## The initial symbols of the coextension

Let $C=S^{195}\cup_\eta e^{197}$. Extend each $j=a,b$ over $C$
through 27 with the null used in the eta projection and its
listed removals. More precisely take the chosen null through 25
and change it by the six listed $V$ inputs to normalize the
remaining top obstruction through 28 to $e_j U_{28}[16]$.
This is possible by the quotient calculation there. These
changes begin at 24. Call the resulting map through 27 $\widehat j$.
It has target $L[s,27]$, where $s=20,21$ respectively.

Take $f:S^{200}\to C$ coextending $\nu$ on the upper cell,
using $\eta\nu=0$. The cofiber has cells $195,197,201$.
There $Sq^2$ and $Sq^4$ carry the first and second generators
to the next. The bottom-to-top coefficient of a degree-six
operation is its $Sq(0,2)$ coefficient. In fact $Sq^4Sq^2$ acts
nontrivially, and $Sq^5Sq^1$ and $Sq^6=Sq^2Sq^4+Sq^5Sq^1$
act trivially. This determines the coefficient by the Milnor
pairing.

The composite $\widehat j f$ vanishes in grade $s$ since $f$
pulls back trivially on cohomology. Lift it off that grade.
For $a$ the next symbol at 21 is zero. The symbols at 22 are
respectively 8 and 2, and the projection onto $X_{24}[1]$ is
zero for both. To verify these claims, use the top of the
three-cell cofiber to test the product. The lower inputs are
exactly the $T$ inputs already chosen through 23 and $V_{22}[2]$
for $a$. The additional upper corrections start too late.
All tested entries are direct or empty except the one
calculated below. The only nonzero direct contribution is
$T_{21}[1]\to X_{22}[2]$ by $Sq(0,2)$. The tests have no
predecessors in stems 200 from grade 21 or 201 from grade 20.
In particular changing the lift off the zero layer cannot
change the tested symbols.

For the interval $T_{20}[1]\to X_{22}[8]$ write
$b=Sq^2Sq^1=Sq^3+Sq(0,1)$, $k=Sq^2$, $h=Sq^1$, $l=Sq^3$.
The two middle cells are $D_{21}[16]$ and $Y_{21}[2]$.
Their first arrows are $q=Sq(1,1)=lh$ and
$r=Sq(2,1)=bk$, and their last arrows are $b,k$ respectively.
In particular $bl=kb=0$. On the bottom class $x$ of the cofiber
use nulls of $hx$ and $h(kx)$ to null $qx$ and $rx$.

Here are details of the section comparison with binary lifts
of these operations. Use the notation
$\mathcal A(d,z)=d u(z)-u(dz)$ of the
[signed section calculation](hnu21.md).
In the first path compare $q$ with $lh$ by $u(lh-q)$.
The comparison after applying $b$ contributes
$\mathcal A(b,lh-q)$. The remainder vanishes by right
linearity for the null $u(bl)$ and naturality at the null of
$hx$. On the second path the comparison of $r$ with $bk$
first contributes $\mathcal A(k,bk-r)$. On $kx$ the comparison
of $b$ with $kh$ then contributes $\mathcal A(k,kh-b)$.
To compare the remaining null for $kkh$ one may replace
$kk$ by $lh$ via $u(kk-lh)$, since it is acting on a null
of $h(kx)$ and $u$ is right linear. This leaves
$\mathcal A(l,hh)$ on $kx$. All four corrections vanish by
[Milnor arithmetic](nuarrival.py). Neither middle cell admits
a change of null on this cofiber. Thus the unshifted pair entry
on $Sq(0,2)$, equal to one, gives bit 8 as claimed.

## The upper cutoff

Let $z$ be the connecting class of $\widehat j$ from
$\Sigma^{-1} C$ into $L[28,31]$. Its lower class is the
connecting class of $j|_{27}$. Use the chosen extension of $j$
through 29 to represent the lower input by zero in grades 28
and 29. Its symbol at 30 is then the prescribed obstruction
of $j$. With this prescription the top input at 28 is
$e_j U_{28}[16]$ as above. Write $u_i$ for the top bits
at $U_{29}$. The direct test $T_{31}[4]$ reads
$e_j+u_8$, so $u_8=e_j$.

For $z\circ\Sigma^{-1}f$ use the three-cell cone in degrees
$194,196,200$. The only upper test through 30 besides the pair
at $Y_{30}[2,8]$ reads $u_1+u_8+w$ at $Y_{30}[4]$, where
$w$ is the auxiliary $X_{28}[1]$ bit. The pair reads only the
auxiliary $X_{28}[16]$ bit. Thus the product is null through
30. With such a null the value at $Y_{31}[2]$ is
$$
           u_1+c_j+p w=e_j+c_j.
$$
The $c_j$ term is precisely the $Sq(0,2)$ on $B_{30}[4]$.
This term must be retained when $j$ is only given through 29.
The test uses every possible input in the indicated degrees.
The reached tests and contributing inputs form separate
antichains with direct or empty intervals across.

By naturality this is the connecting class of $\widehat j f$.
Its null through 30 gives an extension of that composite through
30 with the indicated obstruction bit at 31. One can take its
lower cutoff to be $s+1$ since the initial layer was zero.
This is exactness in the ordinary relative tower. In particular
the forced free symbols calculated above apply to this incoming
class. The two displayed formulas for $e_a,e_b$ follow.

## Subtraction

Use the [earlier reduction](a32nu.md) first, including the change
to the old mask 5 if bit 1 remains at 20. The difference between
old masks 1 and 5 is a sum of the specified connecting changes.
For the resulting class through 28 subtract $a$ times its bit 1
at 20, move to grade 21, then subtract $b$ times its bit 1 at 21.
The projection at $T_{21}[1]$ has no $T_{20}$ predecessor.
The projection at $T_{23}[1]$ has no predecessor in stem 195
from 18 onward or stem 196 from 17 onward. Both subtracted
columns have zero in this projection. These operations therefore
preserve the bit at 23 and change the absolute eta product by
the corresponding linear combination of the two computed tests.

After the subtraction, bit 8 at 21 is excluded by $B_{23}[2]$.
Clear 16 by the second image as in
[the earlier test](a32early.md). The tests at $B_{24}[8]$ and
$B_{25}[32]$ now exclude $T_{22}[4]$ and $T_{23}[16]$.
Adding the direct tests $B_{27}[16]$ and $B_{28}[8]$ gives
$$
                t_{21,2}+t_{21,4}=t_{23,1}.
$$
Consequently if the bit at 23 vanishes one can remove the
remaining mask 6 at 21 by the same connecting change from
grade 17, preserving the bit at 23. A residual class already
represented from 22 necessarily has that bit zero. Conversely
a nonzero residual bit requires retaining a bit at 21.
None of these subtractions asserts that chosen Moore extensions
can also be subtracted.

## Replay

    python3 -B math/75-h/nuarrival.py

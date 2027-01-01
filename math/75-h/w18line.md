# The right product with nu and a determinant in degree 202

**Open.** One sufficient test asks whether the literal unit $W_{18}[2]$ lifts
to the inclusive ordinary interval $B[18,31]$. It always lifts through
30. Write $\rho_2=1$ for failure at 31. Under the assumptions of
[the comparison at 37](edge37.md) and [the height-two formula](h2.md),
$$
 \rho_2=1\quad\Longrightarrow\quad i_{34}=1\quad\Longrightarrow\quad
 h\le 2 .
$$
The current [count](w18line.py) then leaves **14 of 20** pairs,
excluding $(26,3),(27,3),(28,3),(30,2),(32,1),(33,0)$.
If $\rho_2=0$ this test alone gives no exclusion. This is a relative
lifting problem on one prescribed symbol, with no assumption that it
survives incoming differentials in the absolute tower.

The [full product test](#testing-all-directions-with-a-single-right-product)
gives the same payoff if either of two other units fails. Its
value is also open.

## A lift through 30

Use the single [ordinary placement](h30sigma.md) of the earlier
[persistence test](l20.md). The layers $W,Z,X$ have degrees 202, 201,
200. Write $M(i,j)$ for the unshifted scalar entry, taking zero
on an empty interval and the pair entry at height two. Set
$$
 a=W_{18}[2],\qquad b=W_{21}[1],\qquad k=M(a,Z_{25}[32]).
$$
The two inputs are incomparable. In their upward closure all scalar
outputs through 26 are direct and incomparable. The only possibly
nonzero rows are $Z_{25}[32],Z_{26}[2]$, both with entries $(k,1)$.
The prescription $a+kb$ therefore gives a lift through 26. There are
no other degree-202 cells of grades 19 through 22 in this closure.

Its connecting class from 27 extends over the tail. The
[successive removals at 27, 28 and 29](h30r26.md#removing-the-symbols)
apply. At 29 the possible extra unit 8 is excluded for a long lift by
[the two rows at 32 and 33](w23edge.md#consequence-for-right-products).
At 30 remove 4 by the [seventh differential](w23edge.md) and 16
by $W_{26}[1]$. Each removal subtracts a degree-202 class through
the preceding layer, starting at or after 23. This produces a lift
$f$ through 30 retaining the prescribed data through 22.

## A choice-independent bit

Normalize its obstruction at 31 to $r Z_{31}[2]$. Indeed the
second tests exclude bits 4 and 8, and $W_{28}[1],W_{29}[1]$
remove bits 1 and 16 without changing bit 2
[as in the seventh differential](w23edge.md#producing-the-seventh-cycle).
Use the adjusted lift through 30 to take the connecting class $z$
on $B[31,37]$. Its image in
$$
 L=\operatorname{im}\big(\pi_{201}B[31,37]\longrightarrow
                              \pi_{201}B[23,32]\big)
$$
vanishes on adjoining down to 18, by exactness. The
[calculation at 18](l18.md) puts it in $\langle\lambda\rangle$.
On $L$ the normalized initial bit and the test $d$ of
[the two-generator calculation](edge37.md) are coordinates.
Indeed their common kernel maps to zero in $L$ and the two
generators there have independent coordinate vectors.
Thus the image of $z$ is $r\lambda$.

Two normalized lifts of the same literal initial symbol through 30
differ by a class from $B[19,30]$ by exactness. The difference of
their connecting images vanishes on adjoining down to 19. By
[injectivity at 19](l19.md) it vanishes already in $L$.
Consequently $r$ is independent even of changes at 19 through 22.
For $r=0$ the normalized obstruction is zero, and for $r=1$
no other lift can clear it. Hence $r=\rho_2$. In fact $r=0$ allows a
lift through 32, since then the connecting class through 32 is zero
after adjoining down to 23, so also down to 19. Equivalently use
the connecting sequence of the initial layer and $B[19,32]$.

For $r=1$ use the **long** lift of the connecting class. Its $R$
image through 34 after adjoining 23 is $u$ by
[the relative isomorphism](edge37.md#the-relative-isomorphism).
On the other hand the connecting class itself vanishes upon
adjoining 18, through 37. Therefore the absolute restriction of
$u$ through 34 is zero by naturality. In applying $R$ one can keep
the image $Q(30;31,36;37)$ and then adjoin earlier layers, exactly
as for that isomorphism. The raw symbol of $u$ is $X_{34}[6]$,
independent of the two known incoming masks $1,12$ at that stage
by [the incoming calculation](../65-incoming34/). Exactness at
the last layer forces $i_{34}=1$. This argument detects an ordinary
incoming image before taking the quotient by doubles.

## Testing all directions with a single right product

One can test all the initial symbols without choosing a basis for their span. Set
$$
 D_t=\operatorname{im}\big(\pi_{202}B[18,t]\to W_{18}\big).
$$
Let $y\in\pi_{198}B[30,31]$ have initial symbol $U(198,30)[1]$.
Denote its product with $\nu$, after adjoining down to 18, by
$N\in\pi_{201}B[18,31]$. Then
$$
 \begin{aligned}
    D_{30}&=\langle 2,4,8,16,32\rangle,\\
    D_{31}&=D_{32}=\ker(\ell:D_{30}\to\mathbb F_2),\\
    \ell(8)&=\ell(16)=0,\qquad \ell(2)=\rho_2,\\
    N=0&\iff\dim D_{31}=4\iff
       (\rho_2,\ell(4),\ell(32))\ne(0,0,0).
 \end{aligned}
$$
In particular **any one** of the three failures forces $i_{34}=1$.
The product survives on $B[19,31]$. The question is precisely
whether it survives one more layer at the lower end.

### The five-dimensional space

Bit 1 at $W_{18}$ is excluded by the direct test $Z_{23}[2]$ with
all later changes. Unit 2 lifts through 30 as proved above. Unit 32
does so by the [construction at 20](v20.md#constructing-the-second-comparison).
The [third chart](../45-no15/ordinary.txt) has
$$
  d_3 V_{15}[2]=(p_{1011}+p_{1012})W_{18}[24],\qquad
  d_3 V_{15}[8]=p_{1251}W_{18}[16].
$$
These are literal columns with zero second obstruction and zero
second ambiguity. Here $V$ is degree 203. The
[first coefficient](../31-prime2-degree73/) and the
[second coefficient](../38-prime2-counts.md#an-eleventh-reserved-outgoing-rank)
are both one. The two connecting classes lift over the tail.
Hence units 8 and 16 lift together or separately.

For unit 4 it suffices to lift mask 20. In fact the following
calculation works for both 20 and 24. Add $W_{18}[a]$ and
$W_{18}[16]$, with $a=4$ or $8$. Through 26 the only possibly
nonzero summed scalar entries are one at each of $Z_{24}[4,8]$
and equal values at $Z_{25}[32]$ and $Z_{26}[2]$.
Add $W_{21}[2]$ and the common latter value times $W_{21}[1]$.
These two corrections have exactly the indicated pairs of outputs.
The inputs are incomparable. The only intermediate cells on the
paths to the reached outputs are $Z_{22}[2,8]$ leading to $Z_{26}[2]$.
Each of these receives two unit contributions and each has outgoing
$Sq^1$ coefficient one. Their [carries](h2.md) cancel. Thus the
prescription lifts through 26 in the common upward closure. The
same removals through 30 as for unit 2 now apply.

### The one remaining test at 31

For any symbol in $D_{30}$ take the normalized bit at 31 from the
[choice-independence proof](#a-choice-independent-bit). That proof
uses only the existence of the lift through 30. It therefore gives
an additive functional $\ell$ on $D_{30}$, since the connecting map
is additive and the two normalizing changes miss bit 2. Its kernel
is exactly $D_{31}=D_{32}$. The two third columns explain the two
known zeros of $\ell$. As in the same proof a nonzero value gives
a connecting class mapping to $\lambda$ in $L$, so $i_{34}=1$.

By [injectivity at 19](l19.md), the image from all earlier sources
in $\pi_{202}B[19,30]$ at $Z_{31}$ is exactly $\langle1,16\rangle$.
Indeed every connecting class normalizes as before, and its class
in $L$ is zero by injectivity. Both normalizing changes exist.
Thus $\ell$ also computes the ordinary $d_{13}$ to bit 2 modulo
earlier images. Every boundary at the source has a connecting
representative extending over the tail, so $\ell$ vanishes on
all such symbols. This does not require that any particular
initial unit survive to page thirteen.

The lift $y$ exists by minimality. Right composition is independent
of the choice on the last layer since positive-stem maps act trivially
on a single Eilenberg–Mac Lane layer. The primary $Sq^4$ column
is precisely $Z_{31}[2]$, and the columns for all other initial
units vanish. On adjoining down to 19, the two earlier images miss
bit 2. On adjoining down to 18, exactness says this bit dies
exactly if $\ell$ is nonzero. Equivalently the kernel of
$L\to\pi_{201} B[18,32]$ has dimension $5-\dim D_{31}$.
For the latter statement, [the calculation at 18](l18.md)
puts the kernel in $\langle\lambda\rangle$. The converse uses
the connecting class from a null of $\lambda$ after adjoining
18, whose normalized initial bit is one.

## Finite formula

Use the six rows of [the persistence calculation](l20.md#a-relation-on-six-tests)
in this order
$$
 C=(Z_{27}[2], Z_{28}[2], Z_{28}[4], Z_{30}[4], Z_{30}[16], Z_{31}[2]).
$$
Write $A_j=M(a,C_j)$, $B_j=M(b,C_j)$,
$v=M(W_{24}[2],C_4)$, $w=M(W_{26}[2],C_5)$. For any six entries set
$$
 P(t)=t_6+t_5+t_4+t_3+v t_1+w t_2 .
$$
Then over $\mathbb F_2$
$$
                   \boxed{\rho_2=P(A)+kP(B).}
$$

Indeed keep the prescribed lift through 22 above. Of **all** changes
at 23 and later only the units at $W_{23}[1,2,4]$, $W_{24}[1,2,4]$,
$W_{25}[1]$ and $W_{26}[1,2]$ reach these tests. Commas inside a
mask list denote separate units. The six outputs are incomparable.
Every interval across has height at most two. Its possible middle
cells are precisely
$$
 W_{23}[4], W_{24}[2], W_{24}[4], Z_{23}[8], Z_{25}[32], Z_{28}[8].
$$
The first three supply changes of lift. The scalar rows on
$Z_{23}[8],Z_{28}[8]$ are zero. The row at $Z_{25}[32]$ can have
a carry, but all its $Sq^1$ columns into $C$ are zero. The
[spherical formula](h2.md) therefore gives the column $A+kB$
modulo the later changes. Every such change is annihilated by
$P$, including the two exceptional inputs at 23 by the geometric
arguments in [the six-row proof](l20.md#a-relation-on-six-tests).
The first five readings on $f$ vanish, giving the formula.

Equivalently $\rho_2$ is the determinant of the following matrix.
Prepend $Z_{25}[32]$ to $C$ and take columns $a,b,W_{24}[2],W_{26}[2],
W_{25}[1],W_{23}[2],W_{26}[1]$. Write $d=M(W_{23}[2],C_1)$, local
to this matrix. Use $M(W_{23}[2],C_4)=1+dv$ from the seventh differential.
$$
\begin{pmatrix}
k&1&0&0&0&0&0\\
A_1&B_1&1&0&0&d&0\\
A_2&B_2&0&1&0&1&0\\
A_3&B_3&0&0&1&0&0\\
A_4&B_4&v&0&1&1+dv&0\\
A_5&B_5&0&w&0&w&1\\
A_6&B_6&0&0&0&1&1
\end{pmatrix}.
$$
The last six columns pivot on the first six rows. The first row
records the prescription of $k$ separately from the height-two
projection. The determinant drops $d$ automatically, leaving 15
scalar readings. These are readings in **one** signed diagram.
They need not be individually invariant or freely assignable.

## Replay and limitation

Run `python3 -B math/75-h/w18line.py` at the repository root.
The [signed checker](w18line.hpp) includes the earlier six-row
check, the paired scalar entries, the complete intermediate-cell
list, the normalization at 31 and the right product on two layers. The Python part verifies the
determinant identity on all $2^{16}$ formal inputs, and the
conditional count on the current 105 rows. Use `--count-only`
for just the latter. None of these checks assigns the actual
value of the determinant. Its longest entry spans thirteen layers.

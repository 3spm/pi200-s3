# The two-layer comparison on the first Moore input

Use the hypotheses and the signed placement of the
[common Moore test](compat.md) and its
[degree-192 comparison](m38.md). Keep their notation $J,L,C$ in
degrees 184, 185 and 186, and put $V_s=U(183,s)$. Write
$D[i,j]$ for the ordinary interval with inclusive endpoints.
Extend the notation $D(x,y)$ on direct intervals to the $Sq^2$
entry when $x$ is in degree 184 and $y$ in degree 185.

Let $b$ be the specified lift of $L_{12}[2]$ through 21 with no
corrections at 13 or 14 from the common test. Take $c=Rb$ as in
the relative comparison below. We prove
$$
  \boxed{\theta=1\ \Longrightarrow\ p=D(J_{12}[1],L_{16}[2])=1.}
$$
Moreover $c$ starts on $J_{12}[1]$ and its coordinate on
$J_{13}[2]$ in this same placement is zero.

## The relative identity

Apply $R$ to the class of $b$ in
$Q(11;12,16;17)$ of [§66](../66-hidden19/#retaining-three-layers).
Choose a representative $c$ of its image on $D[12,17]$. Its initial
symbol is $J_{12}[1]$ by the primary comparison. An incoming
first boundary cannot change this symbol. We have
$$
                         2b=c\eta\quad\text{on }D[12,17].
$$
Indeed [§74-rank, equation (2)](../74-rank/correction.md) gives
the identity at the accelerated cutoffs and on fibres of projections
between them, using the comparison of
[§74-theory](../74-theory/power.md#a-correction-in-the-left-product).
Both operations shift the four endpoints by one, giving
$Q(12;13,17;18)$. For right composition this is the relative
shift of §66. For doubling the same argument applies since the
layers have exponent two. A difference coming from 11 is
connecting from that one layer and its double and $\eta$-product
both vanish. Changing a lift at 17 also contributes zero to either
operation at 17. The target image group embeds in the group on
$D[12,17]$, and the comparison is an isomorphism on both image
groups. This uses the endpoint convention of
[the two right products](../../A_28.md#a28r13).

Thus the pair $(-b,c)$ extends over the cone of
$(2,\eta):S^{185}\to S^{185}\vee S^{184}$. In the obstruction on
its top cell the entries from $L,J,C$ use respectively $Sq^1,Sq^2$
and the scalar. Signs disappear on the elementary layers.

## The two copies of the ordinary matrix

Use the [marked fibre for $R$](a28mixed14.md), with the loop
shifts understood. Write $U'$ for the source and $V'$ for the
target, so $K_j$ is the fibre of $U'_j\to V'_{j-2}$. A starred
cell of ordinary grade $s$ has physical grade $s+2$. By
[the triangular construction](mixed_scalar.md) the primary
matrix is diagonal, with mixed gap-two scalar the primary $R_0$.

We explain why the same ordinary gap-two matrix may be used on
both diagonal blocks. The map from the three-sphere comparison
to the classifying-space comparison identifies page two by
[the finite power calculation](../74-theory/power.md#a-correction-in-the-left-product).
Make the [finite stable replacement](../23-prime2-compression/compression.md#stable-layers)
on a strip enlarged at both ends, keeping that comparison.
A scalar cancellation of a consecutive pair has a comparison in
both directions. In fact the connecting map from the intermediate
stage to the suspension of the next layer, projected to the paired
factor, retracts the starting summand by the scalar isomorphism.
The map from the following stage has its defining null after this
retraction. Splitting off the summand therefore gives an inclusion
as well as a projection of the reduced intermediate stage,
compatible with the two adjacent maps. Both induce the minimal
identification on page two.

Consequently the comparison induces a map of minimal diagrams
which is an equivalence on each layer in the interior range,
since a minimal layer has the page-two groups as its homotopy groups.
Use the induced equivalence to identify the two pure diagrams
there, with the same graded coordinates. Equivalently, pull the
marked extension back on the quotient and transport the subobject
along this equivalence, in the finite strip used for the tests.
This identifies the signed choices on the pure blocks, with the
[common translation of tracks](../../A_28.md#a28translation).
Mixed gauge changes do not alter them because the primary matrix
is diagonal. The same holds for the normalization at gap three,
which changes no earlier entry.

## The two hidden bits

The initial $R$ column is nonzero, so we retain both output
layers. Use the connecting class of the **single layer** first
cycle $(L_{12}[2],0)$ in $K[13,15]$. It belongs to
$Q(13;14,15;16;K)$ since the first differential is zero and the
connecting class extends along the tail. It is natural under
page-two comparisons. Indeed a change of the original cycle by
a first boundary is the restriction of a connecting lift along
the whole tail, so has zero connecting image on $[13,15]$.

In the accelerated diagram this class is, up to sign, the image of
$c$ under inclusion of the starred subobject. To see this, use a
lift in the quotient through 15 supplied by $b$. Its obstruction
in the fibre is precisely the obstruction to nulling its image in
$V'$ through ordinary layer 13 with the initial null through 10.
The image starts at ordinary layer 12 since $b$ does, and this gives
the asserted representative on adjoining ordinary layer 11.
In terms of cutoffs use $Q(11;12,13;14)$ for the right-hand image,
which maps by the starred inclusion to $Q(13;14,15;16;K)$.
The connecting class and this inclusion thus agree after transfer.
This argument transfers no chosen lift of the nonzero second
obstruction in $K$.

Read the last two tested bits on $J_{13}^*[2,16]$.
There is no incidence to either test from $J_{12}^*$, so there
is no carry or ambiguity in the last $Sq^1$. Neither output has
incidence from either block in degree 185 at physical layer 13,
the possible changes on lifting off that layer. This includes
both $R_0 L_{13}$ and the second image from $L_{11}=0$.
There is also no incidence from degree 185 in physical layer 14.
Hence the connecting test on the two-layer interval reads the
direct entries on the initial unit, as in the
[common projection rule](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
In particular these readings agree with the coordinates of the
chosen $c$ in the pure diagram.

Here are the auxiliary entries of the ordinary gap-two matrix,
with zero-based index in the Milnor list in each operation degree.

| | Input | Output | Degree | Index |
|---|---|---|---:|---:|
| $u$ | $C_{12}[1]$ | $U(188,14)[4]$ | 3 | 0 |
| $v$ | $U(189,13)[8]$ | $U(201,15)[8]$ | 13 | 0 |
| $q$ | $U(197,17)[2]$ | $U(209,19)[2]$ | 13 | 6 |

The [marked calculation](thetak.py) gives
$$
                    q=0,\qquad c_{13,2}=0,\qquad c_{13,16}=u .
$$
It keeps the mixed secondary solution and inserts the two
copies of the ordinary matrix with equal entries given equal
names. It uses the signed equations through span four on stems
182 to 204 and physical layers 11 to 20, with widths $15,14,12$.
The row for $q$ is taken from the larger ordinary calculation,
so its expression is available even though the target of that
particular entry is outside the marked window.

## The cone projection

Put $g=t_2+1+\lambda=t_2$, where $\lambda=1$ by
[the degree-192 comparison](m38.md). In the sphere calculation for
$c$, the tests on units 1 and 8 of $V_{16}$ read just the
coordinates on $J_{13}[1]$ and $J_{13}[4]$, respectively.
Both vanish. There is no primary incidence from $J_{12}$ to $J_{13}$,
so these two zero inputs may be suppressed before projecting the
cone. After excluding them, the
[joint check](thetak.hpp) tests bits 2 and 4 of $L_{16}$ and
bit 1 of $L_{17}$ together on the cone. Write $a(x)$ for
the first of these three entries and $h=a(J_{12}[1])$.
The third entry on $J_{12}[1]$ is
$$
                         t_3+pu+q(1+v+g).
$$

Assume $\theta=1$. Then $t_0=1$, $g=t_2=0$ and all the other
auxiliary residuals vanish by [compatibility](compat.md).
In the row with two inputs evaluate $a(x)$ separately on each
unit. For $C_{12}[1]$ the preliminary
adjustment on $C_{13}[4]$ contributes $t_2=0$ at 17.

| Input $x$ | $[2]L_{16}$ | $[4]L_{16}$ | $[1]L_{17}$ |
|---|---:|---:|---:|
| $J_{12}[1]$ | $h$ | 0 | $pu$ |
| $J_{13}[2]$ | 0 | 1 | 0 |
| $J_{13}[16]$ | 0 | 0 | $p$ |
| $L_{12}[2]$ | $a(x)$ | 0 | $1+pa(x)$ |
| $C_{12}[1],C_{12}[2]$ | $a(x)$ | 0 | $pa(x)$ |
| $C_{12}[8]$ | 0 | 1 | $p$ |
| $C_{13}[1]$ | 1 | 1 | 0 |

All other eligible columns vanish. This includes every later
correction to $c$, every change to $b$ from 15 on and every
top input from 12. On each projection the contributing inputs
and the reached outputs separately form antichains with direct or
empty intervals across. The cone restriction therefore uses the
same coordinates as the pure calculation.

Add the last column to $p$ times the sum of the first two.
The two terms $pu$ from $J_{12}[1]$ and $J_{13}[16]$ cancel.
The coefficient on $J_{13}[2]$ is zero. The obstruction is
therefore $1+ph$. It vanishes by the extension, proving $p=h=1$.

## Intrinsic readings of the first pivot

For any lift $x$ on $D[15,18]$ of $X_{15}[2]$ satisfying
$x\eta=0$ on $D[15,17]$ one has $[8]\partial_{19}x=p$.
Indeed with zero corrections the ordinary obstructions through
18 and the cone obstructions through 17 vanish, and the bit at
19 reads $p$. All changes miss that bit and bit 4 at $Z_{17}$
on the cone, except for $X_{16}[1]$, which contributes one to
both. This includes the auxiliary cone inputs from degree 202.

Alternatively $U(193,14)[3]$ lifts through 17. The two units have
equal earlier obstructions and contribute respectively $1+p$ and
$g$ to bit 1 of $U(192,18)$. Later corrections miss that bit.
Thus the fourth coefficient is $1+p+d$. The same direct
projection check applies.

From the repository root run the following command with assertions enabled.

    python3 -B math/75-h/thetak.py

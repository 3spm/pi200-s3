# Controlling the full ambiguity at grade 14

Use the hypotheses, notation and masks of the [three tests on the cone
of ν](../44-doubling/nu20.md) and the [Moore lift of the first top
symbol](../44-doubling/sigma20.md). Put $D_s=U(204,s)$ and
$V_s=U(203,s)$. We prove that **every vector of
$\langle 8,16,32\rangle$ in $D_{14}$ lifts through 20**. This lets us
work in the interval starting one grade earlier and removes $I_{13}$
from the cost of all three tests. In particular
$$
\begin{aligned}
 c_{18}+i_{18}&\le 2+I_{12},\\
 c_{19}+i_{19}&\le 3+I_{12},\\
 c_{18}+i_{18}+c_{19}+i_{19}&\le 5+I_{12}.
\end{aligned}
$$

## Two more partial lifts in stem 189

For each $x=U(189,13)[1]$ and $y=U(189,13)[4]$, construct a class
through grade 18 with that symbol. Write
$$
 u=U(189,14)[2],\qquad v=U(189,16)[32].
$$
The [signed check](compare.hpp) verifies that these four inputs form
an antichain. In their upward closure the only possible stem-188
cells through grade 18 have the following direct scalar entries.

| Output in stem 188 | $x$ | $y$ | $u$ | $v$ |
|---|---:|---:|---:|---:|
| Grade 17, bit 16 | $q$ | $p$ | $p$ | 0 |
| Grade 17, bit 128 | $q$ | $p$ | $p$ | 0 |
| Grade 18, bit 16 | $q$ | $p$ | $p$ | 0 |
| Grade 18, bit 8 | $r$ | $s$ | $t$ | 1 |

Here $p=p_{1011}+p_{1012}=1$ by the
[degree-73 comparison](../31-prime2-degree73/). No choices for
$q,r,s,t$ are needed. Use the inputs
$$
                 x+qu+(r+qt)v,\qquad y+u+(s+t)v.
$$
Both give zero on all four rows. The checker verifies that the
stem-188 cells through grade 19 in the upward closure are incomparable,
each interval from the inputs to these cells is direct or empty, and
the cell in grade 19 with mask 16 is absent. As in the
[construction for mask 32](../44-doubling/sigma20.md#a-partial-lift-in-stem-189),
the rows therefore give a simultaneous lift through 18 for each sum.
Its next obstruction has bit 16 zero.

## The Moore condition through 16

In the upward closure through 16 the input antichain is an initial
ideal. Each chosen class has double zero on that ideal. The only
other stem-189 cells there are among
$$
                     a=U(189,15)[64],\qquad b=U(189,16)[8].
$$
The preimage of this double after removing the input ideal thus starts
at 15 with possible symbol $a$, and has only $b$ available in grade 16.
Both directions die on passage to $[13,16]$. To see this including
the possible correction at 16, the two columns are
$$
                 d_2 U(190,13)[1]=a,\qquad d_2 U(190,14)[2]=b.
$$
For the first use the connecting representative from the grade-13
cell in its own upward closure. It starts at 15 there since no
stem-189 cell occurs at 14. Its leading term is $a$, and the only
possible stem-189 cell above it through 16 is $b$. Its image in
$[13,16]$ is zero by exactness. Work in grades 15 and 16 of the union of the two upward
closures, omitting $v$. It is permissible to omit $v$ here because
it is an initial cell and does not lie above the grade-13 source
of this boundary. Both representatives map into this diagram.
Subtract the connecting representative if necessary. The difference starts at 16 on $b$, killed by the
second column. This proves the required vanishing of the double in
$[13,16]$ for both lifts.

## The remaining obstruction

Let $w$ be either obstruction in $U(188,19)$. It is the leading
symbol of a connecting class which extends along the tail, so in
particular it must be a raw third cycle. The second columns in the
order of increasing input bits are
$$
                        8,0,0,16,8,0,0 .
$$
Bit 16 of $w$ is absent by the construction, so the coefficients on
1 and 8 vanish. On the four remaining units $2,4,32,64$, the third
test on bit 4 reads $0,0,1,0$ respectively. The entire second image
from $U(188,20)$ is zero. This proves
$$
                         w\in\langle 2,4,64\rangle.
$$
On that space $h_0=0$ and $H_{16}$ takes values in
$\langle8\rangle\subset V_{20}$. This last line vanishes in
$[17,20]$ by the direct column $d_3 D_{17}[2]=V_{20}[8]$.

We can now repeat the [comparison of connecting
classes](../44-doubling/sigma20.md#comparing-the-connecting-classes).
In the notation there, the composite of $b'$ with the Moore lift is
zero after mapping to $[17,20]$, by the preceding paragraph. The pinch
term is killed in the same interval by the two σ products. Thus the
Moore composites lift through 20. The $H_{16}$ columns on $x,y$ are
respectively 24 and 8, which generate $\langle 8,16\rangle$.
Together with the earlier lift of 32 this proves the claim.

## Removing the cost of grade 13

For a normalized half of a double with a relative representative
starting at 18 or 19, compare the representative and the bottom of
the extension over the cone of ν in $[13,19]$. As in the
[third test](../44-doubling/nu20.md#keeping-the-ambiguity-at-14), if
the two agree, a top class through the grade preceding the
representative has its grade-14 symbol in $\langle8,16,32\rangle$.
Indeed the extension contributes a multiple of 32 and changing the
null contributes a primary ν product on $Z_{13}$. Subtract a lift
through 20 of that symbol. This preserves the connecting obstruction
and makes the top class start at 15.

Consequently agreement is impossible for the symbol 16 at 18 or
any nonzero symbol in $\langle1,16\rangle$ at 19. The first has
hidden ν product with bit 1 set. The latter give the nonzero
combinations of 4 and 24. All are detected by the
[three tests](../44-doubling/nu20.md#charging-all-three-tests)
on $V_{20}$ in the interval starting at 15.

Take the same two intersections of spaces of raw symbols as in that
count. For each basis element choose a representative, half and
extension, and take their difference in the kernel of
$\pi_{200}[13,19]$ mapping to the absolute tower through 19. Its
order is at most $2^{I_{12}}$ by the connecting image from $Z_{12}$.
Distinct subsets give distinct sums of differences. An equality
would give agreement for a signed sum retaining a tested symbol at
its first nonzero grade. The sum of the intersection dimensions is
therefore at most $I_{12}$. Their individual lower bounds are
$c_{18}+i_{18}-2$ and $c_{19}+i_{19}-3$, proving all three inequalities.

The signed calculation is part of the [common replay](../45-no15/replay.py).
It also uses the hidden σ check in the earlier Moore comparison.

    python3 -B math/45-no15/replay.py
    python3 -B math/44-doubling/verify.py ARCHIVE
    python3 -B data/bounds_current.py

## Numerical checkpoints

The [first lift](../../data/duals_sigma20.json) reduces 277 pairs to
275. Imposing the three bounds above gives [260 pairs](../../data/duals_nu14.json).
The new inequalities include $a\ge b$ and $b\le 11$, with
$11\le a\le14$ at $b=11$.
The [earlier comparison](../44-doubling/sigma12.md) then removes
$I_{12}$ and forces $a\ge b+1$. This excludes the nine pairs
$(j,j)$ for $3\le j\le11$.

# Two span-four entries for the stable ninth source

Use the [signed comparison hypotheses](../41-incoming37/stable.md)
and the window of [the extended stable calculation](estables.py).
Write $R,B,T,X$ for stable layers in stems $193,194,195,196$,
and $L[i,j]$ for the stable interval with both endpoints retained.
For instance $B_{24}[1]=S(194,24)[1]$. Use the same three basis
changes in stem 195 as [the stable lift from 24](moore.md).
All coefficients are binary. Put $z=T_{34}[3]$.

In this one signed calculation use two direct entries into
$B_{30}[4]$.

* Let $q_U$ be the $Sq^1$ coefficient from $B_{24}[1]$.
* Let $q_C$ be the scalar from $T_{25}[2]$.

There is a lift of $X_{25}[2]$ through 33 with obstruction
$$
                        \boxed{(q_U+q_C)z.}                    \tag{1}
$$
The [page-nine test](v.md) implies that this obstruction cannot be
altered by later corrections. Unequal entries give a nonzero ninth
differential. Equal entries give a lift through 34, whether or not
the source itself is an earlier incoming image.

The two entries in (1) have spans six and five. Further down we
give a second formula using just two entries of span four. Write
$P,Q,N$ for the layers in stems $202,201,200$. Let $\lambda$ be the
direct $Sq^1$ coefficient from $N_{25}[4]$ to $N_{29}[2]$.
Let $\mu$ be the coefficient at index zero in the degree-seven Milnor list
for the unshifted pair operation from $B_{24}[1]$ to $N_{28}[1]$.
This second interval has height two. In the same diagram we have
$$
                     \boxed{q_U+q_C=1+\lambda+\mu.}               \tag{2}
$$
Here the letters $\mu,\lambda$ serve only to name these two local
entries. Neither is assumed to describe an invariant of a separate
tower.

## A Moore map and its bottom

Let $M=S^{194}\cup_2 e^{195}$ and take a coextension
$f:S^{196}\to M$ of $\eta$. We will construct a Moore map
$m:M\to L[24,29]$ whose bottom has a specified lift $F$ through 32.
Write
$$
 U=B_{24}[1],\quad V=B_{26}[2],\quad W=B_{27}[1],\quad C=T_{25}[2].
$$
Use $U,V,W$ on the bottom and $C$ on the top. The table lists all
nonzero outputs through 29 on $R$, through 28 on $B$, through 25 on
$X$, then one output at 30. The entries $a,q_W$ are common across
their occurrences.

| Output | $U$ | $V$ | $W$ | $C$ |
|---|---:|---:|---:|---:|
| $R_{29}[1]$ | 1 | 0 | 1 | 0 |
| $R_{29}[32]$ | $a$ | 1 | 0 | 0 |
| $B_{27}[4]$ | 1 | 0 | 0 | 1 |
| $B_{28}[2]$ | $a$ | 1 | 0 | 0 |
| $B_{28}[8]$ | $a$ | 1 | 0 | 0 |
| $X_{25}[2]$ | 1 | 0 | 0 | 0 |
| $B_{30}[4]$ | $q_U$ | 0 | $q_W$ | $q_C$ |

The [checker](ninth_four.hpp) verifies that the inputs and reached
outputs are separate antichains, that no output precedes an input,
and that all intervals across are direct or empty. The $B$ outputs
use $Sq^1$ on the bottom and the scalar on the top. The $X$ outputs
use the second Milnor coefficient of degree three on the bottom and
$Sq^2$ on the top by the [Moore cone rule](wlift.md).

Prescribe coefficients $1,a,1,1$. The [upward closure construction](../60-incoming32/)
gives the Moore map through 28 with bottom lifting through 29.
Its product with $f$ is zero at 24 with the zero initial auxiliary
null and has symbol $X_{25}[2]$ at 25. Indeed first use the cone
of $f$ through 24 and read the auxiliary obstruction at 25, then
keep the Moore cells through 28 and the bottom through 29. The
auxiliary cell imposes no condition on the two original cells.

Extend the bottom through 32. Each successive connecting class on
$R$ lifts on the whole remaining tail. The second columns in order
of increasing unit are as follows.

| Source | Second columns |
|---|---|
| $R_{30}$ | $2,48,0,0$ |
| $R_{31}$ | $0,1,0,0,48,0$ |
| $R_{32}$ | $0,0,0,48,0$ |
| $R_{33}$ | $4,0,4,48$ |

Use the [joint projection rule](../42-two-obstructions/) on these
connecting classes. Write $S$ for the layer in stem 192 here.

* At 30 the test on $S_{33}[8]$ reads only bit 4.
* At 31 the test on $S_{34}[2]$ reads bit 1. The test on $S_{35}[8]$
  reads the sum of bits 1 and 8 plus a multiple of bit 2, already
  zero by the second columns.
* At 32 use the tests on $S_{35}[4]$ and $S_{36}[8]$ together.
  The first reads the sum of bits 1 and 4 at 33. The second reads
  the sum of bits 2 and 4 at 32 plus a common multiple of the same
  sum at 33. Thus bits 2 and 4 at 32 agree.

The intervals used are direct or empty even for all possible later
corrections. The following second images now remove all remaining
possibilities through 32 and bit 2 at 33.

| Output grade | Corrections on $B$ | Images on $R$ |
|---|---|---|
| 30 | $28[2]$ | 8 |
| 31 | $29[1],29[2]$ | $4,32$ |
| 32 | $30[2],30[16],30[128]$ | $1,6,16$ |
| 33 | $31[1]$ | 2 |

This gives $F$ with obstruction $r\cdot5$ at 33 for some bit $r$.
All bottom changes start at 28. A change there is terminal for
the original Moore map and can be made on its bottom while keeping
the earlier map.

## One compatible top null

Take the Moore map through 28 with that bottom and specify $F$ as
bottom lift through 32. Its obstruction from 29 through 32 has a
representative supported on the top cell. Indeed null the restriction
of the connecting class to the bottom using $F$ and take the induced
map from the quotient cell. Thus the initial top obstruction at
$B_{29}$ lies in the kernel of the second columns $4,32,0$. Remove
its only possible bit 4 by adding the top input $T_{27}[4]$ with
second column 4. The null on the top consequently extends through
29 giving $m$ with the chosen bottom lift $F$.

Let $b$ be bit 4 of the resulting top obstruction at $B_{30}$ using
$F$ to lift the bottom there. No bottom cell from 28 through 29
and no top cell from 26 through 29 precedes this output. Hence
neither the top correction nor the intervening nulls change the
direct test in the table. We have
$$
                       b=q_U+q_W+q_C.                        \tag{3}
$$

## Determining the bottom obstruction

Use the cone of $\eta$ on $F$, with auxiliary inputs $D=X_{23}[1]$
and $H=X_{24}[8]$. Regard $F$ as a class on $[23,32]$ by inclusion.
The table lists all nonzero outputs on $T$ through 27, then all at
28 except for the output on unit 2. The bottom column uses $Sq^2$.

| Output | $U$ | $V$ | $W$ | $D$ | $H$ |
|---|---:|---:|---:|---:|---:|
| $T_{26}[4]$ | 1 | 0 | 0 | $d$ | 1 |
| $T_{27}[1]$ | 1 | 0 | 0 | 1 | 0 |
| $T_{28}[4]$ | 0 | 0 | 0 | $\rho$ | 0 |

Again the inputs and reached outputs are antichains and all intervals
across are direct or empty. In the original upward closure the only
possible additional bottom cell through 27 is $B_{27}[4]$, which
does not precede an output through 28. Thus this test uses exactly
the chosen bottom. Prescribe auxiliary coefficients $1,1+d$ to
clear the product through 27. Remove any unit 2 at 28 by the
connecting lift from $X_{26}[8]$. Thus $\eta F$ starts on
$\rho\cdot4$ at 28.

On $[33,35]$ the connecting class of $F$ starts on $r\cdot5$ at
$R_{33}$. Its $\eta$ product is exactly the terminal class
$r\cdot3$ at $B_{35}$. In fact both initial units have zero
primary $Sq^2$ to $B_{34}$ and the direct $Sq^2$ columns to
$B_{35}$ are 2 and 1. Take zero auxiliary at 33. The bottom
already extends through 35 and every correction on $R_{34}$ has
zero $Sq^2$ to $B_{35}$. These are direct or empty intervals.

By naturality of the connecting homomorphism, $\eta F$ lifts
through 34 with that obstruction at 35. The same null through
27 gives the specified initial symbol at 28. By the
[seventh differential and its target](../60-stable29/),
the resulting obstruction must be $\rho\cdot3$, since all later
incoming differentials through page six miss the target line.
This proves $r=\rho$.

The signed equations in this window give
$$
  q_W = F_3(S(188,27)[4],S(187,30)[1]),\qquad
  q_W(1+\rho)=0.
$$
The second equality uses Boolean multiplication followed by pivot
reduction. The displayed third entry is the only possible bit of
the third differential from that unit. Its second column vanishes,
and its third differential is nonzero by the
[chart product identification](sigma3.md). Therefore
$$
                            q_W=r=\rho=1.                       \tag{4}
$$
This determines the actual obstruction of the constructed bottom
lift. No comparison of free signed coefficients across windows is
needed.

## Composing the obstruction

Let $D'$ be the connecting map of $m$ on $[30,34]$, with source
$\Sigma^{-1}M$. Its bottom has a representative supported on
$[33,34]$ using $F$, starting with $r\cdot5$ at $R_{33}$.
On that short interval either bottom unit 1 or 4 admits a Moore
extension because its primary $Sq^1$ to grade 34 vanishes.
An arbitrary terminal bottom change also extends. Choose such a
Moore extension $D_0$ with this bottom. Its composite with the
desuspended $f$ is exactly $rz$ on $[33,34]$. The two degree-three
columns are 1 and 2, and every $Sq^2$ column from $B_{33}$ is zero.

Subtract $D_0$ from $D'$, keeping the bottom identification from
$F$. The difference factors through the top as a class $y$ in
stem 194 on $[30,34]$. Its initial bit 4 is $b$, since the subtracted
extension starts at 33. The [normalization of the obstruction](moore.md#normalizing-the-obstruction-in-degree-194)
applies to $y$. Its proof needs only a lift on $[30,34]$. It gives
$\eta y=bz$ after adjoining grades 27 through 29.

Thus the connecting class of $mf$ becomes $(b+r)z$ on $[27,34]$.
The difference on $[30,34]$ is a connecting image from $[27,29]$.
Change the product by the corresponding class there and lift
through 33 with obstruction $(b+r)z$ at 34. The prescribed null
through 24 is unchanged. Keeping it gives the required class on
$[25,33]$. Equations (3) and (4) give (1).

## Four projections on a permanent cycle

Let $Z=P_{26}[4]$. This is the unique nonzero $h_3$ product
from $T_{25}$, by the four primary columns $4,0,0,0$.
The [stable chart](../41-incoming37/stable.md#relation-with-the-staircase)
records that product on labels 13313 and 14785. The latter has
level 9000. Thus $Z$ lifts through 33. This use of permanence
would work also for a boundary, since a connecting lift would
then serve.

Fix such a lift. First test on $Q_{29}[4]$ and $Q_{29}[16]$.
These read precisely the bits 2 and 4 at $P_{27}$. Both are
zero. After deleting those bits, test on $Q_{30}[4]$ and
$Q_{30}[8]$. They read bit 8 and the sum of bits 8 and 32 at
$P_{28}$. Thus delete bits 8 and 32 at 28 as well.

Now use four outputs together,
$$
        Q_{31}[8],\qquad Q_{32}[1],\qquad Q_{32}[4],
                  \qquad Q_{33}[2].
$$
For a remaining input $x$ write $\ell(x)$ for the sum of its
scalar entries on these four outputs. The inputs in the test
are $Z$ and all remaining cells of stem 202 through grade 32
that precede any of the outputs. The signed calculation gives
$$
                   \ell(x)=0\qquad(x\ne Z).
$$
For the Boolean check, multiply each row by the scalar $\alpha$
from $T_{33}[2]$ to $B_{36}[1]$ and reduce by the signed pivots.
This scalar is one by the
[third differential calculation](period.md#identifying-the-third-scalar).
The checker verifies in the present window that this is the only
possible bit of the third column and that the second column is zero.
Distribute the remaining products using the pivot equations on
each factor, with $\alpha=q_W=\rho=1$. This gives zero identically
for every indicated row.

For each of the three successive sets of tests the relevant
remaining inputs and outputs are separate antichains. No tested
output precedes an input, and each interval from an input to an
output is direct or empty. No previously deleted cell has a
remaining input predecessor. These checks include every possible
later correction in stem 202. Thus the
[successive projection rule](../27-prime2-fifth/#testing-a-lift)
applies. In detail, when a bit is forced zero, extend the null
of the discarded part over that bit. This is possible since its
other stem-202 predecessors have already been discarded. Restrict
this choice to the downward closure of the next outputs. All
further cells discarded outside the upward closure of the active
inputs have zero $\pi_{202}$, or are initial cells with prescribed
zero bit. The actual lift now gives the simultaneous equations
on the retained inputs. In particular $\ell(Z)=0$.

The remaining signed identity is
$$
      \ell(Z)+\ell(P_{28}[2])+q_U+q_C+1+\lambda+\mu=0.
$$
The checker sums these entries before distributing the products
and reducing the individual factors with the same three fixed bits.
The left side is identically zero. Both $\ell$ terms vanish by
the preceding argument, proving (2). Only the signed pair entry
is used for $\mu$. No spherical evaluation rule for an isolated
degree-seven entry is required.

## Replay

Run from the repository root with assertions enabled.

    python3 -B math/60-stable29/verify.py
    python3 -B math/75-h/period.py
    python3 -B math/75-h/moore.py
    python3 -B math/75-h/sigma3.py
    python3 -B math/75-h/ninth_four.py

The last checker uses the [extended driver](estables.py) on stems
172 through 205, grades 17 through 36 and widths
$17,16,14,12,10,8,6,4,2$. No chart equations are inserted in the
signed solve. The remaining equality $q_U=q_C$ is open.

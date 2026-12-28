# Incoming arrows to grade 32

Use the [grade model](../../data/baseline_787/transfer/jumps.py) with the
ordinary, signed, finite-source and convergence hypotheses of the
[grade-23 calculation](../54-grade23/) and [middle grades](../52-middle/).
Write $Y,X,Z,W$ for stems 199 through 202 respectively. Brackets on
symbols are binary masks added by XOR. Brackets on tests are binary
dot products.

We get
$$
 \boxed{E_7(Z_{24})=0,\qquad
 d_r\colon Z_{32-r}\longrightarrow X_{32}\ \text{is zero for }4\le r\le8.}
$$
A nonzero $d_9$ would have a representative with symbol 32 at
$Z_{23}$. In particular this narrows the source of any extra incoming
rank $i_{32}$. The test for that rank is $[5]$ at $X_{32}$.

## Direct columns and partial lifts

The [upper check](check.hpp) gives these second and third columns, in
increasing unit order. Only second-kernel units occur in the third
column lists. In these rows such units span the whole second kernel.
The last column gives an ambient space containing all raw symbols
surviving the stated tests.

| Grade in $Z$ | Second columns | Third columns | Ambiguity for third columns | Remaining symbols |
|---|---|---|---|---|
| 23 | all zero | $1,0,4,0,8,0$ | $0$ | $\langle2,8,32\rangle$ |
| 24 | all zero | $4+\alpha,4+\beta,\gamma,1$ | $\langle8,32\rangle$ | dimension at most two |
| 25 | $0,32,0,0,40,0$ | $1,1,8,0$ | $\langle2\rangle$ | $\langle 5,32\rangle$ |
| 26 | $2,0$ | $16$ | $\langle8\rangle$ | $0$ |
| 27 | $8,0,0,0$ | $0,32,16$ | $\langle64\rangle$ | $\langle2\rangle$ |
| 28 | $0,0,0,64$ | | | $\langle1,2,4\rangle$ |

Here $\alpha,\beta,\gamma$ are binary multiples of the first unit.
In particular grade 26 is already exhausted on page four. At 27
and 28 the remaining units all lift through 31, with obstruction
supported on $8,64,256$ at $X_{32}$. The check uses only direct or
empty intervals to stem 200, with all scalar entries zero up to 31.
Lift first in the upward closure of each input, as in
[§52](../52-middle/#two-products-with-the-same-leading-symbol).
Each obstruction at 32 can be canceled by the
[second and third images](../52-middle/#passing-to-the-grade-model)
$$
                        B=\langle13,8,64,256\rangle .
$$
This gives the claim for pages four through six and shows that the
incoming space at $X_{30}$ from grades 26 and up is precisely
$\langle16,32,64\rangle$.

## An eta product from grade 23

At $Z_{25}$ the unit 32 is a connecting class. In the upward closure
of $W_{21}[4]$ every interval to stem 201 through 25 is direct or
empty. All these scalar entries vanish except the one to $Z_{25}[32]$.
Thus the connecting class has a representative supported from 25
onwards with that symbol. It lifts through the rest of the tower.

For the other direction take a lift $x$ of $X_{23}[12]$ through 29.
To construct one, use the five cells
$$
 X_{23}[4],\ X_{23}[8],\ X_{24}[8],\ X_{24}[16],\ X_{25}[2].
$$
They form an antichain. In their upward closure the stem-199 cells
through 29, omitting $Y_{29}[8]$, form another antichain. Every
interval across is direct or empty and the sums of the scalar entries
are all zero. As in [§44](../44-doubling/through28.md#a-lift-through-27),
lift first over the downward closure of these outputs within the
upward closure of the five inputs, including any unused inputs.
The remaining cells up to the omitted output have no obstruction
group. The last possible obstruction $Y_{29}[8]$ can be canceled
by the second column of $X_{27}[16]$.

The product $x\eta$ starts at 25. Its symbol has bits 1 and 4 both
set. Indeed the [two product tests of §54](../54-grade23/end23.hpp)
give zero primary product to $Z_{24}$, and the two direct $Sq^2$
tests at $Z_{25}$ each read bit 4 of $X_{23}$. Choose zero auxiliary
stem-202 input at 23. No correction at 24 reaches either coordinate.
This only uses the product of the relative lift through 29.

To continue the product, let $v$ be the connecting class of $x$ in
stem 199 on grades 30 through 34. By naturality the obstruction of
$x\eta$ there is $v\eta$, up to sign. This product is zero through
31 by the primary product at 30. Choose a representative starting
at 32, still through 34, so its symbol is in the second kernel
$\langle1,4,8,64,256\rangle$. The
[correction argument of §52](../52-middle/#removing-the-boundary-and-allowing-all-corrections)
gives $[5]=0$ on this symbol. In fact no stem-199 or stem-200 cell
at 30 or 31 precedes either tested output, and the second columns
from $Z_{30}$ meet both or neither. Hence the symbol is in $B$.
The second images are already zero in the interval from 30 to 32.
Cancel the third images by adding the corresponding partial lifts
from $Z_{29}$ through 31. Equivalently their grade-29 restrictions
change the obstruction in the interval from 30 to 32 by precisely
these classes. We have obtained a lift through 32 preserving the
chosen null below 25 and the two bits at 25.

By the table its symbol there is 5 or 37. Together with 32 it gives
lifts through 32 of the entire remaining space at grade 25. Thus
grade 25 contributes no new incoming rank at either 30 or 32.

## The last direction at grade 24

The second image of $W_{22}$ at $Z_{24}$ is zero and $W_{21}[2]$
has zero second column and third column $4+\epsilon 8$. Together
with the table this gives $\dim E_4(Z_{24})\le1$.

The [lower check](low.hpp) gives a lift $w$ of $W_{19}[17]$ through
22. The two units extend through 21, with summed scalar column at
$Z_{22}$ a multiple of 10, canceled by the second column of
$W_{20}[1]$. These statements use the same upward closure and
antichain checks as above.

Use the [six tests of §54](../54-grade23/#the-two-coordinates-at-25).
They apply to every lift under consideration with earlier inputs
zero, since it already starts after the normalization at 17. In
particular, for a lift through 22 we can use just the first four
of the six outputs, reading the two coordinates of the obstruction
at $Z_{23}$ in the same projection. For $w$ we have
$h_{19,1}=h_{19,16}=1$, $h_{19,2}=0$, and all grade-18 inputs zero.
The test at $Z_{22}[2]$ reads $L=h_{20,1}+1$ so $L=0$.
The tests on $Z_{23}[2,32]$ read $h_{18,1}=0$ and
$N=h_{20,1}+1=L=0$. Since the obstruction is itself a raw cycle,
the table leaves only 0 and 8.

* If the obstruction is 8, we get a connecting representative
  starting at $Z_{23}[8]$ through the rest of the tower. Subtract
  it from the [partial lift of §44](../44-doubling/through28.md#a-fourth-incoming-direction-at-30)
  starting at the same unit, with obstruction $4+\delta 64$ at
  $X_{30}$. By exactness the difference starts at 24 with the same
  obstruction. Grades 25 and up account only for
  $\langle16,32,64\rangle$ at 30, so this is a nonzero sixth
  differential from grade 24.
* If the obstruction is zero, $w$ extends through 23. No extension
  with this leading symbol through 24 is possible. Otherwise the
  last two tests of §54 would give $(k,1+k)$ at $Z_{25}[1,4]$,
  since $L=N=0$ and $h_{19,1}=1$. Raw cycles there have equal bits
  by the table. Thus the obstruction at $Z_{24}$ survives modulo
  every earlier boundary, since any such boundary could be canceled
  by a correction starting after 19. This gives a nonzero fifth
  differential into grade 24.

Both cases exhaust $Z_{24}$ by page seven.

## Remaining possibilities at grades 21 through 23

The [lower check](low.hpp) also gives a lift of $W_{18}[1]$ through 22.
Its obstruction there is $16+\lambda 10$, canceled by $W_{19}[16]$
and, if needed, $W_{20}[1]$. The same test of §54 now gives bit 2
equal to one on its obstruction at $Z_{23}$. This is a connecting
class. Thus every source of a ninth differential can be represented
with bit 2 removed. The remaining symbols lie in $\langle8,32\rangle$.

A source with symbol 8 alone cannot have a nonzero ninth differential.
If 8 is a boundary this is immediate. Otherwise the second case of
the preceding argument applies, so $Z_{24}$ has no sixth differential.
If 8 lifted through 30, subtracting that lift from the same partial
lift of §44 would again force a nonzero sixth differential from 24.
Consequently in this case 8 does not lift through 30. The next
section constructs a lift of 32 through 31. Thus if 40 lifts through
31, so does 8, which must then be a boundary. In either case we can
use the literal symbol 32 for any nonzero ninth differential.

At $Z_{22}$ the second differential reads bit 1 and has image 57.
The second column of $W_{20}[1]$ gives 10 and the third columns of
$W_{19}[2,16]$ give 4 and 16 modulo 10. Thus a nonzero tenth
differential would admit a representative with literal symbol 2.

At $Z_{21}$ the two second columns vanish. The third column of the
first unit has bit 4 set, independent of the ambiguity 57. The second
unit is a connecting class from $W_{17}[1]$, by the empty intervals
through 20 and the single scalar entry at 21. In particular
$E_5(Z_{21})=0$.

## A scalar formula for the ninth differential

Let $D(u,v)$ denote a direct scalar entry from $u$ to $v$, counted
as zero for an empty interval, all in the [upper calculation](check.hpp).
Set
$$
\begin{aligned}
 q&=D(X_{22}[8],Y_{29}[4])+D(X_{23}[8],Y_{29}[4]),\\
 p&=D(Z_{27}[4],X_{32}[4]),\qquad r=D(Z_{27}[4],X_{31}[2]),\\
 t&=D(Z_{29}[1],X_{32}[4]).
\end{aligned}
$$
The unit $Z_{23}[32]$ lifts through 31, and
$$
                 [5]\,d_9 Z_{23}[32]=q+p+rt .
$$
This is an identity in the actual coefficients of the signed
calculation. The replay verifies the reduction and leaves the
value on the right undetermined. The test detects the whole incoming
rank on page nine since $B$ has codimension one in the second kernel
at 32 and there are no further images before this page.

Take a [lift of $X_{22}[8]$ through 27](../44-doubling/through28.md#a-lift-through-27).
Its primary $\eta$ product gives $Z_{23}[32]$. Let $v$ be the
connecting class of the lift on grades 28 through 32 in stem 199.
Its bit 16 at 28 is one by [the sixth differential of §44](../44-doubling/through28.md#the-next-obstruction).
To identify the other relevant coordinates, project simultaneously to
$$
 Y_{26}[4,32],\quad Y_{27}[1,16],\quad Y_{28}[2,4],\quad Y_{29}[4].
$$
These form an antichain, as do their stem-200 predecessors starting
at 22 with just the allowed unit in that grade. All intervals across
are direct or empty. Use the
[common projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
No grade-28 stem-199 cell precedes $Y_{29}[4]$, so this coordinate
of $v$ is defined in the projection.

The tests at $Y_{26}[4]$ and $Y_{27}[1]$ force the corrections
$X_{23}[1]$ and $X_{24}[2]$ to be zero. On the remaining inputs,
the two tests at 28 are the test $Y_{27}[16]$ and a fixed multiple
of it. Both vanish. The test at $Y_{26}[32]$ forces the sum of
the corrections at $X_{23}[4,8]$ to be one. Their columns at
$Y_{29}[4]$ agree and there is no later contribution, so this
coordinate is $q$. The same tests with zero initial symbol rule
out any incoming class on $Y_{29}[4]$ from grades 23 and up.
We can clear the bits 1 and 8 of $v$ at 28 via the lift of
$X_{25}[2]$ and the lift of $X_{24}[16]$, respectively. Thus
we may assume $v$ has symbol 16 at 28.

Subtract from $v$ a multiple $q$ of the
[lift of $Y_{29}[4]$ in §52](../52-middle/#two-products-with-the-same-leading-symbol).
The difference is supported in the upward closure of
$Y_{28}[16],Y_{29}[1,2,8]$ and all stem-199 cells at 30 and above.
Indeed the omitted stem-199 cells have zero coordinates in the
complement, so the projection there vanishes. The only stem-200
cell in this closure through 31 is $u=X_{30}[32]$. The direct
$Sq^2$ entry from $Y_{28}[16]$ to $u$ is one and the closure
misses both terminal tests at $X_{32}[1,4]$. Hence the product
of the difference with $\eta$ has symbol $u$ at 30. After
subtracting a fixed lift of $u$ in its own upward closure, the
remainder is supported at 32 and has $[5]=0$. The subtracted
multiple of $Y_{29}[4]$ contributes exactly $q$ to this last
test after the correction from $Z_{28}[8]$ described in §52.

By naturality, $v\eta$ is the obstruction of the initial product
through 27. Change the product at 27 by $Z_{27}[4]$. The two
connecting classes needed now have the following direct columns,
with all earlier columns zero.

| Input | $X_{30}$ | $X_{31}$ | Test $[5]$ at $X_{32}$ |
|---|---|---|---|
| $Z_{27}[4]$ | $32$ | $r\cdot6$ | $p$ |
| $Z_{29}[1]$ | $0$ | $6$ | $t$ |

The second connecting class maps to zero on grades 28 through 32.
Use it with coefficient $r$. To see the addition of the terminal
tests, subtract the same lifts of $u$ and of $X_{31}[2,4]$ wherever
their symbols occur. Each has a lift in its upward closure with no
further cell of stem 199 or 200 there through 32. In the upward
closures of the two connecting inputs every stem-200 output is a
direct successor, so its coordinate is read independently after
deleting the input. This is the [comparison of lifts in §52](../52-middle/#removing-the-boundary-and-allowing-all-corrections).

The total obstruction thus comes from grade 32 with test $q+p+rt$.
Exactness gives a lift through 31. Its grade-32 obstruction gives
the same test since every ambiguity coming from grades 28 and above
annihilates $[5]$. This proves the formula.

## Verification

Run the replay from the repository root.

    python3 -B math/60-incoming32/replay.py

The [driver](replay.py) uses the [extended signed equations](../42-two-obstructions/#longer-signed-equations)
and restricts the ordinary charts and primary columns from the
two indicated sources. Primary products are checked through degree
21. The width lists start with the secondary width, followed by
the retained widths at gaps 2 and up.

| Source | Stems | Grades | Columns | Arrows | Widths |
|---|---|---|---:|---:|---|
| [§45](../45-no15/) | 184–209 | 10–22 | 1,255 | 23,722 | 18,17,15,13,11,9,7 |
| [§44](../44-doubling/through28.md) | 187–209 | 19–34 | 1,732 | 20,563 | 15,14,12,10,8,6,4,2,0 |

Use the same finite stable replacements as in the two source
calculations. The proof additionally uses the [late tests of §54](../54-grade23/end23.hpp),
the [sixth differential and fourth incoming direction of §44](../44-doubling/through28.md)
and the [middle product calculations of §52](../52-middle/).

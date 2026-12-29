# A stable test for the terminal class at 35

Use the [ordinary and accelerated comparisons](../74-theory/finite.md),
the [finite sign argument](../74-outgoing/finite-hopf.md) and the signed
sphere and chart hypotheses of [§41](../41-incoming37/stable.md).
Write $P[a,b]$ for the ordinary relative interval including both
endpoints and $S(n,s)$ for the stable sphere second page in the Lin
resolution. Use the [terminal class](../74-theory/cuts.md)
$v=X_{35}[21]$ and the pinch $\pi:S^{199}\cup_2 e^{200}\to S^{200}$.

The class $\sigma H v$ has symbol $S(195,34)[3]$, and this symbol
is nonzero on **page nine**. In particular
$$
          \boxed{\pi^*v\ne0\quad\text{in }
          [S^{199}\cup_2e^{200},P[27,35]].}
$$
Consequently an absolute equality $v=2x$ through 35 would require
an incoming differential of length at least nine on $S(195,34)[3]$.
If $x$ starts at 27 or later, any relative representative of $v-2x$
must use a connecting class from grade 26 or earlier to vanish.
This leaves open both the absolute pinch and $S_{32}$.

## Stable image and the relative comparison

Use the comparison followed by the Moore pinch as in
[§52](../52-high/#a-stable-pinch-excludes-the-sixth-differential).
The two retained top labels at $M(196,34)$ read the two units at
$S(195,34)$. Each reads one on $X_{35}[21]$ by the
[comparison equations](v.py). The second columns out of $S(195,34)$
are $8,8$, so the second kernel is the line on 3. In the
[staircase](../41-incoming37/stable.md#relation-with-the-staircase)
the level-9980 label 15042 spans this line since the other label
has a nonzero second differential. Thus the outgoing tests through
page eight vanish.

Use the [image groups of §66](../66-hidden19/#retaining-three-layers).
The class $v$ belongs to $Q(27;28,35;36)$ by minimality. Applying
$\sigma H$ lands in the sphere group $Q(26;27,34;35)$.
Its terminal symbol is read modulo incoming symbols from 26 or
later. The calculation below proves that the class there is nonzero.

For precision a half in $P[27,35]$ need only lift through 35,
even though the image group for its double uses 36. Restrict it to
$Q(26;27,34;35)$. Doubling takes this group to
$Q(27;28,35;36)$, by the same argument as for the right product
in §66. Namely take a representative on $[27,35]$. Its double
lifts through 36 and off 27 because both the obstruction and the
initial layer are elementary. Two representatives differing by a
class starting at 35 have the same double through 35. A connecting
change from layer 26 also doubles to zero, since this layer too is
elementary. This construction commutes with the tower comparisons,
so its image has zero $H$ by the finite sign argument. Consequently
$v$ cannot be such a double, proving the relative pinch claim by
the cofiber sequence.

The same argument at the absolute cutoffs uses
$I_{34}\to I_{35}$ for doubling, as in
[the finite comparison](../74-theory/finite.md#what-passes-through-the-ordinary-comparisons).
If the absolute pinch vanishes, the terminal symbol of $\sigma H v$
must then be an incoming boundary in the sphere. The use of $H$
before taking the pinch matters. On the sphere itself the terminal
symbol 3 is already the double of a lift of $S(195,32)[1]$ through
34. Its second column and primary double vanish, and the two direct
$Sq^1$ entries at 34 are both one. The Moore extension on the
interval $[32,34]$ with zero auxiliary input thus reads exactly 3,
by [the same test as for the temporary doubles](../74-theory/cuts.md#two-kinds-of-temporary-doubles).

## Reducing the sources at 26 and 27

The signed [sphere tests](v.hpp) give the following second columns
in increasing unit order.

| Source | Columns |
|---|---|
| $S(196,26)$ | $0,0,0,2,0,0$ |
| $S(196,27)$ | $0,32,0,32,0$ |
| $S(196,28)$ | $2,0,16,0,0$ |
| $S(196,29)$ | $0,0,2,4,0$ |
| $S(197,24)$ | $2,0,0,0,32$ |
| $S(197,25)$ | $0,0,0,0,0,16$ |
| $S(197,26)$ | $0,8,0,0$ |

Remove incoming symbols by subtracting connecting lifts, which are
available on every further layer. At 26 the second kernel modulo
second images is spanned by $1,4,16$. Their third columns are
$1,16,0$ respectively, modulo the second image 32. Each input has
zero second column and all third entries are direct or empty.
Only 16 remains. Its direct scalar at $S(195,30)[4]$ is one and
no correction at 27 or 28 contributes. This uses the
[joint projection rule](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
on that output. Thus there is no remaining contribution from 26.

At 27 remove the second image 16 and the third image 4 from
$S(197,24)[4]$. The latter has zero second column and the asserted
direct third column. The remaining second kernel is spanned by
$1,10$. On mask 10 the two columns to $S(195,29)$ agree on 32, whose
$h_0$ image is zero. Thus the [third test](../23-prime2-compression/compression.md#spherical-evaluation)
has no carry. Its value is $8+16$ modulo the second images $2,16$.
This is nonzero and in the $h_0$ image, since the latter has columns
$0,8,16,0,0,0,32$ from $S(195,29)$.

There is a second independent third image by the chart arrow
$13849\to14219$. To verify independence without identifying the
two chart bases, the second images in the chart are 14217 and
14218. The three independent labels 14218, 14221, 14222 are
$h_0$ products. They exhaust that image by the rank just computed.
Label 14219 is independent of the sum of the two spaces. Thus the
entire remaining two-dimensional source has been exhausted.

## The last six pages

At 28 remove the second image 8 and the direct third image 2 from
$S(197,25)[1]$. Only 16 remains in the second kernel. Its fifth
differential is nonzero by [the stable fifth test](../74-theory/stable34.md).
Hence a lift through 33 can be taken to start at 29.

On every such lift, bit 4 at 29 vanishes by the second columns.
Bit 1 vanishes by testing $S(195,33)[2]$. Only this initial bit
contributes, with coefficient one, on direct or empty intervals.
Finally the scalar entries into $S(195,34)[1]$ from 29 through 32
are direct or empty and zero except possibly on the two excluded
inputs $S(196,29)[1,4]$. Projection to the predecessors of this
output as above gives zero on the actual obstruction. It cannot
represent mask 3. This proves the page-nine assertion.

## The next three possible sources

In the stable resolution coordinates there is a further reduction if
the source can be represented starting at 22 on mask 2, or starting
at 23 or later. The signed second columns in increasing unit order are

| Source | Columns |
|---|---|
| $S(197,20)$ | $2,0,0,8$ |
| $S(197,21)$ | $0,0,8,0$ |
| $S(197,22)$ | $1,2,0,0,0,16$ |
| $S(197,23)$ | $0,8,0$ |
| $S(196,23)$ | $0,12,0,0$ |
| $S(196,24)$ | $0,0,0,4,0$ |
| $S(196,25)$ | $2,0,0,0$ |

Thus $S(196,22)[2]$ is the second boundary of $S(197,20)[1]$.
After subtracting this connecting class, remove the second image 8
at 23. The second kernel now has generators 1 and 4. On these the
direct scalar test at $S(195,27)[1]$ reads 1 and 0 respectively,
and every entry from 24 or 25 is zero on a direct or empty interval.
Hence bit 1 cannot occur on a lift through 33.

If 23 is zero, remove the second images $1,2,16$ at 24. Its second
kernel leaves only mask 4. If this too vanishes, remove the second
image 8 at 25. Its second kernel leaves $2,4$. At $S(195,29)[4]$
the direct or empty entries from these inputs are 0 and 1 respectively,
and no entry from 26 or 27 contributes. This rules out bit 4 at 25.
The projection rule used above applies at both fourth tests.

It follows that such a source hitting 3 at 34 must, after subtracting
connecting classes, lead on one of
$$
           S(196,23)[4],\qquad S(196,24)[4],\qquad S(196,25)[2].
$$
These are alternative leading symbols. This argument imposes no
claim that the three corresponding differentials exist.
For a source starting at 25 on the five-sphere, see the
[additional Hopf test](hopf.md). The test there uses the
restriction on the source before stabilization.

## Replay

Run the two signed checks from the repository root.

    python3 -B math/74-theory/stable34.py
    python3 -B math/75-h/v.py

The [new driver](v.py) uses the sphere window of the first driver
extended down to grade 16, the primary Moore comparison and the bundled
staircase. It uses no chart constraints in the signed equations.

# The last class in grade 29 supports a seventh differential

Under the chart and tower hypotheses of the [two products](../52-middle/)
and [high-grade tests](../52-high/), including the signed comparison on
the [sphere](../41-incoming37/stable.md), we get
$$
  \boxed{z_{29}=1,\qquad E_8(200,29)=0.}
$$
Write $X_s,Y_s$ for the ordinary unstable layers of stems 200 and 199.
The class $X_{29}[4]$ supports a nonzero $d_7$ to $Y_{36}$, using the
last available rank there. In particular the [product at 32](../52-middle/)
on this partial lift does **not** exhibit an element of order four.
The value of $i_{32}$ is a separate question.

Write $S(n,s)$ for the stable sphere second page in stem $n$ and
filtration $s$ in the Lin resolution. Brackets specify binary masks
on inputs and dot products on tests. The corresponding stable
differentials are
$$
\begin{aligned}
d_6 S(194,27)[2] &= S(193,33)[5]\pmod{\langle 2\rangle},\\
d_7 S(195,28)[4] &= S(194,35)[3].
\end{aligned}
$$
The argument uses only two nonvanishing ranks from the sphere chart.
The signs of the two stable differentials are immaterial over the
binary field.

## Factoring the unknown entry

Use the [signed equations on the extended order](../42-two-obstructions/#longer-signed-equations).
Let $D(x,y)$ be the scalar entry from $x$ to $y$ in the
[upper calculation](check.hpp). Write
$$
\begin{aligned}
 q&=D(S(195,28)[4],S(194,35)[2]),\\
 A&=D(S(122,15)[1],S(121,18)[1]),\\
 B&=D(S(87,13)[1],S(86,16)[1]).
\end{aligned}
$$
Here and below an empty interval has entry zero. We will prove
$q=AB=1$. This argument is needed because the linear elimination
in the signed solver can leave a product of two unknowns as its
own label.

Take $x=S(193,26)[1]$ and $y=S(191,33)[2]$. The whole interval
has height two. Its [seven middle cells](factors.hpp) form an
antichain. All entries across either step are direct.

| Middle cell $z$ | $D(x,z)$ | $D(z,y)$ |
|---|---|---|
| $S(192,29)[1]$ | $A$ | $1+B$ |
| $S(192,29)[2]$ | $1+A$ | 1 |
| $S(192,29)[4]$ | 1 | 0 |
| $S(192,29)[8]$ | 0 | 1 |
| $S(192,29)[32]$ | $A$ | 0 |
| $S(192,30)[2]$ | arbitrary | 0 |
| $S(192,31)[8]$ | $1+q$ | 1 |

Compress to the three antichains $\{x\}$, the middle, and $\{y\}$.
The composite of the two connecting arrows is null, as in the
[common diagram construction](../23-prime2-compression/compression.md).
These arrows are scalars on every summand. Their entries therefore
satisfy
$$
       0=\sum_z D(z,y)D(x,z)=A(1+B)+(1+A)+(1+q)=AB+q .
$$
This is an identity of operations. In particular it requires no
survival assertion about $x$.

## The two ranks

At $(122,15)$ the two second columns are $0,8$, and at $(87,13)$
both are zero. In both cases the incoming second differential at
the proposed third target is zero. The only possible nonzero
third entry on a second cycle is on the first unit, to the first
unit of the target, equal to $A$ and $B$ respectively. Indeed the
[rank check](ranks.hpp) finds only direct or empty intervals,
and the second columns on the kernel units vanish individually,
so there is no [carry](../23-prime2-compression/compression.md#spherical-evaluation).
Thus the two bits are exactly the ranks on page three. If a raw
cycle is hit earlier then its third image is automatically zero.

The [sphere chart in the repository](../../data/resolutions/PI200_section217_certificate.zip)
records nonzero third differentials at both positions. The
[checker](verify.py) uses the explicit arrows and the two levels
$9997,3$, in the [Lin–Wang–Xu convention](https://arxiv.org/html/2412.10876v2#S3).
It makes no identification of chart vectors with individual
resolution basis elements.

| Rank | Source | Chart arrow | Alternative source | Chart arrow |
|---|---|---|---|---|
| $A$ | $(122,15)$ | $2904\to3080$ | $(93,8)$ | $1249\to1320$ |
| $B$ | $(87,13)$ | $1229\to1286$ | $(38,4)$ | $181\to204$ |

For an independent check with smaller stems, the
[lower calculation](lower.hpp) identifies the same ranks using
the last two columns of the table. On each alternative source
the two second columns vanish. The only possible third entry is
on the first unit, to bit 2 for $(93,8)$ and bit 1 for $(38,4)$.
Each equals the corresponding entry in this lower calculation at
$(122,15)$ or $(87,13)$. We pass between the two calculations by
the rank of the actual third differential. Either pair of chart
arrows suffices.

## The stable target at 35

The second columns from $S(194,35)$ are $8,8$, so the second
kernel is precisely the line on 3. We show that the coordinate
$[2]$ vanishes on every raw incoming boundary through page six.

Consider a lift on grades 29 through 34 in stem 195. The second
columns out of $S(195,29)$ in increasing unit order are
$$
                         0,0,0,2,0,0,8.
$$
Thus the coordinates 8 and 64 at grade 29 vanish. From every
other unit of that grade and all units of stem 195 in grades 30
through 33, the interval to $t=S(194,35)[2]$ is direct and its
scalar entry is zero. There is no adjacent stem-lowering arrow.
Project to the predecessors of $t$ and remove the two zero initial
coordinates. All contributing stem-195 cells are now incomparable
because each interval to $t$ is direct. The remaining cells can be
nulled outside their upward closure since the discarded layers admit
no maps from the source sphere. Thus the obstruction at $t$ is zero
by the [common projection argument](../42-two-obstructions/).
Starting later gives the same result. This proves the assertion on
raw boundaries and leaves the entire second kernel unhit through
page six.

Put $u=S(195,28)[4]$. For any lift of $u$ through 34 the same
calculation gives $q$ at $t$. Indeed $u$ does not precede any
stem-195 cell at 29 or any stem-194 cell at 31. After nulling the
other initial coordinates, all grade-29 corrections therefore have
well-defined coordinates, and the second tests at 31 again exclude
8 and 64. The projection at $t$ now includes the direct interval
from $u$, with scalar $q$. No other contribution remains.

## Transfer from the unstable source

The comparison followed by pinch takes $X_{29}[4]$ to $u$ and reads
the bits 8 and 16 of $Y_{36}$ as bits 1 and 2 of $S(194,35)$.
The [replay](verify.py) verifies the top Moore coordinates by generator
ID. The class $X_{29}[4]$ lifts through 35. In fact it is the
[only remaining direction on page four](../prime2-dec20/transfer29.md).
At $Y_{33}$ the second image 8 and third image 2 exhaust the
[raw cycle bound of two](../49-targets/). At $Y_{34}$ and $Y_{35}$
the [raw cycle bounds are likewise exhausted](../52-high/).
Naturality gives a lift of $u$ through 34. This statement also holds
if the input has become a boundary, since then a connecting lift
exists over the entire tail.

Any incoming direction at $Y_{36}$ independent of those through
page three has both bits 8 and 16 set by the
[second-kernel test](../52-high/). Its pinch has bit 2 set.
The preceding stable calculation excludes such a direction on pages
four through six by naturality. On page seven the same test detects
the unstable obstruction exactly, and the stable obstruction has
bit 2 equal to $q$. This proves the second displayed differential
and the equality $z_{29}=q$, using the [absence of all later
targets](../51-tail/).

## The stable source one stem lower

Write
$$
 a=S(194,27)[2],\quad v=S(194,29)[1],\quad
 w=S(193,30)[4],\quad y=S(193,33)[4].
$$
The second columns at $S(193,33)$ are $4,0,4,48$, with kernel
$\langle 2,5\rangle$. The second column on $S(194,31)[1]$ hits 2.
The test $[4]$ vanishes on every earlier boundary through page five.
In fact among all stem-194 inputs from 28 through 31, all intervals
to $y$ are direct and only $v$ has nonzero scalar. Its coordinate
must be zero by the output $S(193,31)[4]$, to which $v$ has scalar
one and no other stem-194 input from 28 on is a predecessor.
In particular $v$ has no earlier stem-194 predecessor in that range.
This is the same projection argument as at $t$.

We construct a lift of $a$ through 32. The inputs $a,v$ are
incomparable. Through 31 all intervals from either input to a
stem-193 cell are direct, with their only nonzero scalar on the
same output $S(193,31)[4]$. In grade 32 their sum gives
$$
                         r\,(1+16)+b'\,(2+4)
$$
for two unspecified bits $r,b'$, again with all intervals direct.
Add corrections at $S(194,30)$ on units $2,16,128$ with respective
coefficients $r,b',r$. These cells are incomparable with $a,v$ and
their second columns are $1,6,16$. This cancels the whole obstruction.
To realize the lift, take the joint upward closure of these inputs.
Every obstruction cell in this closure through 32 has only input
cells as strict predecessors, by directness of the checked intervals.
Hence one can assign the inputs as above, lift over all obstruction
cells, and extend to the rest of the closure where the obstruction
groups vanish.

Finally the interval from $a$ to $y$ has exactly one middle cell,
$w$. Its first scalar is zero. No other chosen input precedes $w$.
The null on this cell is unique since its stem is 193, and the
section term along this path is zero. The
[compressed sphere evaluation](../27-prime2-fifth/) therefore gives
the unshifted scalar from $a$ to $y$, which the signed equations
identify as $1+q$. The direct entry of $v$ adds one, and the
grade-30 corrections have zero entries. This proves the first
displayed differential.

## Replay

    python3 -B math/60-stable29/verify.py

The replay reads the [stable primary input](../../data/resolutions/lin38.res)
and the [sphere chart](../../data/resolutions/PI200_section217_certificate.zip).
The signed runs insert no second or third chart equations.
The chart supplies the nonzero ranks separately. Each window retains
primary entries through degree 21 and only scalars at the final span.

| Option | Stems | Grades | Widths |
|---|---|---|---|
| --window lower | 1–134 | 1–21 | 18, 17, 15, 13 |
| --window upper | 80–198 | 13–37 | 16, 15, 13, 11, 9, 7, 5 |

The upper run alone, together with the chart ranks at $(87,13)$
and $(122,15)$, suffices for the result. The lower run checks the
alternative using $(38,4)$ and $(93,8)$.

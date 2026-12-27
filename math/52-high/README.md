# The last outgoing test at 30 and an incoming test at 34

Use the ordinary, signed and stable hypotheses of the
[target count](../49-targets/) and the [tail calculation](../51-tail/).
Write $X_s,Y_s,Z_s$ for the ordinary layers of stems $200,199,201$.
With the [grade model](../../data/baseline_787/transfer/jumps.py) we get
$$
             z_{30}=z_{34}=0,\qquad
             \sum_{s=13}^{35}z_s\le 23+i_{34}.
$$
In the last inequality the term $i_{34}$ is needed only if a third
independent boundary arrives at $Y_{32}$ from grades at least 13.
In that case a boundary arrives at $X_{34}$ from grades at least 14
in addition to the two second boundaries.

## Targets through grade 36

The [signed columns](ordinary.hpp) give the following second
differentials in increasing bit order.

| Source | Columns |
|---|---|
| $X_{29}$ | $8,0,0,0,0$ |
| $X_{30}$ | $0,0,0,12,0,0,0$ |
| $X_{31}$ | $8,8,8$ |
| $X_{32}$ | $0,1,0,0,4,72,0,64,0$ |
| $X_{33}$ | $23,0,2,0,4,0,0,0$ |
| $X_{34}$ | $0,64,64,64$ |
| $Y_{36}$ | $1,1,0,32,48,16,0,0$ |

At $Y_{34}$ the second image has rank four on $1,4,72,64$. The
third column from $X_{31}[5]$ reads one on bit 32. Indeed the two
inputs 1 and 4 have equal second columns. The direct entries on
bit 32 are 1 and 0, there is no $Sq^1$ into this bit from $Y_{33}$,
and corrections from $X_{32}$ miss it. Thus the
[third test](../23-prime2-compression/compression.md#spherical-evaluation)
is unaffected by the carry or the choice of lift.
This exhausts the [raw cycle bound of five](../49-targets/#grades-20-through-37).
At $Y_{35}$ the second image already exhausts the bound of three.

The second kernel at $Y_{36}$ is
$\langle3,4,56,64,128\rangle$. Its subspace
$H=\langle3,4,64,128\rangle$ contains three independent raw incoming
directions. One is the second image 64, and the other two are the
third images from $X_{33}[2]$ and $X_{33}[128]$. The latter are
$$
                    4+\lambda\,3,\qquad 128
                      \pmod{\langle64\rangle}.
$$
For these inputs there is no preceding scalar path to $Y_{35}$.
The direct third columns give the displayed bits, leaving bits 1
and 2 of the first image unspecified. They agree since the image
is a second cycle. The [raw test at 36](../49-targets/ranks.hpp)
excludes the literal mask 3. Thus $H$ contains at most three
independent raw final cycles, all accounted for. Every further
independent incoming direction has bits 8 and 16 both set.

## A stable pinch excludes the sixth differential

After the second and [third](../22-prime2-filtration30/) outgoing
losses at $X_{30}$, the remaining symbols are spanned by
$1+p\cdot 2,4,16,32,64$ for $p\in\mathbb F_2$.
The [last four directions](../44-doubling/through28.md#a-fourth-incoming-direction-at-30)
are raw boundaries. They lift over the entire tail even if a
boundary occurs later than the test under consideration. It suffices
to consider the first symbol.

Use the same [comparison followed by pinch](../51-tail/#targets-at-37-38-and-39).
On both units 1 and 2 at $X_{30}$ even the comparison to the Moore
term $(196,29)$ vanishes. At $Y_{36}$ the two top Moore coordinates
at $(195,35)$ are numbered 4 and 5, in order of the Lin generators
at $S(194,35)$. They read exactly bits 8 and 16. Thus an independent
sixth image would have sphere symbol 3 in the Lin basis.
The sphere chart uses its own staircase basis. In particular the
level-9998 entry at $(194,35)$ gives a rank-one second differential,
without identifying the value of $d_2$ on either Lin generator.
We use only dimensions and independence within the chart below.

There is no incoming differential to $S(194,35)$ on pages two
through five. The [sphere chart check](replay.py) gives these levels
in the possible sources.

| Page $r$ | Source | Levels |
|---:|---|---|
| 2 | $S(195,33)$ | $2,2,9000,9979,9997$ |
| 3 | $S(195,32)$ | $2,9996,9996,9998$ |
| 4 | $S(195,31)$ | $2,2,9998,9998$ |
| 5 | $S(195,30)$ | $2,2,3,9000,9954,9998$ |

Use the [staircase convention](../41-incoming37/stable.md#relation-with-the-staircase).
Level $10000-q$ passes the outgoing tests strictly before $q$,
including when the value on page $q$ is unresolved. Levels 2 and 3
here are boundaries and 9000 records a permanent cycle. In each
row all vectors except those of level 9998 therefore pass the
outgoing test through page $r$. The level-9998 vectors in that row
have independent recorded second images, and only occur for $r>2$.
Since the vectors form a basis, no further rank is available on
page $r$. This uses no permanence assertion for an unresolved arrow.

By naturality of $d_6$, the target symbol from a source with zero
pinch must be a boundary through page five in the sphere. This
excludes the nonzero symbol 3. The earlier two targets were exhausted
above, and [the tail result](../51-tail/) excludes every target from
37 on. Thus $z_{30}=0$. The same tail result leaves no outgoing
test at $X_{34}$ after its second differential, so $z_{34}=0$.

## A boundary at 32 forces one at 34

For the second differential at $Y_{32}$ the columns are $0,8,8,8$,
giving kernel $\langle1,12,6\rangle$. The second image into this
kernel is 12 and the third column on $X_{29}[2]$ is 1 modulo 12.
It is direct with no preceding scalar path to $Y_{31}$.

At $X_{34}$ the second kernel is again $\langle1,12,6\rangle$.
The second columns from $Z_{32}$ are $1,0,0,0,12,0,0,0$.
Those from $Z_{31}$ are $0,0,32,64,0$, and each of its second
cycles $1,2,16$ has zero direct third column into $X_{34}$
with no preceding scalar path. Thus the raw boundaries there through
page three are exactly $\langle1,12\rangle$.

Suppose the incoming rank at $Y_{32}$ from $X_s$ with $s\ge k$
is three, where $13\le k\le28$. The raw image must then contain
the literal symbol 6. Take a class on grades $k$ through 31 whose
connecting class on grades 32 through 34 has this symbol.
Use the [three-layer composition formula](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/work/differentials/double-eta.md#hidden-composition-on-a-three-layer-portion).
The primary $Sq^2$ matrices from $Y_{32}$ and $Y_{33}$ both vanish.
Hence the product of the connecting class with $\eta$ has a
representative at grade 34 with no carry or next primary correction.
Its symbol is the secondary $Sq^2$ coefficient on 6. On units 2
and 4 the columns are respectively 2 and 4, giving $X_{34}[6]$.

The connecting map commutes with composition by $\eta$. On the
source, the product lifts to grades $k+1$ through 31 since the
first layer is a product of Eilenberg–Mac Lane spaces. Consequently
the representative at 34 vanishes in the interval from $k+1$
through 34. By exactness it is a connecting image from grades
$k+1$ through 33. Its symbol is independent of the boundaries
through page three. This proves $i_{34}=1$ in this case and uses
no incoming rank from a source at or below $k$.

For $k=13$, the [target bound of 24](../51-tail/#consequences)
allowed three directions at $Y_{32}$. We have just bounded this
contribution by $2+i_{34}$, giving the stated inequality.

## Verification

    python3 -B math/49-targets/replay.py
    python3 -B math/52-high/replay.py

The first command includes the ordinary tests on the shared signed
window. The second checks the comparison rows, generator IDs,
staircase bases and explicit second images on the bundled data.

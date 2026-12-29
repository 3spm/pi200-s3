# A four-layer test on the kappa product

Use the assumptions, right product $k=U(214,38)[48]$ and coherent
Moore lift $F$ of [the kappa calculation](kappa.md). Write
$S(n,s)$ for the Lin basis of the stable sphere, and $P[a,b]$ for
the ordinary three-sphere interval including both ends.
There is a further relative exclusion
$$
  \boxed{k\notin 2\pi_{214}P[35,38].}
$$
In particular $k$ survives to page four. If it is hit on page
four, any source $y$ of that differential must satisfy
$$
             \boxed{[16]\,\sigma H y_{34}=1\quad\text{in }S(210,33).}
$$
Here a bracket before a symbol means a binary dot product. This
does not exclude an earlier source in the tower or decide the
[absolute test on $S_{34}$](kappa.md#the-primitive-witness).

## Two stable columns

By [the primary test](../74-theory/j34.md) the stabilized Hopf
image of $X_{34}[6]$ is 4 modulo 16 in $S(195,33)$. The columns
of the product by $d_0$ in this basis are $0,0,32,8,16$.
Hence the symbol $p_M Fk=\sigma H k$ in $S(209,37)$ has bit
32 equal to one. Use the [signed tests](kstable.hpp) in the
same basis. All lists are in increasing unit order.

| Source | Second columns |
|---|---|
| $S(210,35)$ | $0,8,0,16,0,64,0,64,64$ |
| $S(210,34)$ | $128,192,128,2$ |
| $S(211,33)$ | $0,16,80,4$ |

In particular the second image at $S(209,37)$ has rank three.
In the [chart calculation](kappa.md#the-stable-hopf-test) the
three forced monomials $e_3,e_4,e_6$ already give this rank.
Therefore $Q\ne e_5$, regardless of the identification of the
two bases. This rules out both alternatives of the
[three-layer test](kappa.md#a-further-test-over-three-layers).
We give a stronger argument for halves below.

## A half from 35

Suppose $k=2x$ on $[35,38]$. Pass to the accelerated interval
by the same [image comparison](kappa.md#a-further-test-over-three-layers)
using $Q(34;35,37;38)$ and $Q(35;36,38;39)$.
Then on the stable Moore interval $[34,37]$ one has
$$
                    Fk=i_M\eta\,\sigma H x .
$$
The left side starts at 37. The primary symbol of $\sigma Hx$
at 34 lies in $\ker h_0$. In $S(209,34)$ the $h_0$ columns are
$2,0,8,0,0$ and the $h_1$ columns are $288,0,1,0,0$. Thus
$\eta\,\sigma Hx$ starts at 36. Choose this lift off 35 on the
sphere before applying $i_M$.

The difference of the two sides on $[36,37]$ is consequently
a connecting class from a Moore element on $[34,35]$. Its
projection to the sphere has initial symbol $a$ at $S(210,34)$,
second differential zero and obstruction with bit 32 set at
$S(209,37)$. The second kernel at 34 is the line on 5. The
symbol cannot vanish since no second image from 35 contains
bit 32. Thus $a=5$. But a Moore lift through 35 requires
$h_0 a=0$. The $h_0$ columns at 34 are $32,256,128,0$,
giving $h_0a=160$. This contradiction proves the exclusion.

Here a Moore element in $\operatorname{fib}(2:V\to V)$ is a
sphere element with a chosen null of its double. Its leading
symbol on the sphere must be a first cycle to extend over the
next layer. The first obstruction on the null is $h_0$ modulo
first boundaries, exactly as in the three-layer test. This
also explains why removing the layer at 35 on the sphere before
inclusion matters.

## The fourth differential

A fourth incoming on $k$ gives a source through 37 from 34
whose terminal obstruction is $k$, after changing later lifts to
match the representative. Applying $F$ gives a stable Moore
element over $[33,36]$ whose projected sphere element has
obstruction $\sigma Hk$ at 37. Only the sphere restriction through
36 and the null of its double through 35 are needed. These can
also be read in the minimal diagram. For the null use the
restriction through 35 of a lift through 36. For the terminal
obstruction a change in the sphere lift at 36 gives only a first
boundary. Any connecting changes from 32 extend over the tail.

Write $x_{s,j}$ for bit $j$ in the sphere stem 210 at grade
$s$ in this diagram. Compute the obstruction to extending the
sphere element on the bottom and the obstruction to extending the
null on the Moore top. These use scalars on the same cell and
$Sq^1$ from bottom to top.

| Test | Value |
|---|---|
| Top $S(210,35)[32]$ | $x_{34,1}$ |
| Top $S(210,35)[256]$ | $x_{34,2}$ |
| Top $S(210,35)[128]$ | $x_{33,16}+x_{34,4}$ |
| Bottom $S(209,36)[8]$ | $x_{33,4}$ |
| Bottom $S(209,37)[32]$ | $q x_{33,4}+x_{34,2}+x_{34,4}$ |

The coefficient $q$ is not needed. Include every stem-210 input
from 33 through 36 and every auxiliary stem-211 input from 33
through 34. The [checker](kstable.hpp) verifies that the
contributing inputs form an antichain, as do the five outputs,
and that every interval across is direct or empty. The
[common projection](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
therefore uses the same inputs in all rows. Only the bottom is
needed beyond 35, since the projection of a Moore element to
the sphere is independent of the chosen null. The first four
entries vanish. The last is one, which forces $x_{33,16}=1$.

## A separate product of the terminal class at 35

For the [stable ninth test](at22.md), let $g$ denote the permanent
cycle representing $\bar\kappa$. Its product with
$z=S(195,34)[3]$ is $S(215,38)[5]$. This product is already a
third boundary. The input $S(216,35)[128]$ has zero second
column and direct third column 5. All corrections from 36 have
second column in $\langle48\rangle$. The bit 1 of the third
obstruction is precisely bit 128 of the input, and that bit is
also bit 64 in the primary double in $S(216,36)$. Thus testing
$gz$ alone does not exclude a ninth differential on $z$.

## Data and replay

Run these commands from the repository root.

    python3 -B math/75-h/kappa.py
    python3 -B math/75-h/kstable.py

The [driver](kstable.py) reads [the primary strip](lin-high.json.gz)
in stems 193 through 216, grades 27 through 40, with primary
operation degree at most 21. The widths are $16,15,13,11,9,7$.
It checks the overlapping rows against the existing resolutions,
the primary square through degree 22 and the indicated products
by chain lifts. The signed equations use no chart rows.

The strip is a truncated re-encoding of the sphere resolution
in Weinan Lin's [Adams resolution data](https://zenodo.org/records/7865526)
under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Each row gives the database id, index at fixed filtration, stem,
filtration, index in bidegree, then triples of operation degree,
target index in bidegree and binary Milnor coefficients. The
first retained filtration has empty columns. Coefficients outside
the strip are omitted. As for the other stable calculations the
identification with a resolution is an input assumption.

# Comparing the two obstruction groups through 36

Use the conventions and hypotheses of the [relative calculation](relative.md)
and the signed equations of [§73](../73-doubles/). Put
$$
 L_s=\operatorname{im}(G\to G_s),\qquad
 E_s=G_s/L_s,\qquad K=\ker(G_{32}\to G_{28}).
$$
Here $G_s$ retains layers strictly below $s$. By the
[tail bound](../51-tail/#consequences) the image of $G_{37}$
in $G_{35}$ is the actual image. Thus $E_s=D_{s,36}$ for $s\le35$.

There are noncanonical splittings, with $C_2=\mathbb Z/2$,
$$
 \boxed{\begin{aligned}
 E_{32}&\cong D_{32,34}\oplus C_2,\\
 E_{28}&\cong D_{28,31}\oplus C_2^{A_{32}},\\
 \ker(E_{32}\to E_{28})&=E_{32}[2]=\operatorname{im}(K\to E_{32}).
 \end{aligned}}                                             \tag{1}
$$
In particular the two obstruction groups have the following invariants.

| Group | Log-order | Doubling rank |
|---|---|---|
| $E_{28}$ | $6+A_{28}+A_{29}+A_{30}+A_{32}$ | $2+A_{28}$ |
| $E_{32}$ | $6+A_{32}$ | $A_{32}$ |

## A common representative of the last double

Write $v\in G_{32}$ for the image of the terminal symbol $X_{31}[5]$.
For $x\in G_{32}$ write $y=\delta_{32,36}(x)$ for its connecting
image in $\pi_{199}P[32,36]$, and put $\nu(x)=[2]y_{32}$.
Then
$$
                         2x-\nu(x)v\in L_{32}.                \tag{2}
$$
The residues of all doubles are thus fixed by a single terminal class.

To prove (2), write $d=\delta_{32,36}(v)$. Through layer 34,
$2y-\nu(x)d$ vanishes. Indeed the
[relative calculation](relative.md) gives zero through 33 for
$2y$ and reads $\nu(x)$ on bit 32 at 34, modulo the four second
images from $X_{32}$. The symbol $X_{31}[5]$ has zero second
column and bit 32 set on the third column by
[§52](../52-high/#targets-through-grade-36). This accounts for
the full raw space. Through 35 one may continue the null, since
the second images from $X_{33}$ exhaust the raw cycles at $Y_{35}$.
Here as in the relative calculation the connecting classes lift over
the whole tail, so the symbol after a chosen null is a raw cycle.

At 36 use the Moore space $S^{199}\cup_2 e^{200}$ with bottom
the given $y$, mapped into $P[31,36]$. Prescribe bottom zero
and top $\nu(x)X_{31}[5]$ at 31. Extending this prescription through
35 with bottom fixed is precisely choosing a null of
$2y-\nu(x)d$ there. In fact the top is a null of the double of
the bottom. Its projection to layer 31 must be the specified loop
at zero. Lifting the loop starting at the basepoint gives its
connecting class in the fibre. The path still required in the
fibre joins this class to $2y$. Reversing the convention for the
loop has no effect since $v$ has order dividing two.

For the final obstruction the [signed test](shared.hpp) gives
$$
 [16]Y_{36}=z\big([2]y_{31}+[7]x_{31}\big)
$$
for one common scalar $z$, allowing every correction in the
interval. Here $x_{31}$ denotes the top coordinate. The expression
vanishes on the prescribed pair $0,\nu(x)\cdot5$. The raw cycles
with bit 16 zero are exhausted by the three internal images from
$X_{33},X_{34}$, by [§52](../52-high/#targets-through-grade-36).
They can be removed without changing the prescription at 31.
This proves (2).

To pass from $D_{32,34}$ to $E_{32}$ there is no additional
factor at 35, and there is one at 36. Indeed the three internal
images just used miss bit 16. No internal correction from 32
onwards can reach that bit, by the same test with zero bottom
and zero top at 31. The fourth image comes from $X_{29}[4]$
by [§60](../60-stable29/). The resulting kernel of order two
is disjoint from $2E_{32}$ by (2) and the nonzero test on $d$
through 34. In an abelian group any elementary subgroup disjoint
from doubles is a direct summand, by choosing a linear retraction
after reducing the group modulo doubles. This gives the first
splitting in (1), and $\ker\nu$ in $E_{32}$ equals $E_{32}[2]$.

## Projecting to the earlier cutoff

There is an exact sequence
$$
          K\longrightarrow E_{32}\longrightarrow E_{28}
            \longrightarrow D_{28,31}\longrightarrow0 ,
$$
since $L_{32}$ maps onto $L_{28}$. At $Y_{32}$ the images
from layers 28 through 31 contain the plane on $1,12$ by
[the second and third columns](../52-high/#a-boundary-at-32-forces-one-at-34).
They miss bit 2 by the [other signed test](shared.hpp), which reads
$$
                         [2]Y_{32}=0
$$
on **all** Moore inputs from 28 through 31. Taking bottom zero
gives the assertion for the sphere corrections. The plane is the
full kernel of bit 2 on the second cycles.

All incoming images at 33 through 36 are available from layers
at least 28. At 33 use the second image 8 and third image 2
from $X_{31},X_{30}$, as in [§60](../60-targets15/#reading-the-signed-rows).
At 34 and 35 use the images in the proof of (2), including $v$.
At 36 include also $X_{29}[4]$. Thus, after subtracting an image
of $K$ to remove the symbol at 32, every later symbol can be
removed successively by a correction projecting to zero in $G_{28}$.
It follows that $K$ maps onto precisely $\ker\nu=E_{32}[2]$.
In particular the kernel of $E_{28}\to D_{28,31}$ is elementary
of dimension $A_{32}$.

This last kernel is disjoint from doubles. If $2x$ for $x\in G_{28}$
has a lift through 31, use its lift to choose a null of
$2\delta_{28,36}(x)$ through 31. The next obstruction computes
the obstruction of the lift, up to the corrections from layers
28 through 31. This follows by the same loop-lifting argument
with the lower cutoff 28. Its bit 2 is zero by the displayed
Moore test, now with the given bottom. The lifted class therefore
maps to zero in $E_{28}$. This proves the second splitting.

Both single-output tests use the [direct-interval projection](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
For each test the checker includes all comparable inputs in stems
199 and 200 between the first layer and the output, checks they
are pairwise incomparable, and checks every interval is direct.
It reduces the scalar and $Sq^1$ coefficients, allowing the common
undetermined scalar in the first test. The units at 31 in that test
are at the initial layer, so there is no change of representative
in evaluating their coordinates.

## Consequences for equality

Using $S,r$ from [the joint count](../74-global/),
$$
             g=36+S-r-\ell E_{28},\qquad
             g-24=S+(2-r)+(10-\ell E_{28}).
$$
Therefore $g=24$ would require
$$
       E_{28}\cong(\mathbb Z/4)^3\oplus C_2^4,\qquad
       E_{32}\cong\mathbb Z/4\oplus C_2^5 .
$$
The map between them then has rank one and kills $E_{32}[2]$.
Its image is disjoint from $2E_{28}$. These are necessary
conditions. They leave open the question of achieving the
maximal order of $E_{28}$.

Run `python3 -B math/74-rank/shared.py` at the repository root with
assertions enabled. It restricts the [§73 input](../73-doubles/end.py)
to stems 178 through 213 and layers 26 through 36, using widths
22,20,18,16,14,12 and the same last-stage relations.

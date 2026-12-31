# The upper obstruction of the partial stable ν product

Use the stable signed hypotheses of [the page-nine test](v.md),
the [common placements](../../A_28.md#a28translation) and the
[height-two formula](h2.md). Denote the inclusive Lin layers in
stems $191,192,193,195,196,197$ by $C,D,R,T,U,V$ respectively.
Here $C$ denotes a stable layer, distinct from the five-sphere tower.
Use the original stable coordinates in these stems, with the changes
to unrelated units of [the sphere calculation](estables.md).

Let $\delta$ be the ninth coefficient from $U_{25}[2]$ to
$T_{34}[3]$. Let $m,\theta$ be the coefficients in the
[comparison through 23](c20term.md). We obtain the necessary equation
$$
             \boxed{1=G+p\lambda +m(1+\theta)\delta}                 \tag{1}
$$
for a five-sphere source hitting $Hv$ at 34 from 20. The three
letters $G,p,\lambda$ on the right are defined below on **one**
stable sphere diagram. The formula does not require identifying
its free coordinates with those in the calculation of $m,\theta$
or the [two coefficients for the ninth differential](ninth_four.md).

More intrinsically, for the normalized lift $z$ through 28 below,
if $(\partial z)\nu$ is supported at 34 after adjoining 26, then its
class on $[26,34]$ is $(G+p\lambda)T_{34}[3]$, provided it is a
multiple of that symbol. This last provision suffices here and
avoids reading an arbitrary terminal obstruction on just the first bit.
The symbol is nonzero on this interval by [page-nine survival](v.md).

## The stable reduction

A source as above has the common boundary bit $b=1$ by
[the three-block calculation](c20term.md). On $[18,25]$ its stable
image agrees with $z\nu+xq$ up to an element extending through 34,
where $q$ is the [lift of $U_{25}[2]$ through 33](ninth_four.md)
and $x=m(1+\theta)$. Indeed the difference from $z\nu$ starts at 24
with bit $x$ at $U_{25}[2]$ in [the eta calculation](c20eta.md).
Subtract $xq$ there. This changes exactly that bit, since $q$
starts at 25. The [removal through 25](eta25.md#removing-the-two-layers)
then applies. All lower-end connecting corrections used in moving
the difference extend over the tail. The argument works with the
choice of $z$ below. It uses its first symbol, its lift through
28 and the comparison through 23, whose rows allow the changes
after the first symbol.

Connect from $[18,25]$ to $[26,34]$. For the stable image of the
source this gives $T_{34}[3]$, for $q$ it gives $\delta T_{34}[3]$,
and for $z\nu$ it gives $(\partial z)\nu$. In the last term first
connect $z$ from $[19,28]$ to $[29,34]$ and then adjoin 26.
These are ordinary stable products. Naturality for the two interval
cuts gives the same class. Thus
$$
            (\partial z)\nu=(1+x\delta)T_{34}[3]\quad
                         \text{on }[26,34].                     \tag{2}
$$
In particular the product on the left must be zero through 33.
All orientation signs on the terminal line are immaterial.

## Normalization on the bottom

Use $M(i,j)$ for the scalar entry of the signed diagram, including
the unshifted pair entry where needed. For $i$ in stem 192 and
$j$ in stem 195 use the coefficient on $Sq^4$ instead. Put
$$
  I=(R_{19}[1],R_{22}[1],R_{22}[4],R_{24}[4],R_{26}[1]),\qquad
  (x_0,a_0,b_0,u_0,w_0)=I .
$$
Define
$$
 A=M(x_0+a_0,D_{24}[8]),\quad
 B=M(x_0,D_{26}[8]),\quad C'=M(x_0,D_{29}[1]).
$$
Choose the lift $z$ on the upward closure with inputs
$x_0+a_0+A b_0+B u_0+C'w_0$. Through 28 this is exactly the
[partial product construction](hnu21.md) with the extra last
input, which contributes nothing through 28. As there,
$D_{28}[4]$ cannot be the only remaining nonzero obstruction
at 28, since it has nonzero second differential.

We use a third scalar
$$
          M(w_0,D_{29}[1])=M(U_{27}[1],T_{30}[1])=1 .
$$
The equality is checked within the diagram. The second value follows
from the two independent third images in
[the reduction at 27](v.md#reducing-the-sources-at-26-and-27).
Indeed the two source directions may be taken to be 1 and 10,
and the only possible entry for 1 is at $T_{30}[1]$.
Hence the bit at $D_{29}[1]$ in $\partial z$ is zero.
The bit at $D_{29}[4]$ is
$$
                          p=B+C'.
$$
For these two tests all intervals from $I$ are direct or empty.
The second differential of the boundary removes bits 8 and 16.
The tests at $C_{32}[2]$ and $C_{33}[4]$ now read bits 2 and 32
respectively, with no other contributions including all corrections
from 30. Thus $\partial z$ starts on $pD_{29}[4]$.

There is no path from $I$ to $D_{31}[1]$.
Take its bit zero in the induced boundary. The bit on $D_{32}[8]$
is
$$
     G=M(x_0+a_0,D_{32}[8])+B M(u_0,D_{32}[8])
                              +C'M(w_0,D_{32}[8]).
$$
In fact the only intervening cell across from $I$ is $R_{25}[2]$.
Its outgoing scalar is zero, so neither a section term nor a change
of its null contributes, by [the spherical rule](h2.md).
The entry from $b_0$ is zero. On the interval beginning at 29
the only possible predecessor in stems 191 through 193 of this
coordinate is $D_{31}[1]$, already taken zero. In particular there
is no carry to add in reading it. This computation uses the chosen
representative of the boundary, without asserting a value of a
higher differential on $R_{19}[1]$.

## The top of the cone

Use $S^{192}\cup_\nu e^{196}$ with bottom the specified boundary
adjoined to $[26,34]$. A null of its product through 33 is a
comparison over this cone up to 33. By (2) one can take the top
obstruction to be the indicated multiple of $T_{34}[3]$.
In detail, the map of the top attaching sphere agrees with a
terminal representative up to homotopy on $[26,34]$. Restrict
that homotopy through 33 to get the null. One can fix the
bottom representative by homotopy extension.

Remove the second images 2 and 32 at $U_{26}$. The second column
excludes 8, and $T_{29}[1,16]$ exclude inputs 1 and 4.
Then $T_{30}[4]$ excludes 16. The bottom begins at 29 and makes
zero contribution to each of these tests. Next remove the
third image 4 and the second image 16 at $U_{27}$, as in
[the page-nine proof](v.md). Each removal is the addition on
top of a connecting class which extends over the whole interval.
Use $u_{s,i}$ for the remaining top input bits.

The direct equations are as follows, with later top changes and
all remaining bottom bits allowed.
$$
\begin{array}{c|l}
    T_{30}[1]  & u_{27,1}=0\\
    T_{30}[8]  & p+u_{27,2}=0\\
    T_{29}[32] & u_{27,2}+u_{27,8}=0\\
    T_{30}[2]  & u_{28,1}=0\\
    T_{30}[16] & u_{27,8}+u_{28,4}=0\\
    T_{33}[2]  & p+u_{29,1}=0\quad\text{after }u_{27,1}=0.
\end{array}
$$

Finally put
$$
\begin{aligned}
 Y&=D_{29}[4]+U_{27}[2]+U_{27}[8]+U_{28}[4]+U_{29}[1],\\
 E&=T_{31}[2],\qquad F=T_{34}[1],\qquad e=M(U_{29}[4],F),\\
 \lambda&=M(Y,F)+e M(Y,E).
\end{aligned}
$$
Use the row $F+eE$. Here the indicated linear combination is on
**tests**, with $E$ already zero. All inputs have now been accounted
for except the possible changes at $U_{28}[16]$ and $U_{29}[4]$.
Each has column $(1,e)$ at $(E,F)$, so the row kills both.
The other contributions are $G$ at $F$ and the entries of $pY$.

For clarity, take the projection to the predecessors of the listed
tests. The contributing minimal inputs are incomparable and have
no allowed predecessors. The only intervals across of height
greater than one have height two. The intervening cells for
$U_{27}[2,8]$ are among the two top changes just discussed,
$T_{29}[32]$ and $T_{30}[8]$. The $Sq^1$ coefficients from
$T_{29}[32]$ are $(1,e)$, so its carry cancels. The coefficient
from $T_{30}[8]$ to $F$ is zero. For the remaining two-arrow
interval from $D_{29}[4]$ to $F$, the possible middle cells are
$$
               D_{30}[16],\quad T_{30}[8],\quad R_{33}[1].
$$
The first has zero entire outgoing operation into $F$, the
second has zero outgoing $Sq^1$ as just noted, and the third
has zero incoming operation from $D_{29}[4]$. Thus those paths
have zero section action. This last check takes place before
evaluation on the cone. In particular it does not replace a
nontrivial primary relation on the cone by a scalar equation.
The remaining paths are on the top sphere and use the
[height-two rule](h2.md). This gives $G+p\lambda$, proving (1).

## Replay

Run `python3 -B math/75-h/nuend.py` at the repository root.
The [checker](nuend.hpp) uses the [stable input](eta25.py)
and common placements in stems 165 through 205 and grades
16 through 36, with widths $19,18,\ldots,5$. For the secondary
choice add [one coboundary](nuinject.hpp) supported by the
degree-zero homotopy from $D_{31}[32]$ to $D_{32}[8]$.
It adds the incoming primary to the next column and the
outgoing primary to the preceding row. This is an allowed
change of secondary representative. No third or higher free
entry is prescribed.

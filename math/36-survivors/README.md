# The first coordinate in filtration 25

Work at two with the ordinary tower, comparison and obstruction hypotheses
of the [fifth differential into filtration 25](../29-prime2-filtration25/).
Let $Z_s=U(201,s)$, $X_s=U(200,s)$ and $Y_s=U(199,s)$ in absolute grading.
Use $S(t,s)$ for the stable sphere in relative stem $t$.

**The first coordinate of $X_{25}$ occurs in an incoming fifth
differential.** The stabilized iterated James–Hopf invariant sends this
differential to a stable relation. In particular the class
$h_1h_3x_{183,21}$ in $S(191,23)$ must be a boundary by the end of
page five. Its level in the archived Lin–Wang–Xu data is 9000.

## The unstable calculation

Recall that $Z_{20}[5]$ lifts through grade 24. The columns of the
filtered operation $R$ are
$$
\begin{array}{c|c}
 Z_{20}\to X_{20}&3,1,2,0,12,0\\
 X_{25}\to Y_{25}&2,0,0.
\end{array}
$$
Thus $X_{20}[1]$ lifts through grade 24. It cannot lift through grade 25.
Otherwise adding the connecting representative of
$d_3 Z_{17}[2]=X_{20}[8]$ gives a lift through grade 25 of
$X_{20}[9]$, contrary to the [mask 9 obstruction](../28-prime2-mask9/).
Consequently
$$
  R d_5 Z_{20}[5]=d_5 X_{20}[1]\ne0.
$$
Every representative of $d_5 Z_{20}[5]$ on the second page therefore
has odd mask. Also, no earlier boundary in $X_{25}$ can have odd mask.
This proves that the image of $Y_{25}[2]$ on page five is nonzero
and is precisely $d_5 X_{20}[1]$. In the generator tests the primary
rank in filtration 25 is lost, so $y_{25}=1$ when counting actual
ordinary test losses. This uses one of the two outgoing ranks already
charged at grade 20.

## Stable comparison and normalization

Let $D$ be the composite of the two second James–Hopf maps and stabilization
$$
 \pi_n S^3\longrightarrow\pi_n S^5\longrightarrow\pi_n S^9
       \longrightarrow\pi_{n-9}^S .
$$
It gives a morphism of spectral sequences of shift $-2$. Use the
[filtered comparison](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bockstein_20261214/R_comparison.md)
for the first James–Hopf map as in the
[calculation in degrees 76 and 77](../prime2-dec20/degrees/hopf/hopf.md).
For the second, apply the same construction to $S^5=\Sigma S^4$.
The word-weight estimate halves the required weight at each step.
The two comparisons meet at the ordinary looped five-sphere tower.
Compose there and use the ordinary stabilization comparison on the
looped nine-sphere tower. All these maps preserve absolute degree on
looped layers. In particular the two shifts change the layer indices
without requiring an extra loop between the comparisons.

The scalar from $U(12,5)$ to $S(3,3)$ is one. We give the argument to
specify the normalization independently of any high-stem detection.
Use the [low groups from Toda's tables](https://www.math.uni-bielefeld.de/~sek/top/hopf/spheres.htm)
and the 2-local EHP sequence.

* The James–Hopf map $\pi_{12}S^3\to\pi_{12}S^5$ is onto since
  $\pi_{10}S^2=0$. The next James–Hopf map is injective since
  $\pi_{11}S^4=0$. Here $\pi_{12}S^3=(C_2)^2$, $\pi_{12}S^5=C_2$ and
  $\pi_{12}S^9=C_8$ is stable. Thus the nonzero value of $D$ is $4\nu$,
  of stable Adams filtration three.
* Similarly $\pi_{11}S^3\to\pi_{11}S^5$ is onto since $\pi_9 S^2=0$.
  Choose $u$ mapping to $\nu_5\nu_8$, which stabilizes to $\nu^2$
  of Adams filtration two. The first comparison has shift $-1$.
  Hence $u$ has filtration at most three. Its first possible symbol is
  the unique unit in $U(11,3)$.
* The composite $u\eta_{11}$ has exact filtration four. Indeed the
  $Sq^2$ entry from $U(11,3)$ to $U(12,4)$ is one. This is the
  primary right-$\eta$ rule directly on the first two layers.
  The map to the first layer extends across the cone of $\eta_{11}$
  since the first layer is a product of Eilenberg–Mac Lane spaces.
  Evaluating the adjacent obstruction on the extension gives the
  symbol on the top cell, as $Sq^2$ connects the two cells.
  There is no scalar term on an extension choice and no incoming
  boundary to $U(12,4)$ since $U(13,s)=0$ for $s\le 2$.
  The James–Hopf invariant commutes with precomposition by the
  suspended map $\eta_{11}$. It vanishes on this composite since
  $\nu_8\eta_{11}=0$ in $\pi_{12} S^8$.
* The sole unit of $U(12,4)$ is the only possible symbol below grade
  five. So $F^5\pi_{12}S^3$ has order two and meets the kernel of $D$
  trivially. Since $4\nu$ has exact filtration three, the nonzero
  element of this subgroup has exact filtration five. This proves
  the claimed scalar.

The two stable low filtrations also follow from the ordinary Hopf
class $h_2$ with products $h_2^2$ and $h_0^2 h_2$ in the stable
resolution, in the familiar stable stems 6 and 3.

## Computing the leading matrix

Use the transfer through scalar pivots in the filtered comparison cited
above. The input of absolute degree $n$ on a looped layer has degree
$n-1$. Consequently an operation on it is needed through excess $n-2$,
and a comparison square is required through excess $n-3$. These cutoffs
compose. In the square the starting degree after one additional loop is
$n-3$. Each operation of degree $e$ raises the degree being tested by
$e$, so an omitted term of larger excess on any intermediate fundamental
class still vanishes. The stable endpoint has ordinary stable Steenrod
coefficients restricted to these cutoffs.

In the dual convention the comparison maps a stable generator of relative
stem $m-9$ and filtration $s-2$ to unstable generators of absolute
degree $n\le m$ and filtration $s$ by operations of degree $m-n$.
Call its matrix $C$. For $m\le201$, $3\le s\le25$ impose the
components of
$$
                  C\partial_S+\partial_U C=0
$$
ending at $U(n,s-1)$ for $n\ge4$ and $1\le m+1-n\le16$. Both
differentials have positive operation degree. Thus only unknown
operations of degree at most 15 enter these equations, and only in the
chosen rectangle. Omission of the other equations weakens the test.
There is no normalization by chain homotopy. The only prescribed
coefficient is the low scalar proved above.

The forced scalar columns in local Lin resolution coordinates are
$$
 \begin{array}{c|c}
 D:Z_{20}\to S(192,18)&5,13,0,0,0,0\\
 D:X_{25}\to S(191,23)&12,0,0 .
 \end{array}
$$
The stable mask 5 is monomial 2 in its bidegree and the stable mask
12 is monomial 3 in its bidegree, numbering from zero.
Thus either mask 12 is already zero on page five or the stable fifth
differential from the image of mask 5 hits it. This is a boundary
test even if an earlier differential killed the stable source.

## Interpretation and replay

The stable mask 12 is chart entry 12184, $h_1h_3x_{183,21}$.
[Lin–Wang–Xu, Notation 3.5](https://arxiv.org/html/2412.10876v2#S3)
assigns level 9000 to permanent cycles. This example shows why, under
the stated hypotheses, level 9000 alone cannot certify that a cycle has
nonzero image on the limiting page. The argument does not decide any
incoming differential at entry 15443, the separate nonboundary input
in the [filtration-37 calculation](../01-prime2-dec23-f37.md).

Run **python3 -B check.py ARCHIVE** in this directory, using Python
3.11 or later and a C++20 compiler. The argument is the extracted
[archive/pre-simplify](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify)
directory. The [checker](check.py) verifies the low unstable entries,
reads the archived $R$ comparison and solves the new [band of equations](iterated.cc).
It retains the free scalar coordinates until the two comparison
matrices have been checked. For the stable targets it matches resolution
generator numbers against the database columns and the archived chart.
The unstable lift and obstruction inputs have their own checks in the
linked proofs.

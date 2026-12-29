# A hidden product by $\kappa\bar\kappa$ at the terminal test

Use the stable sphere and chart hypotheses of [the terminal test](v.md).
Every decimal number denoting a class below is a **staircase label**,
except for bracketed masks in the Lin resolution. The intervals
$L[a,b]$ include both endpoints. Write $z$ for the terminal class
$S(195,34)[3]$ and $K=\kappa\bar\kappa$ for the stable class
detected by $d_0g$.

The following two products equal $z$ on $L[27,34]$.

| Initial symbol | Lift needed | Right factor |
|---|---|---|
| $10366$ in $S(175,29)$ | through 32 | $\bar\kappa$ |
| $7777$ in $S(161,25)$ | through 28 | $K$ |

Both conclusions hold for **every** lift through the indicated
cutoff. Each of these symbols has a connecting or permanent lift
through all later grades by the staircase. In particular the image of
$K$ times a lift of $7777$ at the absolute cutoff 34 is the absolute
image of $z$. The products are hidden because $g\cdot10366=14821$
is the second image of $14600$.

Neither $10366$ nor $7777$ can be hit through lengths eight and ten,
respectively. There are also restrictions on divisibility at the
corresponding finite stages, given below. These statements leave
open the absolute nonvanishing of $z$.

## The finite products

Use $Q(c;a,b;d)$ for the image from $[a,d]$ in $[c,b]$, with
$c<a\le b<d$, as in [§66](../66-hidden19/#retaining-three-layers).
A stable factor written as $j$ maps trivial on mod-two cohomology
acts on $Q$ by adding $j$ to all four indices. Use the
[four-step construction](right.md#filtration-shift-and-the-last-obstruction)
for $\kappa$ and $\bar\kappa$. This shifted operation commutes with
ordinary **unshifted** composition by a stable sphere class. In
fact at each step the choices of lifts of the composite off the
first grade and through one more grade are still valid choices
after precomposition by the sphere class smashed with the relevant
source. This follows by naturality of that precomposition for all the
maps between the intermediate spectra. Signs will not matter in the
terminal group of order two.

Take $y$ with initial symbol $9688$ in $S(174,26)$ and lift it
through 31. Its level is $9994$. Its product with $\bar\kappa$ has
symbol $14035+14036$ in $S(194,30)$ and lifts through 35. The
[$\eta$ test](period.md) gives
$$
                    \eta(\bar\kappa y)=z\quad\text{on }[27,34].
$$
Here is the basis check. In the Lin resolution the $g$ columns from
$S(174,26)$ are $2,4,4,8,32,0$. The product does not lie in the
second image in $S(194,30)$, which in the chart is spanned by
$14033,14034$. In the Lin basis the second image is spanned by
$8,256$. By the [normalization](moore.md#normalizing-the-obstruction-in-degree-194)
the coefficient on 2 must vanish and the coefficients on 4 and 32
must agree for a lift in this $g$ image. Indeed the third image 96
removes the bit 32 by toggling bit 64, and the direct test on
$S(193,34)[8]$ then imposes that equality. Therefore the coefficient
on 4 is one. No identification of individual staircase vectors with
Lin masks is required.

## Computing $\eta y$

Composition with $\eta$ on $[26,31]$ lifts off grade 26 and through
32. The grade-27 product is zero, by $h_1\cdot9688=0$. Thus take a
representative from grade 28 through 32. We retain its unshifted
image on $[25,30]$. At every following step, incoming symbols
from grades at least 25 can be removed by connecting representatives
through 32 without changing that image.

* At $S(175,28)$ the second images are $10177,10178$, and the third
  image from $9840$ is $10178+10179$. The last two directions
  $10181,10180$ have nonzero second and third differentials,
  respectively. The third target $10569$ has no second incoming
  because all second columns from $S(175,29)$ vanish.
* At $S(175,29)$ remove the second images $10364,10365$. The third
  differential on $10368$ is $10743$, independent of the only
  second image $10742$. Thus the lift through 32 leaves only
  $10366,10367$.
* The $\nu$ column on $10366$ vanishes and on $10367$ it is $11085$.
  This last symbol is nonzero on $[25,30]$. Indeed, in stem 179
  the only second image from grade 28 is $11084$. The grade-27
  source $10724$ has nonzero second differential, and the other
  three have zero third differential. At 26 there is a permanent
  cycle and a class with nonzero second differential. At 25 the
  only class is permanent. These exhaust the possible incoming
  images. But $\nu(\eta y)=0$ on this interval since $\eta\nu=0$.
  Composing the grade-29 representative with $\nu$ and lifting off
  its initial layer reads precisely this primary column at 30.
  Hence $10367$ cannot occur.
* The only grade-30 symbol $10568$ has nonzero second differential
  to $10742$. Thus any difference starting at 30 and lifting through
  32 has zero image through 30.

For any representative $B$ of $10366$ through 32 we now have
$\eta y=\epsilon B$ on $[25,30]$, with $\epsilon\in\mathbb F_2$.
Apply the shifted $\bar\kappa$ operation
$$
                 Q(25;26,30;31)\longrightarrow Q(29;30,34;35).
$$
The commutation noted above and enlargement to $[27,34]$ give
$z=\epsilon\bar\kappa B$. Since $z$ is nonzero even on $[26,34]$,
$\epsilon=1$. Finally $d_0\cdot7777=10366$. The shifted $\kappa$
product of any lift of $7777$ through 28 supplies exactly such a
$B$, proving the second formula too.

## Short arrivals

We use the connecting version of the same filtration shift.
For a partial lift on $[p,s-1]$ and its connecting class on
$[s,d]$, a product of filtration $j$ gives a partial lift on
$[p+j,s-1+j]$ whose connecting class agrees with the shifted
product on $[s-1+j,d-1+j]$. For one step, pull the partial lift
back along the cohomologically trivial factor, lift off $p$ and
extend through $s$. Naturality gives the pulled back connecting
class with the chosen null at $s$. Any ambiguity in lifting off
$s$ disappears on adjoining $s$. Iterate this construction, or use
the shifted operation on $Q(s-1;s,d-1;d)$.

If $10366$ were incoming from grade 21 or later, choose a corresponding
connecting $B$ through 32. The initial $g$ column on any second cycle
in $S(176,21)$ is zero, since $9186,9187$ have independent second
images and $9184,9185$ have zero $g$ column. Thus the shifted partial
lift through 32 can start at 26, even if its original start was 21.
Its connecting class agrees with $\bar\kappa B$ after adjoining 32
and restricting through 34. That would make $z$ zero on $[26,34]$.

If $7777$ were incoming from grade 15 or later, choose a corresponding
connecting lift through 28. At $S(162,15)$ only second and third
images can lift through 24, as the remaining direction $6679$
has nonzero second differential. Remove those images by connecting
representatives, which have no further obstruction. On all three
directions in $S(162,16)$ the $d_0$ product vanishes. The shifted
partial lift through 28 can therefore start at 21, yet its
obstruction at 29 is $10366$. This contradicts the first test.

## Annihilators at finite cutoffs

For a fixed lift $\xi$ of $7777$ through 28, the following classes
are nonzero, even modulo the sum of the indicated ordinary product
images. For each factor the source stem is reduced by its degree
and the four $Q$ indices are unchanged.

| Class in stem 161 | Factors excluded in sum |
|---|---|
| $\xi\in Q(18;19,26;27)$ | $\eta^2,\sigma$ |
| $\xi\in Q(19;20,27;28)$ | $2,\eta^2,\nu,\sigma$ |

To see this, use a universal stable Adams resolution $F^i S$ of
the sphere. The eight-step representative of $K$ lifts to a map
$k:S^{34}\to F^8 S$. The shifted operation is given by pulling
back along the eight resolution maps, then along $k$ without a
shift. For example, factor the chosen eight-step composite through
this tower inductively. Each square lifts because the next map
kills cohomology and the obstruction is a map into a generalized
Eilenberg–Mac Lane spectrum. Naturality of the one-step operation
along these squares gives the asserted formula on $Q$.

The map $k$ kills $\eta^2,\sigma$ already in $F^8 S$, and its
projection to $F^7 S$ also kills $2,\nu$.
Here are details of the tail checks.

* Absolutely $\eta^2\kappa=2\kappa=0$ by the
  [low-stem calculation](right.md).
  Also $\sigma\kappa=0$, since $h_3d_0=0$ and there is no higher
  group in stem 21. For the $\eta^2,\sigma$ products the absolute
  maps on stems 36 and 41 are injective from the tail starting at
  eight. Indeed in stems 37 and 42 through seven every class is
  permanent or already incoming. Likewise in stem 35 through six,
  which proves the required injection for doubling from the tail
  starting at seven in stem 34.
* The $\nu$ composite lifts off grade eight by triviality of
  $\nu$ in cohomology. In stem 37 at grades nine and higher, all
  entries die even in the tail starting at seven. Labels
  $227,234$ are second images from $215,226$, labels $246,253$
  have nonzero second differentials, and $262$ is the fourth image
  from $233$.

Apply eight shifts to the first row of the table or seven to the
second. On the latter use $k$ projected to step seven. For both rows use the same
representative starting at 25 through 28. Its seven-step pullback
starts at 32 through 35. At the eighth step one can use the
unshifted pullback of this representative before lifting off its
initial layer and extending one grade. Forgetting this last shift
recovers the original pullback through 34. Thus the two operations
give the same class on $[26,34]$, namely the image there of the
product computed on $[27,34]$. It equals $z$ and is nonzero.
Precomposing by any of the listed factors
commutes with the shifted resolution maps, then vanishes on the
final unshifted map by the tail checks. This proves the exclusions.

Run **python3 -B math/75-h/gk.py** for the
[chart and product checks](gk.py).

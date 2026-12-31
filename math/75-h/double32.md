# A doubling criterion for the ninth differential on the source itself

Write $T,U,V$ for the stable Lin layers in stems 195, 196, 197.
Use inclusive cutoffs and the hypotheses of the
[stable test](v.md). Write $\delta$ for the obstruction at
$T_{34}[3]$ to lifting $U_{25}[2]$ over grade 34. It is a
well-defined bit by [the lift through 33](at22.md) and
[page-nine survival](v.md). In particular, a connecting image
already at the source gives $\delta=0$.

There is a lift $x$ of $U_{25}[2]$ to $L[25,33]$ with
$2x=0$ through 31. For one such lift there is the equality
$$
       \boxed{\quad 2x|_{[25,32]}=\delta\, U_{32}[4]\quad}
$$
where the right side is the image of the terminal layer.
Moreover for **any** lift through 33 whose double vanishes
through 31, every terminal mask $b$ for that double at 32 satisfies
$$
                 [5]b=\delta .
$$
In particular $\delta=0$ if and only if some lift through 33
has double zero through 32. No assumption on the group structure
of the infinite tower is involved.

## A fourth differential distinguished by two products

The $g$ columns from $S(156,24)$ are $2,4,8,0,32$ and those
from $S(176,28)$ are $17,2,4,16,0,0$. Thus the image of $g^2$
at $U_{32}$ lies in the span of $2,4,16$. The staircase records
the two products from label 7075 to 10361 and on to 14819, and
a nonzero fourth differential from 14819 to 15442.

On each of the three units $2,4,16$ all second and third entries
are zero. Their fourth entries are supported on bit 4 at
$T_{36}$ except for a possible bit 1 from $U_{32}[4]$.
Here one takes representatives in the respective upward
closures, using only the tested direct intervals on the
complement of bit 4. The second image of $U_{34}[1]$ is
$T_{36}[4]$. Therefore that exceptional entry is **one**.
This uses the location of the fourth arrow inside the product
image, without identifying the full staircase basis.

## Comparing the double with the doubled obstruction

Let $x$ be any lift as in the universal statement. Represent
$2x$ on $L[32,33]$ with initial symbol $b$. Its connecting
class on $L[34,36]$ is twice that of $x$ by naturality.
The latter, before doubling, has symbol $\delta T_{34}[3]$.
Indeed its second column must vanish, and the two second
columns are both 8. Its double can be represented at 36
by $\delta T_{36}[20]$. To see this use the Moore extension
through 35 with zero auxiliary input at 34. The first
$Sq^1$ columns at 34 and 35 vanish and the second $Sq^1$
columns from 34 are 4 and 16. This makes the result independent
of changes at 35.

Correct the representative of $2x$ on $[32,33]$ through 35
to have exactly this obstruction at 36. This is possible
by exactness for $[34,35]\subset[34,36]$ in the sense of
restriction. Denote the bits at $U_{33}[1,4]$ by $j,k$.
The [joint projection](../42-two-obstructions/) including
every allowed input through 35 now gives
$$
 \begin{array}{c|c|c}
  &\text{row}&\text{value}\\ \hline
 T_{35}[4]&b_1+j+k&0\\
 T_{36}[1]&b_1+b_4+j&0\\
 T_{36}[16]&b_1+k&\delta .
 \end{array}
$$
Adding proves $b_1+b_4=\delta$. It also proves that this
row vanishes on **all** connecting changes from grades 25
through 31, by the same argument starting with the zero class.
In particular $U_{32}[4]$ is nonzero in $L[25,32]$.


## A choice with $b_1=0$

Here is a construction in a single signed window. Prescribe
$$
     U_{25}[2],\quad U_{26}[4],\quad U_{27}[2],\quad U_{28}[1]
$$
with coefficients $1,1,a,1$. The only nonzero obstructions
through 30 from these four columns in order are
$$
 \begin{array}{c|cccc}
 T_{29}[16]&1&1&0&0\\
 T_{29}[32]&a&0&1&0\\
 T_{30}[2]&1&0&0&1\\
 T_{30}[8]&a&0&1&0 .
 \end{array}
$$
These define the local bit $a$. They all cancel. On the tests
$T_{31}[1,8],T_{32}[1,2,8],T_{33}[1,2]$ the indicated sum
also vanishes. These are individual unit tests. They are read
in the [upward closure](../60-targets15/#reading-the-signed-rows)
of the inputs, so there are no unspecified contributions to
these direct rows.

Clear $T_{31}[2,4]$ by $U_{29}[4,8]$ respectively and
$T_{32}[4]$ by $U_{30}[1]$. For $T_{33}[4]$ use the sum
of $U_{28}[16]$ and both of those changes at 29. Indeed
the first of the three contributes 6 at 31 and zero at 32.
Clear $T_{33}[8,16]$ by $U_{31}[1,2]$. Each change can
be formed separately in its own upward closure. In particular
all of them miss the zero tests above. This defines $x$.

For the double use the [Moore test with fixed bottom](../73-doubles/#the-test-for-every-lift-from-28).
Keep all the inputs and changes just used, and use $V_{25}[1]$
on top. The only possible obstructions through 31, apart from
the four rows specified below, are
$$
 \begin{array}{c|c}
 U_{28}[2]&1+1\\
 U_{29}[4]&a+a\\
 U_{30}[1]&1+1\\
 U_{31}[2]&(1+a)+a+1.
 \end{array}
$$
All vanish. In the last row $1+a$ is the sum of the entries on
the first two prescribed bottom cells. At $U_{29}[16]$ use
$V_{27}[1]$ to clear the obstruction. At $U_{30}[2]$ use
$V_{26}[8]$. At $U_{31}[4,8]$ use $V_{29}[1],V_{27}[16]$
respectively. These corrections are available as changes in
the top cell. Each has no earlier obstruction and the corrections
for 29 and 30 do not affect the listed tests at 31. No formula
for a nondirect obstruction being canceled is needed.

The two rows $U_{30}[2],U_{32}[1]$ are identical.
They see only the bottom change $U_{29}[8]$ and the top
inputs $V_{25}[1],V_{26}[8]$, with coefficients $1,c,1$
for a common $c$. This is a simultaneous direct projection,
so the second row vanishes after the first is cleared.
In these arguments one works in the upward closure of all
the listed inputs. At every direct test in this closure,
no other input arising in the course of lifting can contribute,
since that would require a longer interval. The given bottom
in the closure may be retained throughout by homotopy extension.
Thus the top obstruction at 32 has $b_1=0$.

## Removing the other units

The connecting lift from $V_{30}[4]$ gives $U_{32}[16]$.
The one from $V_{28}[2]$ gives $U_{32}[8]$ modulo 16.
Finally $V_{27}[2]$ has all earlier entries zero and gives
$U_{32}[2]$ modulo 4. All three use only direct intervals
from the specified unit, and the last ambiguity is zero
by the universal row for connecting images. In particular
this proves the additional differential
$$
           d_5 V_{27}[2]=U_{32}[2]
$$
on the actual fifth page. Indeed no cell in stem 197 from
28 through 31 even precedes that target unit. The connecting
lift supplies survival of the target, and the obstruction modulo
all shorter incoming columns is nonzero. Consequently the
proposed source cannot be an earlier boundary either. This
finishes the proof of the equality for $2x$.


## Further columns in the same diagram

The entry from $V_{27}[2]$ to $U_{32}[4]$ just proved zero
also occurs in nine other columns. The table gives each input,
the entire attainable obstruction five grades later, and
the bit on which that common zero occurs. For each input
there is no reached obstruction cell through the preceding
grade. The three numbers in the first column are stem, grade
and unit. The output stem is one lower.

| Input | Obstruction | Common zero | Nonzero on page five proved here |
|---|---:|---:|---|
| 167,21,2 | 1 | 2 | yes |
| 172,22,1 | 9 | 2 | yes |
| 177,23,1 | 2 | 4 | yes |
| 182,24,1 | 1 | 2 | yes |
| 187,25,1 | 1 | 2 | |
| 192,26,1 | 17 | 2 | |
| 197,27,2 | 2 | 4 | yes |
| 202,28,1 | 1 | 2 | |
| 207,29,1 | 4 | 8 | |
| 212,30,1 | 2 | 4 | |

For the five marked rows no later source of the same stem
precedes the lowest unit in the displayed obstruction.
These give five nonzero fifth differentials. In particular
one can discard the last ambiguity on the row at stem 197
without assuming a survival or vanishing from an unmarked
chart entry.

## Verification

Run `python3 -B math/75-h/double32.py` from the repository root.
The [driver](double32.py) uses [the signed test](double32.hpp)
and the [common placements](../../A_28.md#a28translation).
Use stems 160 through 216, grades 11 through 36, primary
width 21 and widths $19,18,16,14,12,10,9,8,7,6,5$. The
right endpoint is 198 for starts before 16, 205 for starts
from 16 to 18 and 216 thereafter. The driver applies the
[endpoint check](bthird.md#a-window-with-two-right-endpoints).
It uses the changes of [the sphere window](bthird.py) and
does not insert chart equations into the signed solve.

The [191 extra columns](lin-216-19.gz) in stems 210 through
216 on grades 19 to 23 re-encode Weinan Lin's
[resolution data](https://zenodo.org/records/7865526)
under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Use the [same convention](g212.md#data-and-verification) and
omit the entering primary column at 19. At 23 these rows fill
the previously omitted first columns. The checker includes the
index comparisons and primary square through degree 22.

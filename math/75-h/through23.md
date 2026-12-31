# The stable source at filtration 23 lifts through 33

Use the [stable tower and signed hypotheses](v.md), with the
[three basis changes](moore.md) in stem 195. Write $X_s=S(196,s)$
and $T_s=S(195,s)$. There is a class on the stable relative interval
$L[23,33]$ with initial symbol $X_{23}[4]$. Thus this candidate
for a differential to $z=T_{34}[3]$ cannot be excluded by an
earlier outgoing test.

Prescribe the following seven inputs in their common upward closure
in [one signed diagram](through23.hpp). Test on all $T$ outputs
through 30 except units $1,2,16$ at 30. Include also unit 1 at 32.
Here are all possibly nonzero rows. The letters $a,b,c,d,e$ denote
bits, using the same bit at each occurrence.

| Output | $23[4]$ | $25[1]$ | $26[1]$ | $26[4]$ | $26[16]$ | $27[2]$ | $27[8]$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $T_{27}[2]$ | $a$ | 1 | 0 | 0 | 0 | 0 | 0 |
| $T_{29}[1]$ | $b$ | 0 | 1 | 0 | 0 | 0 | 0 |
| $T_{29}[16]$ | $c$ | 0 | 0 | 1 | 0 | 0 | 0 |
| $T_{29}[32]$ | $d$ | 0 | 0 | 0 | 0 | 1 | 1 |
| $T_{30}[4]$ | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| $T_{30}[8]$ | $1+d$ | 0 | 0 | 0 | 0 | 1 | 0 |
| $T_{32}[1]$ | $c+e$ | 0 | 0 | 1 | $e$ | 0 | 0 |

The prescribed inputs and reached test cells form separate
antichains, no tested output precedes an input, and each interval
across is direct or empty. The coefficients
$$
                      1,a,b,c,1,1+d,1
$$
annul every row. Thus by the [joint projection](../42-two-obstructions/)
we get a lift through 29 with the stated tests zero. Units
$2,16$ at 30 are second images from $X_{28}[1,4]$ respectively.
Unit 1 there is the third image of $X_{27}[1]$. Indeed
[the two independent third images](v.md#reducing-the-sources-at-26-and-27)
prove nonvanishing modulo second images on that unit of the source,
and its only possible third entry is on unit 1. Thus we can extend
through 30. None of the three changes affects the test at 32.
No $X$ input from 27 through 31 and no $T$ cell at 30 or 31
precedes the tested bit.

Now use [the late corrections](at22.md#a-lift-of-the-proposed-source-through-33).
The second images from 29 clear layer 31. At 32 only unit 4 can
remain, removed by a second image from 30. At 33 all remaining
possibilities are removable by corrections from 28 or later.
This proves the lift.

Consequently if the [ninth obstruction](ninth_four.md) is zero,
then for sources starting at 23 or later the remaining obstruction
at 34 is a single well-defined bit times $z$, read on this lift.
Indeed two choices differ by a class from 24. The [lift by
eta](moore.md), the reduction of later symbols in [the stable
test](v.md), and vanishing of the ninth obstruction show that all
such changes extend through 34. The second kernel at 34 is the
line on $z$. This argument does not decide the bit.

Run from the repository root with assertions enabled.

    python3 -B math/75-h/through23.py

## Primary data and placement

The [driver](stable209.py) extends [the stable calculation](estables.md)
to stems 170 through 209 and grades 19 through 38. It retains the
same primary limit, basis changes and ordering within grades. Use
widths $19,18,16,14,12,10,8,7,6,5,4,3$ and the
[common placement comparison](../../A_28.md#a28translation).
No chart equations are inserted.

The [490 additional rows](lin-209.json.gz) are a truncated
re-encoding of Weinan Lin's [resolution data](https://zenodo.org/records/7865526),
licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Use the [same extraction](estables.md#primary-input-and-reconstruction)
on the sphere CSV, retaining exactly the rows with $199\le n\le209$
and $19\le s\le38$ for which $n>205$ or $s>36$. Keep no terms on
the bottom grade 19. As before, store terms of degrees at most 21
ordered by degree and then by the local index of the predecessor.
For example at grade 19 the four new stems have $6,5,4,6$ generators
and their indices at fixed filtration run from 412 through 432.
The driver checks continuity of the filtration indices, all 332
overlaps with the [higher strip](lin-high.json.gz), and the primary
square through degree 22 on every new row with grade at least 21.

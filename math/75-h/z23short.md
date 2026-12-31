# A fifth obstruction equivalent to the filtration-30 test from 23

Write $U(n,s)$ for an ordinary three-sphere layer in **absolute**
degree $n$. Let $\alpha=z_{23}$ be the
[coefficient from grade 23](../70-grade21/#the-common-projection-at-26-and-30).
In each row below, the specified symbol lifts through the layer
preceding the target. The last column gives an attainable obstruction
at the target. The bit tested in the next-to-last column has value
$\alpha$ for **every** lift to that preceding layer.

| Initial symbol | Target | Test | Attainable obstruction |
|---|---|---|---|
| $U(196,25)[3]$ | $U(195,30)$ | 4 | $14\alpha$ |
| $U(189,23)[1]$ | $U(188,29)$ | 4 | $4\alpha$ |
| $U(188,23)[6]$ | $U(187,30)$ | 8 | $8\alpha$ |
| $U(195,23)[6]$ | $U(194,28)$ | 2 | $2\alpha$ |
| $U(194,23)[2]$ | $U(193,29)$ | 4 | $22\alpha$ |

In particular the five raw lifting problems have the same answer.
Failure of any one of them implies $S_{30}=0$ by
[the incoming test](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30).
If all five lift, this particular incoming test vanishes. This
does not decide the other incoming sources or halves. No initial
symbol is assumed to be free of earlier incoming images.

## Proof

Use a single signed diagram with the
[common placement comparison](../../A_28.md#a28translation).
Use $D(i,j)$ for its direct scalar entry from $i$ to $j$, extended
linearly on sums of units. In the row from degree 189 take inputs
$U(189,23)[1]$ and $U(189,24)[2]$. The only reached targets
through grade 29 are $U(188,29)[4,16]$. The columns are
$(a,1),(0,1)$ and every later change misses bit 4.
Here and below later changes include all possible input units
after the prescribed initial grade. Thus $a=\alpha$ by the raw
test of §70. This identifies the coefficient by an obstruction of
a relative class. There is no identification of the free signed
coordinates of two calculations.

For the first row abbreviate the two degrees by $U_s,T_s$.
The sum of the two initial columns for $U_{25}[3]$ is zero
before 30. Its four entries at grade 30 are
$$
                        (1,1+a,a,a).
$$
The input $U_{28}[1]$ adds $(1,1,0,0)$ there and nothing earlier.
For an arbitrary lift, the test $T_{28}[4]$ first forces the unit
$U_{26}[1]$ to have coefficient zero. No remaining change affects
$T_{30}[4]$. This proves the first row, including its claimed
representative.

For the row from degree 188 write $B_s,D_s$ for degrees 188 and 187.
On the initial mask $B_{23}[6]$ the only possible nonzero outputs
through 30 are
$$
               D_{29}[1],\quad D_{30}[2,4,8].
$$
The last entry is $a$. Use $B_{26}[1]$ to clear the first
entry, possibly changing bits 2 and 4 at 30. The remaining
two corrections $B_{27}[2]$ and $B_{28}[1]$ have just the
single entries $D_{30}[4]$ and $D_{30}[2]$, respectively.
For arbitrary lifts the following successive tests force the
indicated input coefficients to vanish after the previous
zeros have been imposed.

| Test | Input |
|---|---|
| $D_{27}[4]$ | $B_{25}[4]$ |
| $D_{27}[16]$ | $B_{24}[1]$ |
| $D_{26}[2]$ | $B_{24}[2]$ |
| $D_{28}[1]$ | $B_{25}[1]$ |

No other change affects $D_{30}[8]$.

For degree 195 take the units 2 and 4 at 23 and 4 at 24.
Their sum has no obstruction before 28. There only bits 2
and 4 remain, with the former equal to $a$. The third
column on unit 2 at 25 is precisely 4, with no earlier
obstruction. No change at 24 or later hits the test 2 at 28.

For degree 194 take the initial unit 2 together with units
1 and 2 at 25. Their sum has no earlier obstruction and
the three entries on 2, 4 and 16 at 29 all equal $a$,
with every other entry zero. On an arbitrary lift test
$U(193,26)[8]$ first. It reads just the bit 4 at $U(194,24)$.
No remaining change after the initial layer reaches bit 4
at $U(193,29)$.

In each construction, consider the upward closure of the
prescribed and correcting inputs. In that closure all reached
obstruction cells through the target are included in the check.
The contributing inputs and reached outputs are separate
antichains, with only direct or empty intervals across. Hence one
can prescribe the inputs and lift by the
[common projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
For the necessity assertions one uses the same rule in the
downward closure of the indicated tests with all later input
units allowed. Each input used in these tests has no predecessor
among the allowed inputs. The extra four tests in degree 188
are read together with the bit 8 obstruction, so the same
corrections are used throughout.

## Reproduction

Run `python3 -B math/75-h/z23short.py` at the repository root.
The [checker](z23short.hpp) uses the [ordinary data](h30sigma.py)
in stems 173 through 214 and grades 17 through 36. It retains
operation degree 27 for the primary matrix and widths
$24,22,20,18,16,14,12$ through gap seven. The identities of
direct entries use ordinary substitution of the signed pivots.

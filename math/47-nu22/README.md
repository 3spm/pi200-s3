# A joint test at grades 13 and 21

Keep the tower, finite-source, convergence and signed comparison
hypotheses of [the tests at 20](../44-doubling/nu20.md) and the
[grade model](../../data/baseline_787/transfer/jumps.py). Write
$U(n,s)$ for the ordinary layer of stem $n$ at grade $s$, and use
$N,L,X,Z,V,D$ for stems $188,189,200,201,203,204$ respectively.
Brackets on a layer give a binary mask. Put $e=c_{21}+i_{21}$.
We will prove
$$
\begin{aligned}
 e &\le 1+I_{12}+I_{13},\\
 e &\le a_{13}+I_{12}+I_{13}-2,\\
 e+z_{12} &\le a_{14}+I_{12}+I_{13}+I_{14}-1,\\
 e+z_{12} &\le a_{13}+a_{14}+I_{12}+I_{13}+I_{14}-4 .
\end{aligned}
$$
The point of the last three bounds is that a loss needed to erase
the test at 21 cannot also be charged against particular split tests
at 13 and 14.

## Lifts in stem 189

We need the following symbols, with the indicated starting grades,
to lift through 20 in stem 189.

| Grade | Symbols | Grade through which the double must vanish |
|---:|---|---:|
| 13 | 2 and 4 | 16 |
| 14 | 8, 16 and 32 | 16 |
| 16 | 516 | 17 |

For the first two rows use the following common antichain of inputs.
$$
\begin{array}{c|cccccccccc}
 &x&y&u&w&v&r&t&j_1&j_2&j_3\\ \hline
 \text{grade}&13&13&14&15&16&16&16&14&14&14\\
 \text{mask}&2&4&2&8&32&4&128&8&16&32
\end{array}
$$
Take its upward closure through grade 20, omitting the three maximal
cells in $N_{20}$ with masks $4,8,16$. All remaining stem-188 cells
in this closure are incomparable, and all their intervals from the
inputs are direct or empty. Thus the [two-layer argument](../44-doubling/sigma20.md#a-partial-lift-in-stem-189)
applies. The [signed calculation](check.hpp) gives the following
information on the direct matrix.

* Each of $x,y+u,w,v,r,t,j_1,j_2,j_3$ has all outputs zero except
  possibly on the four rows in the table below.
* The last four corrections have the following columns in the stated
  order. Stars denote arbitrary entries.

| Target | $v$ | $w$ | $t$ | $r$ |
|---|---:|---:|---:|---:|
| $N_{18}[8]$ | 1 | 0 | 0 | 0 |
| $N_{20}[1]$ | * | 1 | 0 | 0 |
| $N_{19}[64]$ | * | * | 1 | 0 |
| $N_{19}[4]$ | * | * | 1 | 1 |

This triangular matrix allows a simultaneous solution for each of
$x,y+u,j_1,j_2,j_3$. For the last three, the first two entries
already vanish, so only corrections at grade 16 are needed. Work
in the upward closure of just the inputs used for each solution.
All other retained cells in the closure have zero obstruction group.
Thus there is a lift through 19 whose obstruction at 20 lies in
$\langle4,8,16\rangle$.

Every such obstruction is the symbol of a connecting class which
extends on the tail. On $N_{20}$ the [test at $U(187,23)[4]$](target.hpp)
reads $[1]+[8]$ with no change from $N_{21}$. Hence bit 8 is zero.
The inputs $a=L_{16}[1]$ and $b=L_{17}[1]$ lift through 19 and
their columns at 20 are $4+\epsilon16$ and $16$. Subtract these
corrections to finish the lifts. For the last row of the first
table take $r+L_{16}[512]$. The two inputs give identical columns
through 20 except possibly on $N_{20}[16]$, so use $b$ again.
These assertions use the second antichain in the signed calculation.

Through grade 16 the only additional stem-189 cells above the
first antichain are among $L_{15}[64]$ and $L_{16}[8]$. The double
vanishes on the antichain and is therefore supported on these two
cells in its complement. Both vanish in the interval starting at 13
by [the two connecting representatives](../46-nu/#the-moore-condition-through-16).
For the lifts starting at 14 there are no additional such cells,
as checked directly. Corrections starting at 16 have double zero
through that grade. Finally $h_0$ on $L_{16}[516]$ is zero, so
the last lift has double zero through 17.

## The pinch term

For $j=17,18$ every $q\in\pi_{189}[j,22]$ satisfies
$q\sigma^2=0$ in that interval. As in [the two products through
20](../44-doubling/sigma20.md#a-pinch-term-killed-by-two-σ-products),
$q\sigma$ starts at 19 on the line $U(196,19)[2]$. This also holds
for $j=18$ by the primary product alone.

The signed calculation gives $d_3 U(197,16)[2]=U(196,19)[2]$
directly. Take its connecting representative in $[j,22]$, using a
lift of the input through $j-1$. Its product by $\sigma$ vanishes
in the same interval. Indeed the product on that earlier lift is zero
through $j-1$. It raises filtration, and for $j=18$ the additional
primary column at grade 17 is zero. Now apply naturality of the
connecting map. Consequently we can subtract this representative
before the second product and start the remaining class at 20.
All primary $\sigma$ columns on $U(196,20)$ are zero, as are the
[three hidden columns](verify.py). Thus its product starts at 22
with symbol in $\sigma U(196,21)=\langle16\rangle$. This line
vanishes by $d_2D_{20}[1]=V_{22}[16]$. This proves the assertion
including the earlier-layer ambiguity.

## Moore products through 22

Take each lift above through 20. On restricting through $j-1$, with
$j=17$ in the first two rows and $j=18$ in the last, choose a Moore
extension $m$ on $P_{190}=S^{189}\cup_2 e^{190}$. Its connecting
map on $P_{189}$ to $[j,22]$ restricts on the bottom to the image
of the obstruction in $\pi_{188}[21,22]$. The latter has initial
symbol with bit 1 zero, since $d_2$ to $U(187,23)[2]$ reads that bit
and the connecting class extends. The primary $h_0$ column at
$N_{21}$ is zero. Hence this obstruction extends over $P_{189}$
in $[21,22]$.

Compose the extension with the [Moore lift of $\sigma^2$](../44-doubling/sigma20.md#comparing-the-connecting-classes).
By the $H_{16}$ columns this lands at 22 on the line 16, already
zero after mapping to $[j,22]$. The difference between the two
Moore maps to $[j,22]$ is a pinch term, killed after composition
by the preceding calculation. Naturality now gives a lift of the
product of $m$ with the suspended Moore lift through 22. The leading
$H_{16}$ columns give the following symbols.

| Input | Output |
|---|---|
| $L_{13}[2], L_{13}[4]$ | $D_{14}[32], D_{14}[8]$ |
| $L_{14}[8], L_{14}[16], L_{14}[32]$ | $D_{15}[4], D_{15}[24], D_{15}[16]$ |
| $L_{16}[516]$ | $D_{17}[11]$ |

Each product raises filtration and the leading symbol is unambiguous
by minimality. The extra grade in the Moore condition for the last
row ensures that the prescribed symbol at 17 is retained.

## The obstruction at 22

A partial lift in stem 204 starting at 15 and lifting through 21
has bit 8 zero in its obstruction at $V_{22}$. First, the
[two direct rows at grade 18](../44-doubling/nu20.md#three-scalar-coordinates)
require bits 1 and 2 of its initial symbol to be zero. Here the
coefficient $p_{1011}+p_{1012}$ is one by the
[degree-73 calculation](../31-prime2-degree73/). The other three
directions lift through 22 by the middle row of the preceding table.
Subtract their lifts. The resulting class starts at 16 with unchanged
obstruction.

For such a start the [signed check](target.hpp) leaves just one
possible input to the tested cell, $D_{17}[1]$, with interval direct
or empty. In the downward closure of $V_{22}[8]$, null the projection
away from the upward closure of this input. This is possible through
21 because every removed factor has zero $\pi_{204}$. If the
interval is direct, the tested bit is thus a fixed scalar times a
coordinate at $D_{17}[1]$. Apply this calculation to the lift of
$D_{17}[11]$ from the last row of the table. Its coordinate is one.
Indeed it starts at 17 and one can take the null zero at 16. Its
obstruction vanishes, so the scalar is zero. This proves the claim.

## Counting a loss at most once

Take raw representatives of doubles at grade 21, including incoming
boundaries. Their symbol space has dimension $e$ since there are no
prepaid boundaries at this grade. It lies in the three-dimensional
third kernel, with no literal 8 by [the obstruction through 27](../42-two-obstructions/).
On this kernel the test $[1]$ is nonzero. In fact the
[third columns](../34-doubling/#adding-the-primary-test-in-filtration-21)
on 1 and 32 are 8 and 16 modulo 4. The third column on 4 has bit
8 one by the [signed row at grade 24](../42-two-obstructions/check.hpp),
so some $4+1+\epsilon32$ is a third cycle. Since the kernel of
the test contains 8, we have $e\le2$, and $e=2$ requires a
representative whose bit 1 is one.

Suppose $e=2$ and $I_{12}=0$. We show that **no raw final cycle
in $Z_{13}$ has bit 1 one**. Otherwise its $\nu$ product starts at
14 on $24$ or $16$ by the [primary columns](../44-doubling/nu20.md#keeping-the-ambiguity-at-14).
Together with the lifts of 8 and 32 this would lift the entire
space $\langle8,16,32\rangle$ through 22.

To see the contradiction use the representative at 21 just found.
Normalize its half and take the [extension over the cone of
$\nu$](../39-nu/#extending-a-normalized-half). The bottom agrees
with the representative in $[13,21]$ since $I_{12}=0$ and the two
second columns at 12 are zero. Extend the agreement through 22 by
a last-layer correction as in [the relative obstruction argument](../39-nu/#the-obstruction-to-matching-a-relative-lift).
The null on the bottom through 20 now gives a top class through 20
whose obstruction in $[21,22]$ is, up to sign, the product of the
representative with $\nu$. The primary $\nu$ columns at $X_{21}$
are $24,16,0,0,0,0$. Thus this class lifts through 21 and its
obstruction at 22 has bit 8 one.

The [initial symbol argument](../44-doubling/nu20.md#keeping-the-ambiguity-at-14)
is unchanged. The top class starts at 14 with symbol in
$\langle8,16,32\rangle$, contributed by the extension and by the
primary product on $Z_{13}$. Subtract the hypothesized lift of
that symbol through 22. The result starts at 15, contradicting
the obstruction test. This proves the asserted absence of bit 1.

Consequently in this case $I_{13}\ge1$, and restricting the raw final
cycles to $\langle2,4,32\rangle$ in $Z_{13}$ costs at most $I_{13}-1$
dimensions. The same holds on $\langle2,4\rangle$. Apply
[the split tests at 13 and 14](../44-doubling/#a-zero-first-symbol-at-13)
on precisely these subspaces. In
$$
 a_{13}+I_{13}\ge3,\quad a_{14}+I_{13}+I_{14}\ge 2+z_{12},\quad
 a_{13}+a_{14}+I_{13}+I_{14}\ge5+z_{12}
$$
we may therefore replace $I_{13}$ by $I_{13}-1$ whenever $e=2$
and $I_{12}=0$. In all other cases $e-I_{12}\le1$ and the original
bounds suffice. This proves the four claimed inequalities.

## Replay

The calculations run in two overlapping windows. The comparison
inputs and the obstruction test need no shared choice of signed
coordinates. They meet at the statements about lifts and raw
symbols in the ordinary chart.

    python3 -B math/45-no15/replay.py
    python3 -B math/42-two-obstructions/replay.py
    python3 -B math/44-doubling/verify.py ARCHIVE
    python3 -B math/47-nu22/verify.py ARCHIVE
    python3 -B data/bounds_current.py

Here ARCHIVE is the extracted archive/pre-simplify tree. The
[new grade rows](verify.py) apply to the [251-pair checkpoint](../../data/duals_sigma12.json).

Combining these rows gives $a+b\ge4$, $a\ge b+2$ and $b\le10$,
leaving [238 candidates](../../data/duals_nu22.json). The next
[projection at grade 18](../48-grade18/) improves all three bounds.

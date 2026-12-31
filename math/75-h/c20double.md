# A common doubling test for the earlier five-sphere sources

Use the stable and filtered comparison hypotheses of the
[page-nine test](v.md) and the [doubling calculation](double32.md).
Use $L$ for the stable tower, $C$ for the five-sphere, and
$D,R,T,U,V$ for the stable Lin layers in stems $192,193,195,196,197$.
All endpoints are inclusive.

Suppose a class $s$ in stem 196 through 33 has restriction on
$L[16,22]$ representable from 21 with symbol zero or $U_{21}[16]$.
It suffices that this hold after adjoining down to grade 16.
Write $d$ for its obstruction at 34, in units of $T_{34}[3]$.
This is the only possible obstruction since it is a second cycle.
Then on $L[16,33]$
$$
     2s|_{31}=0,\qquad
     2s|_{32}=U_{32}[b],\qquad [5]b=d
$$
for every terminal representative $b$ of the double. The mask
can be taken to be zero, 1, 4 or 5. In particular $d=1$ forces
the double to be **nonzero already through 32**.

This applies to the stabilization of every degree-201 class on
$C[19,33]$ by the [initial reduction from 19](c19stable.md).
In particular it applies to **both** remaining boundary masks
24 and 30 for a source of $Hv$ from 20. For such a source the
stable image has order four through 32. The nonzero double
persists on adjoining **all** earlier layers. The conclusion is a
necessary condition, with no assertion that such a source exists.

## Removing the double of the initial stable product

Take the [partial stable product](hnu21.md) with lower factor
$z\in\pi_{193}L[19,28]$ beginning on $R_{19}[1]$. Choose the lift
in the window of the [signed check](c20double.hpp). Use
$R_{19}[1],R_{22}[1]$ and the two correcting inputs
$R_{22}[4],R_{24}[4]$. The same direct rows as in that construction
give the lift. In detail, the first two columns agree except
possibly at $D_{24}[8],D_{26}[8],D_{28}[4]$. The correcting
columns are the first two of these units. The last unit has
nonzero second differential, so it cannot be the only obstruction
left at 28.

For the double through 24 use the Moore source with this bottom
and zero auxiliary input. In the upward closure of the prescribed
inputs all bottom and top obstruction cells through 24 are
incomparable, and all cross intervals are empty or direct.
The only nonzero $Sq^1$ entry into stem 193 through 24 is
$$
                  R_{22}[1]\longrightarrow R_{24}[2].
$$
Thus $2z$ through 24 is the terminal symbol $R_{24}[2]$.
This is also the right $\eta$ product of a lift of $D_{23}[2]$ through 25, restricted to 24, by the
primary column. Such a lift exists since the second column of
$D_{23}[2]$ is zero. Consequently
$$
                    2(z\nu)=0\quad\text{on }L[19,25].
$$
Indeed the difference of $2z$ and this $\eta$ product through
25 is supported on the elementary layer 25. Precomposing by
$\nu$ kills that difference, and $\eta\nu=0$ on the suspended
source.

Subtract a multiple of $z\nu$ through 29 to make the difference
start at 23. The agreement through 22 is on adjoining 16 by the
[low product](hnu21.md#the-low-product). Its test uses only
the initial symbol of $z$, allowing all later changes.
At 23 remove unit 8 by the second image from 21 and exclude
units 1 and 2 by the [source reduction](v.md#the-next-three-possible-sources).
This uses only the lift through 27 of the difference.
On the remaining unit 4 both $Sq^1$ rows through 25 are zero.
The bottom second column is zero as well. The Moore test with
zero auxiliary input at 23 therefore gives zero double through 25
for one lift of this symbol. All other changes start at 24, where
the sole nonzero primary double is $U_{24}[16]\mapsto U_{25}[8]$,
a second image from $V_{23}[2]$. This proves the vanishing
through 25 for $2s$.

## Every later correction through 31

The double $2s$ lifts through 35. Indeed it lifts through 34,
and on $[34,35]$ its obstruction is twice a lift of
$dT_{34}[3]$, zero by the primary doubling column.
Lift $2s$ off 25 with this extension retained, using exactness
of the relative interval sequence. The [page-nine reduction](v.md#reducing-the-sources-at-26-and-27)
then removes every symbol from 26 through 28 by connecting
classes from 24 or later. In this argument we only require
the lift through 33.

At 29 the second columns exclude units 4 and 8. The direct test
$T_{33}[2]$ excludes unit 1. At 30 the second column excludes
unit 1 and at 31 it excludes both units 1 and 2. The following
columns remove every remaining symbol, in order of the target
grade. Each source has zero earlier obstruction, and the entire
column shown is attainable in its upward closure.

| Source | Target |
|---|---|
| $V_{25}[8]$ | $U_{29}[2]$ |
| $V_{27}[1]$ | $U_{29}[16]$ |
| $V_{26}[8]$ | $U_{30}[2]$ |
| $V_{29}[1]$ | $U_{31}[4]$ |
| $V_{27}[16]$ | $U_{31}[8]$ |

This gives the claimed support at 32. Units 2, 8 and 16 there
can be cleared by the [three connecting images](double32.md#removing-the-other-units).

## Why the last test persists

Take any representative at 32. Extend it through 33 to represent
the double there, using exactness and retaining that symbol.
Its connecting class on $[34,36]$ equals twice that of $s$.
The calculation of the [doubled obstruction](double32.md#comparing-the-double-with-the-doubled-obstruction)
uses only the representative from 32, and therefore applies without
a lower bound of 25 on the original start. The three rows on
$T_{35}[4],T_{36}[1],T_{36}[16]$ give $[5]b=d$. Applying the
same calculation to the zero class shows that **every** earlier
connecting change preserves this bit, including from grades
below 16. Finally $4s$ is zero through 32 since a terminal symbol
is elementary. This proves the order assertion. For a source of
$Hv$ the obstruction bit is one by [the primary comparison](v.md).

Run `python3 -B math/75-h/double32.py` for the new rows, in the
same window and coordinates as the [doubling criterion](double32.md).

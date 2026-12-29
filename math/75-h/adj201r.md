# A common Moore obstruction fixes the coefficient at 31

Use the [ordinary window through 34](u.md) with its indicated
minimal basis. Write $V,T,Y$ for stems $197,198,199$.
For inputs in the same stem as an output, $D$ reads the direct
$Sq^1$ entry, zero for an empty interval. In that window we have
$$
 \boxed{r=D(V_{26}[1],V_{31}[2])=D(T_{28}[1],T_{33}[4])=0.}
$$
We transfer a relative Moore class, including its two coordinates
of obstruction in the next layer. No values of individual higher
operations need to be identified across windows.

## A prescribed pair of coordinates

Let $M=S^{198}\cup_2 e^{199}$ and write $P[i,j]$ for the ordinary
minimal relative tower with both endpoints included. In the
ordinary minimal basis there exists
$$
               m:M\longrightarrow P[28,32]
$$
with bottom $T_{28}[1]$ and zero top in the initial layer, such
that the obstruction to extending through layer 33 has
$$
                   V_{33}[1]=1,\qquad T_{33}[4]=0.             \tag{1}
$$
Here the first test reads the bottom of the Moore space and the
second reads the top. In particular the bottom need not lift
through 33. We retain the **full layer** of obstruction in the
fixed GEM coordinates when comparing the two calculations.
Each factor reads a unique mod-two cohomology class of $M$.
We use the [finite stable replacement and primary changes of basis](../23-prime2-compression/compression.md#stable-layers)
of the common ordinary resolution of [§73](../73-doubles/).
One can fix this replacement on the whole larger range first,
restricting its primary matrices for each signed calculation. The
changes at $X_{21},X_{23}$ are below the relative start and the
change at $Y_{28}$ is common to both. In particular both calculations
use the same projection onto the two layer-33 factors, including
on a Moore source.

For the construction, begin with bottom inputs $T_{28}[1],T_{30}[8]$
and top input $Y_{29}[2]$. Allow three additional top inputs
$Y_{29}[1],Y_{30}[4],Y_{30}[8]$. Test all $V,T$ outputs through
32 and the two cells of (1). These are exactly the obstruction
stems for maps from $M$, with $Sq^1$ on the bottom-to-top entries
and the scalar on the two diagonal blocks.

The [small signed calculation](adj201r-lift.hpp) verifies that
the sum of the three initial columns vanishes through 32 outside
the three top coordinates $T_{32}[1,4,8]$ and has the values (1).
The three additional columns vanish on all the same coordinates,
including (1), and give $5,4,8$ at $T_{32}$. Thus the three
remaining coordinates can be canceled.

To realize these choices, take the upward closure of the six
allowed input cells. They form an antichain. The reached tests
also form an antichain and every interval across is direct or
empty. Within that closure the reached tests therefore have only
input cells as strict predecessors. Prescribe the six coordinates
just chosen, including any zeros. By the
[common projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
the obstruction at each reached test is exactly its indicated
column sum. Other cells through 32 have zero obstruction group.
This constructs a lift with the two specified tests, which maps
to the required relative class.

## Reading the same class through 34

In the window of [the eleventh differential](u.md), allow the
prescribed bottom $T_{28}[1]$ and every correction through 32
in both input stems. Project to $V_{31}[4],V_{33}[1],T_{33}[4]$.
The [joint check](adj201r.hpp) gives the following columns, with
all other columns zero.
$$
\begin{array}{c|ccc}
 & T_{28}[1] & T_{29}[1] & T_{30}[1]\\\hline
 V_{31}[4]&0&1&0\\
 V_{33}[1]&1&0&1\\
 T_{33}[4]&r&1&1
\end{array}
$$
It checks also that the first entry in the last row agrees with
the stated entry between the $V$ cells. Again the contributing
inputs and tested outputs are antichains with only direct or empty
intervals across, so the three rows use the same corrections.
The first row vanishes since $m$ lifts through 32. The second is
one by (1). These two facts force both displayed corrections to
be zero. The last row is therefore $r$ and is zero by (1).

## Replay

Run `python3 -B math/75-h/adj201r.py` for the prescribed relative
class. This uses 1,711 primary columns and 28,601 arrows of the
ordinary resolution in stems 182 through 211 and layers 27 through
36, with the ordinary chart restricted from [§70](../70-grade21/).
The primary limit is 27, the secondary limit is 20 and the
retained widths decrease by two from 19 to 7. The calculation
uses the [Boolean reductions](../67-chi/refine.hpp).

Run `python3 -B math/75-h/adj201r-read.py` for the three simultaneous
tests in the window of [the incoming test at 34](u.md).

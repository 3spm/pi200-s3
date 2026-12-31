# The second input is a stable fourth scalar

Use the same input and the same representatives as in
[the two ordinary coefficients](input19.md). In particular $a$
has bit 1 zero at $T_{21}$ in the specified stable calculation.
Write $S(n,s)$ for a stable cell group, $T_s=S(195,s)$ and
$U_s=S(196,s)$. Then
$$
             \boxed{B=D(S(201,18)[1],S(200,22)[2])}.             \tag{1}
$$
Here the right side is in the stable diagram of
[the two eta projections](a32eta20.md), with signed label 137406.
This is an entry of span four even if the third obstruction of
the source is nonzero. No survival of this source is assumed.

## Two mixed windows

Write $v=T_{21}[1]$. The short window is the one used for
the ordinary coefficients. For the long window use physical stems
183 through 207, grades 17 through 26 and widths
$19,18,16,13,10,8$. Take the stable block from stable grade 16,
in physical grades from 19 as in [the long comparison](fz21.md).
This lower cutoff is allowed since the shifted comparison on
the ordinary tail from 17 lands in the stable tail from 16.
All comparison coefficients not included in the primary table
are left free. As in the short window, use the ordinary second
columns of §45 with the additional constant columns of §§44
and 70.

In each window take the marked comparison on physical grades 19
through 26, so that the given stable image agrees through stable
23 after adjoining 16 and 17. Only stable layers through 21
are needed. Write $x_0=X_{19}[16]$ for the ordinary input.
The [check](gauge19.hpp) gives in the long window the **identity
of reduced rows**
$$
         D(x_0,v)=D(S(201,18)[1],S(200,22)[2]).
$$
Both rows are also the direct $Sq^4$ coefficient from the ordinary
$191[1]$ at 18 to the stable $S(190,20)[2]$.

In both windows $D(x_0,v)$ reads the coordinate of the given
$t=F x$ on lifting off 18. Indeed the connecting image from the
ordinary input with zero auxiliary choices can have only
$T_{19}[4]$ through stable grade 19. In the projection to $v$
all corrections from ordinary 20 onwards give zero, as do
**every** stable auxiliary in $U$ from 16 to 20. The checker
verifies direct or empty intervals and that no contributing
input has a predecessor among the allowed inputs. Thus these
tests also cover changes of the null on adjoining the earlier
layers, by [the common projection](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
In particular any two representatives from 19 differing by a
connecting class from stable $[16,18]$ have the same reading.
In the short window the same argument gives zero on $T_{20}[2]$.
Here and below $T_{20}$ in the mixed windows uses original units.

We compare the readings by two elementary changes of coordinates.
Both use the same stable minimal tower with fully identified
primary layers, as in [the marked proof](pm21.md). For the first
change write $h$ for the one-step components. On span-two
intervals empty on both sides, the sum of the two terms $dh+hd$
is zero, with $d$ the primary operation matrix. This is the
two-layer calculation in [the earlier comparison](input19.md#agreement-with-the-chosen-a).

## Comparing the two readings at 21

In both mixed windows the coordinate $v$ has no predecessors
from stable stems 195 or higher at 19, or 194 or higher at 20.
Thus on this restriction of the stable tower there is a
projection onto the single factor $v$. Here a restriction to
the indicated stems means taking the upward subdiagram on
those layers, with the terminal layer retained. No primary
arrow lowers stem. At gap two the decrease is at most one,
and all relevant predecessors are checked.

We first compare these projections on the interval from 20.
For every row in the table, the span-two interval from the
source to $v$ is empty. All one-step contributions to $dh+hd$
come from the indicated primary arrows followed by a change
into $v$. The table lists the arrows needed in order.

| Source | Intermediate | Operation |
|---|---|---|
| $T_{19}[2]$ | $T_{20}[4]$ | $Sq^1$ |
| $T_{19}[4]$ | $T_{20}[32]$ | $Sq^1$ |
| $S(193,19)[4]$ | $T_{20}[1]$ | $Sq^3$ |
| $S(193,19)[16]$ | $T_{20}[8]$ | $Sq(0,1)$ coefficient one |
| $S(194,19)[4]$ | $T_{20}[16]$ | $Sq^2$ |
| $S(193,19)[8]$ | $S(194,20)[8]$ | $Sq^2$ |

The last source can also reach $T_{20}[32]$, already handled.
This proves vanishing of every listed scalar change from stem
195. In the last row the only remaining change has degree one.
It vanishes because $Sq^1 Sq^2=Sq^3$ is nonzero.

For the two-step change, restrict the **source** of the
coordinate comparison further. Keep $T_{19}[4]$ and stems
above 195 at 19. At 20 keep $S(194,20)[8]$, all of $T_{20}$
except unit 2, and all higher stems. This gives a subdiagram
since there is no primary arrow from $T_{19}[4]$ to $T_{20}[2]$.
The comparison maps to the previous, larger restriction on
the other side. Indeed its one-step entries have degree the
difference of stems, so it cannot introduce a lower stem at
20. On the interval from 20 the difference of the two
projections is zero by the table and the absence of negative
degree operations. Consequently on the restricted interval
from 19 it factors through the initial layer, by exactness.
The only possible component there is a scalar on $T_{19}[4]$.

Adjoin just $T_{18}[1]$ on the source. Its only primary arrow
in stem 195 goes to $T_{19}[4]$ by $Sq^1$. It misses
$T_{20}[2]$, and in stem 194 at 20 only unit 8 is possible.
Thus this extension uses just the restricted cells. On the
other side adjoin the same initial unit to the larger restriction.
The comparison lands there by the same degree bound. Both
projections extend across this extra layer, since there is no
arrow from $T_{18}[1]$ to $v$ in either diagram. Hence their
difference kills the connecting map of the extra layer. Its
component at 19 would give the scalar just found times $Sq^1$.
The scalar is therefore zero.

This proves equality on the desired class. The short-window
representative can be taken on the further restriction, using
its support at 19 and zero bit 2 at 20. The other omitted
stems at 20 make no contribution to a degree-195 sphere input.
The support restriction is needed only on the source of the
comparison. In particular we have not assigned a common
coordinate to $T_{19}[4]$ by ignoring changes of lower nulls.

## Comparing the fourth scalars

Now put $q=S(201,18)[1]$, $w=S(200,21)[1]$ and
$y=S(200,22)[2]$. Use the long mixed stable block and the
signed sphere diagram of the eta projections. In each, $q$
has zero second obstruction. Take the connecting class into
layers 21 and 22 of a lift through 20. In both calculations its
only possible symbol at 21 is on $w$. The coordinate on $y$
is the direct scalar $D(q,y)$, with no incidence from any
degree-201 correction at 19 or 20. The column at 21 is also
unchanged by corrections, since the second image from 19 there
is zero. Thus we may use the same lift.

There is no primary arrow from any degree-200 input at 21
to $y$. The only possible change of the reading is the scalar
from $w$ to $y$ in the one-step comparison. In both diagrams
$S(200,20)[1]$ reaches precisely $w$ in degree 200 at 21, by
$Sq^1$, and has empty interval to $y$. Applying $dh+hd$ again
gives zero for this last scalar change. Hence the two fourth
readings agree. Together with the mixed identity and the
short-window calculation of $B$, this proves (1).

## Replay

After the eta and ordinary projections, run

    python3 -B math/75-h/gauge19.py

The three parts can also be run separately with arguments
`LOW`, `HIGH` and `STABLE`.

# Excluding a ninth incoming arrow to 10366

In the notation and under the hypotheses of
[the hidden product](gk.md), the class of $10366$ in $S(175,29)$
is nonzero on $L[20,29]$. Thus
[the stable Hopf image of the degree-180 class](gtheta.md)
is nonzero even on this enlarged interval. This concerns a different
ninth differential from [the one into $z$](ninth_four.md).

Suppose there is a source $t$ of degree 176 on $[20,28]$ whose
connecting symbol is $10366$. It suffices to allow that exact
symbol, since a change by a shorter image can be made by adding
the corresponding source on the shorter interval.

## Transferring a third differential

Use one signed window for all the entries in this paragraph.
Let $q$ be the direct scalar from $S(185,25)[2]$ to
$S(184,28)[16]$. The second kernel at $S(185,25)$ is spanned by
1 and 2, and the third columns on these two units are zero and
$q\cdot16$ modulo the second image. Indeed the only extra bit is
32, the second image from $S(185,26)[2]$. The intervals from these
two units to the third outputs are direct or empty. The chart has the nonzero third differential
$11410\mapsto11785$, so $q=1$. No identification of the chart
basis with the Lin basis is used.

Now the second columns at $S(176,20)$ are $0,0,0,3,2$. Test the
projection of a lift to the single bit $S(175,25)[2]$.
From grade 20 its entries are
$$
                           0,\ 0,\ q,\ q,\ q,
$$
and from **every** later grade through 24 they vanish. All source
cells reaching this test form an antichain and the intervals are
direct. Thus the [joint projection](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
applies. In particular the last two input bits vanish by the
second test, and then bit 4 vanishes by this fifth test.

The $\eta$ columns at $S(176,20)$ are $0,0,4,0,0$. Thus our initial
symbol belongs to the second kernel and is killed by $h_1$.
In the staircase these two conditions give the span of
$9057,9058$. Indeed $9060,9061$ have independent second images,
and only $9059$ of the other three has nonzero $h_1$ product.
Remove $9057$ by a connecting lift from $8881$ with no further
obstruction.

## The product source

The remaining possible initial symbol is $9058=h_2\cdot8482$.
Take $x$ in stem 173 starting with $8482$ at grade 19 through 22,
possible since its level is 9995. If the initial symbol is zero
take $x=0$. A shifted product $\nu x$ on $[20,23]$ has exactly
the required initial symbol. Thus $t-\nu x$ through 23 comes
from $[21,23]$. Its leading symbol is a second cycle.
Every such cycle in $S(176,21)$ has zero $g$ product, by the
[short arrival calculation](gk.md#short-arrivals).

Apply the shifted $\bar\kappa$ operation
$$
              Q(18;19,21;22)\longrightarrow Q(22;23,25;26).
$$
Under enlargement and restriction to these cutoffs, the difference
just described has zero product through 25. On the same source
interval the shifted $\nu x$ agrees with ordinary composition
by $\nu$ on $x$. The shifted $\bar\kappa$ operation commutes with
that ordinary composition. Hence the shifted product of $t$ on
$[22,25]$ equals $\nu(\bar\kappa x)$.

The $g$ columns from $S(173,19)$ are $1,0,0,0,0$.
Every lift starting on the unit 1 of $S(193,23)$ has zero
$\nu$ product through 25. To see this, extend over the cone of
$\nu$ with zero auxiliary input. At that unit all the scalar
columns to stem 192 and the $Sq^4$ columns to stem 196 through 25
are zero on direct or empty intervals. This constructs one such
lift by the [upward closure argument](period.md#simultaneous-cone-lifts).
Any difference starts at 24, where every primary $\nu$ column
vanishes. The same argument covers zero initial symbol.

Consequently $\bar\kappa t$ through 32, viewed on $[22,32]$,
has zero restriction through 25. Lift it off those grades to
$[26,32]$. Its connecting class through 34 agrees after adjoining
32 with the shifted $\bar\kappa$ product of a connecting lift
of $10366$, by [the connecting product rule](gk.md#short-arrivals).
The latter product equals $z$ upon adjoining down to 27. Now
adjoin down to 26. The connecting class becomes zero whereas
$z$ is [nonzero there](v.md), a contradiction.

Run **python3 -B math/75-h/garrival.py** for the
[chart and product tests](garrival.py) and the
[two signed windows](garrival.hpp).

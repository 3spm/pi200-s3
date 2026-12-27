# Reserving fifteen outgoing ranks before grades 29 and 30

Keep the hypotheses and notation of the [seven tests](../34-doubling/)
and the [joint loss through 27](../53-joint/). We claim
$$
  (c_{29}+i_{29}-1)+(c_{30}+i_{30}-1)
       \le \sum_{s=12}^{27}z_s-15 .
$$

Use just the two [primary tests at 29 and 30](../34-doubling/#which-symbols-pass-a-test).
As there, take the preimage of the graded doubles in the raw final
cycles of $X_t$, including all incoming boundaries. Its primary $R$
image consists of incoming boundaries at $Y_t$. On removing the
specified incoming subspaces we get the following tests.

| $t$ | Removed at $X_t$ | Dimension left to test | Possible remaining generator | Its $R$ image | Earlier image at $Y_t$ |
|---:|---|---|---|---|---|
| 29 | $8,16$ | $c_{29}+i_{29}-1$ | $4$ | $12$ | $\langle8\rangle$ |
| 30 | $4,16,32,64$ | $c_{30}+i_{30}-1$ | $3$ | $3$ | $\langle16\rangle$ |

At 30 we also removed the
[fourth incoming direction](../44-doubling/through28.md#a-fourth-incoming-direction-at-30).
It is zero under the primary test. The
[third columns](../52-middle/#the-next-possible-start) leave only 3
modulo these four directions. At both grades the removed subspace
maps into the earlier image, and the test on the remaining direction
is injective modulo that image. Thus each unit on the left requires
one additional incoming dimension in its own target.

The [account of earlier images](../34-doubling/#reserving-ten-outgoing-dimensions)
shows these dimensions must come from the $z_s$ with $12\le s\le27$.
Indeed the second images have been removed, the third images at the
two targets vanish modulo them, and no higher outgoing rank in the
original ledger has either target. The sole direction at 11 fails
the second test. We can reserve all the following additional outgoing
ranks, since each lands by grade 28.

| Source | Number | Reason |
|---|---:|---|
| $14,15,16,17,18,20,21,24$ | 10 | [Original ten reservations](../34-doubling/#reserving-ten-outgoing-dimensions) |
| $13$ | 1 | [Fifth differential to 18](../38-prime2-counts.md#an-eleventh-reserved-outgoing-rank) |
| $20,21$ | 2 | [Failures through 27](../42-two-obstructions/) |
| $22$ | 1 | [Sixth differential to 28](../44-doubling/through28.md) |
| $19$ or $21$ | 1 | [Joint loss](../53-joint/#counting-the-loss) |

In the third row the two symbols lift through 25, beyond all earlier
reservations from these sources. For the last row the joint argument
uses only lifts through 27. Either a direction at 19 already fails
by then, or at least five of the six directions at 21 fail by then.
At 21 only two were charged in the original ledger and two more in
the preceding rows. Thus the last rank is separate in either case.
This proves the inequality.

## Projecting to the group

The [grade equations](../../data/baseline_787/transfer/jumps.py)
give $a+3b=64+b-\sum_s(i_s+z_s)$, including the high split
summand. The lower bounds for $i_s$ at $19,20,24,25,26,29,30,37$
are $2,1,1,2,2,1,1,1$, summing to 11.
Since $z_{33}\ge1$, the new inequality gives
$\sum_s z_s\ge16+c_{29}+c_{30}$. Outside 29 and 30 the only possible
double endpoints are $14,18,19,21,32,34$, each of capacity one.
Here we use in particular the [grade 19 bound](../44-doubling/sigma12.md),
the [grade 18 bound](../48-grade18/), the [grade 21 bound](../50-grade21/)
and [exclusion at 23](../54-grade23/). Hence $b\le6+c_{29}+c_{30}$,
so
$$
                         a+3b\le43 .
$$
This removes $(23,7)$ from the [preceding list](../55-joint21/),
leaving **98 pairs**. The new row in the [integer checker](../../data/bounds_current.py)
has right side $-13$ after moving the two constants on the left.
Run `python3 -B data/bounds_current.py` to verify all eight
[certificates](../../data/duals_reserve.json). The [fifth differential from 12](../57-moore/first.md) gives a sixteenth rank in the next step.

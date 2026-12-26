# Use the known incoming line at 20

Under the hypotheses of [the filtration-20 argument](17-prime2-filtration20.md), incorporate the [new incoming differential](20-prime2-degree177/). We prove
$$
                         c_{20}\le y_{20}+i_{18}+i_{19}.
$$

In fact $c_{20}+i_{20}\le3+y_{20}$ by the primary test, and we now know $i_{19},i_{20}\ge1$. A violation forces
$$
           c_{20}=2+y_{20},\qquad i_{18}=0,\qquad i_{19}=i_{20}=1.
$$
The sole extra incoming lines in 19 and 20 have masks 4 and 8 respectively. Both are third images on the tail starting at 13. Again equality in the primary test makes every tested symbol a double modulo the incoming line. In particular mask 2 survives the primary tests and is independent of 8. Its lift may be chosen with literal symbol 2 by subtracting the incoming image of $Z_{17}[2]$ if necessary.

The [extension through 19](17-prime2-filtration20.md#extending-through-19) is unchanged. The top correction starting at 13 is made on successive pages. At 19 and 20 the two incoming lines have already been removed on page four, and any further nonzero obstruction from 13 would force another rank. A change by the line at 20 can again be corrected by the pinched lift from 17. Thus the obstruction on the chosen Moore lift can be taken to be the pinch of 2. Its coextension has the same start through 15 and the same obstruction reading 1 on test 10 at $Z_{22}$. The argument removing the symbols through 18 uses only this start and the short restrictions, so applies verbatim.

## The comparison spanning $V_{19}$

The [previous comparison](17-prime2-filtration20.md#removing-the-symbol-at-19) used a lift of $Z_{17}[2]$ through 20. Here use the lift through 19 with obstruction 8 at 20. Its $\eta$-product starts at $W_{18}[32]$ and extends through 21 since the primary $\eta$ on 8 vanishes. Its obstruction at $Z_{22}$ belongs to
$$
               10 + \eta X_{21} + D W_{20}
                  =10+\langle16\rangle+\langle10\rangle,
              \qquad D=d_2.
$$
Indeed the hidden $\eta$ on 8 is 10 and the next primary columns span 16. Crucially $D W_{20}[1]=10$. Correcting at 20 therefore leaves only 0 or 16. In particular test 10 reads zero on this obstruction. The primary $\eta$ on $Z_{22}$ vanishes, and the hidden $\eta$ on 16 is zero. As before the second product starts at $V_{19}[1]$, extends through 23 and misses bit 8 at $W_{24}$. All these mask entries are included in [columns.py](20-prime2-degree177/columns.py).

Now subtract this comparison. The [partial comparison for the third cycle 3 and final contradiction](17-prime2-filtration20.md#a-partial-comparison-for-the-third-cycle-3) apply unchanged. The original obstruction still has bit 8, and the remaining second and third images miss it. This proves the asserted inequality.

## Count

The [integer combination](../data/duals_line20.json) for $(a-1)+3b$ uses the strengthened row and gives the upper bound 69. Thus $a+3b\le70$. The four pairs removed are $(20,17),(17,18),(14,19),(11,20)$. Together with $3b-a\le49$ we obtain $6b\le119$, hence $b\le19$. The [resulting list](../data/allowed.csv) contains 628 pairs.

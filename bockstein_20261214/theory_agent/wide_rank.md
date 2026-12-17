# The first incoming operator at filtration 12

Run `python3 -B theory_agent/wide_rank.py rebuild` to regenerate the new comparison. Without the final argument the replay checks its reduced table. The proof uses [rank transport](transport.md) and [the primary geometric comparison](../R_comparison.md). Use the extra [mixed comparison](../R_secondary.md) only for the stronger generator estimate.

The weak form of the primary equations at width 32 and filtration through 13 gives
\[
 R_{201,12}=(3,0).
\]
The earlier width-16 computation left the coefficient of 3 unknown. The input comes from the same primary resolution in filtrations 0 through 14. The small export supplies the full Milnor multiplication table through 36, omitting all secondary terms since only primary multiplication is read. The equation bound is the reduced excess cutoff \(n-3\) of the parent solver.

Write \(p=I_{12}\) for the outgoing rank from \(U(201,12)\), \(d\) for its second rank and \(r\) for the rank of \(R_{201,12}\) on its raw final cycles. Thus \(d\le p\), \(d+r\le1\), and \(r=1\) if \(p=0\). We retain \(I,O\) as in transport.md, including \(p\) in \(I\).

* On the possible second outputs \(2,8,32\), the map \(R_{200,14}\) has independent images \(4,80,64\). Hence \(d=1\) forces a second noncycle in the 200-stem at 12 by naturality. It is an additional outgoing rank, so \(O\ge d\).
* When \(r=1\), mask 3 at \(U(200,12)\) gives a new order-two class outside the doubles, independent by its initial filtration. It also lifts to a raw final cycle of \(V_{12}=M(200,12)\) with nonzero bottom by the Moore-source exact sequence applied to the full group. To justify the leading lift, the earlier Moore rows vanish below 11 and its row 11 is a second noncycle. Hence every actual Moore element starts at 12 or later. The lift must start at 12 to have the stated bottom symbol.
* The second rank out of \(V_{12}\) is at least \(1+d\). The existing rank-one test uses the 512 bit and the second image on \(jU(201,12)\) lies in \(\langle256,1024,4096\rangle\) and has rank \(d\). Besides these noncycles, the \(2-p\) raw cycles from \(jU(201,12)\) and \(r\) raw cycles with nonzero bottom are independent. The remaining shared flow capacity is at most \(1+p-d-r\). Counting the split rank at 12 as well, we obtain \(a\ge6-I+d+2r\).
* An outgoing loss at 12 consumes no high generator test at the target 14. This saves \(d\) from the generic charge \(2O\). Moreover the quotient by \(F^{13}\) can contribute at most \(2-d-r\) new doubles since \(d\) positions are lost and \(r\) generators there lift with order two. This saves another \(d+r\). Thus \(G\ge G_0-I-2O+2d+r\).

It follows that
\[
 2b+O+d+2r\le61,\qquad
 3b\le128-G_0-3d-3r.
\]
At length 67, \(a\ge8\), hence \(b\le29\) already using primary \(R\). In the mixed branch \(G_0=39\), so \(b\le28\) whenever \(d=1\) or \(r=1\), in particular whenever \(I_{12}=0\). A necessary condition for \(b=29\) is therefore that the ordinary first column at \(U(201,12)\) is a second cycle but no vector with its weight-one coordinate survives all later outgoing differentials. The argument leaves the global mixed ceiling 29 in place.

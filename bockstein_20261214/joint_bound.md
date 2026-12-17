# The new joint upper bound

Put \(X=\pi_{200}(S^3)_{(2)}=C_2^a\oplus C_4^b\), \(L=a+2b\) and \(G=a+b\). The result of the joint calculation is
\[
1\le a\le64,\qquad 0\le b\le29,\qquad
G\le64,\qquad L\le67,\qquad \boxed{a+3b\le94}.
\]
In particular \(b=29\) forces \(L\le65\) and \(a\le7\). At \(L=67\) one has \(b\le27\). The new inequality removes exactly \((8,29),(9,29),(11,28)\) from the region specified by the other displayed inequalities. The remaining points are a relaxation. Attainability has not been shown.

This uses the master log's hypotheses on the unstable resolution, comparison towers, filtered operations, stable tracks, sphere chart, convergence, support and exponent four. The geometric arguments for the filtered operation used here are in [R_comparison.md](R_comparison.md) and [R_secondary.md](R_secondary.md). In particular the signed comparison of the two layers must calculate the actual next symbol. The programs verify finite matrix consequences of those claims. They do not supply independent proofs of those geometric hypotheses.

## Two ordinary ranks

Let \(R\) denote the composite of the second James–Hopf map and the loop of the adjoint of \(\eta_3\). It acts from \(U(n,s)\) to \(U(n-1,s)\) in the ordinary chart. In the following calculation \([h]\) is the binary dot product with a bit mask. We use the four linked third-differential tests at \((201,21),(200,23),(201,23),(200,24)\) from [linked.md](nonlinear_agent/linked.md), including [the direct test](right_agent/direct694.md).

* \(R_{201,21}(1)=1\). Pulling test 8 back by \(R_{200,24}\) gives 24. The class 1 at \(U(201,21)\) lies in the image of bottom restriction from the Moore-source third page. Test 28 annihilates the entire restriction image at \(U(200,24)\), including second boundaries. Naturality makes the value of test 24 equal to that of \(24+28=4\), namely 1. Thus \([8]d_3 U(200,21)[1]=1\).
* \(R_{201,24}(1)=1\). Pulling test 16 back by \(R_{200,27}\) gives 6. Test 2 is zero on the indicated column. Thus \([4]d_3 U(201,24)[1]=[16]d_3 U(200,24)[1]=1\). Test 4 vanishes on the entire plane spanned by 4 and 8 at \(U(201,24)\). The [archived \(Q_2\) calculation](inputs/work/thirdpage/q2.md) forces an odd output on this plane by [the product location](inputs/work/continuation/products/short_products_and_q2.md). Tests 1 and 4 annihilate both second boundaries. The new third image is independent.

These give one additional outgoing loss at 21 and one additional incoming loss at 27. The resulting length and generator caps in bands 12–19, 20–26, 27–36 and 37 onward are respectively \((39,37),(19,18),(7,7),(2,2)\). Their sum gives \(L\le67,\ G\le64\). [bounds.py](bounds.py) checks the ledger, including the earlier [tail argument](cut37.md).

## Charging a missing class only once

Use the [rank transport argument](theory_agent/transport.md). Write \(I\) for outgoing rank from stem 201 in filtrations 12 through 16 beyond the three already counted, and \(O=67-L-I\). Both are nonnegative. The [cut at the tower endpoint](theory_agent/split_rank.md) accounts even for incoming arrows from those sources into the high tail.

Restriction of \(R\) to raw final cycles in filtrations 13 and 14 gives four directions of order two outside the doubles before losses. The two tests at 15 and 16 share one further possible obstruction in the Moore-source calculation, apart from capacity charged to \(I\). The high split contributes one. In particular \(a\ge6-I\). The generator count consists of 20 from the prefix through 16, one high split, 17 primary tests, two deductions for paid boundaries, and three [hidden tests](theory_agent/rank_bound.md). An additional incoming loss charged to \(I\) costs at most one and every other length loss costs at most two. Thus \(G\ge39-I-2O\).

Write \(r=1\) if \(I=0\), and \(r=0\) otherwise. At width 32 the comparison forces \(R_{201,12}=(3,0)\), including when the solver uses no homotopy normalization. When \(I=0\), both source symbols are raw final cycles. There are no incoming boundaries at \(U(200,12)\). Hence the image with symbol 3 is represented by an actual nonzero element of order two. Indeed inversion acts by negation on \(S^3\), and the James–Hopf map takes inversion to the action of the smash of two degree minus one maps, of degree plus one. Its induced homomorphism therefore kills doubles and has image of exponent at most two. No double starts this early.

The prefix count allowed at most two extra doubles from \(X/F^{13}X\). An actual order-two lift with nonzero leading symbol reduces this allowance by one. Equivalently, doubling on \(X/F^{13}X\) with target \(2X/2F^{13}X\) has a nonzero kernel in that case. The other generator tests begin at 17. Consequently
\[
G\ge39-I-2O+r,\qquad I+r\ge1.
\]
The same filtration-12 input gives either this saving or a cost in length. Combining the estimates gives
\[
3b=2L-G-a\le134-39-6-r\le89,\qquad
a+3b=2L-G\le134-39-I-r\le94.
\]
This proves both bounds without choosing any unknown differential. [joint_bound.py](joint_bound.py) checks the two naturality squares, the comparison entries, the arithmetic and the excluded integer pairs. The output is in [joint_bound.json](certificates/joint_bound.json).

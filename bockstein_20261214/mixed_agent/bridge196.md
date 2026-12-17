# Two three-cell comparisons detect OUT23 and IN26

Use the actual filtered U to M comparison, its aligned primary and secondary models, and finite-source hypotheses used for the archived two-cell calculations. M is the stable target. The same hypotheses apply to the three-cell source below. No R operation or hidden comparison entry is needed for these two bridges.

## The source and strict tests

Take the cofiber F of a map from the cofiber of eta to the sphere extending degree two on its bottom cell. Such a map exists since twice eta is zero. Suspend so that the F cells have degrees n, n+1 and n+3. As in [second23](../right_agent/second23.md), the operations from bottom to middle and middle to top are Sq¹ and Sq², respectively. On the bottom, Sq¹ Sq² vanishes and Sq² Sq¹ reaches the top, so the latter pairing reads precisely the second Milnor coefficient in degree three, dual to ξ₂.

Write H, J, R₃ for the three corresponding primary matrices. With labels in bottom, middle, top order, the raw first differential is

    (x,y,z) ↦ (0, Hx, R₃x + Jy).

The top labels for U use absolute degree n+3. For M the bottom degree is n−4 and filtration is one lower. The primary comparison on these triples has diagonal blocks N, with off-diagonal entries C₁, C₂ and C₃ reading Sq¹, Sq² and ξ₂. These are just evaluations of the primary operations on mod-two cohomology. Inclusion of a top class and restriction to the bottom are natural for d₃.

For d₂ we use the strict-test argument of the archived work/delta/theory/nu-strict-test.md. To test a bottom-to-top entry of degree three, intermediate primary paths have total degree four. When all input primary terms in degrees 1 through 3 vanish literally, or all output primary terms in degrees 1 through 4 vanish literally, there is no such path. Factor onto the active intermediate factors on one side and the zero output or input on the other. The two comparison triangles may be chosen strict and the relation-track summand on that projection is zero. This leaves just the ξ₂ entry of the ordinary secondary matrix V. In the zero-output case this applies to a sum of bottom inputs too, since the correction from a first lift factors through those same zero output terms. For middle-to-top tests we can also use the ordinary two-cell formula on the quotient by the bottom. The intermediate degree-one term for a bottom-to-middle entry is the Moore-space coefficient, modulo the H image. All tests below kill the relevant first boundaries.

## The comparison starting at U(196,22)

Use x of mask 2 with middle and top zero. Every primary term in degrees 1 through 3 is zero. The bottom and middle d₂ components are zero by the U secondary entries, and the top target U(198,24) has dimension zero. Thus x gives a coefficient second cycle.

Its primary comparison has zero bottom and middle. In the top M(195,21) it has bit 1 zero and bit 8 one. The remaining bits 2,4,16,32 are top first boundaries with zero lower components, so the compared class is the top inclusion of 8. This is an ordinary second cycle.

In the M comparison target use the sum of test 1 on middle M(192,24) and test 8 on top M(194,24). This kills all first boundaries. To check second boundaries, the raw source components are M(192,22), M(193,22), M(195,22). All their first columns into the other cells vanish. The top test has no incoming primary terms of degrees at most four. Its secondary pullback on the three components is (1,0,0) by the strict test. The middle test also pulls back to (1,0,0) by the degree-one and ordinary secondary entries. The sum therefore descends to page three.

The same sum pulls through the primary comparison to test 1 on the bottom U(195,25), with the other components zero. Applying naturality to the included top and restricting to the bottom gives

    [1] d₃ U(196,22)[2] = [8] d₃ M(195,21)[8],
    p2017 = p3607.

The existing beta[72] gives p3607=1 and hidden_right[723] gives p950=p2017. Thus d₃ from U(201,23)[1] to U(200,26) has bit 1 set. This is IN26.

## The comparison starting at U(190,21)

Use x of mask 1 with middle and top zero. Again the primary terms in degrees 1 through 3 vanish. The lower d₂ components vanish by the U entries. The top target U(192,23) has dimension two. Its first bit is zero by the strict test, and its second bit is in the J image.

The comparison is zero on bottom and middle and has top bit 1 set at M(189,20). Every other bit is in the top first-boundary image with zero middle. In the bottom test only, the raw primary equation leaves scalar variable 6400, corresponding to N(175,18) from mask 1 to bit 8. This is q25. Its vanishing is the inherited ordinary d₃ naturality deduction 3994, comparison index 7 in numerical_upper_workspace/differentials/run400/current_relations.json. The archive replay reconstructs this indexing. No such scalar restriction is required in the U(196,22) argument.

Use the top test 1 in M(188,23). Again it has no incoming primary terms of degrees at most four. Its strict secondary pullback on each middle and top basis vector is zero. On the bottom M(186,21) its first two entries are zero and its last two entries agree. The lower first-differential matrices are H=0, R₃=(0,0,4,4), J=0. Every first cycle therefore has equal bottom bits 4 and 8, so this second-boundary pullback vanishes on all first cycles. The top test also kills first boundaries.

The test pulls through the primary comparison to bit 1 on bottom U(189,24) alone. Naturality gives

    [1] d₃ U(190,21)[1] = [1] d₃ M(189,20)[1],
    p1661 = p4690.

The [stable sphere inclusion argument](../nonlinear_agent/linked.md) gives p4690=1. In the sphere chart d₃ sends ID 11197 to 11598. The source maps to mask 1 plus a combination of 2 and 4, and the target maps to mask 1. At M(188,23) the second boundaries are spanned by 4 and the first coordinate of the indicated d₃ image modulo that span is p4690, since only column 1 can contribute. Finally hidden_right[502] and hidden_right[601] give p923=p1661. Thus d₃ from U(200,23)[1] to U(199,26) has bit 4 set. This is OUT23.

## Replay

In this directory run `python3 -B replay196.py` for the portable check, or `python3 -B replay196.py --archive` for comparison against the default archive in Downloads. A path may follow --archive. Re-extract the triangular proofs with `python3 -B proof196.py`. The two equations are in [mixed196.json](../swarm/mixed196.json). The stable graph, beta and hidden right deductions are external inputs to the two endpoint conclusions.

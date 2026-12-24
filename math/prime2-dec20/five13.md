# Five fourth cycles from filtration 13

Under the hypotheses of [the two-layer comparison](sigma17.md) and [the signed calculation](delta.md), the following holds.
\[
 d_4 Z_{13}[2,4,8,16,32]=0,\qquad i_{17}\le 1.
\]
The only possible additional incoming source at 17 is the first unit of \(Z_{13}\). The third image from \(Z_{14}\) was already charged.

Write \(e\) for the primary right \(\eta\) action and \(e'\) for the first hidden action when the primary one is zero. We use the ordinary cone second columns of the project, allowing both the next primary image and the incoming second boundaries. This is the same relative connecting map as in the degree-18 cutoff. All spaces below are ordinary second-page spaces and all spans use decimal masks.

## Reading a shifted fourth obstruction

Take a third cycle \(x\) in filtration \(s\) and choose a partial representative through \(s+3\). Its obstruction has an initial symbol \(y\) at \(s+4\) which is a third cycle. Any representative of the fourth differential can be chosen, since the preceding interval contributes exactly the incoming boundaries through page three.

Suppose \(ex=0\). The shifted representative through \(s+4\) can start at \(s+2\) with symbol \(w\in e'x\), including the ambiguities just described. Its obstruction at \(s+5\) has symbol \(ey\) modulo first boundaries. In particular if the allowed \(w\)'s are all third cycles then \(ey\) is a second boundary. When \(ey=0\) in the second page itself, the obstruction starts at \(s+6\), with symbol in \(e'y\) which represents \(d_4w\) modulo the earlier boundaries. This symbol must be a third cycle.

For this last assertion retain the chosen partial representative, before quotienting by changes in its earlier layers. The connecting image has a two-layer representative in \(D_{s+4}^{(2)}\) as in [sigma17.md](sigma17.md). Apply the one-step shift. Choosing the last extension of the shifted representative changes the obstruction by a connecting image from layer \(s+4\), invisible in \(D_{s+5}^{(2)}\). Lifting off the initial zero symbol of the shifted representative changes no connecting image. Hence when the new initial obstruction is zero, its trailing symbol is the asserted one modulo second boundaries. This is the fourth obstruction of the representative starting at \(s+2\), as claimed. One can equivalently apply the same calculation to a third obstruction and a right \(\nu\)-shift.

## Two successive right Hopf tests

First, every fourth obstruction of the plane \(\langle4,8\rangle\subset U(187,14)\) has bit 8 zero at \(U(186,18)\). The two units are third cycles and have zero primary and hidden \(e\) columns, with zero next primary image. The target has no incoming boundaries through page three. Its second kernel has basis \((2,5,8,16)\), each killed by \(e\). The hidden columns on this basis at \(U(187,20)\) are \((0,0,8,0)\) modulo \(\langle16,32\rangle\). None of \(8+\langle16,32\rangle\) are third cycles. In fact the third test 4 is one on 16 and 32 and zero on 8, whereas test 8 is one on 8 and equal on 16 and 32. Incoming second boundaries at \(U(187,20)\) are zero. The shifted obstruction test gives the desired exclusion.

Now consider \(d_4\) on \(U(186,12)\) into \(U(185,16)\). By [sigma17.md](sigma17.md), all inputs are third cycles. The second kernel at the target has basis \((2,4,8,16)\). Subtract the earlier second line 8 and the third column with bit 16 to get a representative \(y\in\langle2,4\rangle\). On the first three source units \(1,2,4\), the primary \(e\) is zero. The hidden columns belong to the plane \(\langle4,8\rangle\) of the preceding paragraph, including the next primary ambiguity. There are no second boundaries there. At the target \(ey=0\) and the hidden columns on 2 and 4 are respectively 0 and 8 modulo 16. The first test therefore gives \(y\in\langle2\rangle\) on these three source units.

## The remaining input by the comparison with R

We first check that **bit 2 at \(U(184,17)\) vanishes on all boundaries through page four**. This follows directly from the chart through page three. For page four take an input in \(U(185,13)\), where all columns are third cycles. Its fourth obstruction \(z\) lies in \(\langle2,12\rangle\) by the second kernel and the third test 16. The primary \(e\) on the input vanishes and its hidden columns lie in \(\langle3,16\rangle\) at \(U(186,15)\), including all ambiguities. These are third cycles. The primary \(ez\) must therefore be in the second image \(\langle8,6\rangle\) at \(U(185,18)\). Since \(e(12)=32\) and \(e(2)=0\), one has \(z\in\langle2\rangle\). But \(e'(2)\) at \(U(185,19)\) is 4 modulo \(\langle8,16\rangle\), with no incoming second boundaries. This coset has no third cycle. The third test 5 forces bit 8 zero, after which the third test 8 gives one. This proves the boundary assertion.

Return to \(x=U(186,12)[8]\) with fourth obstruction represented by \(y\in\langle2,4\rangle\). The primary \(R\) kills both target units. Its value on \(x\) is \(U(185,12)[16]\), the \(\nu\)-product of the sole unit in \(U(182,11)\). This latter unit is a third cycle. The fourth target at \(U(181,15)\) has second kernel \(\langle1,4\rangle\), where 4 is a second boundary and only 1 has nonzero third test 1. Thus the unit is a fourth cycle. The primary \(\nu\) on all of \(U(181,16)\) vanishes, proving that \(Rx\) is a fifth cycle.

By the two-layer obstruction comparison, the hidden \(R\) on \(y\) therefore belongs to the incoming boundaries through page four at \(U(184,17)\), up to primary \(R\) on the next layer, which vanishes. The signed comparison on the two input units 2 and 4 gives bit 2 respectively zero and one. On both units the initial scalar column and the \(Sq^1\) column vanish, so neither composite has a path of total operation degree one. The result adds on the pair by the homomorphism on the two-layer groups, since both leading images vanish. The boundary assertion therefore shows \(y\in\langle2\rangle\) also for the last input.

## Passing to degree 201

By the fourth-boundary argument of [sigma17.md](sigma17.md), the fourth differential on the \(H_{16}\) image of each unit of \(U(186,12)\) is obtained by applying \(H_{16}\) to its fourth obstruction modulo boundaries through page three. The image columns at the source are \((2,36,0,8)\), whereas \(H_{16}\) on the representative \(y\in\langle2\rangle\) is zero. This proves vanishing on 2, 36 and 8 in \(Z_{13}\).

Unit 4 is the \(\sigma\)-product of the third cycle \(U(194,12)[1]\). The fourth target at \(U(193,16)\) has second kernel \(\langle2,4\rangle\) on which \(\sigma\) vanishes, proving the same conclusion for 4, hence for 32.

Finally unit 16 is the \(\nu\)-product of the second cycle \(U(198,12)[1]\). Its third obstruction at \(U(197,15)\) is in \(\langle66,68,32\rangle\). The primary \(\nu\) on this space is zero, the hidden columns are respectively \(10,10,0\), and the next primary image is zero. The second boundary 10 pays all these columns. The shifted third obstruction thus gives zero fourth differential on 16.

Run `python3 -B five13.py` and `python3 -B R19sign.py` after the earlier checks. The signed comparison is the replay in [sigma17.md](sigma17.md) on two different units, with 90 mixed rows and 32,698 triangular rows in `r19raw.json.gz` selected from the same ordinary secondary input.

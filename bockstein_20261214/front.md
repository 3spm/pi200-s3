## 1. Current numerical bounds

For \(X=\pi_{200}(S^3)_{(2)}=C_2^a\oplus C_4^b\), let \(L=a+2b\) and \(G=a+b\).

**Under the project’s inherited hypotheses** the current region is
\[
1\le a\le64,\qquad 0\le b\le29,\qquad L\le67,\qquad G\le64,\qquad \boxed{a+3b\le94}.
\]

The last inequality is the stopping result. It excludes \((a,b)=(8,29),(9,29),(11,28)\) even after imposing all four preceding bounds. Thus \(b=29\) forces \(a\le7\), and \(L=67\) forces \(b\le27\). The separate ceilings have not fallen further. The known split \(C_2\) gives \(a,G,L\ge1\). No positive lower bound on \(b\) or exact pair is established.

The proof uses the assumed resolution comparison, stable tracks, filtered actions, chart data, convergence, support and exponent four. The filtered James–Hopf and signed secondary comparisons are explained in [R_comparison.md](../bockstein_20261214/R_comparison.md) and [R_secondary.md](../bockstein_20261214/R_secondary.md). The numerical replay tests their consequences. It does not prove the geometric hypotheses. The earlier prime-three result \(c\in\{5,6\}\) is unchanged.

### Reproduction

The supplement [Pi200-bounds-replay.zip](Pi200-bounds-replay.zip) contains the calculation, raw matrix slices and certificates. After extraction, run `python3 -B bounds.py` in the bockstein_20261214 folder. See [joint_bound.md](../bockstein_20261214/joint_bound.md) and [joint_bound.json](../bockstein_20261214/certificates/joint_bound.json). The earlier master archive remains the source for the historical sections below.

### Independent changes to the length and generator counts

|Calculation|Change in \(L\) ceiling|Change in \(G\) ceiling|
|---|---:|---:|
|Shifted cone at filtration 37|−1|−1|
|Outgoing 31, incoming 17, second incoming 23|−3|−3|
|Incoming 24, outgoing 23, incoming 26|−3|−3|
|Outgoing 24|−1|−1|
|Outgoing 21 and second incoming 27 via \(R\)|−2|−2|
|Total since the supplied log|−10|−10|

The four filtration bands 12–19, 20–26, 27–36, and 37 onward contribute at most 39/37, 19/18, 7/7 and 2/2 to \(L/G\), respectively. The cone removes its last possible kernel line. The two new ordinary comparison squares force chart bits 2343 and 2472. The second incoming line at 27 is independent of the earlier \(Q_2\) line.

Let \(I\) be the extra outgoing rank in stem 201 at filtrations 12–16 beyond the three previously counted, \(O=67-L-I\), and \(r=1\) for \(I=0\), zero otherwise. Rank transport gives \(a\ge6-I\) and \(G\ge39-I-2O+r\). The extra \(r\) follows from the width-32 identity \(R_{201,12}=(3,0)\). If \(I=0\), this gives an order-two lift with nonzero initial symbol and saves a generator in the prefix. In every case \(I+r\ge1\). Thus \(3b=2L-G-a\le89\) and \(a+3b=2L-G\le95-I-r\le94\). This last step changes the joint region without further changing either individual ceiling.

### Bockstein matrices

The independent checkpoint replay checked 40 hashes and 846 columns, recovering \(95-39-44=12\). For the shared containing family of secondary assignments the extension through filtration 105 projects 444,805 equations with rank 120,671. The ranges enclose every allowed assignment. Their endpoints need not all be geometrically realizable.

|Filtrations|Coefficient \(E_3\) dimension|Rank in|Rank out|First Bockstein homology|Rank out on \(E_4\) at most|Rank out on \(E_5\) at most|
|---|---:|---:|---:|---:|---:|---:|
|14–24|93–95|38–39|40–44|12–14|37|37|
|12–32|144–148|56–58|64–69|21–24|53|51|
|12–105|248–252|89–91|91–96|65–68|80|77|

At one assignment in the restricted system, the tuple (dimension, incoming rank, outgoing rank, homology) in 12–40 goes from \((141,56,58,27)\) on \(E_4\) to \((136,56,56,24)\) on \(E_5\). The raw columns are in [page5.json](../bockstein_20261214/certificates/page5.json). The actual derived homotopy Bockstein has rank \(b\) by [the exact couple](../bockstein_20261214/beta2.md). The pagewise drops do not yield another reduction to \(b\).

The six parallel workers checked the same higher-differential system. Their further constraints did not establish an additional global loss. All research workers stopped at the joint improvement. The unfinished width-36 secondary run and stem-210 extension contribute no credit. No paid API work was started in this continuation.

## 2. Earlier Bockstein calculations and conventions

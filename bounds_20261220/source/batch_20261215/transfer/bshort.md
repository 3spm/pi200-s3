# Order-four factors in degree 200

15 December 2026. Use the comparison, chart, convergence, exponent and support hypotheses of the [transfer calculation](PROOF.md) and [seven tests](seven.md), including the compatible filtered Moore-source calculation. Write \(X=C_2^a\oplus C_4^b,\ L=a+2b,\ G=a+b\). The improvement in the integer region is
\[
 \boxed{3b-a\le71.}
\]
This removes five pairs and leaves 955. The uniform ceiling is still 26. A separate calculation bounds the part of the double subgroup visible using only incoming Moore second differentials by six. All later ranks stay free.

## Counting inside the truncated tower

Keep the notation of [the two cuts](../PROOF.md). Set \(p=I_{12}\le2,\ k=I_{13}+\cdots+I_{16},\ I=p+k,\ O=64-L-I\). Let \(J\) count the outgoing rank at \(U(201,17)\). The shifted endpoint bound gives \(0\le J\le O\). In the cut starting at 14 we may put \(m=\min(k,4)\) for the normalization loss since only the two ranks at 13 and two at 14 are in question. Then
\[
 a\ge\max(3,10-I-J),\qquad
 G\ge48-\rho-I-m-2O+2J .
\]
Here \(\rho\le\min(7,1+r)\) is the projected ordinary boundary rank from [seven tests](seven.md) with \(r\) the increase from page four onward.

The other cut, starting at 13, gives the stronger estimate
\[
                         G\ge39-p-2O+2J .
\]
To see the saving, let \(A=\pi_{200}T_{13}/\mathrm{im}\,\pi_{200}T_{18}\). For each filtration count the full preimage of the graded doubles of \(A\) among raw cycles. It contains the incoming boundaries of this truncated calculation, by taking zero as the doubled lift. Its dimension minus the dimension of those boundaries bounds the graded double subgroup. Incoming arrows starting at 13 or later are present at this cutoff. This follows by projecting the higher layer to the cutoff, where its kernel symbols are exactly the cumulative incoming boundaries from these sources. See [the endpoint argument](../../bockstein_20261214/theory_agent/split_rank.md). Omitted initial primary boundaries are exponent-two GEM images as in [transport](../../bockstein_20261214/theory_agent/transport.md).

* Through 15 the double allowance for \(A\) is one by the primary and first hidden matrices. Outgoing \(d_2\) at \(U(201,13)\) is zero, so no extra arrow in \(k\) can end here.
* At 16 the coextension test reads bit 1. Four raw coordinates minus its rank and the paid line 4 leave at most two.
* At 17 primary \(R\) modulo 8 and the weight-128 coextension test have joint rank three. The old hidden test on 4 adds one. Seven coordinates minus these four tests and the two paid boundaries leave one. See [the filtration-17 argument](../../bockstein_20261214/theory_agent/c17.md) and [the proof of its required bit](../c17/proof.md). Both tests of products use the image in the original tower, where a boundary is still zero. Extra losses to boundaries in stem 199 are charged separately.

Thus if \(k_0\) of the \(k\) arrows land through 17, their independent raw boundaries lower these double allowances by \(k_0\) in total. They lower prefix length by exactly the same amount. The quotient at 12 contributes at most one additional double by the actual order-two lift of mask 3. Before the other losses we therefore count \(30-(1+1+2+1)=25\) generators through 17. The later and high tests add \(1+17-2+3-1-2-2=14\), including the transfer deductions. Later incoming arrows from \(k\) consume no such test since the tests already allow boundaries in their domains. Arrows from 12 can still cost one each. Every additional loss in \(O-J\) costs at most two by [rank accounting](../../bockstein_20261214/theory_agent/rank_bound.md). This proves the stronger estimate.

Now \(3b=2L-G-a\) gives
\[
 3b\le\min(79-k,70+\rho+m)-J,\qquad 6b\le149+\rho-2J .
\]
Since \(k+J\ge10-a-p\ge8-a\), we get \(3b-a\le71\). In particular \(a=3\) forces \(b\le24\), and \(a\le6\) forces \(b\le25\). Equality \(b=26\) requires \(k=1,\ J=0,\ O=2,\ a=9-p\) and \(\rho=7\), hence \(r\ge6\). See [integer projection](bend.json).

## The actual pinch and its extra incoming ranks

Use the Moore **source** with bottom cell of dimension \(n\), written \(M(n,t)\) at filtration \(t\). Let \(V=M(200,-)\), \(W=M(199,-)\). Precomposition by pinch gives \(j:U(200,t)\to W_t\). Let \(Z_t,B_t\) be the ordinary raw final cycles and boundaries, \(C_t\) the preimage of \(\mathrm{gr}^t(2X)\) inside \(Z_t\), and \(Q_{t,r}\) the raw incoming boundaries in \(W_t\) through \(d_r\). Use the filtration on \(2X\) induced from \(X\). The [Moore exact sequence](../../bockstein_20261214/beta2.md) gives \(jC_t\subseteq Q_{t,\infty}\) and \(\sum\dim(C_t/B_t)=b\). Define
\[
 E_t=\dim\frac{(jZ_t+Q_{t,2})\cap Q_{t,\infty}}{jB_t+Q_{t,2}},\qquad E=\sum_{t=12}^{37}E_t .
\]
These are ranks of extra incoming boundaries on ordinary cycle images, beyond second differentials and ordinary boundaries. They can be calculated successively by intersecting \(jZ_t+Q_{t,2}\) with \(Q_{t,r}+jB_t\) and taking dimension increases. Each increase is bounded by the incoming rank on that page.

Map \(C_t/B_t\) to the displayed quotient. A kernel element can be represented, after subtracting a final ordinary boundary, by an ordinary second cycle \(x\) with \(jx\in Q_{t,2}\). Compute this inverse image and divide by the ordinary second boundaries. This is exactly \(\ker j_3\), used here only as an upper estimate. [The matrix replay](bshort.py) checks both descriptions on all 309 local cases. Each row depends on at most eight bits and is checked on every setting of those bits, even if some settings do not extend globally.

| \(t\) | Nonempty kernel representatives, binary masks written in decimal | Remaining allowance |
|---|---|---:|
|14|68 and at most one of 2, 8, 10, 32, 34, 40|1|
|15|256|1|
|17|64 if \(\delta=1\)|\(\delta\)|
|19|4, 8|2|
|23|8, 16|0|
|26|4|1|
|28|8|0|
|32|5|0|
|35, 36|32 in each|0|

Here \(\delta\) is the bit in \(d_2U(200,15)[128]=8\delta\). All omitted rows in 12–37 have zero kernel.

At 14, primary doubling from 13 vanishes, so the quotient at 12 bounds all doubles there by one. At 23 the ordinary third arrow on 8 from \(U(201,20)\) gives \(16+c\cdot1\). The outgoing third arrows on 1, 16 and 8 have values 4, 0 and 32 modulo 16. Squaring to zero forces \(c=0\). Thus 16 is a boundary and 8 is not a cycle. At 28 the ordinary third images 1 and 8 fill the remaining space. At 32 mask 5 is 64 modulo second boundaries and is hit from \(U(201,29)[2]\). The [length ledger](../../bockstein_20261214/inputs/work/sub60/audit/current_budget.json) gives zero at 35 and 36. There are no earlier survivors below 12, and \(F^{38}X\) is exactly the nondivisible split line by the [tail calculation](../../bockstein_20261214/next_agent/d4.md#filtration-38).

It follows that
\[
 \boxed{b\le5+\delta+E\le6+E.}
\]
In particular \(E\le3\) suffices for \(b<10\). This is a sufficient condition. The numerical bound on \(E\) remains open.

## Length of a doubling jump

Primary \(h_0\) on the ordinary second cycles is literally zero except at 22, 29 and 34, with images 16, 64 and 64 respectively. These are final boundaries by the third arrow at 23 above and second arrows into 30 and 35. Thus \(2F^sX\subseteq F^{s+2}X\) throughout, including the split tail.

Use [the actual multiplicities](../../bockstein_20261214/beta2.md#counting-with-filtrations) \(m_{s,t}=\dim\big(\mathrm{gr}^t(2F^sX)/\mathrm{gr}^t(2F^{s+1}X)\big)\), which sum to \(b\). For a literal primary zero, the [hidden formula](../../bockstein_20261214/inputs/work/differentials/hidden.md) gives the two-step symbol \(T_sx+h_{0,s+1}z\). Its pinch is the Moore second boundary of the extension with bottom \(x\) and zero top correction. The next primary term pinches to zero. Thus these two-step images fit within the six dimensions already counted. At 29 and 34 the outputs 31 and 36 vanish, using the forced third arrow on mask 5 out of 31 and the ledger at 36. The sole remaining exception at 22 has rank at most one modulo the literal kernel. Consequently
\[
 \sum_s m_{s,s+1}=0,\qquad \sum_s m_{s,s+2}\le6+\delta .
\]
For \(b\ge10\) at least four extra Moore dimensions and at least three jumps of length three or more are necessary. These two counts can overlap. Neither is assumed to vanish.

## Four third-page exclusions

[The common-subquotient replay](bthird.py) computes third maps from the intersection of second cycles modulo common boundaries to the sum of target cycle spaces modulo the sum of target boundaries. It imposes the ordinary chart, pinch, restriction, extension and coextension equations. The intersection of source cycles spans all possible source cycles at the four tested rows. Quotienting by more target boundaries only enlarges the inverse-image allowance.

* At 22 the third boundary envelope adds at most 32 and 128. Its ordinary preimage among second cycles is spanned by 1 and 4. Mask 1 has nonzero ordinary third differential even after adding 4, and 4 is the ordinary third boundary from \(U(201,19)[1]\).
* At 32 the only possibly nonzero Moore column is \(1+c\cdot16\). The pinch plane and all second boundaries have bit 1 zero. Keeping this column intact leaves only the previous kernel, already hit.
* At 34 even allowing the full extra line 288, the preimage lies in the ordinary second boundaries \(\langle1,12\rangle\).
* At 37 the entire source modulo common boundaries is generated by 128, the pinch of the ordinary second cycle \(U(201,34)[16]\). Its third image is a pinched ordinary boundary. Subtracting that boundary leaves only the second-page preimage, already paid.

Hence \(E_t\) in these four rows receives no increment on \(d_3\), and any graded double there needs a new Moore boundary from page four onward.

Let \(h\) count the rows among 32, 34 and 37 with \(E_t>0\). Each has length allowance one, using the separate high split from 38 onward. None supplies an existing generator test in the cut at 14. For each of the \(3-h\) missing late ranks we can count the entire surviving row as generators. An incoming arrow charged to \(I\) can cost one at the prefix or at a new row, only once. A \(J\) arrow can now cost one at a new row. All other losses still cost at most two. This gives
\[
 G\ge51-\rho-I-m-h-2O+J,\qquad 6b\le146+\rho+h-J .
\]
Thus \(b=26\) also requires all three new late ranks, in addition to the ordinary tests. If any of the three rows has \(E_t=0\), then \(b\le25\). [Matrix output](bthird.json) and [projected counts](bend.json).

## How plausible are single digits?

This comparison is descriptive. The degree-200 calculation above has no primary doubling. For reference, the [classical table](https://spheres.konradvoelkel.com/classical-unstable/) and its 2-primary tables for [stems 25–31](https://spheres.konradvoelkel.com/classical-unstable/t/oda_stems_25_31/), [32](https://spheres.konradvoelkel.com/classical-unstable/t/miyauchi_mukai_stem_32/) and [33](https://spheres.konradvoelkel.com/classical-unstable/t/stem_33_low_spheres/) give 12 order-four and 55 order-two factors over degrees 4–36. The pooled length is 79. In the archived resolution through filtration 46, at degrees 6, 13, 14, 20 and 21 the raw dimension already equals the known length and the primary rank is one. At 26 and 33 the primary rank vanishes. Taking that low-degree chart as complete, the number \(v\) visible by primary doubling lies between 5 and 10.

If the residual density of hidden factors transferred to degree 200, scaling to the length ceiling 64 would give \(64(12-v)/(79-2v)=2.17\) to \(6.49\). The same calculation on degrees 22–36 gives 3.37 to 9.33. The unadjusted pooled density on degrees 20–36 instead scales to 10.29. Each reference degree has at most one order-four factor and the high-degree group could behave differently. There is no justified probability distribution here. [Reference values and sensitivity](calibrate.json).

## Replay

From this directory run the following commands with assertions enabled.

    python3 -B bshort.py
    python3 -B bthird.py
    python3 -B bend.py
    python3 -B calibrate.py

The first three check the new matrix and projection claims using the existing mathematical inputs. The fourth only reproduces the descriptive comparison.

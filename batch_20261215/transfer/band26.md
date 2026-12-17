# Partial halves at 26, 29 and 30

Assume the hypotheses and notation of [jumps](jumps.md) and [partial lifts](longer.md). Then
\[
 c_{26}-e_{5,26}\le1,\qquad
 c_{29}-e_{4,29}=0,\qquad c_{30}-e_{5,30}=0.
\]
The line at 26 has representative 4. The same bound holds for \(m_{23,26}+m_{24,26}\) by using actual halves starting at 23.

As in the partial-half argument, represent each class in the kernel defining \(e_{5,t}\), after an ordinary boundary subtraction, by twice a class on \(P[t-4,t]\). Its double is zero through \(t-1\) in that interval. When normalizing the half we need only preserve its **absolute** double through \(t\). A raw ordinary boundary can be removed from its leading symbol using the connecting representative of zero, which maps to zero absolutely. For a residual half starting at \(s=t-3\) in the two cases below, both \(h_{0,s}\) and \(h_{0,s+1}\) vanish and \(T_s\) vanishes on the second cycles. Thus the residual double is automatically zero through \(s+2\) in \(P[s,s+2]\) by the [first hidden formula](../../bockstein_20261214/inputs/work/differentials/hidden.md). This uses only the lift on that interval. Its terminal symbol at \(t\) therefore pinches into \(Q_{t,3}\). Initial first boundaries are removed by the usual exponent-two connecting corrections.

For \(t=26\) the half's first symbol at 22 belongs to the second cycles \(\langle1,4,8\rangle\), and is killed by \(h_0=(0,8,0,16)\). The ordinary third differential on 1 is nonzero and 4 is the ordinary third boundary from \(U(201,19)[1]\). Removing 4 leaves a half starting at 23. To see the remaining line explicitly, the third cycles at 23 are spanned by
\[
 16,\qquad 2+p_{2360}\,8,\qquad 4+p_{2249}\,8 .
\]
Indeed the respective third columns on masks \(1,2,4,8,16\) are \(4,p_{2360}\,32,p_{2249}\,32,32,0\) modulo 16. The paid boundaries include 16 and a class with bit 2. Remove them. The third remaining generator lifts through 26 on the Moore source. In \(V_{23}\) the corresponding raw columns on 256 and 512 are \(p_{2249}\,512\) and 512 modulo the exact second boundaries \(\langle258,4\rangle\). Their indicated combination vanishes. Subtract its bottom restriction. The residual half starts at 24 where \(T_{24}\) on second cycles has image \(\langle4\rangle\) and \(h_{0,25}=0\). This proves the bound.

For \(t=30\), the half's first symbol at 26 has no bit 2. Indeed \(T_{26}=(0,8,0,0)\), \(h_{0,27}=0\), and the only ordinary second boundary at 28 is 2. Remove the two ordinary boundaries \(1,8+q\,4\) from \(U(201,23)\) as in the [transfer calculation](PROOF.md). Only bit 4 remains. With that bit absent the residual starts at 27, where \(T_{27}\) is zero except on mask 16, excluded by the second differential. The [third calculation](jumps.md) gives \(c_{30}-e_{4,30}=0\). We can always remove the remaining bit by a finite Moore lift.

Use raw masks as in [the finite-source calculation](jumpcones.py), with the top cell in low bits. At \((k,n,s)=(1,194,25)\) the second cycles 2 and 192 have the **same** third differential \(8+p_{1938}\,2\) in \((1,193,28)\) modulo \(\langle1160,650\rangle\). The common and enlarged second-boundary spaces there coincide, so 194 is a third cycle. Right multiplication by \(\sigma\) on the Moore source (the operation h8C1) has columns
\[
 (0,2,0,0,0,0,16,0,0)
 \quad\text{on masks }(1,2,4,8,16,64,128,256,512).
\]
Thus 194 maps to 18 in \(V_{26}\), with bottom 4 and top 2. The same operation from \((1,193,29)\) into \(W_{30}\) is zero on the entire group. By naturality the fourth differential on 18 vanishes. Restrict a lift through 30 to the bottom sphere. This gives a half with leading symbol 4 and double zero through 30, since it extends on the Moore space. Its subtraction finishes the proof at 30.

The same argument applies to a half starting at 26 with terminal double at 29. Its bit 2 is again excluded, and removing the two boundaries and the bottom of the Moore lift leaves a half at 27 whose double is zero through 29 by the first hidden formula. This proves the asserted third-page exclusion at 29.

For actual halves at 26, the relative double need not vanish through 28 since the output 8 from bit 2 is an ordinary boundary. The same argument on the kernel of bit 2 still gives \(m_{26,29}+m_{26,30}\le1\).

## Independent ways to remove mask 4

If \(z_{24}=0\), the [linked cycle](../../bockstein_20261214/nonlinear_agent/linked.md) at 24 gives an actual double with symbol 4 at 26. Its absolute double is zero by exponent four. Subtract it from the half to remove the remaining bit. This needs no relative exponent assertion.

Independently suppose \(i_{29}=i_{30}=0\). The second cycle \(U(201,26)[2]\) lifts through 31. Any nonzero third or fourth arrow would cost extra incoming rank at 29 or 30, since the paid lines there already come from other sources on the same or earlier pages. The fifth target is zero since \(U(200,31)\) has zero fourth page. Apply equation (1) of [partial lifts](longer.md) with \(i=26,j=31\). The leading symbol of the image under \(R\) is 4. Its double through 30 is zero absolutely, since the connecting term from 25 dies on absolute projection. The image through 30 therefore supplies the same normalization.

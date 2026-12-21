# Lifting a class from the second layer

Use the inherited comparison of the double suspension fiber with the localized Goodwillie tower, the layer identifications and convergence. For the filtered statement use also the geometric hypotheses of [the lifting comparison](../lower/criterion.md), §§2–4. Ordinary Adams filtration on a spectrum is denoted by \(F\). In this note \(A=\Sigma M\), \(B,C,D,E,R\) denote the layers of arity \(4,8,16,32,64\), \(P\) denotes the stage ending at B, and \(X=\pi_{197}W(S^1)\). Write \(j\) for the map \(\pi_{197}B\to\pi_{197}P\). At prime two, length is the binary logarithm of order.

## The order calculation

Put
\[
 K_A=\ker(\pi_{197} A\longrightarrow \pi_{196}B),\qquad
 U=\operatorname{im}(\pi_{198}A\longrightarrow\pi_{197}B).
\]
For each later layer \(V\) write \(r_V\) for the length of the image from the preceding stage in \(\pi_{196} V\) and \(t_V\) for the length of the quotient of \(\pi_{197}V\) by the image from the preceding stage in degree 198. Exactness gives
\[
 \ell X=\ell K_A+\ell(\pi_{197} B/U)+\sum_{V=C,D,E,R}(t_V-r_V).
\]
The arity-64 target in degree 196 is zero. All terms of arity at least 128 miss these degrees by connectivity. This counts actual finite groups, including all extensions. For fixed later and second-layer data the exact threshold on \(|K_A|\) for \(\ell X\ge2\) is
\[
 2^{\max(0,\,2-\ell(\pi_{197}B/U)+\sum_V(r_V-t_V))}.
\]
Replacing each \(r_V\) by an upper bound and omitting \(t_V\) makes this a sufficient test.

## A filtered bound on the losses from B

Let \(I_s=j(F^s\pi_{197} B)\) and \(I_s^\infty=I_s\cap\operatorname{im}(X\to\pi_{197}P)\). For a spectrum \(V\) set
\[
 T_V(h)=\sum_{u\ge\max(0,h)}\dim E_2^{u,196+u}(V).
\]
Then
\[
 \ell I_s^\infty \ \ge\
 \ell I_s-T_C(s-1)-T_D(s-5)-T_E(s-13).                         \tag{1}
\]
In particular \(I_{17}^\infty=I_{17}\). If a separate known element of \(X\) has nonzero image in \(\pi_{197}A\), a single nonzero element in \(I_{17}\) forces \(\ell X\ge2\). Without the separate projection input, order at least four in \(I_{17}\) suffices. No survival in B or nonmembership in \(U\) is inferred from a second-page vector.

Here are the filtration details. Pull back the stages after P to the fiber of \(P\to \Omega^\infty A\). This gives an ordinary tower beginning at \(\Omega^\infty B\) with the same subsequent fibers and with the stage maps to the original tower. The pullback principal fibrations have the restricted classifying maps by naturality. Restrict the suspension variable to the odd spheres as in §§2–3 of the lifting comparison. All positive grades now are multiples of **four**. Indeed this holds first for \(\Omega^\infty B_i\) on the sphere Adams tower of B, by the symmetric power calculation. Products and the sums of grades in the cobar construction preserve this divisibility for each new fiber. The targets \(\Omega^\infty\Sigma V_i\) have simply connected values and transitions null after extension to mod-two homology on graded coalgebras. The towers are used only through arity 32 and only in a finite range of indices.

Start with \(c=0\) for the transitions of \(\Omega^\infty B_i\). For arity \(d=8,16,32\) the stable adjoint factors through degree \(d\) by the unitary polynomial comparison. In the diagonal argument of §4 there are now \(d/4\) possible positive grades, in descending order \(d,d-4,\ldots,4\). Glue them at indices \(a+c,\ldots,a+c+d/4-1\) to supply a lift to target index \(a\). The earlier-index map on each grade is homology-null. The pushout transition factors through the intermediate pushout moving down the newly attached quotient and its overlap first, then the earlier part. Over mod-two homology the first map factors through the earlier part and the second kills that part. The one-index spacing allows the intermediate pushout. The resulting transitions therefore lift successively through the Adams tower. With \(l=c+d/4-1\), the obstruction at index \(i\) factors through \(V_{(i-l)_+}\). Take the actual fiber into \(V_{(i-l-1)_+}\). For \(i>l+1\) the transition of fibers factors through the intermediate fiber with preceding source and higher target. The first map on graded coalgebras over homology projects trivially to the preceding source and factors through the loop of the higher target. The second kills this loop. This gives \(c'=l+1\), so \(l=1,5,13\) successively.

At each step in homotopy degree 197 the index of the lifting subgroup is at most the order of the image of
\[
 \pi_{196}V_{(s-l)_+}\longrightarrow\pi_{196}V_{(s-l-1)_+}.
\]
For \(s-l>0\), truncate the Adams tower at \(s-l-1\). Only the first row can have additional second-page classes. That row contributes nothing to the positive-gap image. Thus the length is at most \(T_V(s-l)\). When \(s-l\le0\), use the ordinary full group. Indices multiply under repeated lifting and cannot increase under passage to an image. This proves (1) after passing to the original P. Arity 64 has no further obstruction by the degree-196 vanishing.

## Numerical verification for the octic layer

The stem 196 dimensions in filtrations 0 through 14 for C are
\[
 0,2,1,4,5,12,8,8,10,15,14,11,3,5,2 .
\]
Their sum is 100. All rows from 15 through 25 are zero. Higher C rows, D rows above 11, E rows above one and all R rows vanish by the normalized relative bar support test of [the late-layer audit](../highvanish/main-audit.md). The short check below explicitly enumerates this support. For C the first excluded case is filtration 26, with degree \(196+26-9=213\). Twenty-six factors of weight at least eight leave five, which cannot be obtained from the allowed weight increments or a further factor.

[The C evaluator](laterbatch.cc) uses the length-three admissible words with final index two or three, shifted down five. This is the [Nervo layer module, Proposition 1.3.1](https://arxiv.org/pdf/2609.31269#page=12). It computes single squares of power-of-two degrees by Adem reduction. For a general positive degree \(d\) other than a power of two put \(x=2^{\nu_2(d)}\). The Adem relation for \(Sq^x Sq^{d-x}\) has \(Sq^d\) with coefficient one since \(\binom{d-x-1}{x}\) is odd. All remaining square degrees are smaller. The antipode recursion gives \(\chi Sq^d=\sum_{j=1}^d Sq^j\,\chi Sq^{d-j}\).

For a Milnor index \(r=(r_1,r_2,\ldots)\) put \(a=\sum r_i\) and \(v=2(r_2,r_3,\ldots)\). The product \(Sq(v) Sq^a\) has coefficient one on \(Sq(r)\). Indeed in the Milnor coproduct only the terms \(\xi_i\otimes 1+\xi_{i-1}^2\otimes\xi_1\) on each generator can contribute. Thus take integers \(0\le m_i\le r_{i+1}\) for \(i\ge1\), \(m_0=a-\sum_{i\ge1}m_i\ge0\). The output index is \(u_i=2(r_{i+1}-m_i)+m_{i-1}\), with coefficient one exactly when this sum has no binary carries for every \(i\). Taking every \(m_i=r_{i+1}\) yields \(u=r\). Every other term has strictly larger sum of entries at the same degree. This terminates the triangular recursion, with \(\chi Sq^a\,\chi Sq(v)\) as the product after reversing factors. The cached matrices are indexed by the input cell degree.

As in [the strip calculation](strip.md), tensor Lin's resolution diagonally with the module. In fixed internal degree the unit term for \(Sq(r)\) is the matrix of \(\chi Sq(r)\) on the module. The program calculates both adjacent matrices, checks their composite is zero, and subtracts their ranks from the middle dimension. In addition, every incoming rank in filtrations 1 through 15 agrees with the outgoing rank in the neighboring stem in the independent §195 table. The rank records are in [part one](c196a.out), [part two](c196b.out), and [part three](c196c.out).

Run \(\texttt{python3 -B later_check.py}\) for the arithmetic, independent rank comparison and cutoff checks. From this directory run \(\texttt{sh later_replay.sh /absolute/path/to/S0_Adams_res_261.csv}\) to recompute the matrices from the original Lin CSV. The replay uses smaller batches and compares every recorded dimension and rank.


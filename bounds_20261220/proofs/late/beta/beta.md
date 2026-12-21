# A zero leading attachment and five involutions in the aggregate fiber

Use the sphere and circle towers, positive-degree comparison and convergence conventions of the fourth-stage argument. In particular \(B_i=\Sigma^{-2}S^3(i)\), \(A_i=S^1(i)\), \(D=W^1(4)\), \(E=W^1(5)\). The adjacent attachment
\[
       \beta_3\colon \pi_n B_3\longrightarrow\pi_{n-1} B_4
\]
lowers stable Adams filtration by at most one. The relevant two leading maps on ordinary second pages satisfy

| Domain | Codomain | Domain dimension | Codomain dimension | Possible ranks |
|---|---|---:|---:|---:|
| \(B_3(198,6)\) | \(B_4(197,5)\) | 5 | 1 | 0 |
| \(B_3(199,5)\) | \(B_4(198,4)\) | 3 | 3 | 0 or 2 |

The second statement concerns the leading map only. The full incoming rank \(\nu\) on the fourth sphere layer also includes lower-filtration and earlier-stage sources.

## Implications for actual groups

By the [direct transfer calculation](../rel/transfer.md), \(f_3 s_4 F^4 A_4(197)\subseteq F^6 B_3(198)\). By the first line of the present calculation, \(\beta_3 F^6 B_3(198)\subseteq F^6 B_4(197)=0\). The fourth-stage comparison gives \(\beta_3 R_4=f_4 F^4 A_4(197)\), with \(\ell f_4 F^4 A_4(197)=\epsilon\), the rank of the ordinary stable \(d_2:D(197,4)\to D(196,6)\). Therefore
\[
               \epsilon=0,\qquad f_4 F^4 A_4(197)=0.
\]
Here the comparison with the actual differential is the one in **fourth.md** in the accompanying stage proof. It uses the positive-filtration permanence in \(B_4(197)\), the Ext connecting isomorphism to \(D(196,6)\), and the filtration-preserving Whitehead equivalence.

The aggregate fiber \(\mathcal K=\operatorname{fib}(T_5\to T_3)\) now contains a subgroup \((\mathbb Z/2)^5\). Indeed in the truncated ordinary Adams tower for \(D\) starting at four, all \(3+4\) dimensions in rows four and five survive to the quotient by row six. The only possible outgoing differential was the just-excluded one. The quotient is elementary by the zero \(h_0\) product from row four. Hence the finite two-group at that stage has at least seven independent involutions. At most \(3-u\) are lost on projection to the ordinary group, where \(u\) is the actual rank of \(\pi_{198}D\to\pi_{197}E\). By the Moore lifting argument the remaining directions have order-two lifts. The image of the fifth layer independently contributes \(1-u\). This is the truncated-tower estimate of **dtest/rows.md** and **moore_layers.md** in the earlier lifting proof with the outgoing cost set to its actual rank.

Consequently \(G\ge 6-w\) including the independent periodic class, with \(w\) the elementary rank of the image of \(\pi_{198}T_3\to\pi_{197}\mathcal K\). In particular this improves \(G\ge3\) if \(w\le2\). It does not assert that all five involutions survive projection to the full unstable group.

## Why the comparison has linear equations

Use the argument of the earlier **work/crosscheck/incoming4.md**, §§1–2 for the boundary between these two layers. We recall the precise restriction needed. Put \(J=\Sigma^{-1}B_3\). The stable adjoint of the looped attachment factors through the reduced quadratic approximation \(P(J)\) to \(\Sigma^\infty\Omega^\infty J\), on spectra. This follows from polynomial truncation in the sphere variable at degree 16, since \(J\) has homogeneous degree 8, and the omitted terms have slope at least 24. The tower \(P(J_i)\times_{J_i}J_{i+1}\) formed with a minimal stable Adams tower has mod-two homology-null transitions. Indeed a transition factors through \(P(J_i)\). Over the field its first step lands in the quadratic subobject since the linear transition is null, and its second step kills that subobject since taking the extended square after extension to the field preserves the chosen nullhomotopy. Successively lift to the minimal target tower and precompose by the infinite loop space units. This constructs the shifted pointed maps of towers whose action on homotopy realizes the boundary.

The comparison of successive fibers therefore commutes with their adjacent primary arrows. On the window of \(B_3\) stems at least 105 and output \(B_4\) stems at most 198 the entries of this square are ordinary stable Steenrod operations. In detail, use a single input Eilenberg–Mac Lane factor in the twice-looped source and project to a single output factor in the once-looped target. The least degree of an input is \(105-1-2=102\), and the greatest output degree is \(198-1=197\). Thus all these operations are in the stable range and there are no products of two positive inputs in the output. Smaller intermediate degrees cannot contribute by connectivity. Larger intermediate degrees cannot contribute because the remaining map cannot lower generator stem. The primary resolution entries have positive degree by minimality, and the intervening equal-loop comparisons are nondecreasing in stem by connectivity. This also justifies composition using the restricted operations.

Let \(S_i\) denote the free module in resolution index \(i\) of the length-three module ending in indices at least four, and \(R_i\) that for the length-four module with the same terminal restriction. Their word coordinates respectively shift cohomology of \(B_3,B_4\) up by 5 and 7. Thus the shifted comparison in the allowed window gives Steenrod matrices
\[
     F_i:R_i\longrightarrow S_{i+1},\qquad
     d_S F_i=F_{i-1}d_R\quad (i\ge1),
\]
of word degree zero. In fact a generator of \(R_i(t)\) has stem \(t-i-7\), exactly the stem of a generator of \(J\) in \(S_{i+1}(t)\). At a coefficient of the equation from \(R_i(t)\) to \(S_i(v)\) we impose \(v-i-5\ge105\), \(t-i-7\le198\). The scalar part of \(F_i\) transposes to the leading map. This does not require identifying the forward attachment with a specific algebraic Hecke map.

## Small certificates in the raw Steenrod algebra

Both desired matrices have word degree 209. Use the minimal resolution of **rel/minimal.md** for \(S\), and exactly the same procedure for \(R\). For the latter the projected module has shift 60 and weights \(8,12,14,15\). This follows immediately on multiplying by the Hilbert polynomial of \(A(2)\) and counting admissible length-four words ending in at least four. The quotient procedure again checks the rank in each degree. For \(R\) the run to degree 218 supplies actual lifts through 210.

A certificate is a sum of chosen coefficients of the matrix equations above. Each summand consists of an index \(i\), an \(R_i\) generator \(z\), an \(S_i\) generator \(g\), the degree of the intervening operation, an admissible word, and a binary output mask. Read from low byte to high byte for word order. The scalar functional at this entry is the sum of the masks times the coefficients of the indicated words. The two certificates are in **w5.txt** and **w4.txt**, with 16 and 32 terms respectively.

For clarity suppose the coefficient at \((i,z,g)\) is the functional \(L\). Writing the differential entries on the left of the generators, a possible coefficient \(w\) of \(F_i(z)\) at generator \(h\) contributes
\[
                       L(w\,d_S(h,g)).
\]
A possible coefficient \(w\) of \(F_{i-1}(h)\) at generator \(g\) contributes \(L(d_R(z,h)\,w)\). These two contributions account for every term. Sum them for each matrix position and each admissible \(w\) of the required degree.

Every \(L\) used annihilates \(A(2)^+A\). The verifier tests all \(Sq^a w\) with \(a=1,2,4\) and appropriate word degree. Thus data in the last eight degrees of the \(S\) calculation suffice. In the first product formula, if the degree of \(w\) is between one and seven then \(w\in A(2)^+\) and the result is zero. For degree zero at \(t=209\) use the projected representative in \(S\), whose omitted correction lies in this same ideal. All other rows required have ordinary actual differentials in the stored range. For efficiency, when testing the first product one can also skip any positive \(w\) starting with a square of degree below eight or of odd degree. An odd square of degree \(a>1\) equals \(Sq^1 Sq^{a-1}\). No such omission is used on the second product.

The independent script **verify.py** uses the Adem relations on ordinary words. All contributions except the desired scalars cancel. In the first certificate the resulting scalar columns have masks \(1,2,4,8,16\), so all five coefficients vanish. In the second the nine scalar columns have masks \(1,2,4,8,16,32,64,128,72\). The allowed row-major masks are \(0\) and \(328\), the latter giving the three rows \(0,1,5\) of rank two. In particular a matrix of rank one or three is impossible. The raw tests run in the smaller windows \(136\) through \(197\) and \(106\) through \(198\), respectively.

## Verification and reproduction

From this directory use **python3 -B verify.py** to verify the witnesses directly from the restricted differential records in **certificate.json**. These records are extracted by **gather.py**. The two large input resolutions can be regenerated by running **sh replay.sh**. With the prior **rel** run already on disk, **sh replay.sh reuse** omits that step. The full run also rediscovers the witnesses by the search in **cert.cc**. This uses projected linear equations, streaming one column for each possible comparison coefficient into a binary elimination. The direct check above is independent of the elimination and of its pivot choices. It uses the same minimal-resolution input.

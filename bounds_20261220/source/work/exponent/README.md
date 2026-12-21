# An η constraint and a test of the degree-lowering operation

This directory is exploratory. No reduction to the project ceilings from this test has been booked.

## Geometric restrictions on a possible order-four summand

Write \(A_n=\pi_n(S^3)_{(2)}\), \(D_n=2A_n\), \(e\) for precomposition by the suspended Hopf map, and \(V_n=A_n[2]/D_n\). In this degree range the groups have exponent four. Thus \(b_n=\dim D_n\), \(a_n=\dim V_n\). By [Theriault, Proposition 3.4 and its proof](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A91D310265DC90779CC2A34CAFDED0F0/S0008439500021172a.pdf#page=8), one has
\[
 2 x = e T x = T e x,
 \qquad
 T:A_n\longrightarrow A_{n-1}[2].
\]
Indeed take the projection of the looped section \(\Omega\delta\) to the sphere, then the homomorphism of the map \(\bar\eta:\Omega S^5\to S^3\). Projection out of the homotopy fiber of squaring lands in the kernel of squaring. Precomposition with a suspended map of the domain commutes on the homotopy groups of based maps after adjusting the loop indices. These statements require only the indicated high dimensions. The proof uses the actual section, with no assumption that the self-equivalence corrected to define that section is the identity on homotopy.

For example, \(e\) carries a choice of order-four generators of \(A_n\) to independent vectors of \(V_{n+1}\), since applying \(T\) recovers their doubles and \(T(D_{n+1})=0\). The same argument with the two maps interchanged puts \(b_n\) independent vectors in \(V_{n-1}\). **Thus \(b_{200}\le\min(a_{199},a_{201})\)**. Moreover,
\[
 \operatorname{rank}(e:A_n\to A_{n+1})=b_n+b_{n+1}+\operatorname{rank}(\bar e:V_n\to V_{n+1}).
\]
Here \(\ker e\subset A_n[2]\) and \(e(A_n[2])\supset D_{n+1}\) give the two terms. Adding the bounds on \(b_n\) and \(b_{n+2}\) in \(a_{n+1}\) would require a separate independence argument.

## A related operation on the unstable Adams second page

Use [Baer, §2](https://arxiv.org/pdf/2609.23984#page=3) for the lambda algebra conventions. On nonempty words in \(\Lambda(3)\) define
\[
 R=\lambda_1 H_3,
\]
where \(H_3\) takes the coefficient after the initial \(\lambda_2\), zero on other words. This sends absolute degree \(n\) to \(n-1\) at the same filtration. Here are checks internal to the differential graded algebra. No identification with \(T\) is needed for them.

* Multiplication \(\lambda_1\Lambda(5)\subset\Lambda(3)\) is a cochain map. The two extra first letters are treated by \(\lambda_1\lambda_3=0\) and \(\lambda_1\lambda_4=\lambda_2\lambda_3\), with \(\lambda_3\Lambda(9)\subset\Lambda(5)\). For the last assertion the ordinary unstable composition range gives \(\lambda_3\Lambda(8)\subset\Lambda(5)\). More generally \(\lambda_3\Lambda(9)\subset\Lambda(5)\) follows by viewing \(\lambda_3\) in \(\Lambda(5)\) and handling first letter 8 and subsequent maximal doublings by \(\lambda_i\lambda_{2i+2}=\lambda_{i+1}\lambda_{2i+1}\). Equivalently the usual admissibility rewrites never raise a first index past its bound when the excess of one is passed through a chain of maximal doublings. This shows \(R^2=0\), since the only nonzero \(H_3\lambda_1\) has an initial \(\lambda_3\) factor.
* Define the derivation \(D(\lambda_i)=\lambda_{i+1}\) in the lambda algebra with \(\lambda_{-1}\) allowed. This is compatible with its defining relations, the iterated derivations of \(\lambda_i\lambda_{2i+1}=0\). Removing terms with rightmost \(\lambda_{-1}\) after applying the commutator gives \(dD+Dd=[\lambda_0,-]\) and \(dD^2+D^2 d=[\lambda_1,-]\) on nonnegative letters. For the first identity, \(D+\lambda_3 H_3\) preserves \(\Lambda(3)\) and has the same commutator with \(d\). On positive stems \(\lambda_0x=\lambda_1^2 H_3 x\), because a nonempty admissible word of positive stem starts with either 1 or 2, and \(\lambda_0\lambda_1=0\), \(\lambda_0\lambda_2=\lambda_1^2\).
* For \(y\in\Lambda(5)\), write \(P_i y\) for stripping the initial \(\lambda_i\), zero on other words. Then \(K y=D^2 y+\lambda_5 P_3 y+\lambda_6 P_4 y\) stays in \(\Lambda(5)\). In \(d(\lambda_1K)+(\lambda_1K)d\), the extra terms after \(\lambda_1[\lambda_1,-]\) have initial index at least 3. Indeed \(dP_4=P_4d\), \(d\lambda_5=\lambda_3\lambda_1\), \(d\lambda_6=\lambda_5\lambda_0+\lambda_3\lambda_2\), \(\lambda_1\lambda_3=0\) and \(\lambda_1\lambda_5=\lambda_3\lambda_3\). All the other terms are already in \(\Lambda(3)\), so this higher-index sum must vanish. Consequently the two homotopies together give \(h_1 R=h_0\) on positive stems, using right multiplication for the \(h_i\). The hopf coefficient commutes with right \(\lambda_1\) in this range, hence \(R h_1=h_0\) also.

The numerical test below conditionally treats \(R\) as commuting with \(d_2\) and admitting a chain lift of internal degree one on the high-stem strip. A prospective geometric proof uses \(H_3\) followed by \(S^5\to BS^3\) detecting \(\eta\). The primitive module \(N\) for \(H^*(BS^3)\) is spanned by the iterated squares of the generator in degree 4. Its module loop is \(\Sigma^3\mathbb F_2\) and the first left derived loop vanishes by injectivity of the top-square operation. This suggests the chain lift between resolutions. A compatible tower comparison still needs proof. The numerical test does not assume that the looped section in Theriault is this map.

## Computations

Programs are to be run from this directory. The sparse solver uses the corresponding secondary solver's arithmetic with zero inhomogeneous term and filtration shift zero. The leading matrices satisfy \(h_1 R=h_0\) and \(h_0R=0\). For the test, \(h_0R=0\) also follows from \(h_1R=h_0\) and \(R^2=0\). The joint calculation eliminates quadratic monomials from \(d_2^2=R^2=d_2R+Rd_2=0\) over the Boolean ring and iterates after each new linear relation.

```
python3 build.py
clang++ -std=c++17 -O2 -mcpu=native rmap.cpp -o rmap
./rmap ../secondary/power28.alg ../secondary/u18a.res r18d15.json 16
python3 bound.py 11 18 151 200 r18d15.json ../secondary/u18cc.json
```

For \(11\le f\le18\), \(151\le n\le200\), through operation degree 15, the lift equations and normalizations have rank 5,870 on 5,958 entries of \(R\). The joint constraints give 28 additional linear relations over these and the secondary calculation. They leave its 109 forced rank units unchanged. At \(n=200\) the two forced outgoing rank units at filtrations 14 and 15 were already present. **Net additional reductions for \(a+2b,a+b,b\) are \((0,0,0)\)**.

The endpoint experiment adapts the incoming-image solver to the degree-lowering map. At filtration 15 the vector of mask 64 in the \(n=200\) resolution is a forced \(R\)-cycle and has \(d_2\) output of mask 8 in \(n=199\). The known incoming vector of mask 10 at filtration 17 has \(R\)-image zero. Therefore an \(R\)-boundary at filtration 15 with mask-64 coordinate nonzero would force an additional incoming rank at filtration 17. The endpoint test through degree 16 permits all \(R\)-boundaries to have that coordinate zero. **Net additional reductions are again \((0,0,0)\)**. This is an inconclusive test of a very specific obstruction.

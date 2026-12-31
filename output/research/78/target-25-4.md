# A joint product test for the pair (25,4)

**Status.** The pair still has one integer witness. Under the repository's hypotheses it requires a ten-dimensional subspace of a particular joint image in degree 200. It also requires an involution in degree 199 with zero right product and a specified nonzero left product. I have not proved either requirement impossible.

This argument uses the hypotheses, original masks and inclusive cutoffs of [pi200-s3 at b2c61dc](https://github.com/3spm/pi200-s3/tree/b2c61dcc28d97ffba56cc5770a38c1502d3af753). The accompanying program checks the finite linear algebra and the integer enumeration. The homotopy inputs are identified below.

## The proposed test

Let \(A_s(n)\) be the ordinary stage group through \(s\) and \(I_s(n)\) the image from \(s+1\). Set
\[
 P=I_{34}(199)[2],\qquad B=I_{35}(200),\qquad
 M:P\longrightarrow B\oplus B,\quad y\longmapsto(ey,Jy).
\]
Here \([2]\) means the subgroup killed by two. The two operations are right composition with the suspended Hopf map and left composition by \(\eta_3\) after suspension. The endpoint conventions are those of [finite matching](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/74-theory/matching.md).

The candidate implies all three inequalities
\[
 \dim eP\ge6,\qquad \dim J(P\cap\ker e)\ge4,\qquad
 \dim\operatorname{im}M\ge10 .
\]
A more specific test is available. Write \(B_{\rm act}\) for the image of the actual group in \(B\), and \(k=X_{35}[32],\ f=X_{35}[4]\). The candidate forces
\[
 \boxed{F^{32}B_{\rm act}\oplus\langle k,f\rangle
       \subseteq J(P\cap\ker e).}
\]
In particular a test at grade 32 can focus on the left product of a right-null class. An upper bound of nine for the joint rank or three for the second rank would exclude this candidate. Neither bound is part of the input.

## The ten inputs

The [enumerator](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/w.py) has 120 refinements. The only one for (25,4) has state CSCCC, \(A_{30}=1,A_{32}=0\), and \(i_{18}=j=i_{32}=i_{34}=0\). There are four independent actual doubles with leading grades 18, 30, 32, 34. Denote their images through 35 by \(d_{18},d_{30},r,u\). Choose \(r\) to be the actual component of \(2a_4+v\), where \(v=X_{35}[21]\), and choose \(u\) to be the actual component of the lift of \(X_{34}[6]\). Both choices are doubles since the final three surviving directions are all used by doubles and the split tail vanishes through 35. The [cut calculation](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/74-theory/cuts.md) gives
\[
 2a_4=r+v+\epsilon k,\qquad 2a_3=k.
\]
The actual image intersects the terminal layer trivially. The three terminal vectors \(f,k,v\) are independent. Among terminal classes only the line on \(k\) lifts through 37. This accounts for the possible change by \(k\) when using a relative lift of the grade-34 generator.

For each double \(d=2x\) take the restriction of \(Rx\). The [actual identities](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/73-doubles/README.md) give \(2Rx=0\) and \(eRx=JRx=d\). This supplies the four inputs with outputs \((d,d)\). No equality between the two products of an arbitrary finite-stage class is assumed.

The next six inputs are restrictions of lifts starting in the indicated grade and defined through at least 35. All six belong to \(P\) by [the exponent bound in degree 199](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/adj199.md). The table allows independent binary coefficients. Write \(C=\langle f,k\rangle\).

| Start | Right product \(e\) | Left product \(J\) |
|---|---|---|
| 29 | \(r+a u+b k\) | \(u+c k\) |
| 31 | \(v\) | \(r+v+u+\epsilon' k\) |
| 32 | \(u+d k\) | in \(C\) |
| 33 | \(k\) | in \(C\) |
| 34, first combination | 0 | \(f\) |
| 34, second combination | 0 | \(k\) |

The following facts justify the table, including its cutoff at 35.

- At 29 use the normalized lift of \(Y_{29}[4]\) from [the simultaneous products](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/eta36.md) and [the matching argument](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/two_products.md). Both products lift through 37. The left one is \(u\) through 34. For the right one the table in [§73](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/73-doubles/README.md#the-test-for-every-lift-from-28) uses only the bottom through 31. It vanishes through 31 after the given corrections and reads one on test 5 at 32, since the grade-28 input is zero and bit 4 at 29 is one. The subsequent lift supplies the second kernel, and \(i_{32}=0\) preserves the test. There is no surviving grade 33. Projection through 34 therefore reads \(r+a u\), with at most the terminal change \(b k\) through 35.
- At 31 the two entries on the **same input** follow from [the preimage of the terminal class](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/two_products.md). The right entries at 32 and 33 follow from the two adjustments to that input in the same proof. The grade-32 lift extends through 36, so its product extends through 37.
- For the two left entries at 32 and 33 apply [the relative interval argument](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/74-theory/j34.md#using-the-relative-interval). The input through 35 gives its shifted left product through 36. This suffices to exclude the third loss on unit 128 at grade 33 and place the grade-34 symbol in the second kernel. Remove the second images from 31 at grade 33 and from 32 at grade 34. A remaining 6 would contradict survival of its Hopf image on the five-sphere interval starting at 30, since the left product has zero Hopf image there. Thus the products are terminal. By [the terminal left product criterion](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/early_boundary.md), the terminal part of the left image from filtration 22 or higher is exactly \(C\) when \(i_{32}=0\).
- At 34 the two inputs \(Y_{34}[2],Y_{34}[16]\) have right columns zero and left columns spanning \(C\), by [the finite EHP calculation](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/74-theory/finite.md#rank-consequences-for-degree-200) and [the terminal check](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/early_boundary.py).

## Elimination

The four diagonal inputs and the rows at 31 and 33 have six independent right products. Use the two rows at 34 to cancel any left component in \(C\) without changing the right component. In particular the row at 33 can be made \((k,0)\). This removes any right \(k\) from the rows at 32 and 29. The row at 32 now gives \((u,0)\). Subtract the diagonal input for \(u\) to get \((0,u)\). In the row at 29 clear the left component and the possible right \(u\) to get \((r,0)\). Subtract the diagonal input for \(r\) to get \((0,r)\). The four independent right-null outputs are therefore \(f,k,u,r\) on the left, proving the claimed inclusion and the joint bound.

## A smaller test through 28

Let \(\rho_s\) denote restriction through layer \(s\), and let \(G\) be the actual degree-200 group. Inside the degree-199 group through 28, the candidate forces
\[
  \dim_{\mathbb F_2}\left(\rho_{28}(P\cap\ker e)
                       \cap \rho_{28}(RG)\right)\ge 2 .
\]
Here the kernel is taken **before** restriction, so the right product must vanish through 35.

In fact, using just the six late rows we can choose \(z_u,z_r\) starting at 29 or later with
\[
 Mz_u=(u,0),\qquad Mz_r=(r,u).
\]
For \(z_r\) remove the possible right \(u\) using \(z_u\) and leave the left \(u\) in place. Choose actual halves \(x_u,x_r\) of the indicated doubles through 35. Restrict the following inputs to \(P\):
\[
 t_u=Rx_u+z_u,\qquad t_r=Rx_r+z_r+t_u.
\]
Then \(Mt_u=(0,u)\) and \(Mt_r=(0,r)\). Their restrictions through 28 agree with those of \(Rx_u\) and \(R(x_r+x_u)\). If any nonzero combination vanished there, the corresponding actual half \(x\) would satisfy \(Rx\in F^{29}\). Since \(i_{32}=0\), [the obstruction to late halves, equation (2)](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/74-theory/j34.md) gives \(2x=0\), contradicting independence of \(r,u\) through 35.

In addition, any \(t\in P\) with \(et=0\) and \(Jt=r\) must be visible through 21. Otherwise \(v\) would be a left product from filtration 22 or later by adding the late preimages of \(2a_4,2a_3\) from [the filtered involution lift](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/74-theory/square.md#a-lift-of-a-double-by-an-involution), contradicting \(i_{32}=0\) by [the terminal criterion, equation (6)](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/early_boundary.md). A proof excluding this single simultaneous preimage would suffice. The argument gives no such exclusion yet.

The precise test at 21 uses the repository's \(D_{33}^{\circ}\) and \(D_{34}\), the restrictions of left kernels defined in [the early boundary calculation](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/early_boundary.md). Set \(E=\rho_{21}(P\cap\ker e)\). The candidate forces
\[
 \dim\frac{E\cap D_{33}^{\circ}}{E\cap D_{34}}=1.
\]
Indeed the adjustment of \(t_r\) to a left preimage of \(v\) keeps its restriction through 21 unchanged. By equation (1) of that calculation this restriction represents the nonzero coset of \(D_{33}^{\circ}/D_{34}\), which has dimension at most one. It belongs to \(E\) by the original choice of \(t_r\). Thus proving \(E\cap D_{33}^{\circ}\subseteq D_{34}\) would suffice even if \(D_{33}^{\circ}\ne D_{34}\).

## Replay

Run `python3 -B check-25-4.py /path/to/pi200-s3`. The checker confirms the unique row and tests 2,048 assignments, including the weaker option of allowing an extra terminal \(v\) in both unknown left entries. The joint rank bound is unchanged in that weaker check. The exact inclusion uses the displayed table. The checker does not calculate the unresolved homotopy groups.

# Filtration 37 admits a nonzero fourth-page class

Use \(U_r(n,s)\) for the unstable Adams sequence on \(S^3\) with
absolute stem \(n\), and \(M_r(n,s),S_r(n,s)\) for the stable Moore
and sphere sequences in ordinary stems. Use the
[primary comparison](../highvanish/omega2.md)
\(\nu_r:U_r(n,s)\to M_r(n-4,s-1)\) of
[Baer, Theorem 2.5](https://arxiv.org/pdf/2609.23984#page=4).
Mask \(2^j\) means basis vector \(j\), starting at zero.

**Lemma.** The class of mask 32 at \(U_2(200,37)\) is nonzero on the
fourth page. More precisely the unstable incoming third differential
has zero mask-128 coordinate after applying \(\nu_3\). This uses only
the primary image calculation below and the ordinary stable secondary
input of [the cone-of-eta calculation](../lower/proof_eta.md).

## Exact dimension of the source image

Write \(W=\Lambda(3)/\Lambda(1)\), \(T\) for the two-cell Moore
lambda complex with cell degrees 2 and 3 in filtration one, and
\(Q=T/W\) for the quotient using Baer's injection. In internal degree
232 the cohomology sequence gives
\[
 \dim H^{34,232}(Q)=
 \dim\operatorname{coker}\nu_2(201,34)
 +\dim\ker\nu_2(200,35).
\]
Indeed the relative stems on the two sides are \(232-34=198\)
and \(232-35=197\). The removed \(\Lambda(1)\) in this region has
no cohomology, since its words have relative stem zero.

By the [Hecke resolution, §§1–7](../highvanish/hecke.md), there is
an exact complex \(0\to Q\to C_2\to C_3\to\cdots\) with
\(H^{a,t}C_k=\operatorname{Ext}_{\mathcal A}^{a-k,t}(D_k,\mathbb F_2)\).
Here \(D_k\) has the admissible length-\(k\) square words ending
in 2 or 3. Let \(Z_k\) be the image in \(C_k\). Both
\(H^{33,232} Z_3\) and \(H^{34,232} Z_3\) vanish. For the first group,
the successive terms bounding its dimension have Ext filtration
\(36-2k\) for \(k\ge3\). For nonnegative filtration the least possible
internal degree is at least
\[
                   2(2^k-1)+2^k(36-2k)\ge254>232
\]
by freeness over \(\mathcal A(k-1)\). This bound is smallest at
\(k=3\) in the indicated range. The second group has Ext filtration
one larger and obeys the same estimate. The sequence therefore gives
an **isomorphism**
\[
 H^{34,232}(Q)\simeq H^{34,232} C_2
      =\operatorname{Ext}_{\mathcal A}^{32,229}
           (\Sigma^{-3}D_2,\mathbb F_2).
\]
The latter is the second-layer primary group at stem 197 and
filtration 32. Its cochain dimension, cycle dimension and boundary
dimension are \(533,271,268\) by
[the primary computation](../stabletails/s37.md), so its dimension
is three. This part uses no secondary comparison of the Hecke complex.

## Six source vectors without a full resolution at stem 201

The comparison uses an ordinary free chain lift from the shifted
Moore resolution to the shifted unstable one, as proved in
[omega2.md](../highvanish/omega2.md). Keep only equations up to
operation degree 12. In a primary chain identity of degree at most 12
each unknown map coefficient has degree at most 11 since minimal
differentials have positive-degree entries. Thus the actual solution
satisfies every retained equation. The computation uses no homotopy
normalization of the unknowns.

The comparison at \((200,35)\) is a \(6\times 7\) matrix. Take
columns \(3,5,6,2,0,4\) in that order. Their pivots in the ordered
row basis \(2,4,8,1,16,32\) are all one, with possible extra terms
only in preceding rows. Thus it has rank six. The kernel dimension
is one. The preceding identity gives
\[
 \dim\operatorname{coker}\nu_2(201,34)=3-1=2.
\]
The target \(M_2(197,33)\) has dimension eight. Hence the desired
image has dimension six exactly.

To determine that image, take a vector \(h\) annihilating it.
In the dual free resolutions, the combination of the eight Moore
generators with coefficients \(h\) must map to a sum of positive
operations on unstable generators in absolute stems at most 200.
There are no same-stem terms in the differential of the eight
Moore generators, as checked directly in the resolution. Hence
every term on the other side of their chain equation uses a
comparison variable from the calculation through stem 200. In
particular, no previous unknown scalar at stem 201 occurs.

For the given combination, any positive coefficient of its image
may be treated as a fresh variable. Eliminate these variables from
the chain equation. The elimination matrix is independent of \(h\),
since only the target unstable differential occurs in its columns.
The residuals are linear in \(h\), with coefficients affine in the
earlier comparison parameters. Each residual vector across the
eight generators must pair to zero with *every* such annihilator,
so belongs to the actual image for the actual choice of parameters.
This is exactly the computation in [recover.inc](../exponent/recover.inc)
and [testaff.inc](../exponent/testaff.inc).

The following six residuals suffice. An asterisk is an unknown binary
coefficient, with no independence assumption.

| Residual row | Vector in \(M_2(197,33)\) |
|---|---|
| 0 | 1 |
| 3 | 2 |
| 15 | 8 |
| 19 | 16 |
| 9 | \(4+{*}\cdot8\) |
| 17 | \(128+{*}\cdot16\) |

These span six dimensions for every choice. The exact dimension above
proves
\[
             \operatorname{im}\nu_2(201,34)
                      =\langle1,2,4,8,16,128\rangle.
\]
In particular every image has zero mask-32 coordinate.

## Effect on the differential

The target class maps to mask 128 in \(M_2(196,36)\) and is an
unstable second-differential cycle by [the cycle test](../exponent/lower37.md).
In the Moore target the incoming second-differential boundaries are
\(\langle 6,32\rangle\). Thus its mask-128 coordinate rules out
an incoming unstable second differential and remains well-defined
on the third page.

For every Moore second-differential cycle \(v\) at \((197,33)\), the
mask-128 coordinate of \(d_3v\) equals the mask-32 coordinate of \(v\).
For clarity, the top pinch from the source reads its upper three
coordinates as bits zero through two on \(S_2(196,33)\). On the
target it reads its upper five coordinates as the sphere bits at
\((195,36)\). For a pinched cycle \(x\), bits zero and two are equal.
The [cofiber-of-eta test](../lower/proof_eta.md) gives
\(h_1d_3x=16\cdot x_0\) in raw sphere coordinates with zero
ambiguity, and \(h_1\) has columns \((0,0,0,0,16)\) there. This
proves the identity by naturality of the pinch.

Every unstable third-differential preimage at \((201,34)\) has Moore
image represented by a cycle in the six-dimensional subspace just
computed. The mask-128 coordinate of its third differential therefore
vanishes. This excludes an incoming third differential on mask 32.
The [outgoing tests](../exponent/lower37.md) show that this class
passes all outgoing differentials, completing the lemma.

The immediate effect on both global bounds is zero. An unstable
incoming differential of length at least four can have source
filtration at most 33. The Moore class is already a third-differential
boundary, so ordinary comparison on later pages alone cannot exclude
these remaining sources.

## Verification

From this directory run **python3 -B exclusion34.py** for a direct
check of the six rows and the two triangular minors. The independent
ungauged comparison is regenerated by **sh replay34.sh**. It uses
the existing minimal inputs **y200_44.res** and **q198.res** and mode
4, in which the gauge bit is off. The primary dimension is checked
in both **t21.dims** and **replay37.dims**. For the stable secondary
rows run **python3 -B ../lower/check_eta.py**. For the second
candidate and the full unstable pair see [pair37.md](pair37.md).

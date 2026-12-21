# Recovering the next symbol of a filtered comparison

The input here is the tower zigzag in [R_comparison.md](R_comparison.md). This argument uses precisely the stable track equivalence and the endpoint primary and secondary coordinates of the project's [track calculation](../work/differentials/tracks.md). A map on the second page by itself gives no such next symbol. The construction below explains the extra information carried by the zigzag of **tower maps**.

## A group which is invariant under comparison

For a pointed tower \(Y\), write
\(P[i,j]=\operatorname{fib}(Y_j\to Y_{i-1})\) and \(L_i=P[i,i]\).
Use high homotopy groups throughout, so all groups in the argument are abelian. Put
\[
 D_s(Y;n)=
 \frac{\operatorname{im}\{\pi_n P[s,s+2]\to\pi_n P[s,s+1]\}}
      {\operatorname{im}\{\pi_{n+1}L_{s-1}\to\pi_n P[s,s+1]\}} .
\]
The denominator lifts by the same connecting map with the longer interval. There is a natural exact sequence
\[
0\longrightarrow
 \frac{E_2(n,s+1)}{d_2 E_2(n+1,s-1)}
 \longrightarrow D_s(Y;n)\longrightarrow
 \ker(d_2:E_2(n,s)\to E_2(n-1,s+2))\longrightarrow 0.       \tag{1}
\]
Indeed projection to \(L_s\) gives the raw first cycles which lift through the next two layers. Dividing by the displayed denominator quotients them by the preceding first boundaries. In the kernel subtract such a preceding lift to set the first symbol to zero. The remaining symbol in \(L_{s+1}\) has to be a first cycle. Changing its representative by the connecting image of \(L_s\) costs a first boundary. The preceding lifts with first symbol zero give exactly the incoming second boundaries, by definition of \(d_2\). This proves (1), including the possible additive extension. Every backwards comparison which is an isomorphism from \(E_2\) on is therefore invertible on \(D_s\). Projection of actual filtered classes to the two-layer subquotient is compatible with this construction, with the ambiguity from choosing a relative lift retained.

For a map between these extensions with leading maps \(C\), restricting to the kernel of the first \(C_s\) and taking the cokernel of the second \(C_{s+1}\) gives a well-defined homomorphism by (1). We use the still larger ambiguity \(\operatorname{im} C_{s+1}\) on *all* classes at the next filtration. On an actual input this is the first hidden comparison, modulo second boundaries and the next primary image. When the output is zero in the abutment, its next symbol is also allowed to lie in any later incoming boundary. That additional allowance is made in the rank count.

## Reduction of a tower diagram

Align layers by looping, so the differential is a map \(d_i:E_i\to E_{i+1}\) and the canonical intervening nullhomotopy is a track \(N_i:d_{i+1}d_i\Rightarrow0\). All towers in the zigzag have GEM layers. For a general tower use the connecting map \(\Omega L_i\to L_{i+1}\), and align far enough to loop all maps at least once more. A diagram of actual tower maps gives a primary map \(c_i\) and tracks
\[
 K_i:d'_i c_i\Rightarrow c_{i+1}d_i,\qquad
 N'_i c_i=(d'_{i+1}K_i)\,(K_{i+1}d_i)\,(c_{i+2}N_i).       \tag{2}
\]
Products of tracks here are pastings in written order. To obtain them take the maps between the fiber sequences of the relative intervals. In the based path model the two-step nullhomotopy contracts the connecting path of the intervening fiber. Applying a map of the diagram and contracting this path commute, which gives (2). Homotopy limits and comparisons can be taken in a common fibrant diagram model before taking fibers. Level equivalences used to switch between models give additional backwards arrows with the same property.

There is also a useful description of the induced map on (1). A relative element is given by a sphere map \(x\) to the first layer and a null track \(A:d_i x\Rightarrow0\). The obstruction to one more lift is the difference of \(N_i x\) and \(d_{i+1}A\). A preceding boundary uses \((d_{i-1}y,N_{i-1}y)\) with the usual suspension shift. A comparison takes the pair to
\[
                 (c_i x,\ (K_i x)(c_{i+1}A)).
\]
These formulas follow by specifying the path to the base point in the defining homotopy fibers. They show that changing representatives, pasting the same comparison tracks on every occurrence, and composing diagrams respect (1). In particular the looped model is sufficient by adjunction. It is unnecessary to choose a splitting of (1).

Use the primary scalar cancellations of the previous note. After the changes of coordinates the primary maps split as a minimal block and a sum of identity pairs. A further point is needed when composing comparisons through intermediate towers. **The off-diagonal components of the null tracks can be removed.** Indeed take the canonical diagonal null tracks, using the projected tracks on the minimal block, and compare them with the given ones. On components involving a contractible block the difference \(v\) is a loop of maps. The triple law \(dN=Nd\) gives \(dv+vd=0\) there. On loops of maps the coefficients in the stable range form matrices of Steenrod operations one degree lower. Let \(h\) be the inverse on each identity pair, zero on its starting term, so \(dh+hd=1\) on that block. For a component landing in a contractible block set \(w=hv\), and for a component from a contractible block to a minimal block set \(w=vh\). Then \(dw+wd=v\). Changing the comparison of each primary map to its representative by the loop \(w\) changes the pair track by precisely this quantity, by whiskering the two adjacent loops. All these changes are zero on the minimal-to-minimal components. Thus the primary inclusions and projections now preserve the null tracks. They induce inverse isomorphisms on (1), since the contractible part has zero second page. In particular a composition through such an intermediate object can be computed entirely in the minimal coordinates.

Here are size and locality details for this step. The mixed equations used below have source and target absolute stems in the range 190 through 204 after allowing the one-stem shift, and adjacent filtration indices between 14 and 27. One may work with all slots of the zigzag in a larger interval, for example layer dimensions 140 through 240, aligned at 32. Before primary minimization each connecting map can decrease layer dimension by at most one, and a map of layers cannot decrease it. A null track across two arrows can decrease it by at most one since a loop into lower degree has zero reduced cohomology there. A track of a comparison square cannot decrease it at all. Primary changes of coordinates and inverses are triangular in layer dimension. The contracting \(h\) increases layer dimension by exactly one wherever it is nonzero. Thus in checking a triple or one use of the contraction the extra factors within four slots of an endpoint suffice on the decreasing side of each path. In the already minimal diagrams differential and comparison entries never decrease the common stem and a single pair track can lose only one. Inverses of triangular comparison maps have the same property.

These restrictions may be made on individual columns and rows. Primary representatives are sums of operations on single factors after looping. An omitted high factor in a track whose endpoints no longer use that factor contributes only a loop of maps, of cohomology degree below the degree of that factor. It restricts injectively on setting that factor to zero. A track to an omitted low factor is trivial on a source of higher dimension by the same degree test. These are the two restrictions of §3 of the archived track calculation. At alignment 32 an even more conservative stable test uses layer dimensions 170 through 216 at indices 12 through 30, with minimum aligned dimension 150 and maximum 214. The inequalities for fully faithful stable evaluation on maps and tracks hold with room to spare. One only projects the coherence relations whose intermediate terms are covered. There is no assertion of exactness at the artificial ends of the interval.

After this reduction a backwards comparison has invertible diagonal scalar blocks on the minimal layers. Invert its primary matrix in increasing operation degree, and invert the comparison track by whiskering its reverse with the primary inverses. This gives (2) in the opposite direction by cancellation of the original pastings. Equivalently use inverse equivalences and their two triangle identities. On (1) the resulting map is the inverse, since composing the primary maps and the tracks gives the identity there. This explains why a zigzag suffices for the secondary test.

## The signed equation and its strict tests

Use the stable matrix track equivalence in §§3–5 of the archived calculation. Its normalization on inclusions and projections applies also to the comparison arrows. In the pair algebra write \(b,b'\) for binary lifts of the two differentials, \(v,v'\) for their null tracks with boundaries \(b^2,(b')^2\), and \(c\) for the binary lift of the leading comparison. For the orientation of the tracks in (2), the comparison track \(k\) satisfies
\[
 \partial k=b'c-cb,\qquad b'k+kb=v'c-cv.                       \tag{3}
\]
The first equation is a difference of the endpoints in degree zero of the pair algebra, before mod-two reduction. The second is exactly the equality of pastings. Both equations use the same aligned filtrations, since the loop shift here changes the space degree by one and the filtration by zero. On the two endpoint towers the chosen \(v\)'s agree after the common loop shift by using the same primary representatives and their structure tracks. In particular the retained secondary unknowns can be the *same* unknowns on the two copies of the sphere.

Write \(r=b'c-cb\), \(k=u(r)+H\), \(v=u(b^2)+V\), and similarly for \(v'\), where \(u\) is Nassau's right-linear section. Substituting in (3), the two right products of sections have no correction. The left products add the two obstructions \(A(b',r)\) and \(A(c,b^2)\). The equality of the remaining section terms follows from \(b'r+rb=(b')^2c-cb^2\). This is the signed mixed equation used in [left_hidden.py](left_hidden.py). Compare the splitting calculation in [Chua, §9.2](https://arxiv.org/pdf/2105.07628#page=36). We use the equation as a consequence of (2), without identifying an unstable tower with a synthetic spectrum.

In the four unit-column tests used here \(c_s x\) has literally zero scalar column and the specified output row kills every scalar column of \(c_{s+1}\). Every primary path of total operation degree one through \(d'c\) or \(cd\) on this entry is absent. Indeed \(d,d'\) have strictly positive operation degree after minimization, so a path would require one of those scalar entries. The two composites on the test factor are strictly zero. Their compositors restrict to identities by the structural normalization just described. We can null the positive-degree part of \(c_s x\) in higher factors, whose next differential misses the test. Similarly the path \(A\) can be chosen inside factors of stem at least the input stem. The tested row of \(c_{s+1}\) kills these factors. The formula on (1) now reads exactly the degree-zero \(H\) entry evaluated on the sphere unit. There is no binary sum in the input and no mod-four carry to discard. Changes of the first lift add next primary images or second boundaries, annihilated by the tests. For a sum of inputs use additivity of (1) in the quotient.

## Finite verification

The proof is independent of a gauge choice for the primary comparison. The program [rawloop.cc](left/rawloop.cc) is run with the homotopy normalization switched **off** and the weakened comparison equations of [R_comparison.md](R_comparison.md). It has 3,054,821 binary unknowns, zero fixed homotopy pivots and rank 1,410,282. Its entire scalar export agrees byte for byte with the earlier normalized export. Keeping the positive operations of degrees up to six on the rows in the proof gives 12,247 independent binary parameters. The secondary variables are those of the same archived sphere calculation, so all terms, including the products of independent primary and secondary parameters, must cancel.

[strict_r.py](strict_r.py) verifies these four identities by adding 31, 2, 1 and 1 rows respectively. The sum in each case contains exactly the single \(H\) coordinate and the indicated constant. The input is in stem 200, the output in stem 199.

|Input filtration|Input mask|Output filtration|Output mask tested|Value|
|---|---:|---|---:|---:|
|17|4|18|32|1|
|24|1|25|4|0|
|24|4|25|4|1|
|26|2|27|4|1|

The [generator calculation](theory_agent/rank_bound.md) charges all later boundary indeterminacies separately. In particular these identities constrain the graded symbols of doubles. They do not certify four permanent classes.

For the ungauged replay, [strict_r.py](strict_r.py) first treats the entries of the ordinary correction matrix as independent. It groups the result by monomials in the free primary comparison parameters. All 399 remaining coefficients vanish on reducing against 13,676 triangular equations selected from the archived file `higher_comparison_workspace/secondary_extension/u_v8_28.json`. The selected raw rows are in `certificates/raw_R_reduction.json.gz`. This check does not require equality of the positive-degree operations between two gauge choices.

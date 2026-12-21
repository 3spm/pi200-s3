# The mixed transfer calculation

Use \(N=H^*B_3[5]\) in the positive word coordinates of **minimal.md**, and \(D'=H^*D[7]\), the length-four words ending in 2 or 3. Here brackets indicate shifting cohomology upwards. At the level of Steenrod modules form
\[
 0\longrightarrow D'\longrightarrow M\longrightarrow N\longrightarrow 0.
\]
A basis of \(M\) consists of the two types of words. Left multiplication by a square uses ordinary Adem relations, retaining only these two types. To see this, take two consecutive lengths in \(A/A Sq^1\) with lengths four and three. Pull back along the length-three submodule of words ending in at least four and push out by the length-four quotient discarding words ending in at least four. In a multiplication by a single square, the length cannot decrease and the unchanged-length terms cannot decrease the terminal index, by the usual propagation of the Adem relations in an admissible word. Thus discarded terms are absent in the displayed subquotient, also for a composite operation.

In the notation of the fourth-stage comparison, the connecting map in Ext is exactly the primary
\[
 \mathrm{Ext}^{s-1,t}(D',\mathbb F_2)
       \xrightarrow{f_3 s_4\gamma_4}
 \mathrm{Ext}^{s,t}(N,\mathbb F_2).
\]
This uses the consecutive-length extension representing the symmetric product reverse map \(s_4\), together with the ordinary layer inclusion and quotient. It is a rank before division by any incoming image in the Goodwillie tower. We evaluate the dual connecting map on Tor.

## Mapping two resolutions

Use the minimal resolution of \(N\) from **minimal.md**. Lift its augmentation on the free basis of \(F_0\) by the corresponding length-three words in \(M\). For \(F_1\), apply that lift to the differential. All length-three terms cancel, giving a vector in \(D'\). This is the map \(g_1\) implemented by the routine for the last coefficient. Resolve \(D'\) by the normalized relative bar over \(A(3)\). This resolution is free by the same tail freeness as in the fourth-layer computations. Indeed if \(U\) is free over \(A(3)\), then \(A\otimes_{A(3)}U\) is free over \(A\). The relative bar kernels are free over \(A(3)\) successively by the relative splitting.

Continue \(g_1\) to a comparison into that resolution, with index lowered by one. On a free generator take the comparison of its differential, and apply the relative bar contraction which inserts a unit at the left and takes the previous leading coefficient modulo \(A(3)\). This is legitimate since the differential maps to a cycle. Extend \(A\)-linearly and continue. After tensoring with the trivial right module the result is the connecting map on Tor, by the lifting description of the boundary homomorphism. Equivalently the \(s-1\) coefficients of a path from \(F_s\) down to \(F_1\) become the successive slots, and \(g_1\) applied to the final generator gives the last factor.

The first differential of a generator in \(F_s\) is needed only in its projection modulo \(A(2)^+\). Indeed any summand in \(A(2)^+F_{s-1}\) introduces a left coefficient in \(A(2)^+\) in the first slot. Since \(A(2)\subset A(3)\), this vanishes against the trivial right module. All remaining coefficients use the actual differentials. Successive normalized prefixes can be collected over equal residual generators, since balancing over \(A(3)\) and the terminal contraction respect those equalities. A slot of degree below 16 is zero in \(A/A(3)\). A suffix with \(h\) remaining slots must have total degree at least \(30+16h\), since the target module is supported from 30 onwards. These tests allow removal of many terms before multiplying out.

Every resulting vector is checked for vanishing bar differential. For each nonempty list the target homology is calculated by the fourth-layer algorithm. First reduce the vectors by the complete columns over the pure suffix pivots. This is exactly the row map used to reduce the remaining boundary columns in **bits.cc**. Extending the reduced boundary basis by these reduced cycles therefore computes their rank in homology. The same row map is used for all the cycles at the same bidegree, so dependencies are preserved.

## Independent small checks

For low degrees the routine **control/group.cc** works directly with the sphere resolution supplied in the earlier work. It applies the antipode to its Milnor coefficients to form a right resolution and tensors with \(M\). Products of squares on the module are computed from the Adem relations. The inverse total square gives the antipode on single squares. To convert a general Milnor basis element, use the Milnor product of \(Sq^a\) times the basis element with indices \(2r_2,2r_3,\ldots\), where \(a=\sum r_i\). The leading term has indices \(r\). All other contributions have strictly larger sum of indices, giving the finite triangular recurrence in the code. The action of the antipode reverses this order of composition.

The differential is triangular in the module decomposition, so the excess of the full rank over its two diagonal ranks is the rank of the connecting map. The code processes all columns together, giving the \(D'\) columns priority for shared pivots, so they retain their correct diagonal rank. Pivots on \(N\)-coordinates count the other diagonal rank. The input in **control/first.csv** comprises the sections extracted by **control/prefix.py** from the earlier sphere table and its byte index, through word degree 96 and resolution index 5. This covers all controls through total degree 124 since \(M\) starts in degree 28. The main calculation uses no sphere table, relying solely on the Steenrod relations and the two modules above.

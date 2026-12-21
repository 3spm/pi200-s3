# Lifting from filtration sixteen of the second layer

Use the geometric hypotheses of [the filtered lifting argument](../../lower/criterion.md), the order setup of [the later-layer calculation](../../stabletails/later.md), and the simultaneous comparison of [secondary.md](secondary.md), §§1–3. Let \(P\) be the second stage, \(j\colon\pi_{197}B\to\pi_{197}P\) the fiber map and \(X=\pi_{197}W(S^1)\). Put
\[
 I_s=j(F^s\pi_{197}B),\quad I_s^\infty=I_s\cap\operatorname{im}(X\to\pi_{197}P),
 \quad T_L(h)=\sum_{u\ge\max(0,h)}\dim E_2(L;196,u).
\]
Then
\[
 \ell I_s^\infty\ \ge\ \ell I_s-T_C(s-1)-T_D(s-3)-T_E(s-11).
\]
In particular \(I_{16}=I_{16}^\infty\). Together with [the split class detected on the first layer](aggregate.md), a nonzero \(I_{16}\) would raise both lower bounds to two. Its nonvanishing has not been proved.

First pull the tower back to \(\Omega^\infty B\), as in [the later-layer calculation](../../stabletails/later.md). The subsequent principal fibrations have layers C, D, E. All positive unitary polynomial grades are multiples of four. Divide these grades by four, and apply [secondary.md](secondary.md) with the letters A, B, C there replaced by B, C, D here. For the Adams stages of each spectrum, it gives the two compatible lifts
\[
 \begin{split}
 \Omega^\infty B_i&\longrightarrow \Omega^\infty\Sigma C_{(i-1)_+},\\
 K_i=\operatorname{fib}(\Omega^\infty B_i\to\Omega^\infty\Sigma C_{(i-2)_+})
        &\longrightarrow \Omega^\infty\Sigma D_{(i-3)_+}.
 \end{split}
\]
The second row is (3) there with \(j=i-3\). For lower indices use the ordinary classifying map on the augmented fiber. This is a loss of three indices from B to D. The first loss to C remains one.

For completeness, these lifts can be chosen on the functors before evaluation, as needed for the final E comparison. Use the universal Adams towers given by smashing with powers of \(\operatorname{fib}(S\to H)\), where \(H=H\mathbb F_2\). Their transitions have natural H-linear nullhomotopies. In the construction of [secondary.md](secondary.md) the polynomial diagonal nulls, the transfer argument and the fiber factorizations use only these nullhomotopies and natural operations. The needed split surjection \(HV_i\to HZ_i\) also holds in the functor category. Choose sections of \(HJ_i\to HL_i\) from the displayed factorization through a null transition, and apply the H-linear extended square for the fiber sections. Both horizontal fiber sequences split using the H-null connecting maps. The comparison between the splittings is triangular, with sections on both diagonal entries, and a section for the entire matrix follows by subtracting the off-diagonal component in the fiber. Hence the inclusion of the H-linear pullback into the sum has a left inverse. The resulting transitions are naturally H-null and the successive universal Adams lifts exist as natural transformations. This verification avoids any need to infer natural nullity from pointwise zero homotopy groups.

For the last comparison let
\[
 N_i=\operatorname{fib}(K_i\longrightarrow \Omega^\infty\Sigma D_{(i-4)_+}).
\]
Use the graded suspension-spectrum coalgebras of [the filtered lifting argument](../../lower/criterion.md), §§3–4. The transitions of \(K_i\) become null over H for \(i>2\), since the preceding source lifts through the current C-target. The same proof gives null transitions for \(N_i\) when \(i>4\), since the preceding \(K_{i-1}\) already lifts through the current D-target. Explicitly each transition factors through the intermediate fiber with lower input and higher target. After passing to the H-linear graded coalgebras the first step projects trivially to the input, so factors through the loop of the target, and the second step is null on that loop. For E there are at most eight positive grades. The diagonal starting at threshold four therefore loses \(4+8-1=11\) indices.

For an obstruction of loss \(l\) charge only the image of \(\pi_{196}L_{s-l}\to\pi_{196}L_{s-l-1}\) when \(s-l>0\), or the ordinary group otherwise. This positive-gap image is bounded by \(T_L(s-l)\) by truncating the stable Adams tower one row lower. The lifting indices multiply and passing to an image cannot increase an index. Arity 64 adds no degree-196 obstruction. This proves the inequality. For \(s=16\) the three tail starts are 15, 13, 5, above the respective support ceilings 14, 11, 1.

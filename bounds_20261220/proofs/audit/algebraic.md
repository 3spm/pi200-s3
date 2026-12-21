# A filtered algebraic Whitehead splitting at two

This result applies to ordinary stable Ext groups and the algebraic Goodwillie maps. It does not identify a topological differential with a particular algebraic one. In the notation below the terminal-index restriction matters even over the circle. For example, \(Sq^4 Sq^4=Sq^7 Sq^1+Sq^6 Sq^2\).

Use the Laurent-coordinate conventions, pair formulas, positivity statements and cochain maps of **work/highvanish/hecke.md**, §§1–6 in the earlier project, based on [G. Wang's algebraic Goodwillie tower](https://pouiyter.github.io/The%20algebraic%20Goodwillie%20tower.pdf). Denote the full Steenrod algebra by \(\mathcal A\). Write \(D_k[d]\) for its fixed-length subquotient spanned by admissible square words of length \(k\) ending in an index at least \(d\), with \(D_0[d]=\mathbb F_2\). Use unshifted word degree \(t\) and set
\[
  A_k^{r,t}=\mathrm{Ext}_{\mathcal A}^{r,t}(D_k[2],\mathbb F_2).
\]
This is the stable circle layer up to its suspension by \(1-2k\). Let \(h=r+k\). The algebraic forward map \(\sigma:A_k^{r,t}\to A_{k+1}^{r-1,t}\) is the Hecke map. Let \(S:A_k^{r,t}\to A_{k-1}^{r+1,t}\) be the connecting homomorphism induced by taking two consecutive lengths inside \(\mathcal A/\mathcal A Sq^1\). This is the primary reverse map of the symmetric product filtration in the compatible word coordinates.

**Claim.** In every bidegree \(t>h\) the endomorphism
\[
                         Q=\sigma S+S\sigma
\]
is unipotent, already on the cochain spaces. It commutes with both operators. Hence both horizontal complexes are split exact on Ext in these degrees, with contracting operators \(S Q^{-1}\) and \(\sigma Q^{-1}\), respectively. In particular
\[
                   A_k=\operatorname{im}\sigma\oplus\operatorname{im}S .
\]
The excluded degree \(t=h\) includes the ordinary powers of \(h_0\) on the sphere.

## The two operators on the dual complexes

A dual cochain basis consists of pairs \((q;b)\), where \(q\) has length \(r\) and positive entries with \(q_i<2q_{i+1}\), while \(b\) has length \(k\) and entries satisfying \(b_i\ge2b_{i+1}\), \(b_k\ge2\). Require \(|q|+|b|=t\). Empty blocks are allowed. Let \(T_i\) be the Laurent pair operators, \(R_i=1+T_i\) and denote the longest-word idempotents for the respective operators by \(e,\widehat e\), with their positions given by the block. The basis vector in the Laurent space means \(\widehat e(q)\otimes e(b)\).

For all integer coordinates the operator dual to \(\sigma\) enlarges the lambda block by one and applies its \(\widehat e\). By the positive-index argument of **hecke.md**, §§3,5 it restricts to the indicated spaces. The unrestricted operator in the other direction enlarges the square block by one and applies its \(e\). The operator dual to \(S\) is this latter operation **followed by discarding** admissible square-block coordinates ending below 2.

Indeed, expand \(\widehat e(q)\) on the shorter normalized lambda basis and the remaining letter \(a\). No shorter normalized prefix with a nonpositive entry can occur, since its first entry would be nonpositive and the ordinary dual normalization only decreases that entry. The coefficient for each positive \(a\) is dual to multiplying lambda words by \(\lambda_{a-1}\) on the left. In the ordinary stable lambda complex the length-increasing part of the Steenrod action on \(b\) gives exactly the connecting homomorphism in question. In Laurent coordinates this action is square-block straightening of \((a,b)\), retaining only admissible outputs with terminal index at least 2. To see this, on an inadmissible pair the replacement is
\[
 (x,y)\longmapsto\sum_{j<y} {y-j-1\choose x-2j}(x+y-j,j),
\]
where a term requires \(x-y+1\le j\le x/2\). If the moving right-hand index reaches zero or a negative value it can be propagated through the suffix, staying nonpositive, and further straightening never increases a nonpositive terminal entry. A strictly positive path is ordinary Adem straightening until it loses length or ends in a positive word. A lost length cannot be recovered by straightening the remaining factors. When \(a\le0\) no retained term is possible. These observations prove the formula, including all exclusions by the quotient \(\mathcal A/\mathcal A Sq^1\). By the length estimate in **hecke.md**, §3 the Steenrod action increases length by at most one. The stable lambda differential therefore has two components, the fixed-length differential and \(S\). Squaring it gives the cochain identity and \(S^2=0\). The identities for \(\sigma\) are those of the Hecke construction.

## Unrestricted identity and the error from discarding terms

Before the terminal restriction the two operators satisfy the anticommutator identity. This is [Kuhn, Proposition 6.9](https://arxiv.org/pdf/1308.4441#page=19), with the block order reversed. To see it directly, sandwich the two operators on the block boundary, \(T_r\) and \(R_r\), between the two copies of \(\widehat e_{[1,r]}e_{[r+1,h]}\). Absorption and the longest-word identities combine the square-block factors in the first composite and the lambda-block factors in the other. Their sum is the original projector since \(T_r+R_r=1\). For an empty block the nonzero composite is the identity by absorption.

Only one composite can introduce an error after restriction. It first enlarges the square block and discards some coordinates, and then enlarges the lambda block. We show every discarded contribution, after this second operation, has lambda coordinate strictly **larger in lexicographic order** than its input. In the proof it is legitimate to retain an arbitrary integer terminal index at intermediate steps. In particular we do not project to positive Laurent coordinates between the two operations.

Fix the last letter \(a\) of a lambda term for now. Suppose square-block straightening of \((a,b)\) produces an admissible block \(c\) with terminal index \(d<2\) and \(k\ge1\). Then
\[
                           a\le |b|+d-k.                         \tag{1}
\]
One proof tracks the moving letter from the left through \(b\). If it becomes admissible before propagating through every entry, the terminal index remains at least two. More explicitly, after the initial replacement with new right index \(j\), the first letter exceeds the sum of all following entries by at least two because \(a-2j+b_1-\sum_{l>1}b_l\ge2\). Normalize the tail inductively. If the normalized tail has terminal index at least two, property (8) in **hecke.md** applies to the entire tuple, so the final result remains above two. Otherwise, each propagation through \(b_i\) decreases the moving index by at most \(b_i-1\). Later straightening may decrease the terminal index further, so this argument by itself must include that later step. If the tail terminal is \(d'\le1\), all the inequalities (8) hold with \(d'\) throughout the whole tuple, including its initial letter by the previous estimate. The unrestricted inequality (8) is preserved by every pair operator for every integer \(d'\), by the same two pair inequalities or by translating the block by \((2^kK,\dots,K)\). Thus no further straightening can lower that terminal index. This proves (1) by induction.

Now expand \(e(c)\) and let \(x\) be its first letter in any term. Every expanded tuple satisfies (8) with \(d\), hence
\[
            2x\ge a+|b|+d \ge 2a+k .
\]
Therefore \(x>a\). In words, the error replaces the last lambda letter by a strictly larger integer before final lambda projection. When \(k=0\) the sole discarded cases have \(a\le1\), and the replacement is \(x=a\) instead.

## Lexicographic comparison after lambda projection

Consider the error as a linear operator on the last lambda coordinate with the square block retained as an auxiliary variable. Each replacement \(a\mapsto x\) has \(x\ge a\). The operator \(F\) making this replacement commutes with the shorter lambda projectors. Therefore
\[
 \widehat e_r F\widehat e_r
     =\widehat e_r F R_{r-1}R_{r-2}\cdots R_1
\]
on ordinary tuple representatives. To see this, expand the rightmost projector as \(\widehat e_{r-1}R_{r-1}\widehat e_{r-1}\) and absorb the outer shorter projector into the leftmost one. Next expand the remaining \(\widehat e_{r-1}\). Its outer \(\widehat e_{r-2}\) commutes with \(R_{r-1}\) and with \(F\), so it too is absorbed. Continue to the end.

Apply the displayed product on the right to a normalized \(q\), from right to left. Each \(R_i\) either leaves its pair unchanged or transfers \(L_i>0\) from right to left. Put \(L_0=L_r=0\). At step \(i\) the two entries are \(v=q_i-L_{i-1}\), \(z=q_{i+1}\), so \(v<2z\). The pair formula gives
\[
                  v\le 2z-L_i-1                                   \tag{2}
\]
even when \(L_i=0\). The resulting entries before the replacement are \(q_i-L_{i-1}+L_i\).

To carry out the final lambda projection apply rule (7) of **hecke.md**, which at an inadmissible pair \((u,w)\) transfers a positive amount \(j\) to the right satisfying \(2j\le u-2w\). On integer tuples this terminates by translating by the weighted vector as above, since the rule depends only on the difference \(u-2w\). Let \(J_i\) be the cumulative rightward amount across the \(i\)-th boundary, with \(J_0=J_r=0\). Throughout the normalization, in any order, we have
\[
                      2(J_i-L_i)\le J_{i-1}.                       \tag{3}
\]
This holds at the start. For a move at \(i\), substitution of the current two entries and (2) gives
\[
 \begin{split}
 2(J_i+j)&\le v+3L_i-2z+J_{i-1}+2(J_{i+1}-L_{i+1})-J_i\\
         &\le 2L_i-1+J_{i-1}.
 \end{split}
\]
The possible change \(x-a\ge0\) on the final position can only decrease the right-hand side. The last inequality uses (3) at \(i+1\). For \(i=r-1\) that inequality is automatic. All other inequalities in (3) persist because the changed quantity occurs only on the right in its neighbor's inequality. This proves (3), with a strict inequality at every coordinate where a move has occurred.

If any \(L_i\) is nonzero, let \(i\) be the first such index. The previous \(J\)'s are zero by (3), and \(J_i<L_i\), whether or not any move crossed this boundary. Thus the final lambda tuple is lexicographically larger than \(q\). If all \(L_i=0\), then every \(J_i=0\), and the strict increase at the last position suffices when \(k\ge1\). When \(k=0\), a discarded term with no transfers would require \(q_r\le1\), hence every positive entry of \(q\) equals one by lambda admissibility. This is precisely the excluded degree \(t=h\). The case \(r=0\) has no error at all.

At fixed \(h,t\) the restricted basis is finite. Hence the error is nilpotent. The dual operator and the induced operator on cohomology are unipotent as claimed. Both operators commute with \(Q\) by their square-zero identities. The inverse on each group preserves cycles and boundaries because both spaces are finite dimensional and preserved by \(Q\). This completes the proof.

## A resulting rank test for the fourth layer

At fixed \(h,t\), use \(B_i\) for the corresponding Ext group with terminal index at least four, \(C_i\) for the quotient module's Ext group on terminal indices two and three, and \(\gamma_i:C_i\to A_i\), \(f_i:A_i\to B_i\) for the primary maps. Let \(V_i=\operatorname{im}\gamma_i\), \(U_i=\operatorname{im}f_i\), \(W_i=B_i/U_i\). These are complexes under \(\sigma\) by naturality with respect to terminal-index restriction. Write \(H_j\) for homology at index \(j\) under this operator.

If \(V_4=A_4\) and \(A_5=0\), the dimension of \(f_3 S\gamma_4 C_4\) modulo \(\operatorname{im}(\sigma:B_2\to B_3)\) is
\[
      \dim(A_4/\sigma V_3)
        -\operatorname{rank}\big(H_2(W)\to H_3(U)\big).
\]
Indeed, exactness of \(A\) gives \(H_3(U)\cong H_4(V)=A_4/\sigma V_3\). Also \(A_3=\sigma A_2+SA_4\), and \(\sigma U_3=0\) since \(U_4=0\). The formula follows by applying the exact homology sequence to \(0\to U\to B\to W\to0\). These hypotheses hold for \(A_4\) at stem 197, filtrations four through six, by **fourth.md**, including the exact primary row there. This comparison eliminates the need to choose any particular contracting inverse. A topological application would also have to account for higher incoming images, and for actual permanent representatives.

## Finite cross-check

**hecketest.py** computes both arrows on the dual cochain bases and independently checks the differential using the residue formula of **hecke.md**. The commands

~~~sh
python3 -B hecketest.py 22 6
python3 -B hecketest.py 34 5
~~~

test all \(1\le h\le6,t\le22\) and \(1\le h\le5,t\le34\), respectively, with \(t>h\). These give 27,458 and 143,514 basis checks, with respectively 3,759 and 35,446 nonzero correction columns. Every off-diagonal entry is strictly lexicographically increasing. The checks also test all three square-zero identities and commutation with the ordinary differential.

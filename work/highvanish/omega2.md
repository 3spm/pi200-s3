# Computing Baer’s Moore comparison on minimal resolutions

Let \(k=\mathbb F_2\), let \(N=H^*(S/2;k)\) have generators in degrees 0 and 1 connected by \(Sq^1\), and let \(\mathcal A\) be the mod-two Steenrod algebra. Write \(F(d)\) for the free unstable module on a generator of degree \(d\). Use internal degrees throughout. Let \(P\) be a minimal free unstable resolution of \(\Sigma^3 k\), and \(Q\) a minimal free stable resolution of \(N\).

## The procedure

1. Lower each generator degree of \(P\) by two, and interpret its differential in the corresponding free unstable modules. Remove the unique generator of degree \(s+1\) in each homological degree \(s\) after that shift, and remove every differential term landing on a multiple of one of those generators. Call the resulting complex with indices shifted down one \(Y\). Thus \(Y_i\) comes from \(P_{i+1}\).
2. Raise each generator of \(Q\) by three and take the free unstable module on it, again interpreting the differential in these modules. Call this complex \(D\Sigma^3Q\), where \(D\) denotes destabilization. Compute a chain map
\[
                c:D\Sigma^3Q\longrightarrow Y
\]
taking the bottom \(Q_0\) generator to the bottom \(Y_0\) generator. For each successive free generator \(x\), solve \(\partial c(x)=c(\partial x)\) over \(k\) in that internal degree. Any solution works.
3. Retain the \(Sq^0\) coefficients and transpose. In particular a stable Moore generator of filtration \(f-1\) and internal degree \(n+f-2\) pairs with an unstable generator of filtration \(f\) and internal degree \(3+n+f\). The resulting matrix is the \(E_2\) map of [Baer, Theorem 2.5 and (2.5)](https://arxiv.org/pdf/2609.23984) from unstable relative stem \(n\) to stable Moore stem \(n-1\), for \(n>1\).

No explicit lambda words are required in this algorithm. The proof below deals separately with existence and uniqueness, then with identification of the map.

## Homology of the shifted complex

Write \(\Omega\) for the algebraic left adjoint to suspension of unstable modules. In particular \(\Omega F(d)=F(d-1)\) for \(d\ge1\). Let \(\Phi\) double degrees, with the usual doubled squares. For a free unstable module \(L\), the sequence
\[
 0\longrightarrow\Phi L\xrightarrow{Sq_0}L\longrightarrow
 \Sigma\Omega L\longrightarrow0,\qquad Sq_0x=Sq^{|x|}x
\]
is exact. Indeed on \(F(d)\) the map inserts the top square, giving precisely the admissible basis words with excess \(d\), bijectively. The quotient retains the words of excess at most \(d-1\). These are natural maps, and \(\Phi\) is exact on graded vector spaces.

Applying the sequence to \(P\) gives \(H_0(\Omega P)=\Sigma^2k,\ H_1(\Omega P)=\Sigma^5k\), with all higher homology zero. Apply it again to \(\Omega P\), which is also free termwise. Because the top square acts trivially on each of these two homology groups, one gets
\[
 H_0(\Omega^2 P)=\Sigma k,\qquad
 0\to\Sigma^4 k\to H_1(\Omega^2P)\to\Sigma^3 k\to0,\qquad
 H_2(\Omega^2 P)=\Sigma^9k.
\]
There is no higher homology. In \(P_s\) there is a unique generator in the smallest degree \(s+3\), and its differential for \(s>0\) is \(Sq^1\) of the preceding one. For example, this follows from the lambda resolution below, whose only word of minimum internal degree at length \(s\) is \(\lambda_0^s\). These generators and their multiples form the free resolution of \(\Sigma k\) in \(\Omega^2P\), with the same \(Sq^1\) differential. Removing this subcomplex eliminates \(H_0\) alone.

The extension in \(H_1\) is nontrivial. In the lambda resolution after removing the indicated subcomplex, the generators in degree one of the original complex are \([\lambda_1]\) and \([\lambda_2]\), now of internal degrees 3 and 4. The relation from \([\lambda_1\lambda_0]\) is \([\lambda_2]+Sq^1[\lambda_1]\). There are no further generators in these two internal degrees and homology in degree 4 is one-dimensional. Thus \(Sq^1[\lambda_1]\ne0\). Comparison of free resolutions preserves this calculation, as detailed below. In the shifted indices,
\[
 H_0Y=\Sigma^3N,\qquad H_1Y=\Sigma^9k,\qquad H_iY=0\quad(i>1).
\]

## Existence and uniqueness

The only obstruction after covering the identity of \(\Sigma^3N\) lies on generators of \(Q_2\) of internal degree 6. Indeed each lifting problem for \(c(x)\) in degree \(i\) has obstruction in \(H_{i-1}Y\), in internal degree \(|x|+3\) with \(|x|\) measured in the original \(Q\). The degree-one problem is solved by the identity on \(H_0\). Likewise the obstruction to a homotopy between any two choices agreeing on \(H_0\) can occur only on \(Q_1\) generators of internal degree 6, since the homotopy lifts a cycle in \(H_iY\).

Neither set of generators exists. Here is the full Moore lambda calculation in internal degree 6. Use \(B,T\) for the bottom and top cells and write subscripts for the lambda indices. In length one,
\[
 d B_5=B_{31},\qquad
 d T_4=B_{22}+B_{31}+T_{21}+T_{30}.
\]
The length-two basis in order \(B_{22},B_{31},B_{40},T_{12},T_{21},T_{30}\) has images
\[
 B_{111}+B_{210},\quad0,\quad B_{210}+B_{300},\quad
 T_{110},\quad B_{111},\quad B_{210}.
\]
The two ranks are 2 and 4, so Ext vanishes in both lengths. Existence and homotopy uniqueness follow by induction over generators. Both complexes are minimal, so all choices induce literally the same map on indecomposables.

## Lambda resolutions and conventions

We give the chain-level verification to specify the operation order. Use [Ravenel, §§3.3.1–3.3.4](https://www.sas.rochester.edu/mth/sites/doug-ravenel/mybooks/ravenel3rd.pdf#page=97) for the mod-two lambda algebra \(\Lambda\), with generator \(\lambda_i\) of internal degree \(i+1\), admissibility \(i_{r+1}\le2i_r\), and \(\Lambda(d)\) imposing \(i_1<d\). In particular its differential is a derivation. We will use
\[
 \Lambda(d)_u\,\lambda_i\subseteq\Lambda(d)\quad\text{for }i<d+u,
\]
where \(u\) is internal degree. To see this, in a word let \(b_j=i_j+1\). The condition \(b_j\le d+\sum_{r<j}b_r\) holds on the initial admissible block and still holds when appending such an \(i\). A lambda reduction on \(p,q\) in these \(b\)-coordinates, with \(q\ge2p\), replaces them by \(q-p-k,2p+k\) with coefficient \(\binom{q-2p-k-1}{k}\) and \(0\le2k\le q-2p-1\). The first new entry is at most \(d+\sum_{\rm earlier}b_r\), and the second is smaller than the old second while the first has increased. This proves closure. The rule also holds when \(q=2p\), since the word then reduces to zero.

For the sphere of dimension \(d\), write \(P^\Lambda(d)\) for the free unstable complex on symbols \([I]\) dual to the admissible basis of \(\Lambda(d)\), in degree \(d+|\lambda_I|\) and homological degree the length of \(I\). Its differential is
\[
 \partial[I]=
 \sum_J\langle\lambda_I,d_\Lambda\lambda_J\rangle[J]+
 \sum_{J,i\ge0}\langle\lambda_I,\lambda_J\lambda_i\rangle
 Sq^{i+1}[J].
 \tag{1}
\]
Here the pairing extracts a basis coefficient and the second sum uses **right** multiplication by \(\lambda_i\). Use the identical formula with the unrestricted stable algebra, no instability cutoff and \(d=0\) for the stable ground field. This is the dual lambda resolution in [Mahowald, §5](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Mahowald-ImJ.pdf#page=22). We include a direct resolution check.

In the stable formula, expanding \(\partial^2\) gives zero from \(d_\Lambda^2\). The mixed terms cancel by the derivation rule except for the differential of the inserted letter. The remaining quadratic identity, at the admissible pair \(\lambda_{m-1}\lambda_{n-1}\) with \(n<2m\), is
\[
 Sq^n Sq^m+
 \sum_{a=0}^{\lfloor n/2\rfloor}
 \binom{m-a-1}{n-2a}Sq^{m+n-a}Sq^a=0.
\]
In fact the \(a=0\) term comes from \(d_\Lambda\lambda_{m+n-1}\) and those with \(a>0\) from reducing \(\lambda_{a-1}\lambda_{m+n-a-1}\). This is precisely the Steenrod Adem relation. Associativity of \(\Lambda\) gives the same identity after any prefix. The unstable formula is the quotient of the destabilized shifted stable formula by generators outside \(\Lambda(d)\), since \(\Lambda(d)\) is closed under \(d_\Lambda\) and the right multiplication condition proved above accounts for every nonzero \(Sq^{i+1}\).

To verify exactness in either case, filter each internal degree by the full word
\[
 (a_1,\ldots,a_l\,|\,i_s+1,\ldots,i_1+1)
 \quad\text{of the basis vector }Sq^{a_1}\cdots Sq^{a_l}[I].
\]
Shorter total length has lower filtration and at a fixed length lexicographically larger unmarked words have lower filtration. Terms from \(d_\Lambda^\vee\) shorten the total length. A Steenrod Adem reduction either shortens or increases the word lexicographically. In a dual lambda reduction the original pair order is reversed, so the correction also increases the word lexicographically. The sole possible leading term moves the first letter after the bar into the left block unchanged. The left block has admissible adjacent pairs \(p\ge2q\), and the right block has strictly inadmissible adjacent pairs \(p<2q\). Thus each occurring nonempty unmarked word occurs with exactly two adjacent bar positions, paired by this leading differential. In the unstable case the condition on every letter is that it be at most \(d\) plus the sum of the letters to its right, independent of the cut. The filtration is finite in each degree. This proves exactness away from the empty word and the augmentation at that word.

For \(N\), replace \(\Lambda\) in the stable formula by \(B\Lambda\oplus T\Lambda\), with cell degrees 0 and 1, \(d B=0,\ d T=B\lambda_0\). The same proof gives a chain complex. Filter by the two cells. The subcomplex on the dual top cell and the quotient on the dual bottom cell resolve the two shifted ground fields. The generator dual to \(B\lambda_0\) has boundary \([T]+Sq^1[B]\), so the resulting homology in degree zero is exactly \(N\). Denote this stable resolution by \(Q^\Lambda\).

## Identification with the geometric comparison

In the lambda models, the quotient and reindexing defining \(Y^\Lambda\) leave the generators dual to \(W=\Lambda(3)/\Lambda(1)\). Formula (1) survives, with the output generator degree now \(1+|\lambda_J|\). Define
\[
 \theta:W\longrightarrow B\Lambda\oplus T\Lambda,\qquad
 \begin{aligned}
 \lambda_1 J &\longmapsto BJ,\\
 \lambda_2 I &\longmapsto TI &&(I\in\Lambda(4)),\\
 \lambda_2\lambda_4 I'&\longmapsto T\lambda_4 I'+B\lambda_5 I'.
 \end{aligned}
\]
Here \(J\in\Lambda(3)\), \(I'\in\Lambda(9)\), including empty words. Cell degrees have been shifted down one compared with the convention \(e_1,e_2\) in Baer. This is [Baer’s chain map on the lambda complexes](https://arxiv.org/pdf/2609.23984), so its dual already commutes with the scalar part of (1).

For the positive-square terms, fix an output basis word \(w\in W\). A coefficient \(Sq^{i+1}[w]\) can only occur if \(i<1+|w|\). At every such \(i\) we have
\[
 \theta(w\lambda_i)=\theta(w)\lambda_i.
\]
Indeed in the first case \(i<3+|J|\), hence \(J\lambda_i\in\Lambda(3)\). In the second \(i<4+|I|\), hence \(I\lambda_i\in\Lambda(4)\). In the third \(i<9+|I'|\), hence \(I'\lambda_i\in\Lambda(9)\). In that case both \(\lambda_4\) and \(\lambda_5\) can still precede every resulting monomial, so the correction commutes as well. For larger \(i\) the square on the output vanishes by instability. This verifies every coefficient in (1) and proves that the generatorwise dual of \(\theta\) extends to a chain map
\[
 D\Sigma^3 Q^\Lambda\longrightarrow Y^\Lambda.
\]
It takes the generator dual to \(B\) to the one dual to \(\lambda_1\), inducing the identity on \(H_0\).

Finally compare \(Q\to Q^\Lambda\) and \(P^\Lambda(3)\to P\) by the ordinary comparison theorem for free resolutions, covering the respective identities. The latter comparison and its inverse preserve the indicated \(\lambda_0\) towers after applying \(\Omega^2\), since both resolutions have a unique lowest-degree generator in each homological degree and comparison induces the identity on those Ext groups. Their homotopies vanish on the lowest generators for degree reasons. They therefore induce homotopy equivalences after quotienting and shifting. To see the claim about lowest degrees in the minimal resolution, apply indecomposables to the free lambda resolution. The words \(\lambda_0^s\) survive the scalar differential, with no possible boundary since \(d_\Lambda\lambda_1=0\). There are no lower internal degrees. Minimality forces the unique generator there, with differential \(Sq^1\) of the preceding generator by exactness.

Composing with the two comparisons gives a map from \(D\Sigma^3Q\) to \(Y\) covering the identity of \(\Sigma^3N\). By homotopy uniqueness this induces the same matrix as any lift in step 2. Passing to dual indecomposables recovers exactly \(\theta\) on lambda cohomology in the canonical comparison coordinates. The shifted and unshifted scalar differentials agree, and the removed tower contributes only relative stem zero. In the stems in question Baer’s theorem identifies the resulting map with a morphism of Adams spectral sequences. No uniqueness statement about arbitrary geometric lifts of the topological map is needed.

### An implementation caution

A nonminimal stable Moore resolution obtained as a shifted mapping cone of a sphere \(h_0\)-chain map is also valid. To use it, one can compare it with the minimal \(Q\) or minimize it before lifting. If one lifts directly on a nonminimal model, degree-6 generators can occur in contractible pairs. Arbitrary solutions for their images need not extend at the next step. Minimizing those pairs or enforcing their two equations simultaneously avoids this problem. The output on the nonminimal stable side must be taken on scalar cohomology.

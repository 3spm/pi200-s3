# The coefficient of 1024 on the Moore third differential

Write $M(n,s)$ for the stable Adams second page of the mod-two Moore **target** in stem $n$ and filtration $s$. In the coordinates of the archived joint chart,
$$
\boxed{[1024]\, d_3 M(195,13)[16] = p_{5518}=1.}
$$
This uses the project's stable Adams chart and signed secondary comparison hypotheses, with the stable Moore resolution and the matrix track realization used in the filtration-17 proof (archive file `batch_20261215/fiber/v17.md`). In particular we use the signed tracks of the target resolution after precomposition by maps from finite spectra. The calculation of corrections on such maps is in [the secondary operation proof](corrections.md). The independent [sphere product](sphere.md) uses the Lin–Wang–Xu chart hypotheses.

Let $E_2(T;n,s)$ denote the same page for source $\Sigma^n T$. We use the stable Adams tower of the target throughout. At the first page a cochain gives a vector in $M(n+d,s)$ on each cell of degree $d$. The first differential acts by applying the primary matrices to the cell cohomology classes. All coefficients on these pages are in $\mathbb F_2$. Brackets specify a vector or a dot-product test by its binary mask in decimal. Thus $D[16]$ in a cochain means mask 16 on the cell $D$. Write $D_2$ for the second differential.

## The connecting test

Use the eleven-cell spectrum $W$, its marked wedge $Z=(x,B,g)$ and quotient $V=W/Z$ from [the construction](geometry.md). For $Z\to W\xrightarrow{j}V$ let $\delta$ be the connecting homomorphism of the first-page complexes, of degree $(-1,1)$. The first differential on the wedge is zero. Take
$$
 w=x[8]+B[16]+g[8] \quad\text{at }(194,13),\qquad
 \lambda=f[9]+I[15]+J[44] \quad\text{at }(192,17)\text{ on }V .
$$
The first differential of $w$ is zero. Its restriction $z$ to $Z$ is a second cycle, and $\lambda$ kills first boundaries. The following table gives the three restrictions of $\lambda\delta$ and their values on the respective third differentials. The tests vanish on all incoming second boundaries.

| Cell | Input | Test on third target | Value |
|---|---|---:|---|
| $x$ | $M(194,13)[8]$ | 37 | 0 |
| $B$ | $M(195,13)[16]$ | 1536 | $p_{5518}$ |
| $g$ | $M(199,13)[8]$ | 39 | $p_{6065}+p_{6067}$ |

The second row tests 512 and 1024 together. The 512 component vanishes in the joint chart and the 1024 component is well defined alone, since the second boundaries span mask 12. The third row is zero by [the sphere product](sphere.md).

Choose $v\in E_2(V;193,15)$ with $j^*v=D_2w$, possible by exactness. The [three-page connecting formula](../prime2-dec20/grade26.md) gives
$$
 \lambda D_2v = \lambda\delta(d_3 z) = p_{5518}.                         \tag{1}
$$
For clarity, the formula applies here because the wedge gives a direct sum of minimal first-page complexes. On each interval of layers the cofiber sequence gives a fiber sequence of mapping spectra. Lift $z$ through layer 15 and $w$ through 14, matching their restrictions through 14 by surjectivity on each layer. Their relative obstruction in the quotient starts on layer 15 and represents one such $v$. Extending this obstruction through 17 gives $D_2v$ by computing from layer 15. Computing by the other order of the two connecting maps gives $\delta(d_3 z)$, because on layers 16–17 the connecting map vanishes on each layer and is the primary connection from the first to the second. The same two-layer argument gives $D_2\delta=\delta D_2$ on second pages. Thus changing the chosen preimage by a primary connecting class, or the third image by a second boundary, has zero tested effect.

## Two small extensions determine the restrictions of the lift

Let $P=(x,A,D,g,I)$ and $Q=(x,B,c,E,h,J)$ be the two subcomplexes. The constructions of $P^+$ and $Q^+$ give primary connections $\partial_P$ and $\partial_Q$ from their respective lower subcomplexes $Y=(t,s,A')$ and $S^{-1}_t$ to the quotients $P,Q$. Use
$$
 y_P=t[1]\in E_2(Y;195,12),\qquad
 y_Q=t[4]\in E_2(S^{-1};195,12).
$$
The $t$ cells have degrees $-2,-1$ respectively. Both inputs are first cycles. Directly applying the primary matrices gives
$$
 \partial_P y_P=w|_P+I[u],\qquad
 \partial_Q y_Q=w|_Q+J[u'].
$$
The two symbols $u,u'\in M(201,13)$ stand for possible top components. We need no resolution entries in stem 201.

The signed calculation on the lower subcomplexes gives representatives
$$
 D_2 y_P=s[1024]+A'[a],\quad a\in\langle 2,4,16\rangle,\qquad
 D_2 y_Q=t[1024].
$$
Each stated coordinate test kills first boundaries and has no two-arrow path. The same calculation gives zero for each of bits 1 and 8 on $f$ in $D_2 w$. For these assertions the signed matrix alone suffices by [the two-null calculation](corrections.md).

All three possible $A'$ directions go to first boundaries under $\partial_P$. The connection on $s[1024]$ gives $I[66]$, homologous on $P$ to $D[16]$. The second connection gives
$$
 \partial_Q D_2 y_Q=c[64]+E[16]+h[532]+J[66].
$$
Now replace $v$ in (1) by
$$
 \widehat v=v+D_2\big(I[u]+J[u']\big).
$$
Here the top classes pull back from the two top sphere pinches of $V$. This preserves $D_2 v$ since $D_2^2=0$. On each branch the top correction cancels just the unknown term from that branch, by $D_2\partial=\partial D_2$. It leaves the tests on $f$ unchanged. We have therefore proved the following conditions on the cochain $\widehat v$, where restrictions are taken modulo first boundaries on the respective subcomplexes.
$$
 \begin{aligned}
 d_1\widehat v&=0, & [1]\widehat v_f=[8]\widehat v_f&=0,\\
 (j^*\widehat v)|_P&=D[16],&
 (j^*\widehat v)|_Q&=c[64]+E[16]+h[532]+J[66].
 \end{aligned}
$$

## The remaining four directions

On the 59 cochain coordinates of $V$ at $(193,15)$ the displayed system has rank 38. Its homogeneous kernel contains the 17-dimensional space of first boundaries from $W$. They are supported on $V$ because the marked wedge is minimal. Modulo those boundaries, the solution space is a translate of the span of the last four rows in the next table by the first row. Passing to this quotient preserves $\lambda D_2$ by the ambiguity calculation for (1).

| Cochain on $V$ | Signed value | Path correction | $\lambda D_2$ |
|---|---:|---:|---:|
| $A[8]+c[1344]+D[18]+E[2]+h[100]$ | 1 | 0 | 1 |
| $f[2]$ | 0 | 0 | 0 |
| $D[2]$ | 0 | 0 | 0 |
| $c[2]+h[2]$ | 0 | 0 | 0 |
| $D[16]+I[64]$ | 1 | 1 | 0 |

The signed column and the complete path lists are the numerical calculation below. The [path corrections](corrections.md) follow by evaluating the two nullhomotopies, including both branches on the first row. Thus $\lambda D_2\widehat v=1$ for every allowed lift. Equation (1) gives the claim.

## Finite calculation

Run `python3 -B detector.py PATH` with the unpacked `archive/pre-simplify` checkout as PATH. The script uses the Moore resolution and symbolic joint third chart in `batch_20261215/fiber/v17_data.zip`. The ordinary Adem relations recover the action of all squares through degree nine, and change of basis gives the Milnor actions. The script checks the signed resolution against the primary one through operation degree eight in the window used for secondary calculations. For incoming first boundaries any omitted stem-201 generator is on a top cell, with no outgoing operation of positive degree.

The 37 signed tests reduce by 20,787 archived triangular equations. The test on $c[2]+h[2]$ additionally uses the established zero of the scalar from $M(174,10)[4]$ to bit 1 of $M(173,12)$, the final signed Moore identity in `batch_20261215/fiber/mixed17.py`. All other tests reduce with no extra substitutions. The script also checks the unrestricted path lists of lengths $10,0,0,6,4$ in table order. See [the operation calculations](corrections.md) and [the sphere calculation](sphere.md) for their separate short checks.

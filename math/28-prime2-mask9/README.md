# Two independent losses from grade 20

Use the finite stable tower, simultaneous track coordinates and order of [the fifth-page argument](../27-prime2-fifth/README.md). Write $X_s=U(200,s)$ and $Y_s=U(199,s)$. We prove
$$
                    z_{20}\ge 2.
$$
In fact $X_{20}[9]$ and $X_{20}[11]$ both fail to lift through grade 25. Together with the earlier failure for $X_{20}[2]$, this excludes all three nonzero vectors of their plane. No incoming boundary can account for such a failure, since a connecting representative lifts along the remaining stages. All four directions at $X_{20}$ are second cycles.

## The two tests

As in the preceding argument let $u,v$ denote the coordinates of a putative lift in $X_{21},X_{22}$. Use subscripts on them for the coefficients on the indicated single-bit masks, and put $c=u_2+u_{16}$. Subscripts zero on the pair operations denote scalar entries. On outputs, $[k]$ denotes the dot product with mask $k$.

For $x=X_{20}[9]$ put $p=[2]Z_0 X_{21}[2]$. The two obstruction tests are
$$
\begin{array}{c|c|l}
\text{target}&\text{test}&\text{obstruction}\\ \hline
Y_{23}&1&c\\
Y_{25}&2&1+p c .
\end{array}
$$
They cannot both vanish. In particular the mask 2 test in grade 25 is nonzero for every lift through grade 24, if any exist.

For $x=X_{20}[11]$ put $\alpha=[1]W_0x$, $\beta=[4]Z_0x$, and $\gamma=[8]T_0x$. Write $q$ for the $Sq^1$ entry of $W$ from $(199,23,0)$ to $(199,26,5)$. The three tests are
$$
\begin{array}{c|c|l}
Y_{23}&1&\alpha+c\\
Y_{24}&4&\beta+c+v_2\\
Y_{25}&8&\gamma+qc+v_2 .
\end{array}
$$
The signed equations give $\gamma+\beta+(1+q)\alpha=1$. Adding the last two rows and $1+q$ times the first again gives a contradiction.

In both tables we use the same relative coordinates throughout, by the projection argument of [the fifth-page calculation](../27-prime2-fifth/README.md). The antichain checks there apply to each input bit together with the full next two layers of stem 200. Taking their union preserves the antichain property because all the added input bits have grade 20. For every projection the interval has no chain of length three, the corrections from $u,v$ are direct, and no intermediate cell can carry operations on both sides. The scalar tests therefore add on the input bits without any binary carry contribution.

## The main signed sum

Use zero-based cell and Milnor indices. For a signed row across $g$ grades, the tuple $(n,s,d,i,j,k)$ tests component $k$ of the equation from $(n,s,i)$ to $(n+d-2,s+g,j)$. For an **entry** of $V$ the corresponding output is $(n+d-1,s+2,j)$.

Use the six-grade identity
$$
\delta T+T\delta+Z^{(1)}V+W^{(2)}W+V^{(3)}Z=\Theta_6.
$$
For the main calculation add the following four rows.
$$
\begin{array}{rrrrrr}
195&19&6&1&1&0\\
195&19&6&0&1&2\\
196&19&5&0&1&0\\
195&19&4&0&0&0 .
\end{array}
$$
The $T$ terms sum to $[2]T_0X_{20}[9]$. For the shifted entries the homogeneous secondary system gives equality of the required placements of $V$. The lone shifted nondirect $W$ coefficient is multiplied by the scalar $W_0$ from $(195,19,0)$ to $(194,22,0)$. This scalar is zero by the third chart, so the shifted entry may remain independent.

Write $e_i=[2]Z_0 X_{21}[2^i]$. The first five sums under *five* in the certificate have respectively 70, 13, 6, 1 and 8 rows of the five-grade equation. After applying the four-grade equations they give
$$
       e_0=e_2=e_3=e_5=e_1+e_4=0 .
$$
This gives the correction $pc$. Use these five equalities in the main sum. To remove the scalar $Z$ entries from $(198,21,j)$ to $(197,25,0)$ for $j=1,2$, add the five-grade equations $(197,20,2,j,0,0)$ with the respective coefficients of these entries. Then add the last list of 282 five-grade equations. The remaining identity after the four-grade substitutions is
$$
                [2]T_0 X_{20}[9]+1=A+BC+DE
$$
with the following entries of $V$.
$$
\begin{array}{c|rrrrrr|c}
 &n&s&d&i&j&k&\text{value used}\\ \hline
A&180&20&10&2&0&2&1\\
B&181&18&1&0&3&0&1\\
C&181&20&7&3&3&1&1\\
D&181&18&1&0&4&0&\text{arbitrary}\\
E&181&20&7&4&3&1&0
\end{array}
$$
Thus the right side vanishes. This proves the constant term in the last test for mask 9.

The values of $A,B,C,E$ use 1,077, 348, 19 and 19 rows of the ordinary signed **secondary** equation and scalar chart, respectively. These four sums use a wider range of stems and operation degrees than the rest of the calculation. They only require stems 164 through 204, within the interior of [the finite stable replacement](../23-prime2-compression/compression.md). We make no new normalization in the wider range. Sum the equations before substituting any secondary coordinates. Every entry outside the original range cancels, leaving 381, 92, 25 and 30 entries, respectively, including the tested entry if it survives the sum. Reduction in the original secondary system gives the stated values.

For the mask 11 identity sum the six-grade rows $(200,20,1,i,5,0)$ and five-grade rows $(200,20,3,i,5,1)$ over $i=0,1,3$. The six correction coefficients on $X_{21}$ in the last test use $(200,21,1,i,5,0)$ across five grades, one for each $0\le i\le5$. The remaining evaluations in both tables use only the lower equations.

## Verification

Run **python3 -B mask9.py ARCHIVE** with the extracted [archive/pre-simplify](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify) directory. The program uses the interval and arithmetic helpers of the preceding proofs, with its own [row selections](rows.json.gz). It verifies the secondary normalization by independent coordinate tests and keeps the third-chart parameters and earlier-boundary variables symbolic. The lists *merged.w* and *merged.h* use the four-grade equation and spherical evaluations, and the difference of its two placements, respectively. The latter has no section term. The checker tests the four wider secondary sums and 38 polynomial identities, with no normalization of $W,Z,T$.

## Pair count

Inserting $z_{20}\ge2$ into the [integer checker](../../data/bounds_current.py) gives the [bounds at this step](../../data/duals_mask9.json)
$$
       a+b\le47,\qquad a+2b\le49,\qquad a+3b\le68,\qquad 3b-a\le48.
$$
The 21 exclusions are $(48-b,b)$ for $0\le b\le2$, $(50-2b,b)$ for $3\le b\le18$, and $(5,18),(8,19)$. This leaves 530 of the previous 551 pairs.

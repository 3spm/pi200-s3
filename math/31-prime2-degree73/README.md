# Two losses at filtration 16 from a differential on the nine-sphere

Under the project's tower, comparison and convergence hypotheses we obtain
$$
p_{2330}=1.
$$
Write $U(n,s)$ for the three-sphere group on the second page in absolute degree $n$ and filtration $s$. Input masks denote sums of basis vectors. A mask on the left denotes a mod-two dot product.

## From the stable 67-stem to degree 136

On $S^9$ the first vector in degree 76 and filtration 9 stabilizes to $C''$. Its stable third differential is $nm$. The [EHP comparison](ehp.md) shows that applying $P$ and retracting suspension gives $d_3 U(73,11)[1]=U(72,14)[1]$. We use [Baer, Proposition 2.1](https://arxiv.org/pdf/2609.23984#page=3) and [Isaksen, Wang and Xu, Table 6](https://arxiv.org/pdf/2001.04511#page=118), with the classical stable input identified explicitly.

Extend the input over $M=S^{73}\cup_2 e^{74}$. The signed equations below ensure this is a second cycle and that there is no second boundary at $U(72,14)$. The [Moore calculation](moore.md) pairs the extension with $i_M h_6$ on the right. The two $Sq^{64}$ columns give
$$
      [8]d_3 U(136,12)[5]=1 .
$$
Only a partial lift of the right class is used.

## The signed equations

Use the placements, Milnor sections, compression and spherical evaluation of [the four-grade argument](../23-prime2-compression/compression.md). In its notation set
$$
 A = [8]W_0 U(136,12)[5],\qquad B = [2]W_0 U(165,13)[1].
$$
Each second column on the input bits vanishes separately, so the scalar carry in equation (2) there is zero. The functionals annihilate the incoming second images from $U(136,13)$ and $U(165,14)$ respectively. Thus $A$ and $B$ are intrinsic third-page tests. Knowing $A=1$ suffices once we establish $A+B=0$ and $B+p_{2330}=0$.

Use the finite stable replacement of that argument with the following cutoffs. The cover retains degrees from $m$ up. The stable comparison uses Freudenthal through $2m-3$, and the displayed truncations have descending cutoffs on the layers.

| Calculation | $m$ | Initial truncation | Grades | Layer cutoff at $s$ |
|---|---:|---:|---:|---:|
| Moore input | 60 | 116 | 9–16 | $115-(s-9)$ |
| $A+B$ | 110 | 216 | 6–18 | $215-(s-6)$ |
| Both higher calculations | 120 | 236 | 8–30 | $235-(s-8)$ |

The three calculations use degrees 72–76, 113–167 and 163–204 in grades 11–14, 8–16 and 10–20 respectively. Each lies in the interior with room for scalar cancellation. The coordinate $B$ agrees across the two larger bands by spherical comparison.

The [row selections](rows.json.gz) are in four groups. Each gives a list of four-grade equations and spherical tests, followed by equations for the secondary matrix $V$ and the shift difference $L=V'+V$. Ordinary secondary rows can include the inherited scalar chart. All its free parameters are retained.

| Test | Four-grade and chart rows | Ordinary secondary rows | Shift rows | Terms before substitution |
|---|---:|---:|---:|---:|
| Moore input at 73 | 0 | 4 | 0 | — |
| $A+B$ | 967 | 77,311 | 6,331 | 32,646 |
| $B+p_{2330}$ | 968 | 110,466 | 11,295 | 35,770 |
| $p_{2330}+p_{1011}+p_{1012}$ | 85 | 76,052 | 17 | 2,890 |

In the first group the four rows, in order $(n,s,d,i,j,k)$ of the compression proof, are
$$
 (73,11,1,1,0,0),\ (73,11,1,1,1,0),\
 (74,11,3,0,0,0),\ (73,11,4,0,0,1).
$$
They give $d_2 U(73,12)=0$ and the vanishing degree-one secondary entry from the first unit at $(73,11)$ to $(73,13)$. There is no two-arrow primary path for that entry, so its shift difference vanishes.

In the $A+B$ calculation make a single [change of comparison](../25-prime2-filtration24/#simultaneous-choices). With zero-based indices let $x=(145,12,1)$, $z=(145,13,0)$ and $y=(145,14,1)$. The primary entry from $x$ to $z$ is zero and that from $z$ to $y$ is $Sq^1$. Changing the null by the identity loop from $x$ to $z$ toggles $V_{yx}$ by the formula $\delta K+K\delta$. Choose this entry zero, making the same change in both placements. All other entries, including any changed by the same loop, remain subject to the signed equations.

For each of the last three groups sum the specified rows and add the test in the first column of the table. The $W$ entries, boundary variables and third parameters cancel. Substituting the two linear systems into both factors of the remaining terms gives the zero polynomial over the Boolean ring. The [checker](signed.py) constructs the required primary blocks from admissible words and includes the path, carry, cycle and boundary checks. It uses ordinary operations through degree 26.

The first two sums give $p_{2330}=B=A=1$. The last one gives **$p_{1011}+p_{1012}=1$**, superseding the equality in [the December 24 note](../09-prime2-dec24-d3sq-and-f34.md). The [local square calculation](square.md) explains why the square in degree 183 permits this value. The last sum and the square comparison are independent of the pair exclusion.

## Rank and pair count

Put $X_s=U(200,s)$, $Y_s=U(199,s)$ and $Z_s=U(201,s)$. The ordinary third columns, with no incoming second boundaries at either target, give
$$
 d_3 X_{16}[1]=Y_{19}[8],\qquad
 d_3 Z_{16}[1]=X_{19}[2],\qquad
 d_3 Z_{16}[16]=X_{19}[4].
$$
The last column was [already counted](../15-prime2-comparison/) using $p_{2424}=1$. The two incoming vectors at $X_{19}$ are independent. Thus $z_{16}\ge1$, $I_{16}\ge2$ and $i_{19}\ge2$. The last two inequalities describe the source and target of the same incoming rank. Together these changes cost two additional dimensions in stem 200.

The [exact certificates](../../data/duals_degree73.json) give
$$
 a+b\le44,\qquad a+2b\le46,\qquad a+3b\le64,\qquad 3b-a\le44.
$$
For each $0\le b\le2$ the excluded values of $a$ are $45-b,46-b$. For each $3\le b\le18$ they are $47-2b,48-2b$. This removes 38 of the [previous 501](../30-prime2-four-images.md) pairs, leaving 463. At $b=18$ only $a=10$ remains.

## Verification

Use Python 3.11 or later with SQLite deserialization, a C++20 compiler and the extracted [pre-simplification archive](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify). From this directory, with ARCHIVE set to the path of that tree, run

~~~bash
python3 -B run.py "$ARCHIVE"
python3 -B moore.py "$ARCHIVE"
python3 -B signed.py "$ARCHIVE"
python3 -B square.py "$ARCHIVE"
python3 -B mixed_square.py "$ARCHIVE"
python3 -B ../../data/bounds_current.py
~~~

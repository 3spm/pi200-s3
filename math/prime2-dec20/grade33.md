# A second independent outgoing differential at filtration 33

Under the [inherited hypotheses](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/batch_20261215/transfer/PROOF.md), the third differential out of $U(200,33)$ has rank at least two. The length ledger already charged one dimension there in addition to the second differentials. This supplies one more.

Use ordinary absolute degrees, and use $C(n,s)$ for the source cofiber of $\eta$ with top cell in degree $n$. Masks are decimal, sums of masks are binary vector sums and bit 1 means the coefficient selected by mask 1. Let $g$ denote the degree-20, filtration-4 stable sphere class. We use the [filtered product formula](pairing.md), including the differential on the right.

## A small stable input

For a cofiber $K=S^{199}\cup_\eta e^{201}$, the Adams spectral sequence of stable maps $K\to S^{154}$ has the chart of $C\eta$ in stem 47, by dualizing the two-cell cofiber. This identifies the filtrations as well since the source is finite and the right tower is obtained by smashing with powers of the unit fiber. In filtration 5 this entry has dimension two on both pages two and three. Its third differential has rank one, with target the one-dimensional entry at $(46,8)$. In the [Lin–Wang–Xu data](https://zenodo.org/records/14875701) this is confirmed by the levels 9000 and 9997 at the source and 3 at the target, with the differential and its matching incoming record both filled. The entry “0” denotes basis index zero. See [the database conventions](https://arxiv.org/pdf/2412.10876#page=13). We use no identification of the two source bases. Also $g$ survives and neither of its second or third targets is present.

## The right differential forces a coefficient

Let $x=[5]\in U(154,24)$. The six equations from the earlier ordinary secondary calculation, lines 15771 through 15781 of low_u.json at odd positions, give equality of the columns with input indices 0 and 2 on all three output bits. Hence $d_2x=0$. Choose a representative $z\in U(153,27)$ of $d_3 x$.

Take the primary right basis $y_1,y_2$ at $(47,5)$ computed by the free resolution, and let $v$ denote the unique nonzero target at $(46,8)$. The first of the two source vectors is a pure top cochain and the second is supported on the bottom. Write $d_3 y_i=\lambda_i v$. The two coefficients are not both zero. The products have the following columns, in increasing order of input bit.

| Left bidegree | Right factor | Result | Columns |
|---|---|---|---|
| 154,24 | $y_1$ | $C(201,29)$ | 0,0,0,0 |
| 154,24 | $y_2$ | $C(201,29)$ | 256,0,0,0 |
| 153,27 | $y_1$ | $C(200,32)$ | 0,0,0,0 |
| 153,27 | $y_2$ | $C(200,32)$ | 4,0,0,0 |
| 154,24 | $v$ | $C(200,32)$ | 4,0,0,0 |

The unspecialized finite-source chart gives $d_3 C(201,29)[256]=0$. The second-boundary space in $C(200,32)$ lies in the span of masks 77, 8, 64, 2128 and 4192. The functional with mask 5 kills all of them and takes value one on the second cycle $[4]$. Apply it to

$$
0=d_3(xy_i)=z y_i+\lambda_i x v .
$$

The first equation gives $\lambda_1=0$, so $\lambda_2=1$. The second now says that bit 1 of $z$ is set.

## Two multiplications by g

The products by $g$ are

$$
\begin{array}{c|l}
 U(154,24)\to U(174,28)&11,2,4,8\\
 U(153,27)\to U(173,31)&1,2,16,0\\
 U(180,29)\to U(200,33)&2,4,16,32,64,128,0\\
 U(179,32)\to U(199,36)&1,2,4,32,64,128 .
\end{array}
$$

Thus $xg=[15]$, and $d_3(xg)=zg$ has bit 1 set. In the original shared chart, with $p=p_{471}$, $q=p_{472}$,

$$
\begin{aligned}
 d_3 U(174,28)[15]&=p[1]+q[2]\pmod{\langle64\rangle},\\
 d_3 U(180,29)[1]&=p[3]+q[4]\pmod{\langle16\rangle},\\
 d_3 U(180,29)[32]&=[32]\pmod{\langle16\rangle}.
\end{aligned}
$$

The first line is the sum of the columns 2, 5 and 8. It forces $p=1$. The next two inputs multiplied by $g$ give $[2],[128]$ at $(200,33)$. Their third images are

$$
[3]+q[4],\qquad [128]
                   \pmod{\langle64\rangle}.
$$

The entire incoming second image at $(199,36)$ is precisely $\langle64\rangle$. Both values are cycles and they are independent for either value of $q$.

## Accounting and replay

The old filtration-33 row charged three outgoing second ranks, two incoming second ranks, one further incoming rank and one outgoing loss beyond the second page. The incoming charge remains separate because all incoming boundaries are represented by outgoing cycles. Thus the two third ranks give one additional outgoing loss, $z_{33}\ge1$, exhausting the last dimension in this grade. The grade-33 generator test already permits one source loss and the additional one is represented by $z_{33}$ in the same inequality. Its target in filtration 36 cannot be used for any earlier test. The ranks are independent of the [earlier transfers](transfer29.md).

Run `python3 -B proofs/grade33.py source` from the verification directory. The [checker](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/grade33.py) tests the shared equations, the stable rows, all possible coefficient values and the final ranks. The [independent primary calculation](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/right33.py) constructs a stable free resolution in admissible words through filtration 9 and internal degree 54, then solves each lifting equation and checks the substitution. It uses [a compressed window](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/windows33.gz) of dg24 through dg36, plus the six earlier secondary equations and an extract of the stable chart. All overlapping primary blocks through weight 21 are compared with the Milnor resolution. To compare the entire extract with the historical files, [regenerate33.py](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/regenerate33.py) takes the original bockstein_20261214 directory as its argument.

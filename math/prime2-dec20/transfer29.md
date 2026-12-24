# Two losses in degree 200 from a pair of Moore products

Use the same hypotheses as in the [rank ledger](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/batch_20261215/transfer/jumps.md) and the [transfer comparison](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/batch_20261215/transfer/PROOF.md). In particular the ordinary and finite-source Adams towers, the operation $R$ on both towers, their chart comparisons, the stable Adams inputs and convergence are assumed. All calculations are at 2. This proof adds two ranks and locates both of them.

**Result.** There is a nonzero $d_3$ from $U(201,26)$ to $U(200,29)$ and a nonzero $d_4$ from $U(200,24)$ to $U(199,28)$. The remaining associated graded dimensions in degree 200 at 24 and 29 are at most one each. No positive lower bound on the number of order-four factors follows from this argument.

## Conventions

Write $U(n,s)$ for the ordinary second page at absolute degree $n$ and filtration $s$. Put $P_j=S^j\cup_2 e^{j+1}$ and use $M(n,s)$ for the source $P_{n-1}$ with top cell $n$. A decimal mask encodes a binary vector, with $+$ denoting XOR between masks. A raw Moore vector lists the ordinary top bits first and the bottom bits next. Use $B_2$ for incoming second boundaries. Values of $d_3$ are in the quotient by $B_2$. An entry in brackets in this proof is a mask.

We use two stable right factors $y_w:P_{m+w-1}\to S^m$ of filtration $j$, with $(w,j)=(15,3),(33,4)$. In each case their leading cocycle is one on the unique bottom generator at stem $w-1$, with zero on the top. Desuspend or suspend within the stable range as necessary. Then on third-page classes

$$
d_3(xy_w)=(d_3x)y_w.
$$

Here is why these operations exist. The stable Moore spectrum $M=S/2$ has dual $\Sigma^{-1}M$, by dualizing its defining cofiber. The stable filtered mapping problem is therefore the sphere-source problem $\pi_w M$. Indeed dualizing a finite source commutes with smashing the Adams resolution by the successive unit fibers, identifying the filtrations and pages. In the [Lin–Wang–Xu data](https://zenodo.org/records/14875701) included with the project the entire Moore entries $(15,3)$ and $(33,4)$, of dimensions one and two, survive. The incoming checks are in [transfer29.py](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/transfer29.py). Thus any prescribed second-page vector in those positions can be represented. No agreement of individual basis labels across the two stable calculations is necessary.

The maps and their shifts can be used on the space towers. The smallest sphere has dimension 162 and all domains here have dimension at most 201. For a filtration-$j$ stable map take its lift into the $j$-th term of the stable Adams resolution of the sphere. Apply the one-step comparison from the transfer proof to the $j$ transitions. The transitions are zero on mod-two cohomology. As in that proof, finite skeleta with cutoffs $220-i$ at resolution term $i$ suffice. Each higher term has strictly lower cutoff, preserving the zero maps on cohomology. These skeleta and the required diagrams are realizable by cellular induction and Freudenthal since $222<2(162)-2$. One can thus pull back to the Moore source by the actual lifted right map. This gives the indicated filtered operation of shift $j$. The primary cone descriptions compose to the Yoneda product. On the free resolutions this means lifting the left cocycle through $j$ differentials and applying the right cocycle. Internal degree differences through 37 are in the unrestricted range of the suspended calculation.

## A third boundary on the Moore source

Write $p$ for the coefficient of the pure top $[1]$ in $d_3 M(179,22)[2]$. The finite-source chart gives only that direction for this image. All four pure tops in the following square are second cycles and survive the incoming second boundaries:

$$
\begin{array}{ccc}
 M(179,22)[2]&\xrightarrow{d_3}&p\, M(178,25)[1]\\
 R\downarrow && \downarrow R\\
 M(178,22)[12]&\xrightarrow{d_3}&M(177,25)[2].
\end{array}
$$

The vertical maps are computed on ordinary top coefficients. Naturality of the [filtered $R$ comparison](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/bockstein_20261214/R_comparison.md) with the pinch holds already on the second page. It applies to a pure top even when the ordinary input before pinch has a nonzero second differential. The ordinary columns are $2\mapsto12$ at $(179,22)$ and $1\mapsto2$ at $(178,25)$. The lower right has zero incoming second image. The square forces $p=1$, so

$$
d_3 M(178,25)[1]=0
$$

by $d_3^2=0$.

## Two products determine the unknown coefficient

In the common ordinary chart put $q=p_{246}$ and $r=p_{286}$. The relevant unspecialized equations are

$$
\begin{aligned}
 d_3 U(163,22)[1]&=q[1]+(1+q)[8]+r[32]\pmod{\langle16\rangle},\\
 d_3 U(168,22)[2]&=q[6]\quad\text{with no second boundary}.
\end{aligned}
$$

Both inputs are second cycles. The same parameter $q$ in the two lines is essential. The expressions are checked against the ordinary third chart and its shared equations, before making either deduction.

The primary products below are given on the ordinary basis in order $1,2,4,\ldots$.

| Left bidegree | Right factor | Output | Product columns |
|---|---|---|---|
| $163,22$ | $y_{15}$ | $M(178,25)$ | $1,2$ |
| $162,25$ | $y_{15}$ | $M(177,28)$ | $0,8,1,2,4,0$ |
| $168,22$ | $y_{33}$ | $M(201,26)$ | $0,16,32,0,0,0,0$ |
| $167,25$ | $y_{33}$ | $M(200,29)$ | $0,256,0$ |

Multiplying the first ordinary input by $y_{15}$ gives the Moore boundary just proved. Its third differential is zero. On the right side of naturality the test on bit 2 reads $1+q$. The second boundary space of $M(177,28)$ is $\langle4,8\rangle$, and the possible ordinary correction $[16]$ maps to $[4]$. Thus $q=1$.

The second input now has third image $[6]$. The $y_{33}$ product takes the input to $[16]$ on the Moore source and its differential to $[256]$. Here $B_2 M(200,29)=\langle8,272\rangle$. Since $272=256+16$, the output is the nonzero class of $[16]$. Equivalently, the linear functional with mask 272 annihilates the entire boundary space and takes value one on $[256]$.

In the common chart the Moore third column on $[16]$ and the ordinary third column on $[2]$ at $(201,26)$ have the same coefficient $p_{1938}$ of $[16]$. The ordinary target has second boundary space $\langle8\rangle$. Therefore

$$
p_{1938}=1,\qquad d_3 U(201,26)[2]=[16]\ne0 .
$$

## The fourth differential follows without fixing another parameter

Put $v=p_{2368}$ and set $x=[4]+v[1]$ in $U(200,24)$. It is a second cycle. The third columns on $[1],[4]$ are $[16],v[16]$, so $x$ is a third cycle for both possible values of $v$. The incoming second and third boundaries are spanned by $[57],[12]$, independent of $x$.

If $d_4 x=0$, the exact couple gives a representative starting at 24 through layer 28. Representatives may be corrected at later layers. The right-$\eta$ comparison raises filtration by one and gives a representative through layer 29. Its primary value at 25 is zero. The two-cell cofiber of $\eta$ computes its next value by the second obstruction of an extension on the cofiber, projected to the top cell. The bottom second differential vanishes. On the inputs $[4]$ and $[1]$ the top values are $[2]$ and zero, respectively, and the entire correction map $\eta U(200,25)$ is zero. This is the cofiber comparison of [the finite-source calculation](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/bockstein_20261214/right_agent/right_source.md). Accordingly the new representative starts with $U(201,26)[2]$ and lifts through 29. This contradicts the nonzero third differential above. Equivalently one can work on the chosen raw cycle. Earlier boundaries lift through every subsequent relative stage and do not obstruct choosing its leading mask.

This proves $d_4x\ne0$ with target at 28. At 24 the second-page dimension is six, with one incoming and one outgoing second differential and one incoming and one outgoing third differential. The fourth-page representatives can be taken to be $x,[32]$. At 29 the second-page dimension is five, with one incoming and one outgoing second differential, and now one incoming and one outgoing third differential. Only $[4]$ remains there on the fourth page. These are upper bounds on eventual dimensions.

## Rank charges

Use $z_s,i_t,I_j,y_s$ exactly as in [the ledger](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/batch_20261215/transfer/jumps.md). The two ranks newly proved give $z_{24}\ge1$ and $i_{29}\ge1$. In addition two previous allowances can be sharpened.

* In the shifted endpoint inequality for $12\le s\le17$, the incoming rank from filtration 26 is independent of all ranks from filtrations $s$ through 17. At the same target, later-page images are counted modulo the earlier ones. The new incoming is below the tail cutoff. Hence $1+\sum_{j=s}^{17}I_j\le\sum_{t=s+2}^{37}i_t$.
* The generator tests kept in the ledger have latest target $s+1$ at $s=17,24,26$ and target $s$ elsewhere. None tests grade 28. In particular the one new fourth differential landing at 28 cannot contribute to a loss of test rank $y_s$. In the prefix through target $u$, for $26\le u\le33$, the right side $\sum_{j\le u-2}z_j$ includes that direction at source 24. Subtract one from this allowance. This uses the target-specific rank counting in the ledger, with the test at 26 ending by 27 and the next primary test at 29. The new direction cannot supply a second boundary in any other target.

The [integer verifier](../../data/baseline_787/bounds.py) applies these restrictions. At this step the resulting bounds are $a+b\le60,\ a+2b\le62,\ a+3b\le82,\ 3b-a\le61,\ b\le23$. They leave 872 pairs from the previous 931.

## Reproduction

Run **python3 -B proofs/transfer29.py** from the extracted verification directory. The [free-resolution calculation](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/right29.py) builds the stable resolution in admissible words using the mod-two Adem relation and checks the differentials, kernels and chain lifts. The proof uses no equality obtained by assigning values to unresolved chart variables.

The compact file windows29.gz contains admissible entries in absolute degrees 162 through 201, with dimensions from filtration 22 through 29, plus the SHA-256 hashes of the original files. All 21,782 nonzero overlapping blocks of weight at most 21 and the corresponding zero entries are compared in Milnor coordinates with the included full21.res. To regenerate the window from the earlier project's original binary resolution, run **python3 -B proofs/regenerate29.py PATH** with PATH the directory containing dg22.bin through dg29.bin. The extraction check passed on the original files. The standalone verifier uses the included window for higher weights.

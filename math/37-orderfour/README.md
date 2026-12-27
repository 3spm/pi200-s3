# The filtration-12 test on page four

Write $X_s=U(200,s)$ and $Y_s=U(199,s)$ in the ordinary chart. Under the project hypotheses,
$$
                     d_3 X_{12}[2]=d_4 X_{12}[2]=0.
$$
There is no second differential on this mask, and [all incoming sources vanish](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/lower_20261215/LOWER.md#2-reaching-degree-200). Hence it represents a nonzero class on page five. This matters for the order-four question because [a surviving class with this symbol](../prime2-dec20/jump15.md#proof) has double with symbol $68$ in grade 14. Reaching page five alone does not prove survival to the limit.

## Signed equations

We use the [compression proof](../23-prime2-compression/compression.md) and the [filtration-24 proof](../25-prime2-filtration24/README.md) with the same finite stable replacement, ordered subquotients, and three placements of the secondary tracks. Take the signed rows and spherical tests of those proofs over a larger range. The secondary rows have starting stems at least 165 and operation degrees at most 18. The four-grade signed rows have starting stems at least 177 and operation degrees at most 17. Intermediate stems stay between 164 and 204 and the original grades are between 10 and 28, inside the range of the finite replacement. In particular the normalization by changes of loops is available simultaneously on this set of rows.

The ordinary chart gives
$$
 d_3 X_{12}[2] = 361 p_{2294}+2 p_{2295}+4 p_{2182}+8 p_{2184}+128 p_{2301}
$$
in $Y_{15}$ with zero second boundaries. The coefficients multiplying the parameters are binary masks. The compression proof gives $p_{2182}=p_{2184}=0$. The four-grade rows below give $p_{2294}=p_{2295}=p_{2301}=0$.

In $Y_{16}$ the second boundaries have basis $256$. The third chart out of $X_{13}$ has only the possible image $136 p_{1508}$ on mask 1 modulo this line. The [actual involution](../prime2-dec20/jump15.md#proof) with that symbol forces $p_{1508}=0$. The tests against each of the masks $1,2,4,8,16,32,64$ thus kill all earlier boundaries.

For each test apply the spherical evaluation (4) of the filtration-24 proof, with the selected output consisting only of the corresponding bit. The input has zero $h_0$ and zero scalar $d_2$. Every $d_2$ column out of $X_{13}$ is zero. The $h_0$ entering each selected bit vanishes, and the verifier checks the absence of chains of length three to each of these outputs. Thus the tested fourth differential is the corresponding scalar pair entry of $Z$. The signed five-grade rows below force all seven entries to vanish.

Only $128$ remains modulo the second boundary. But $d_2 Y_{16}[128]=4$ and $d_2 Y_{16}[256]=0$. Every fourth-page target class is represented by a second cycle. This rules out $128$ and proves the assertion.

## Replay

Run `python3 -B survival.py ARCHIVE` in this directory with the extracted [archive/pre-simplify](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify) tag. The [certificate](rows.json.gz) follows the row conventions of the filtration-24 proof.

| List | Count | Meaning |
|---|---:|---|
| vs.zero | 62,203 | Independent coordinates of $\delta K+K\delta$ for $V$ |
| ls.zero | 5,185 | Independent coordinates for each shifted difference |
| vs.sums | 121,293 | Signed secondary equations including 6,364 scalar chart rows |
| ls.sums | 13,045 | Homogeneous equations for each shifted difference |
| w.sums | 10,664 | First four-grade relation and 1,671 spherical rows |
| h.sums | 2 | Sum of the two four-grade relations |
| five | 7 sums | Five-grade relations in increasing order of the tested bit |

The checker normalizes the secondary coordinates, eliminates the linear $W,H$ and earlier-boundary variables, and reduces the remaining equations on Boolean monomials. The sums of lengths $2,5,18,21,30,3,3$ each leave precisely the desired $Z$ coordinate among the $Z$ variables. After lower substitutions the remaining polynomials vanish. The verifier allows a further check on individual factors of each residual monomial, requiring a provably zero factor in each. No choice of values for unsolved parameters is used.

# A fifth differential into filtration 25

Use the diagram, signed comparison and tower hypotheses of the [filtration-24 proof](../25-prime2-filtration24/) and the project's filtered James–Hopf comparison $R$. Put $Z_s=U(201,s)$ and $X_s=U(200,s)$. We will also need the obstruction to lifting $X_{20}[9]$ through grade 25 from the [preceding calculation](../28-prime2-mask9/).

We claim that $Z_{20}[5]$ admits a lift through grade 24 but none through grade 25. Hence it supports a nonzero fifth differential and
$$
                          i_{25}\ge1.
$$

## Lifting through 24

First the second columns of both summands of $Z_{20}[5]$ vanish, and the third column of their sum is $(p_{2432}+p_{2442})[1]$ without second-boundary ambiguity. The four-grade identities in the [certificate](rows.json.gz) give $p_{2432}=p_{2442}$.

Consider the functional of mask 33 on $X_{24}$. It kills the second and third incoming lines with representatives 57 and 12. We obtain
$$
                      [33]d_4 Z_{20}[5]=0.                                 \tag{1}
$$
Indeed the evaluation rule (4) in the filtration-24 proof applies to this sum. The primary $Sq^1$ columns from its two input units agree, and the $Sq^1$ entering the target is zero. All second columns on $Z_{21}$ vanish. For each input and tested output the checker rules out chains of length three in the four-grade interval. Thus the left side of (1) is the tested sum of the scalar $Z$ entries in the notation of that rule.

There are 18 signed equations across five grades in the certificate. Their sum cancels these four scalar entries, leaving only terms from shorter intervals. The program [incoming.py](incoming.py) uses the signed Milnor arithmetic of the earlier proof, verifies the secondary normalizations and computes the four-grade equations with separate shifted variables. Substitution in each factor and reduction by the remaining polynomial identities give zero. Run `python3 -B incoming.py ARCHIVE` in this directory, with the extracted [archive/pre-simplify](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify) directory as the argument.

At $X_{24}$ two dimensions remain on page four. By the [outgoing calculation](../prime2-dec20/transfer29.md) one dimension supports a fourth differential. Thus the fourth incoming image has dimension at most one. The [incoming calculation](../25-prime2-filtration24/) provides one class on which 33 takes value one. The functional is therefore injective on this image. Equation (1) proves the vanishing of the fourth differential of $Z_{20}[5]$, giving the required lift.

## The obstruction at 25

The primary columns of $R:Z_{20}\to X_{20}$ are $3,1,2,0,12,0$. Hence any lift of $Z_{20}[5]$ through 25 gives, by applying the filtered comparison, a lift of $X_{20}[1]$ through 25. The [third differential from degree 201](../20-prime2-degree177/) takes $Z_{17}[2]$ to $X_{20}[8]$ with no earlier ambiguity. Its connecting class lifts along the entire tail starting at 20. Add its restriction through 25 to the proposed lift of mask 1. This gives a lift of mask 9, contradicting the [preceding obstruction](../28-prime2-mask9/). This proves the claim.

At $X_{25}$ there are three original coordinates and one outgoing third differential. The two remaining places are the [grade-25 allowance](../../data/baseline_787/transfer/jumps.py). In particular the new fifth incoming image had no previous charge. The argument requires no identification of its other coordinates.

## Pair count

Adding $i_{25}\ge1$ to the [preceding inequalities](../28-prime2-mask9/) gives the [certified bounds](../../data/duals_into25.json)
$$
       a+b\le46,\qquad a+2b\le48,\qquad a+3b\le66,\qquad 3b-a\le48.
$$
The 21 exclusions are $(47-b,b)$ for $0\le b\le2$, $(49-2b,b)$ for $3\le b\le18$, and $(10,19),(11,19)$. This leaves 509 of the previous 530 pairs. At $b=19$ the last two inequalities force $a=9$.

# Two independent late sources

The new inequalities are

$$
b\le22,\qquad a+3b\le79,\qquad 3b-a\le58.
$$

This step uses only the hypotheses of [the two Moore transfers](transfer29.md) and [the nine-cell test](grade26.md).

For each $12\le s\le17$, the [shifted endpoint count](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/batch_20261215/transfer/jumps.md) assigns each extra outgoing rank $I_j$ in degree 201, for $s\le j\le17$, to a missing rank $i_t$ of degree 200 with $s+2\le t\le37$. Keep the same convention for paid ranks and the same high-filtration cutoff.

There are two further ranks in this interval for every s. The differential from 23 to 26 has rank at least three, against two already paid. The differential from 26 to 29 supplies a rank beyond the paid ranks there. Their sources are outside the early interval and their targets are distinct. If an early source also reaches 26 or 29, its differential has length at least nine. It lands on a page where the third differential images have already been divided out. Thus there is no overlap with either of these new ranks. This gives the simultaneous inequalities

$$
2+\sum_{j=s}^{17}I_j\ \le\ \sum_{t=s+2}^{37} i_t .
$$

The previous endpoint bound reserved just the rank at 29. Replace its constant 1 by 2. Do not charge either late rank twice in the length sum.

The new integer linear combinations in [the certificate file](../../data/baseline_787/certificates.json) give

$$
9b\le206,\quad 3((a-1)+3b)\le235,\quad -(a-1)+3b\le59.
$$

The separate high involution contributes the shift by 1. Rounding gives the displayed bounds. The last two inequalities also imply $6b\le137$. Exactly ten points of the previous region fail these restrictions. In particular no pair at $b=23$ remains. At $b=22$ the interval is $8\le a\le13$.

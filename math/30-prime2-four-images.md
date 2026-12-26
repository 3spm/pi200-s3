# Four incoming images from filtrations above 17

Under the hypotheses of the [jump count](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/batch_20261215/transfer/jumps.md), write $I_j$ for the additional outgoing rank on $U(201,j)$ and $i_t$ for the additional loss at $U(200,t)$ other than outgoing rank. The count is relative to the original allowances of the [grade model](../data/baseline_787/transfer/jumps.py).

For every $12\le s\le17$ we have
$$
         4+\sum_{j=s}^{17} I_j \ \le\ \sum_{t=s+2}^{37} i_t .
$$

Indeed the [shifted endpoint argument](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bockstein_20261214/theory_agent/split_rank.md) charges each outgoing dimension in the sum on the left to an incoming dimension starting at grade $s+2$, including the endpoint allowance for contributions in the tail. The following four additional dimensions have sources above 17 and targets in the displayed range below the tail.

| Source filtration | Page | Target filtration | Proof |
|---:|---:|---:|---|
| 20 | 4 | 24 | [Nonzero on mask 2](25-prime2-filtration24/) |
| 20 | 5 | 25 | [Nonzero on mask 5](29-prime2-filtration25/) |
| 23 | 3 | 26 | [Third dimension of the image](prime2-dec20/grade26.md) |
| 26 | 3 | 29 | [Incoming differential at 29](prime2-dec20/transfer29.md) |

For any of these targets $t$, a hit from $j\le17$ occurs on page $t-j$, strictly later than the page in the table. Its rank is taken in a quotient by the earlier incoming image. It cannot pay for the listed dimension again. The two differentials out of grade 20 are successive losses on distinct pages, and the four targets have different grades. This extends the [previous separation of two images](../data/baseline_787/bounds.py). The existing lower bounds on individual $i_t$ still apply.

## Pair count

The [integer combination](../data/duals_late.json) for $3b-(a-1)$ uses the inequality at $s=12$ with multiplier two. Four separate images in place of two improve the bound on $3b-a$ from 48 to 44. Combining it with $a+3b\le66$ gives $6b\le110$ and hence $b\le18$.

Exactly eight pairs disappear from the preceding 509. They have $b=17$ and $a=4,5,6$, or $b=18$ and $6\le a\le9$, or $(a,b)=(9,19)$. This leaves 501 pairs, with $a=10,11,12$ at $b=18$.

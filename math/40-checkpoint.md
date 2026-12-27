# Counting without a survival assumption in filtration 37

> [Section 41](41-incoming37/) resolves the question left open here. This note preserves the count before that calculation.

The checkpoint list has **430 pairs** under the project's other hypotheses.
It uses the [December 20 model](../data/baseline_787/) with the
high split summand in $F^{38}$ and the original one-dimensional
allowance in grade 37. It leaves the fate of that allowance open.

## Why the two counts differ

[Section 1](01-prime2-dec23-f37.md) uses a specific class in filtration
37 of the unstable tower. Its stable pinch is the class labelled 15443.
The chart records level 9000. Passing the outgoing tests leaves open
whether an incoming differential kills a class. [Section 36](36-survivors/)
gives an example of this distinction elsewhere in the chart.
The [gap estimates](32-prime2-dec26-cut37-lemmas/) concern the truncated
tower and do not decide this incoming question in the full tower.

An exploratory calculation suggests checking the fourth differential
from $U(201,33)[7]$ to $U(200,37)$ against coordinate 32. The unresolved
step is to verify the obstruction with its lower corrections and earlier
boundaries. **No incoming rank at 37 is claimed or used here.** The
calculation also leaves out the extra split row $a_{37}\ge1$ and the
derived lower bound $a\ge4$. The split classes in grades 12 and 13
and the high summand still give $a\ge3$.

## Comparing like assumptions

Each column applies the same additional tests from top to bottom.
The counts are upper bounds on the number of possible pairs.
No assertion of realizability is made.

| Last test included | Without the extra split | Assuming the extra split |
|---|---:|---:|
| [Degree 73](31-prime2-degree73/) | 486 | 463 |
| [Six tests on doubles](34-doubling/) | 481 | 457 |
| [Seventh test](34-doubling/#adding-the-primary-test-in-filtration-21) | 477 | 453 |
| [Reserve the outgoing rank at 13](38-prime2-counts.md) | 459 | 435 |
| [Second fifth image at 25](35-comparisons/) and [five late images](38-prime2-counts.md#five-late-incoming-dimensions) | 435 | 412 |
| [Extension over the $\nu$ cone](39-nu/) | **430** | **406** |

The checkpoint [integer certificates](../data/duals_without_split.json) give
$$
 a+b\le43,\qquad a+2b\le44,\qquad a+3b\le57,\qquad 3b-a\le41.
$$
Adding the last two gives $6b\le98$, hence $b\le16$. At $b=16$ the
remaining values of $a$ are 7, 8 and 9. The [conditional list](../data/conditional_406.csv)
omits precisely these 24 pairs from the [checkpoint list](https://github.com/3spm/pi200-s3/blob/58d5d30/data/allowed.csv):

- $(3,b)$ for $0\le b\le14$,
- $(18,13)$ and $(15,14)$,
- $(a,15)$ for $a=4,5,6,12$,
- $(a,16)$ for $a=7,8,9$.

Run `python3 -B data/bounds_current.py` at the repository root. The
checker verifies both sets of nonnegative integer row combinations
and enumerates both lists independently. The checkpoint exclusions use
all 787 input pairs. The conditional replay uses the 754-pair snapshot.
The geometric arguments and their separate replays are linked above.

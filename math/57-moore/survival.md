# Every third cycle in grade 15 lifts through 27

Keep the tower, chart and signed hypotheses of the
[target bounds](../49-targets/), [grade-15 double](../52-first/),
[joint test](../53-joint/) and [Moore transfer](../55-joint21/power.md).
Write $X_s=U(200,s)$ and $Y_s=U(199,s)$. The vector $X_{15}[69]$
survives at least to page 13.
More generally $X_{15}$ has no outgoing differential on pages 4
through 12.

For sources in grades at least 15, the total rank of differentials to
$Y_{19},\ldots,Y_{27}$ is at most 19. The following are the bounds
in increasing order of target grade.

| Target | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |
|---|---|---|---|---|---|---|---|---|---|
| Rank | 1 | 2 | 1 | 1 | 1 | 3 | 3 | 3 | 4 |

At 19 use the [support test and exclusion](../49-targets/#grades-15-through-19).
At 21 use the [vanishing sums](../55-joint21/#cost-of-three-incoming-directions) with the grade-14 input zero. They apply
without the additional hypotheses of that section because no
normalization at grade 14 is required. The possible image is contained
in the line of mask 20. At every other target use the raw cycle
[bound for that grade](../49-targets/#grades-20-through-37). In each grade count the earlier pages first, so that
a later image contributes only its rank modulo earlier images.

The following losses on sources strictly after 15 all occur by grade
27 and land in this same range.

| Source | Count | Reason |
|---|---|---|
| 16 | 1 | [Third differential](../31-prime2-degree73/) |
| 17 | 2 | [Third differential and failure through 22](../34-doubling/#reserving-ten-outgoing-dimensions) |
| 18 | 2 | [Second and third differentials](../23-prime2-compression/) |
| 21 | 5 | [At most one of six dimensions lifts through 27](../55-joint21/power.md) |
| 20 | 3 | [Two losses through 25](../28-prime2-mask9/) and [failure of 4 through 27](../42-two-obstructions/) |
| 22 | 2 | Second image 4 at 24 and third image with bit 1 at 25 |
| 23 | 2 | Third images 4 and 32 modulo 16 at 26 |
| 24 | 2 | Second image 16 at 26 and third image 16 at 27 |

For the last three lines use the ordinary columns and the direct
entries from the [calculation through 28](../44-doubling/through28.md). At 22 use units 2 then 1. At 23 use
units 1 and 8. The latter scalar column to 32 is the one checked in
§44. At 24 use units 2 then 1. Every third input here has zero
second defect, and the indicated third images are independent of
the respective second images. There is no second image from 16 to 18.

The lower counts sum to 19. This also excludes any outgoing image
from grade 19 through 27, since all its possible targets are in the
same range. In particular the lift of the literal unit at 19 required
by [the joint test](../53-joint/) exists through 27. Its final
equation gives $H=0$ in the signed coordinates of that test.

There is no room for any further image from grade 15 either. Thus
the third kernel of dimension 7 lifts through 27. In particular the
mask 69 lifts. No earlier differential can reach its bit 1 at grade
15 by the ordinary columns for sources at 12 and 13 and the absence
of lower sources in stem 201. This gives a nonzero class on page 13.
Alternatively, assuming $i_{18}=0$, an incoming boundary with this
symbol would itself lift through all grades and contradict its
nonzero double by §52-first.

The lift still has the prescribed double through 18. If $b=0$ and
$i_{18}=0$, some page at least 13 must therefore carry a nonzero
differential from this class. This argument alone does not settle
those pages.

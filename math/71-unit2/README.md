# The remaining coefficient of the fifth differential at 13

Under the signed tower and chart hypotheses of [§45](../45-no15/),
the remaining third-chart coefficient in that calculation is zero.
In the notation of [§31](../31-prime2-degree73/) the new identity is
$$
                 p_{1158}+p_{1011}+p_{1012}=1.
$$
Since §31 gives $p_{1011}+p_{1012}=1$, we have $p_{1158}=0$.
Here $p_{1158}$ is bit 8 of the third differential on the **second**
unit at $U(185,12)$. The chart has no second-image ambiguity on this
column. On the first unit $p_{1155}=1$ by [§24](../24-prime2-jump15/).

Consequently the row of [§45](../45-no15/#the-same-functional-detects-the-obstruction-and-the-jump)
at $Y_{18}[16]$ is exactly
$$
                    (0,0,0,1,0,0).
$$
Every symbol at $X_{13}$ lifting through grade 18 has bit 8 zero.
The projection imposes no restriction on bit 2. This identifies the
lost direction without adding a second loss to the count.

## Calculation

Use the [finite stable replacement](../23-prime2-compression/compression.md#stable-layers)
with the cover retaining degrees from 126 up, initial truncation 247,
and layer cutoffs $246-s$ for grades 0 through 23. These are below
the stable comparison bound $2\cdot126-3=249$ and leave the window
of stems 130 through 214 and grades 2 through 21 in the interior.

The [driver](replay.py) checks the primary composites through degree 27
on 3,117 generators with 117,966 arrows. It uses 1,408 second and
766 third chart columns with the second-chart substitutions of
[§69](../69-incoming/). The third chart begins at stem 173. At
$X_{21}$ replace unit 16 by mask 48 as in [§67](../67-chi/). The
driver applies the inverse change to both the primary columns and
the chart before accepting the transformed data.

Use the [signed equations](../42-two-obstructions/#longer-signed-equations)
in the secondary gauge of degree 24. Retain degree 22 at span two
and solve the span-four equations through degree 21. The
[check](check.hpp) reduces the asserted relation directly, before
imposing either parameter value from §31. It also recovers the
overlap relation $p_{2330}=p_{1011}+p_{1012}$ of that section.
There are no additional Moore equations in this solve.

## Replay

    python3 -B math/71-unit2/replay.py

With **--archive ARCHIVE** the driver regenerates the ordinary
columns. With **--from-dg DIR** it reads the primary columns
from the compact resolution of [§33](../33-secondary/), beginning
with the grade-one basis. Both options can be used together.

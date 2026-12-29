# A third boundary in the stable Moore calculation

Under the signed tower and comparison hypotheses of [§41](../41-incoming37/)
and [§45](../45-no15/), the class $M(196,15)[10]$ is zero by
page four.

Use the two-cell Moore source with cells in degrees 196 and 197.
At the first layer the only differential is $h_0$ from the lower
cell to the upper cell one grade later. After cancelling the unit
pairs, a cycle is read on the retained coordinates in
[q198.ids](../../data/resolutions/q198.ids). The checker identifies
these coordinates by their sphere labels in
[lin38.ids](../../data/resolutions/lin38.ids).

Choose $a=S(196,12)[16]$ on the lower cell and $b=S(197,12)[4]$
on the upper cell. Together they represent $M(197,12)[9]$.
They are incomparable, and all entries at grade 13 vanish.
Here are the columns at 14 and 15. The rightmost column is
projected to bits 1 and 4.

| Input | $S(196,14)$ | $S(195,15)$ | $S(196,15)$ modulo $h_0$ |
|---|---|---|---|
| $a$ | $64+\alpha\,32$ | $8+\alpha\,128$ | $\delta\,4$ |
| $b$ | $64$ | $0$ | $4$ |

All other measured entries vanish. All the intervals measured are
direct or empty and the reached outputs are pairwise incomparable.
Thus the table is simultaneous on the chosen inputs. At grade 15
the $h_0$ columns from $S(196,14)$ in unit order are
$2,0,16,32,0,8,0,64$, which gives the indicated projection.

## Two zero coefficients

The $Sq^1$ coefficient from $a$ to $S(196,14)[32]$ and the scalar
coefficient from $a$ to $S(195,15)[128]$ both reduce to $\alpha$.
The signed elimination treats each monomial as a separate column.
We can still use multiplication in the underlying Boolean ring.
In the replay's numbering, the pivot equations give
$$
 v_{2292}=0,\qquad v_{528841}=v_{2292}+v_{11730},
 \qquad \alpha=v_{11730}.
$$
But $v_{528841}=v_{2292}v_{308379}$. This forces $\alpha=0$.
The $Sq^1$ coefficient $\delta$ from $a$ to $S(196,15)[4]$
is $v_{302024}=v_{8179}v_{8252}$, where $v_{8252}=0$.

Hence $a+b$ lifts through 14. Its connecting symbol at 15 is
a first cycle. Its upper-cell bit 4 and lower-cell bit 8 read
respectively as 2 and 8 in the minimal resolution. This proves
$$
 d_3 M(197,12)[9]=M(196,15)[10]\pmod{\operatorname{im} d_2}.
$$

## Replay

Run `python3 -B math/74-global/alpha.py` from the repository root.
The [driver](alpha.py) uses [lin38.res](../../data/resolutions/lin38.res)
on stems 132 through 198 and grades 3 through 25. The primary
degree limit is 21 and the successive widths are 16, 15, 13, 11,
9, 7, 5. The [checks](alpha.hpp) identify the products by their
factors and reduced rows, independently of the displayed column
numbers. No ordinary chart entries are supplied.

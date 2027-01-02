# Two of the coefficients at the ordinary start in grade 19

Use the hypotheses and the specific representatives of the
[Moore equation](mo31.md), [ordinary input](input19.md) and
[eta projections](etaoutput.md). Here $A,B$ are the multiplicities
in the reduction of $F x$ for $x$ starting on $X_{19}[16]$.
They are unrelated to the names of the rows in the endomorphism
calculation. We get
$$
     B=1,\qquad \beta=0,\qquad J=A d,\qquad
     c=\xi(X_{19}[16])=e_b=d+J=(1+A)d.                         \tag{1}
$$
In particular only the second stable eta projection is needed
for the [entire second incoming row](xicollapse.md). The
calculation does not decide whether that projection vanishes.

## Stable input

Work in the signed stable sphere tower on stems 177 through 216,
grades 16 through 32, primary width 25. The labels $T,U,V$ refer
to stems $195,196,197$ and $B_s$ to 194. Use the changes in
[the two eta projections](a32eta20.md). All tests here use only
the primary columns and signed equations, with no chart
differentials specified.

First apply the [comparison of placements](gauge19.md) to the
source $S(201,18)[1]$. In this window the third scalar gives
$S(200,21)[1]$ and the direct fourth entry to $S(200,22)[2]$ is
one. The checker repeats the full stable end of that comparison,
including the primary column from $S(200,20)[1]$ which rules out
a change from the third. Thus the fourth **entry** gives $B=1$.
There is no claim of a fourth differential on this source.

## A representative with no correction at 21

Use the cone for the right eta product through 24 with bottom
through 28. Take the following bottom and top inputs in this window:
$$
 x=T_{20}[1],\quad u=T_{23}[2],\quad qv=q T_{23}[8],\quad
 w=T_{24}[1],\quad r=V_{22}[2].
$$
The first is old mask 5. The last is on top. Set
$q=D(x,B_{26}[4])$ and $j=D(x,B_{28}[1])$. With $v=T_{23}[8]$,
the complete list of reached tests, aside from $B_{28}[16]$,
has the following direct coefficients.

| Test | $x$ | $u$ | $v$ | $w$ | $r$ |
|---|---|---|---|---|---|
| $B_{25}[8]$ | 0 | 0 | 0 | 0 | 0 |
| $B_{26}[1]$ | 1 | 0 | 0 | 1 | 0 |
| $B_{26}[4]$ | $q$ | 0 | 1 | 0 | 0 |
| $B_{28}[1]$ | $j$ | 0 | 0 | $j$ | 0 |
| $B_{28}[4]$ | 1 | 1 | 0 | 0 | 0 |
| $U_{24}[2]$ | 1 | 0 | 0 | 0 | 1 |

These inputs and tests give two antichains, with no test
preceding an input. They give zero simultaneously. At the
remaining bottom output one can change the lift by $T_{26}[2]$,
whose second column is exactly $B_{28}[16]$. This occurs after
the top endpoint. This constructs a class $a'$ through 28 with
no input at 21 and with eta product null through 24.

To compare with the chosen $a$, repeat the three
[primary comparisons](input19.md#agreement-with-the-chosen-a)
in the new stable window. They identify the three bits $1,2,4$
at 21 for the initial old mask 5 between this placement and the
mixed placement, hence also with the original eta placement.
The tests there have no predecessor from the chosen initial
mask, so these coordinates add on subtracting the two lifts.
The difference $a-a'$ starts at 21, has bit 1 zero there, and
the sum of bits 2 and 4 is $\beta$.

This difference has zero eta product on $L[18,24]$. Apply
[the residual argument](residual23.md) directly from grade 21
with zero half. As in [the Moore comparison](mo31.md), the
condition on the top of any null of the zero half follows from
the second columns on $V_{18}$ and the third test at $U_{21}[4]$.
The test for bit 1 at 23 gives zero. After eliminating bit 16
at 21, the two tests $B_{27}[16],B_{28}[8]$ in that argument
force the sum of bits 2 and 4 at 21 to vanish. Eliminating 16
did not affect the sum. Hence $\beta=0$. Substitution into the
Moore equation and the eta projections gives (1).

## Replay and data

Run `python3 -B math/75-h/bcols.py` at the repository root in
addition to the linked comparisons. The [input driver](bcols.py)
checks overlap with 1,237 earlier nonempty columns and the primary
square through operation degree 25. The [signed tests](bcols.hpp)
check the common placement and the whole table, keeping $q,j$
symbolic.

The 1,476 records in [the added table](lin-bcols.json.gz) are a
truncated re-encoding of Weinan Lin's
[Adams resolution](https://zenodo.org/records/7865526) under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Each records the source CSV ID, index in its filtration, stem,
filtration, index in its bidegree and primary terms in the
[existing convention](estables.md). They cover stems 199 through
216 and grades 16 through 32. For a direct check against the
original sphere CSV archive, run
`python3 -B math/75-h/bcols_csv.py PATH/TO/S0_Adams_resolution.csv.zip`.

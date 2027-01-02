# A stable Moore lift forces the whole second row to vanish

Use the [standing hypotheses](../74-global/) and the stable signed
tower of the [two eta columns](a32eta20.md). On the ordinary
three-sphere write $D,\xi$ for the two readings in [the joint
test](xi.md). On stable stems $194,195,196,197$ use $B,T,U,V$.
Here $d_\eta$ denotes **only** the scalar $d$ in the **original**
[eta calculation](etaoutput.md). It is distinct from the degree-164
differential and from the dimension in the two-rank formula.

We prove
$$
 d_\eta=0,\quad J=0,\quad e_a=e_b=0,\quad
 \xi=0,\quad A_{32}=0.
$$
In particular $A_{30}+A_{32}\le1$. The main point is that the
equation obtained by testing a Moore map is also available on
a stable input which need not come from the three-sphere.

## A sufficient test for the original coefficient

Use inclusive intervals $L[i,j]$. As in [the Moore equation](mo31.md)
put $P_n=S^n\cup_2e^{n+1}$. It suffices to construct a map
$k:P_{195}\to L[20,28]$ with the following properties.

* Its initial bottom is $T_{20}[1]$ (old mask 5), with zero initial
  top. In the stable placement of the eta columns the bottom agrees
  with $a$ on bit 1 at 21, with their common initial symbol fixed.
* Its bottom has zero eta product on adjoining down to 18 through
  24. The **Moore map** $k\eta$ is zero through 20 and has top
  bit 1 zero at $V_{21}$ for a choice of this null.
* Its obstruction on adjoining 29 has bottom zero and top bit 2
  zero in $T_{29}$. The other top bits are unrestricted.

Here is the reduction. Write $t$ for the bottom of $k$. Subtract $a$
on the sphere and lift the difference off 20. It starts at 21 with
bit 1 zero and its eta product on $L[18,24]$ is zero. Apply
[the two readings at 24](residual23.md#the-two-readings-at-24)
with zero half, so its bit 1 at 23 is zero. For this use of the
zero half, the initial-null condition follows from the second
columns at $V_{18}$ and the third test at $U_{21}[4]$ as in
[the first-column comparison](bcols.md).

Now use [the reduction to 24](residual23.md#from-the-residual-to-filtration-24).
For the representative constructed below, all three bits $1,2,4$
agree at 21. Indeed the original $a$ has bit 2 equal to
$\beta=0$ by [the stable inputs](bcols.md) and has no bit 4.
Thus one only needs to exclude bit 8 and remove bit 16 by the
second image of $U_{19}[32]$ there. This removal changes neither
bit 2 nor bit 4. From 22 the remaining changes come from $U_{19}[1]$
and $U_{20}[8]$. All vanish on adjoining to 19. Consequently on
$L[19,28]$ the actual bottom can be written as $a+l$ with $l$
starting at 24. Use a homotopy on the bottom of the same Moore
map. Alternatively the general removal of mask 6, if needed,
is covered by [the simultaneous removals](mo31.md#retaining-the-product-under-the-earlier-removals).

The properties on the product and at 29 persist. Adjoining lower
layers commutes with the top obstruction, and changing a lift by a
homotopy of the bottom does not change the class of the Moore map.
The three direct tests on $l$ exclude
$T_{24}[1,4],T_{25}[1]$ as in
[the simultaneous bottom calculation](mo31.md#choosing-all-bottom-inputs-at-once).
We now have the hypotheses of the
[top elimination](mo31.md#removing-the-initial-top-inputs)
with bottom coefficients $(A,B,C)=(1,0,0)$. This part of that proof
uses only the stable map, its eta condition and the stated
obstruction. In particular it does not require a preimage under
the Hopf comparison.

Explicitly, the eta condition removes $U_{19}[4],U_{20}[1]$.
After the other top removals there, take the combination of the
three top tests $T_{25}[8],T_{27}[1],T_{29}[2]$ with coefficients
$g+\rho,\rho,1$ from [the last table](mo31.md#eliminating-the-later-top-inputs).
It kills every remaining top and the residual $l$. The first two
tests vanish because the Moore map exists through 28, and the last
by the stated condition at 29. On $a$ this combination is exactly
$d_\eta$ by [the original signed computation](etaoutput.md#the-raw-moore-tests).
Thus $d_\eta=0$. In particular, the sufficient test applies with
the agreement on all three bits checked below.

## Constructing the Moore map

In a new signed stable placement use the same changes of primary
basis as in the eta columns. Let $Q$ denote a direct scalar or the
$Sq^1$ entry of a direct operation, as determined by the endpoints.
Choose the following four bottom inputs and one top input:
$$
 x=T_{20}[1],\quad b'=T_{23}[2],\quad v=T_{23}[8],\quad
 w=T_{24}[1],\quad u=U_{23}[1].
$$
The coefficients in that order are $1,1,q,1,1$ with
$q=Q(x,B_{26}[4])$. Set $r=Q(x,T_{29}[2])$ in this same placement.
The five cells form an antichain. The following table gives the
direct tests before weighting the $v$ column.

| Output | $x$ | $b'$ | $v$ | $w$ | $u$ |
|---|---:|---:|---:|---:|---:|
| $B_{25}[8]$ | 0 | 0 | 0 | 0 | 0 |
| $B_{26}[1]$ | 1 | 0 | 0 | 1 | 0 |
| $B_{26}[4]$ | $q$ | 0 | 1 | 0 | 0 |
| $B_{28}[4]$ | 1 | 1 | 0 | 0 | 0 |
| $B_{29}[1]$ | 1 | 0 | 0 | 1 | 0 |
| $T_{27}[1]$ | 1 | 0 | 0 | 0 | 1 |
| $T_{28}[4]$ | 0 | 0 | 0 | 1 | 1 |
| $T_{29}[2]$ | $r$ | 0 | 0 | 1 | $1+r$ |

In particular the last sum is $r+1+(1+r)=0$. This uses a
relation between entries without deciding $r$. No value of a
single seventh entry has been transferred between placements.

Here are the details for interpreting the table as a lift.
Use the [upward closure construction](../60-incoming32/#direct-columns-and-partial-lifts)
with the Moore parameter. Check the bottom through 29, the top
through 28, and just bit 2 on the top at 29. Other than the table,
the only possible tests reached in these ranges are
$$
 T_{26}[4],\quad T_{27}[2],\quad T_{28}[2],\quad
 B_{28}[16],\quad B_{29}[4].
$$
The table outputs are an antichain, all intervals from the five
inputs to them are direct or empty, and none of these five further
tests precedes a table output. Thus the table applies while lifting,
including for the last bit on the same lift.

Clear the first three further tests successively by pure top changes
on $U_{24}[8],U_{24}[2],U_{26}[8]$. Each change lifts up to the
grade immediately before its indicated test and has that test as
its sole first obstruction. To see this, the only intervals to
top tests through 28 from those three inputs are their respective
direct entries of value one and a possible longer interval from
$U_{24}[8]$ to $T_{28}[2]$. The last change is chosen after this
longer contribution. None of the changes reaches any output of
the table or precedes any prescribed input. These are modifications
by the pinch in the tower through the preceding grade. No
simultaneous assignment of comparable top inputs is needed.

For the last two tests, the obstruction at a layer on the Moore
parameter extends up the tail as a connecting class, so its
primary outgoing operation vanishes. On the Moore source there
is a $Sq^1$ from $B_{28}[16]$ to $B_{29}[4]$ and from $B_{29}[4]$
to $B_{30}[256]$. At each of those two target bits the indicated
bottom input is the unique contributing bottom. A top input could
only contribute by a primary scalar, which is zero by minimality.
Thus the remaining bottom test at 28 vanishes. After the lift to
28, the same argument makes the remaining bottom test at 29 vanish.
This proves the required condition at 29 without asserting that
$k$ extends as a Moore map through that layer.

## Checking the two products and the placement

Through 24 there is no later bottom input in the upward closure
of the four bottom cells. The top on $u$ does not reach another
bottom input there. On the cone of $\eta$ for the sphere bottom
through 24 take auxiliary $V_{22}[2]$. The five inputs are
an antichain and the sole reached product test is $U_{24}[2]$,
reading one each from $x$ and this auxiliary. Hence the bottom
product is zero through 24.

The right eta product of $k$ with its Moore parameter retained
starts at 21. Its initial symbol on top at $V_{21}[1]$ vanishes.
Indeed the initial Moore top is zero, and there is no primary
arrow there from $x$, including in degree three. This is the
first-layer test on the smash with the eta cone used in
[the Moore comparison](mo31.md#the-additional-moore-extension).

There is no reached bottom cell at 21 in the new construction.
To compare its readings with $a$ repeat the three primary
[change-of-placement tests](input19.md#agreement-with-the-chosen-a)
in this new diagram. They give zero change on each of bits
$1,2,4$ at 21 from old mask 5, using the same primary identification
through the mixed placement as for $a$. This verifies the required
agreement. Higher signed coordinates of the two representatives
have not been identified.

## Consequences

Return to the original class from the three-sphere.
The [two stable inputs](bcols.md) give $J=A d_\eta$ and
$c=\xi(X_{19}[16])=(1+A)d_\eta$, so $J=c=0$ regardless of this $A$.
The [two eta projections](etaoutput.md) are both zero.
The [whole-row result](xicollapse.md) and
[the joint test](xi.md) now give
$$
 \operatorname{rank}\xi=0,\qquad
 A_{32}=\operatorname{rank}(\xi|_{\ker D})=0.
$$
This is the extra incoming rank at 32. It does not prescribe
$S_{32}$ or the full incoming rank at 32.

In [the 48-row calculation](i18count.py) the compatible planes for
$c=0$ leave exactly the 36 rows with $A_{32}=0$.
There are four choices at 30, three at 32 and three at 34.
For $s=S_{30}$ one obtains precisely
$$
 0\le s\le1,\quad s\le h\le s+2,\quad 0\le b\le3-h,\quad
 29+h\le a+b\le29+h+s
$$
in the integer projection. In particular $h=0$ if and only if
$a+b=29$. There are 21 quadruples, 16 triples $(a,b,h)$ and
**13 distinct pairs**. The three eliminated pairs are
$(26,2),(27,1),(28,0)$.

The [absolute Moore quotient](quotient23.md) is now elementary.
Indeed $r'=2-h+s$ by the two-pinch rank. The
[separate rank test](dr.md) gives $d-r'=m_0$ since $\xi=0$, where
$m_0=31-a-b+h-s$ by [the three rows](nend.md). Adding gives
$d=33-a-b=\log_2|Q|$. Thus $2Q=0$. In particular
$X(31)=L$ in the notation of [the bottom restriction](quotient23.md#the-bottom-restriction),
because the second row on $X(29)$ vanishes.

## Reproduction

Run the [signed check](czero.py) and [enumeration](czerocount.py)
from the repository root with assertions on. The former includes
the [matrix and support tests](czero.hpp). The earlier replays for
the comparison are `etaoutput.py`, `mo31.py`, `input19.py`,
`residual23.py`, `bcols.py` and `xicollapse.py`.

    python3 -B math/75-h/czero.py
    python3 -B math/75-h/czerocount.py

Use stems 166 through 216 and grades 13 through 36, primary width
25, secondary width 23 and retained widths 22 down to 2 in steps of
two for spans two through twelve, with the last matrix scalar only.
Use the [unshifted solver](ninth_symmetry.py) and its original
endpoint margins. The driver limits optional coordinate choices
to degree 19, flattens pivots during elimination and shortens the
threshold for introducing aliases, whose defining equations are
retained for expansion.

The primary input combines `lin38.res` with [the previous 1,476
rows](lin-bcols.json.gz) and [845 additional records](lin-czero.json.gz)
in the same format. The added records fill missing bidegrees
and missing parts of existing columns, without duplicating a term.
The driver checks the primary square after changing basis.
The source is Weinan Lin's [Adams resolution](https://zenodo.org/records/7865526)
under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The [basis table](lin-czero-e2.json.gz) records stem, filtration,
monomial and the filtration indices of the terms of its representative.
This is an extract of `S0_AdamsE2_basis` from the
[Lin, Wang and Xu sphere database](https://zenodo.org/records/14272280).
Match every monomial against the repository's [sphere chart](../32-prime2-dec26-cut37-lemmas/verify_cut37.py).
Use [Notation 3.5](https://arxiv.org/html/2412.10876v2#S3)
for the levels. For each relevant page use a recorded differential
when present, a zero for a lower level, and leave an unidentified
outgoing value free. Third equations are imposed only for inputs
known to be second cycles and when the second image into their
target is known. They allow independent changes by the entire
second image and include the signed carry for the input sum.

The database and the chart have different staircase presentations
and some different information. To avoid depending on this
difference, leave 33 additional second readings free and omit
19 third readings. Omit all further third equations whose source
or boundary space is no longer certified. The [source check](czero_data.py)
tests each retained input-output pair in monomial coordinates
against the span of the database rows, with the full second
boundary space added on the third page. All 4,314 fixed second
and 1,941 third readings pass. The other second outputs are free
before imposing the signed equations.

To check both extracts against the archives, run

    python3 -B math/75-h/czero_data.py S0_Adams_resolution.csv.zip kervaire_database.zip

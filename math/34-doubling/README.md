# Counting doubles and incoming boundaries at six filtrations

> The pair counts here use the superseded split assumption at grade 37. See the [current count without that assumption](../41-incoming37/).

Use the hypotheses of the [filtered comparison](../15-prime2-comparison/)
and the [fifth-page calculation](../27-prime2-fifth/), including their
ordinary chart, signed comparisons and convergence assumptions.
Relative to the [degree-73 result](../31-prime2-degree73/), this gives
$$
                 a+3b\le62,\qquad 3b-a\le42 .
$$
In particular $b\le17$. Six of the 463 pairs are excluded by this step.

Write $X_s=U(200,s)$, $Y_s=U(199,s)$ and $Z_s=U(201,s)$ on page two.
In the [grade model](../../data/baseline_787/transfer/jumps.py), let
$c_t=\sum_s m_{s,t}$ be the dimension of the grade-$t$ part of the subgroup
of doubles. Let $i_t$ denote additional losses other than outgoing ones at
$X_t$, and $z_s$ additional outgoing ranks from $X_s$. All dimensions are
relative to the original allowances in that model. We prove the joint row
$$
 \boxed{\quad
 c_{17}+c_{19}+c_{22}+c_{26}+c_{29}+c_{30}
 +i_{19}+i_{22}+i_{26}+i_{29}+i_{30}
 \ \le\ \sum_{s=12}^{27}z_s-3.\quad}                                  \tag{1}
$$

## Which symbols pass a test

Let $X=\pi_{200}(S^3)_{(2)}$. The James–Hopf composite $R$ kills $2X$.
Take the preimage of $\operatorname{gr}^t(2X)$ in the raw final cycles
of $X_t$. This space contains all incoming boundaries. A raw symbol in
this space may be represented by a relative lift mapping to a double in
the absolute group, since a connecting class on the tail corrects any
boundary change. The primary $R$ image must be a final incoming boundary
at $Y_t$. On a unit with literally zero primary image one can instead test
the [first hidden comparison](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bockstein_20261214/R_secondary.md)
at $Y_{t+1}$ modulo the next primary image and all incoming boundaries.

In each of grades $19,22,26,29,30$ first divide out the specified incoming
subspace in the second column below. These subspaces contain the incoming
directions charged in the original model, plus two more at 19, one at 26
and one at 29. They consist of actual boundaries in the raw coordinates.
Thus the dimension to bound is
$$
 c_t+i_t-e_t,\qquad (e_{19},e_{22},e_{26},e_{29},e_{30})=(2,0,1,1,0).
$$
Indeed $i_t-e_t$ counts exactly the further incoming directions in these
five grades. The separate high endpoint allowance does not enter them.
Final cycles sit inside the indicated third kernels, so no survival
assumption is made for any of the representatives.

| $t$ | Divide out at $X_t$ | Representatives spanning the remaining third cycles | Test in degree 199 | Bound before further boundaries |
|---:|---|---|---|---:|
| 19 | $2,4$ | $1,8,16$ | $Y_{19}$ modulo $8$ | 2 |
| 22 | $4$ | $8$ | $Y_{22}$ as below | 0 |
| 26 | $1,4,8$ | $2$ | Hidden at $Y_{27}$, bit $4$ | 0 |
| 29 | $8,16$ | $4$ | $Y_{29}$ modulo $8$ | 0 |
| 30 | $16,32,64$ | $1+2p_{2282},4$ | $Y_{30}$ modulo $16$ | 1 |

At 19 the [two incoming directions](../31-prime2-degree73/) have
primary images $8,0$. The three other primary images are $8,0,23$.
At 22 the second kernel has basis $1,4,8$. Mask 1 has third differential
$1+2p_{2355}$ and the third differential from $Z_{19}$ takes 1 to 4.
The remaining 8 has $R$ image 16.

At 26 use the [three-dimensional third image](../prime2-dec20/grade26.md).
After subtracting those boundaries the only possible nonzero representative
is 2. Its primary $R$ is zero and the [hidden test](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bockstein_20261214/theory_agent/rank_bound.md)
has value one on bit 4. All next primary changes and the second and third
boundaries at $Y_{27}$ miss this bit. At 29 the [fourth page](../prime2-dec20/transfer29.md)
has only mask 4 left, with $R$ image 12. At 30 use the
[third columns](../22-prime2-filtration30/). The two indicated
representatives have images $1+2p_{2282}$ and zero. The first image is
independent of 16 for either value of the parameter.

At 17 use the [coextension bound](../13-prime2-filtration17.md) and
[its refinement](../15-prime2-comparison/#two-boundaries-that-preserve-the-tests-at-17).
One has $c_{17}\le1$, with zero if the ordinary tests in $Y_{17},Y_{18}$
lose no rank. The incoming lines at $Y_{17}$ are 8 and 6 before further
losses. The extra 6 misses the primary image even after adjoining 8.
At $Y_{18}$ the hidden symbol $h$ on $X_{17}[4]$ satisfies $[32]h=1$
and $[70]h=0$. Both functionals kill 92. The known new boundary $w$
satisfies $[70]w=1$, so $h\notin\langle92,w\rangle$. This preserves
the hidden test.

There is also a useful chart consequence. The incoming image of
$Z_{14}[8]$ at $X_{17}$ is $64+4p_{1251}$ modulo the second line 10.
The [obstruction on 64](../27-prime2-fifth/) implies $p_{1251}=1$.
Otherwise 64 itself would be an incoming boundary and lift through all
later grades. In particular 4 also fails to lift through 22, since
$4+64$ lifts as a boundary. This observation is independent of (1).

## Reserving ten outgoing dimensions

For the tests just listed, an additional incoming boundary in any of
$Y_{17},Y_{18},Y_{19},Y_{22},Y_{27},Y_{29},Y_{30}$ can increase the sum of
the bounds by at most one. Each target occurs in only one test. In the
primary cases this follows by taking the inverse image of an enlarged
subspace under a linear map. In the two other cases the bound before
further boundaries is zero and the entire tested dimension is at most
one. For grade 17 the latter assertion uses $c_{17}\le1$.

The following table lists ten dimensions already known among the $z_s$.

| Source $s$ | Number | Filtration of target in degree 199 | Reason |
|---:|---:|---|---|
| 14, 15 | 2 | 17, 18 | [Preserved tests](../15-prime2-comparison/) |
| 16 | 1 | 19 | [Line 8](../31-prime2-degree73/) |
| 17 | 1 | 20 | [Third differential](../20-prime2-degree177/) |
| 17 | 1 | 21 or 22 | [Failure through 22 on 64](../27-prime2-fifth/) |
| 18 | 1 | 21 | [Third differential](../23-prime2-compression/) |
| 20 | 2 | At least 23 and at most 25 | [Plane failing through 25](../28-prime2-mask9/) |
| 21 | 1 | 24 | [Second third image](../prime2-dec20/twentyone.md) |
| 24 | 1 | 28 | [Fourth differential](../prime2-dec20/transfer29.md) |

The second reserved dimension at 17 is justified even without deciding
the fourth differential. Mask 64 is a third cycle. If it fails at 21,
its fourth image goes to an untested grade. Otherwise choose a lift
through 21. By the three evaluations in the
[fifth-page proof](../27-prime2-fifth/#the-obstruction-tables), the first
two tests force $u_4=u_2=0$, and the obstruction at $Y_{22}$ has bit 8
equal to one. This representative is independent of 16. Consequently,
when no further boundary exists at $Y_{22}$, the test on 16 succeeds.
When a further boundary exists there we allow the whole dimension, even
if the new boundary can change the choice of the fifth image.

All original incoming boundaries at the tested $Y$ grades have been
allowed above. For clarity, the second images at $19,22,27,29,30$ are
respectively $0,0,0,\langle8\rangle,\langle16\rangle$. The third images
there are $\langle8\rangle,0,\langle16\rangle,0,0$ modulo second
boundaries. The original higher outgoing ranks from $X_{27}$ have
targets at 31 or later by the [vanishing third column](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bockstein_20261214/theory_agent/rank_bound.md).
The original earlier ledger has no other higher outgoing charge ending
in these tested grades.

All remaining boundaries under consideration therefore come from
additional outgoing arrows of page at least three and source at most 27.
The second images have already been included. There is no source below
12 for these pages, since the sole direction at 11 fails the second
test. Thus the remaining rank is at most $\sum_{s=12}^{27}z_s-10$.
The six bounds before these changes sum to three. Adding back the four
previously subtracted incoming directions gives (1).

## Integer projection and replay

The [integer certificates](duals.json) give $(a-1)+3b\le61$ and
$3b-(a-1)\le43$. Restoring the high split summand gives the two bounds
at the top. They remove $(4,16),(5,16),(7,17),(8,17),(12,17),(10,18)$,
leaving 457 pairs relative to the 463-pair stage.

Run the [checker](replay.py) in this directory with the extracted
[pre-simplification archive](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify).

    python3 -B replay.py ARCHIVE

It checks the ordinary columns, the signed hidden test and the integer
certificates. It uses the linked obstruction and comparison results as
inputs. Only regenerating the optional integer certificates with
`--generate` requires SciPy.

## Adding the primary test in filtration 21

Let $L$ denote the left side of (1). One can strengthen (1) to
$$
 \boxed{\quad L+c_{21}+i_{21}\ \le\ \sum_{s=12}^{27}z_s-1.\quad}             \tag{2}
$$
This gives $a+3b\le61$ and $3b-a\le41$. Applied directly after (1),
it leaves 453 pairs, removing $(6,16),(14,16),(9,17),(11,17)$.

The new test reads bit 2 of $R:X_{21}\to Y_{21}$. We first show that
the second reserved loss at 17 cannot erase this test. Write $e$ for
right composition with $\eta$ and $U_s=U(198,s)$. We have
$$
 eY_{16}[64]=X_{17}[64],\qquad
 d_2Y_{16}[64]=0,\qquad
 d_3Y_{16}[64]=p_{1123}\,U_{19}[16].
$$
There is no second ambiguity in the last formula. The primary $e$ on
$U_{19}[16]$ vanishes, and its first hidden value is zero modulo
$eU_{20}=\langle16\rangle$ in $Y_{21}$. The latter calculation uses the
$\eta$ cofiber with top degree 200. Its pure bottom 16 at grade 19 has
zero second column.

Indeed, take the partial lift of $Y_{16}[64]$ with obstruction starting
at $U_{19}$. The obstruction of its $\eta$ product is the $\eta$ product
of that obstruction. Applying the
[two-layer rule for a vanishing primary product](../21-prime2-line20.md#the-comparison-spanning-v_19)
places it in grade 21 in $\langle16\rangle$ modulo earlier boundaries.
This also holds when $p_{1123}=0$, since then the obstruction starts at
20. At $Y_{21}$ the second boundaries vanish and the third boundaries
are spanned by $16+4p_{2336}$ from $X_{18}[2]$. Hence every representative
of this fourth image misses bit 2. If the fourth image is zero, the
original test at 22 still holds by the fifth obstruction used in (1).
Thus both reservations hold simultaneously, irrespective of the page
of the loss on $X_{17}[64]$.

There are no second or third incoming boundaries at $X_{21}$.
The second cycles have basis $1,4,8,18,32$. Modulo the second line 4
at $Y_{24}$ the third columns on 1 and 32 are respectively 8 and 16
by the [calculation at 21](../prime2-dec20/twentyone.md). The other
columns belong to their span. Thus the third kernel has dimension three,
and contains a vector $4+\alpha+\beta\cdot32$. Since the primary $R$
columns on the six units are $0,20,26,0,0,16$, this vector reads one on
the new test for either value of both parameters. The preimage of doubles
therefore has dimension $c_{21}+i_{21}\le2$ before any further boundary
at $Y_{21}$. Further boundaries are charged in the same sum as in (1).
The added test uses a distinct target, proving (2).

The same checker verifies the additional chart entries and the
[integer certificates](duals21.json). The function `add21(rows, model)`
adds (2) independently of (1).

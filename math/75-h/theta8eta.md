# Two differentials needed to change the exchange bit

Use the hypotheses and notation of [the two ordinary bits](z19lift.md)
and [the common obstruction](theta19.md). In the stable sphere let
$m$ denote the fifth bit from $S(199,23)[2]$ to $S(198,28)[4]$
in [the eta test](eta25.md), and $\delta$ the ninth bit from
$S(196,25)[2]$ to $S(195,34)[3]$. Then
$$
             \boxed{\theta_8\ne\varepsilon
                         \ \Longrightarrow\ m=\delta=1.}
$$
Thus if either differential vanishes, the relative dependence of
the two pinches on $B[20,35]$ is precisely $\varepsilon=1$.
In applying the eta test the lower endpoint here is 19, so we
retain the alternative $m=1$.

## The shifted product starts one step later

Take a lift $z$ on $B[19,31]$ with symbol $Z_{19}[8]$.
Use an accelerated representative with first cocycle $jv$,
where $v$ is a cocycle for $X_{18}[2]$ and $j$ is left
insertion of $\lambda_1$. We use lower-end connecting changes
over the tail to correct first boundaries, as in
[the specified null calculation](fzcal.md). The initial class
is unchanged. Write $H z$ on $C[19,30]$ using the null of
$HJ$ on the first layer. Let $a$ denote its stabilization on
$L[19,30]$. By [the shifted comparison](shifteta.md) we have
$r$ on $B[20,31]$ with
$$
                      \sigma r=\eta_{(1)}a .
$$
On adjoining 19 and restricting through 27 this equality gives
the ordinary right product $a\eta$. We claim
$$
                     a\eta=0\quad\text{on }L[19,27].             \tag{1}
$$

Indeed $r$ is a representative of $Rz$ up to the indicated
target comparison and endpoint. Its restriction through 21 in
$Q(19;20,21;22)$ is zero. To see this, the map from that
group to $Q(18;19,21;22)$ is injective since in ordinary
coordinates the second and third columns from $Z_{18}$ vanish
and the second columns from $Z_{19}$ vanish. The image there
is zero by [the double test](r19eight.md). Thus on the
accelerated interval with 19 adjoined the restriction of $r$
through 21 vanishes. By exactness we can represent it from 22,
retaining its lift through 31. Now
[the stabilization calculation](sigma27.md) gives zero on
$L[21,27]$ for this representative. Its restriction with 19
adjoined proves (1). This argument uses only the equality
after adjoining 19, so no chosen null of the product is
transported to a higher lower endpoint.

## The null at stable grade 18

Let $q$ be the normalized partial lift in stem 193 of
[the common calculation](nuend.md). Then
$$
                   (a-q\nu)|_{[18,23]}=0.                       \tag{2}
$$
Here and below adjoining 18 means taking the image of the
class from 19. We justify the specific choice of null in this
statement. The marked class over $Z_{19}[8]$ with the null
of $HJ$ just chosen has vanishing $V_{16}$ and vanishing
bits 1 and 2 on $V_{17}$ in the first table of
[the marked calculation](fz21.md#the-first-table). For the
left product these are precisely the two-layer conditions of
[the calibration](c19cal.md#retaining-the-stable-coordinate-at-17).
Changing the higher restriction from the calibrated lift to
$z$ preserves them. In fact the first ordinary symbols agree
with the same null, so the difference on the split interval
through physical 20 starts at 20 with zero stable component.
Its ordinary symbol at 20 is unrestricted. That difference,
being supported on the last layer, transfers by the split
page-two comparison. Equivalently one may use the difference
of the left and right nulls calculated in the calibration,
whose two tested bits are zero, in
[the retained-grade proof](fzcal.md#the-remaining-comparison).
The four other stable inputs on $V_{17}$ are allowed there.
All remaining connecting changes in that proof are from stable
18 or later. This proves (2).

## Using the fifth bit

Take $t$ from 24 through 29 representing $a-q\nu$ after
adjoining 18, by (2). Use the stable image in
$Q_L(18;19,29;30)$ for $a$ and the product through 28 for
$q\nu$. Through 29 one can use the shifted product of the
lift of $q$ through 28, forgetting its shift, as in
[the common calculation](theta19.md). In particular
$(q\nu)\eta=0$ through 27 on the interval from 19, by ordinary
stable composition. On $L[19,27]$ the difference between
$t$ and $a-q\nu$ is a connecting class from the single layer
18, since it vanishes on adjoining that layer. Its ordinary
right product by $\eta$ is zero by naturality of the connecting
map and vanishing of this product on a single stable layer.
Consequently $t\eta=0$ on $L[19,27]$ by (1).

By [the four tests on the cone](eta25.md#the-cone), the bit
$x$ on $S(196,25)[2]$ of this representative satisfies $x=mb$
for a bit $b$ on the auxiliary cell. The proof of
[the ordinary formula](theta19.md#the-obstruction-homomorphism)
applies with this $t$, since it has the prescribed restriction
after adjoining 18, hence also after adjoining 17. It gives
$\theta_8=\varepsilon+x\delta$, proving the result. No
identification of the free entries in separate signed
presentations was used.

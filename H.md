# The high rank $h$ in $\pi_{200}(S^3)_{(2)}$

**13 pairs remain.** The [new stable Moore lift](math/75-h/czero.md)
gives $\xi=0$, hence $A_{32}=0$. The
[new projection](math/75-h/czerocount.py) removes
$(26,2),(27,1),(28,0)$. In particular
$$
 \boxed{a+b=30+h-A_{30},\quad 29+h\le a+b\le29+h+S_{30},\quad b+h\le3.}
$$
We have $h=0$ exactly when $a+b=29$. The four pairs in this case
are disjoint from the nine for $h>0$. **The value of $h$ remains open.**

The [incoming line at 18](math/75-h/i18.md) is hit. The two ordinary
columns from $Z_{14}[2]$ and $Z_{14}[4]$ satisfy $A_2+A_3=1$.
A lift of their sum through 17 has connecting symbol $X_{18}[8]$.
Thus $i_{18}=1$ and $c_{18}=S_{18}=0$. The
[absolute Moore extension](math/75-h/paircut.md#the-shorter-test)
exists through 18. The degree-164 coefficient $d=A_2=1+A_3$ remains
open. The [earlier projection](math/75-h/i18count.py) removed
$(27,3),(28,3),(30,2),(32,1)$, leaving 16 pairs at that checkpoint.

The [certificate](math/75-h/i18.txt) uses secondary equations through
operation degree 34. The [replay](math/75-h/i18.py) sums 5,965 of them
in the Milnor basis. After one known second differential and 7,282
zeros the remaining six entries sum to zero. The ordinary signed
calculation identifies that sum with $1+A_2+A_3$. All six entries
are read in the same placement as the two columns.

The [finite stage at 20](math/74-outgoing/finite20.md) is now determined.
In degree 200 its group is $(\mathbb Z/2)^{32}$ and the image there
from stage 27 is $(\mathbb Z/2)^{27}$. The only remaining possible
births of actual doubles are 30, 32 and 34.

[Proof of $A_{32}=0$](math/75-h/czero.md) · [Proof at 18](math/75-h/i18.md) · [Proof at 30](math/75-h/b30.md) · [Proof at 21](math/75-h/erjoint.md) · [Progress on the three classes](#progress-after-the-exclusion-at-28) · [Proof of $A_{28}=0$](A_28.md) · [Proof of $A_{29}=0$](#h-a29) · [All 13 pairs](#pairs-by-rank) · [Rank replay](#replay-rank) · [Three further tests](#three-tests) · [Open calculations](#open-calculations) · [Proof index](#proof-index)

All results use the [standing comparison and convergence hypotheses](math/74-global/).
Paths are relative to the repository root. Counts in the earlier
proof notes refer to their stated checkpoints. The summary and
current enumeration include the restrictions at 21, 30, 18 and 32. The
[common placement comparison](A_28.md#a28translation) and
[Boolean calculation for the obstruction at 20](A_28.md#a28value13)
are available for further signed tests.

## The extra incoming rank at 32 vanishes

Use the stable representative starting at $T_{20}[1]$ in the
[eta coordinates](math/75-h/etaoutput.md), old mask 5. In a larger
stable diagram add $T_{23}[2],qT_{23}[8],T_{24}[1]$ on the bottom
and $U_{23}[1]$ on top of the Moore source. The last direct test
on $T_{29}[2]$ is $r+1+(1+r)=0$.
Three earlier top corrections miss this test. Two possible bottom
errors vanish by their outgoing $Sq^1$ entries.

The [proof](math/75-h/czero.md) compares the resulting Moore map
with $a$ at 20 and 21. Applying the [top elimination](math/75-h/mo31.md)
on that input forces $d_\eta=0$ in the original diagram.
Hence $J=0$ and $\xi(X_{19}[16])=0$. The [whole-row calculation](math/75-h/xicollapse.md)
then gives $\xi=0$. This proves $A_{32}=0$ without deciding $S_{32}$.
Use the [signed replay](math/75-h/czero.py) and the
[36-row count](math/75-h/czerocount.py).

## Excluding both pairs with $a=25$

A surviving double at 30 requires an incoming image at 18.
In particular doubles cannot start at both layers. The [full proof](math/75-h/b30.md)
uses a [comparison from the cone of $\eta$ to a Moore source](math/75-h/b30cone.md).
When the incoming test at 30 vanishes, its top obstruction kills
involutions whose right product with $\eta$ through 19 is zero or
the absolute image of $Z_{19}[6]$.

With $i_{18}=0$ the [early reduction](math/75-h/erqk.md) leaves
two masks at 13. For [mask 32](math/75-h/x32.md) the already
determined obstruction of the degree-198 lift vanishes. For
mask 38 a [short Moore extension](math/75-h/g38.md) clears the
first reading. A [simultaneous extension](math/75-h/d38.md)
and a [square product](math/75-h/y20sig.md) clear bit 128 at
18. [Two cone comparisons](math/75-h/qd38.md) equate it to
one of the tests at 19. A [coextension of $\nu$](math/75-h/q38.md)
with its lift fixed through 17 clears the other. This leaves precisely
the alternatives above. The new restriction removes 15 of the 120
witnesses after [the marked fibre calculation](math/75-h/erjoint.md).
Both eliminated pairs had $h=0$.

## What decides the question

Let $G=(\mathbb Z/2)^a\oplus(\mathbb Z/4)^b$, $g=a+b$ and $T=F^{35}G$. The exponent here is bounded by four. Thus $b=\dim_{\mathbb F_2} 2G$. The different rank under study is
$$
 h=\dim_{\mathbb F_2}\frac{F^{30}G+2G}{T+2G}=S_{30}+S_{32}+S_{34}.
$$
Here $S_i$ counts an unused surviving direction at $i$. The [finite rank theorem](#h-cuts) tests $h$ through the inclusive cutoff 35. Pull back along the top pinch of the mod-two Moore space. Write $\pi u,\pi v,\pi w$ for the images of the following classes.

| Class | Initial symbol | What it measures |
|---|---|---|
| $u$ | $X_{34}[6]$ | $\dim\langle\pi u\rangle=S_{34}$ |
| $v$ | $X_{35}[21]$ | $\dim\langle\pi u,\pi v\rangle=S_{34}+S_{32}$ |
| $w$ | $X_{30}[3]$ | $\dim\langle\pi u,\pi v,\pi w\rangle=h$ |

Any one nonzero image proves $h>0$. All three have to vanish to prove $h=0$. A nonzero image of $u$ leaves 8 pairs. A nonzero image of either $u$ or $v$ leaves at most 8. The rank of a span can be smaller than the number of nonzero images.

## Two ranks on the same Moore space

The [relative calculation](math/75-h/joint24.md) gives **three
independent pinches on layers 24 through 35**. Adjoining layers
23, 22 and 21 together costs at most one relation. The rank on
each of $[23,35]$, $[22,35]$ and $[21,35]$ is three if $Z_{22}[2]$
lifts through 34, and two otherwise. The
[two tests on that symbol](math/75-h/z22joint.md) remain open.
No absolute nonvanishing follows from these relative ranks.

There is an [absolute formula](math/75-h/quotient23.md#only-three-images-of-a-single-moore-source)
using just three restriction images. With $B_t$ the ordinary stage
through $t$ inclusive, set $P=S^{200}\cup_2e^{201}$ and
$M(t)=\operatorname{im}([P,B_t]\to[P,B_{23}])$. Put
$$
 Q=M(29)/M(35),\qquad d=\dim Q/2Q,\qquad r'=\dim M(31)/M(35).
$$
The latter quotient is elementary. The results are
$$
 \boxed{h=3-\left\lfloor\frac{d+r'}2\right\rfloor,\qquad
 a+b=33-\log_2|Q|,\qquad S_{30}=0\iff d-r'=2.}
$$
In particular $h=0$ if and only if $d=4$. Proving $d\le3$
would leave 9 pairs. Proving $r'\le 1$ would leave 8.

The [vanishing of the second row](math/75-h/czero.md#consequences)
now gives $2Q=0$, so $d=33-a-b=3-h+A_{30}$.
The [joint projection](math/75-h/czerocount.py) has the following
pair counts. A pair can occur in more than one row.

| $r'$ | $d=0$ | $d=1$ | $d=2$ | $d=3$ | $d=4$ |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 2 | 0 | 0 |
| 1 | 0 | 2 | 2 | 3 | 0 |
| 2 | 0 | 0 | 3 | 3 | 4 |

The [separate tests](math/75-h/dr.md) put both ranks into
$A=[P_{199},B_{35}]$. Write $C=[P_{199},B[24,35]]$ and
$z=\widehat Rw$ from a long relative lift. On the flag
$$
 V=\langle\pi u,\pi v\rangle\subset
 W=\langle\pi u,\pi v,\pi w,z\rangle\subset C[2]
$$
of dimensions two and four, $r'$ and $d$ are exactly the
kernel dimensions of $C\to A$ restricted to $V$ and $W$
respectively. Furthermore
$$
 F^{31}C/F^{32}C\xrightarrow[\cong]{2}V,\qquad
 r'=2-\dim 2F^{31}A,\qquad 2F^{32}A=0.
$$
One can compute $d-r'$ directly on $[P_{200},B_{29}]$
as the rank of the two obstruction bits $D i^*,B$ at 30
on $\ker(\xi i^*)$. The [earlier joint table](math/75-h/dr.md#replay)
uses the 105 witnesses before the incoming test at 18. Neither numerical rank has been decided.

The [lift of the coevaluation to Moore inputs](math/75-h/nend.md)
shows that the image of the three rows $(P,B,T)=(D i^*,B,\xi i^*)$
is invariant under $(p,b,t)\mapsto(b,0,0)$. Hence for
$m_0=31-a-b+h-S_{30}$, the rank of these three rows,
$$
 \begin{aligned}
 m_0\ge2&\iff B\ne0\text{ or }\operatorname{rank}(P,T)=2,\\
 S_{30}=1&\iff B=0\text{ or }B=T,\\
 m_0=3&\iff B,T\text{ are independent}.
 \end{aligned}
$$
With $\xi=0$ we have $m_0=1+A_{30}-S_{30}$. Exact ranks
$0,1,2,3$ retain $6,6,9,0$ pairs respectively.
The [sources at 17](math/75-h/rank17cs.md)
and [ordinary normalizations](math/75-h/rank13cs.md) give reduced
generating lists down to the absolute endpoint.

The [calculation on all bottoms](math/75-h/xicollapse.md)
now eliminates the exceptional case $B=T\ne0$. Set
$c=\xi(X_{19}[16])$. Then
$$
 \boxed{S_{30}=1\iff B=0,\qquad
 \operatorname{rank} T=\operatorname{rank}\xi=c,\qquad
 S_{30}=0\implies m_0=2+c.}
$$
The [second-row projection](math/75-h/xicount.py) cut the 105
witnesses before the incoming calculation to 99 without losing a pair.
The [stable Moore lift](math/75-h/czero.md) gives $c=0$, so $T=0$
and $m_0=2$ exactly when $S_{30}=0$. The [updated counts](math/75-h/czerocount.py)
are 9 pairs for each value of $S_{30}$, with five pairs in common.
With no extra ordinary incoming at 30, a
[comparison retaining the null at 29](math/75-h/b30sigma.md)
requires the $R$ image of the sigma lift to equal $w$ through 30
for $S_{30}=0$.

The [obstruction at 27](math/75-h/t27short.md) gives another
sufficient test for $S_{30}=0$. When $j=0$, its bit 8 on **all**
degree-199 lifts from 13 or later through 26 is exactly
$([1]y_{15}+[256]y_{15})B(X_{17}[2])$. The bit $B(X_{17}[2])$
can also be tested without producing any such lift.

The [stable test on the degree-92 factor](math/75-h/nu98.md)
gives $y\eta=0$ on $[8,12]$ and $y\nu^2=0$ on $[9,14]$ for
the input $S(92,10)[1]$ extending through 19. The second result
uses two cone entries forced equal in one signed placement
and a rank-one third differential in stem 77. With full lifts the product $y\nu^2$ equals
$\epsilon M^2$ on $[9,19]$ and is nonzero on $[9,15]$.
This is a relative identity for the degree-195 factorization.

The [stable seventh differential](math/75-h/m4.md) has a
representative on $S(181,17)[1+16k]$ hitting $(M^2)^2$ at
$S(180,24)[2]$ modulo second images. Its product by $\kappa$
starts at $S(195,21)[2]$ and has obstruction $S(194,28)[8]$.
This fixes the leading obstruction only.

The [glued representative](math/75-h/m4p.md) for the second
stable eta column starts at 21 with first bit one, has zero
eta product on $L[18,24]$, and lifts through 28. On adjoining
to 25 its obstruction through 31 is
$\lambda\kappa\ell+\mu o z$, where $z=M^2$ and
$\ell$ lifts the difference of $z^2$ and the connecting
class from the seventh differential to filtration 25.
The [mixed kappa test](math/75-h/ktail.md) computes the first
product on this interval by just bit 2 at 26 of the normalized
$\ell$. These tests do not decide the column or the pair count.

The [lower endpoints](math/75-h/dr17.md) give $r_s,d_s$ by
restricting these two kernels to $B[s,35]$. In particular
$$
  r_{23}=r_{22}=r_{21}=\beta,\qquad
  d_s-r_s=2\alpha\quad(20\le s\le23),\qquad
  r'\ge\max(\beta,\xi(X_{19}[16]))+\max(\theta_8,\theta_{16}),
$$
where $\alpha=z_{23}$ and $\beta$ is taken zero when $\alpha=1$.
For $\alpha=0$ the note gives $d_s-r_s$ down to 18 using the
two bottom units at 19 and the earlier parity $\rho$.
If $\alpha=\rho=0$, the ordinary incoming test at 30 from 17
is exactly $D(X_{19}[1])\kappa$ on the first unit.
The marked comparison computes $\kappa=q+kp$ on just five
physical layers and eliminates the other bottom unit.
The individual entries remain open.

The [rank at 20](math/75-h/dr20.md) has a two-column test when
$k=\max(\beta,\xi(X_{19}[16]))=0$. In particular when $\theta_8=1$,
$$
             r_{20}=1+\max(k,b_0+b_1).
$$
Here $b_0$ is the failure bit at 31 on $W_{18}[32]$, and $b_1$
is the coefficient in the right product calculation at 21.
On adjoining 19 either bit separately suffices to kill the
pinch of $u$. The note handles $\theta_8=0$ too and gives an
extra test on the kernel of $(\theta_8,\theta_{16})$.

The [two-cone calculation](math/75-h/sigcross.md) now gives a
**relative lift of $Z_{18}[12]$ through 34**. The
[correction on the Hopf cones](math/75-h/hopf_pair.md) gives a
five-row cancellation at 32. At 34 the obstruction is pulled back
to a cone of $\nu$. Two tests at 35, one on each cell, agree
there. One reads the remaining bit and the other is zero.

Consequently the [three incoming directions](math/75-h/rankcs.md)
$X_{19}[2,4,8]$ have representatives with zero double through 35.
Let $L$ be the span of $(k,0),(b_0,0),(b_1,0),(t_8,\theta_8)$
and $(t_{16},\theta_{16})$. The exact rank is
$$
    r_{19}=\dim L+\operatorname{rank}(\Phi:E\to V/L).
$$
The remaining domain $E$ is on just $X_{19}[1,16]$, with
$\xi=0$ and also $D=0$ when $\alpha=0$. This is a relative rank
formula. The map $\Phi$ and the effects of lower endpoints
are not evaluated here.

The [comparison from degree 190](math/75-h/n21.md) further gives
a single direct scalar $\omega\leq\alpha$ with
$$
  \omega=0\quad\Longrightarrow\quad
  Z_{19}[30]\text{ lifts through }34,\qquad
  \theta_8=\theta_{16},\qquad D_8+D_{16}=0\text{ on }[20,34].
$$
In particular the last two columns of $L$ agree modulo $(k,0)$
whenever $\alpha=0$. This uses the **same** signed diagram as the
lift on 12. A [separate null](math/75-h/eta-global.md) makes the
eta product of its degree-193 connecting class zero over the
whole tail, without prescribing the initial top of this longer null.

At [lower endpoint 18](math/75-h/rank18cs.md), put
$K_s=\ker(V\to C_s)$. For an ordinary $z$ from 18 through 29
with $A(z)=0$, record the pinch of its connecting image in $C$
as a vector in $V$. Let $P_0$ be the span of these vectors.
Then
$$
 K_{18}=K_{19}+P_0
 \qquad\text{unless }\alpha=0,\quad\rho=\sigma=1.
$$
In that case add $b\in V$ with $z_*+b\in Q_{19}[2]$, where
$z_*=\widehat Rw$ for the factored Moore lift. The proof gives
$\widehat Ru=\widehat Rg=0$ in $C$ and reduces $P_0$ modulo
$K_{19}$ to the masks $2,9,1$ at $Z_{18}$, omitting $1$ if
$\alpha=0$ and $\rho=1$. The three vectors themselves are open.

The [Moore coextension at 15](math/75-h/dr4.md) and the
[comparison from degree 203](math/75-h/rlate.md) prove
$\ell(4)=\ell(2)=0$ on $W_{18}$. Hence
$$
             \ell=b_0[32],\qquad \dim D_{31}=5-b_0.
$$
The product of any Moore map through 29 with the coextension of
$\eta$ lifts through 31 retaining its restriction through 28.
The comparison uses a lift of $V_{18}[1]$ through 27 and a
vanishing of $R$ on lifts from degree 202 starting at 28.

When $\alpha=0$ the [right product from degree 197](math/75-h/drnu.md)
reads $\rho$ on any lift through 29 of $(q\nu)|_{19}$, where $q$
starts at $Q_{17}[1]$ and lifts through 20. The same bit is
a three by three determinant of ordinary scalar and $Sq^4$ entries
with gaps at most ten. Its value is still open. If it is one
then $d_{18}-r_{18}=2$, hence $S_{30}=0$.

Additional tests include the [product from 19](math/75-h/n19-in.md),
[an order test](math/75-h/gamma-in.md), and the [five direct
scalars](math/75-h/rhoscalar.md) and [tenth differential](math/75-h/rhod10.md)
for the comparison at 18.

The [finite comparison of the two Hopf products](math/75-h/jr.md)
gives $JR=eR=2$ on one-step images, with the output shifted up
one layer. In particular each relation $a\pi v+b\pi u=0$
requires $k\in\ker(e:I_{34}(199)\to I_{35}(200))$ with
$Jk=a(v+2a_4)+(a+b)u$ modulo $2a_3$.
For $i_{32}=0$ this excludes the displayed preimage of $v$
itself from the image of $R$. The other representatives of
its coset remain to be tested.

Run the new checks from the root with assertions enabled.

~~~sh
python3 -B math/75-h/joint24.py
python3 -B math/75-h/quotient23.py
python3 -B math/75-h/dr.py
python3 -B math/75-h/dr17.py
python3 -B math/75-h/dr20.py
python3 -B math/75-h/hopf_pair.py
python3 -B math/75-h/sigcross.py
python3 -B math/75-h/rankcs.py
python3 -B math/75-h/rank18cs.py
python3 -B math/75-h/dr4.py
python3 -B math/75-h/rlate.py
python3 -B math/75-h/drnu.py
python3 -B math/75-h/gamma-in.py
python3 -B math/75-h/rhoscalar.py
python3 -B math/75-h/nend.py
python3 -B math/75-h/rank17cs.py
python3 -B math/75-h/rank13cs.py
python3 -B math/75-h/xicollapse.py
python3 -B math/75-h/nu98.py
python3 -B math/75-h/m4.py
python3 -B math/75-h/m4p.py
python3 -B math/75-h/m4k.py
python3 -B math/75-h/ktail.py
python3 -B math/75-h/xicount.py
~~~

## Two finite ways to test for incoming images

The [three-layer order test](math/75-h/line186.md) uses any lift of
$U(186,26)[1]$ through 28. Its order is four after adjoining layers
21 through 25, and $4-2z_{23}$ after adjoining layer 20 as well.
Its double has terminal mask 38. Two independent columns clear 4 and
32. The remaining bit 2 has incoming image precisely $2z_{23}$.
The [degree-193 calculation](math/75-h/interval193.md) gives
$$
 \pi_{193}B[23,29]\cong
 (\mathbb Z/2)^{12+z_{23}}\oplus(\mathbb Z/4)^{4-z_{23}}.
$$
Doubling and the two indicated right products on $\pi_{193}B[27,30]$
have a common kernel after mapping to their respective intervals.
The order drop in either calculation would leave 6 pairs. Both are
tests of the same open coefficient. Run
`python3 -B math/75-h/interval193.py` for the joint signed replay.

There is a [six-layer calculation in degree 194](math/75-h/interval194.md).
Let $e$ be any lift of $U(193,27)[8]$ to the ordinary interval
$B[27,28]$. Let $q$ be the rank of $e\eta$ after adjoining down to 23.
Then
$$
 q=1-z_{23},\qquad
 \pi_{194} B[23,28]\cong(\mathbb Z/2)^{15+q}.
$$
The product is nonzero on the two layers alone. Vanishing on the
larger interval is equivalent to [exclusion of top mask 2](math/75-h/top194.md)
for one Moore extension. The [shortest prescription](math/75-h/interval194.md#a-single-column-without-intermediate-corrections)
is to take $U(196,25)[3]$ with no intermediate corrections through
29 and read bit 4 of its obstruction at 30. The bit is $z_{23}$.
It is one exactly when the product of $U(192,29)[1]$ with $\nu$
vanishes on $B[25,30]$, equivalently $q=0$. This gives $i_{30}=2$
in the vanishing case.

There is a [second product test](math/75-h/w18line.md#testing-all-directions-with-a-single-right-product).
Take any lift $y$ of $U(198,30)[1]$ through 31 starting at 30.
Then $y\nu$ survives on $B[19,31]$. Its vanishing on $B[18,31]$
would imply $i_{34}=1$ before the quotient by doubles. The product
vanishes exactly when the dimension of the initial symbols in $W_{18}$
lifting through 31 is four. The
[Moore product](math/75-h/dr4.md) and the
[degree-203 lift](math/75-h/rlate.md) show that four of the
five units through 30 always lift through 32. Thus the product
vanishes exactly when $W_{18}[32]$ fails at 31. The
[determinant for unit 2](math/75-h/w18line.md#finite-formula)
is zero.

| Extra hypothesis | Current rows retained | Distinct pairs |
|---|---:|---:|
| None | 36 | 13 |
| $e\eta$ vanishes after adjoining 23 | 9 | 6 |
| $y\nu$ vanishes after adjoining 18 | 12 | 8 |
| Both | 3 | 3 |

These are [conditional upper bounds](math/75-h/top194.md#combining-with-the-degree-202-test).
Neither numerical test is settled. Run
`python3 -B math/75-h/czerocount.py` for the joint table.
The full signed replays are `python3 -B math/75-h/interval194.py`
and `python3 -B math/75-h/w18line.py`.

## Testing parity using three higher spheres

The [squaring-map calculation](math/75-h/squaring.md) computes the
order and the number of order-four factors without a filtration
on the three-sphere. Let $K_i(d)=\pi_i S^d[2]$,
$Q_i(d)=\pi_i S^d/2$ and write $k_i(d),q_i(d)$ for their dimensions.
All groups are at two. Put
$$
 t=\dim\ker(E^2:K_{199}(7)\to K_{201}(9)),\qquad
 v=\operatorname{rank}(E^2:Q_{200}(7)\to Q_{202}(9)).
$$
Then
$$
 a+2b=k_{200}(5)+q_{201}(5)-k_{201}(9)+t-v .
$$
Even length retains **6 pairs** and odd length **7 pairs**.
The note gives a second version using a single suspension calculation
with mod-four coefficients. The [checker](math/75-h/squaring.py) compares
the cancellation identity with 32 small degrees. The five inputs
above have not been evaluated in the target degrees.

The [unitary bundle argument](math/75-h/unitary.md) gives an independent
test for $b>0$. Let $P^{201}(2)$ have top pinch $q$, and let $\iota$ include
$S^5$ into $\Sigma\mathbb HP^2$. Finding a single $y\in K_{200}(5)$ with
$\iota y\eta_{200}q\ne0$ would retain **10 pairs**. A zero composite
does not decide the question. The [three-term parity test](math/75-h/unitary.md#the-order-from-a-map-of-moore-sources)
and [periodic summands](math/75-h/moore_j.md) isolate an odd contribution
and three cancelling pairs of directions. The residual parity remains open.

## A sharper rank bound

Put $s=S_{30}$. The first two letters of the state are IS by
[the exclusion at 21](math/75-h/erjoint.md) and
[the incoming line at 18](math/75-h/i18.md). We have $u=v=w=0$
in [the integer calculation](math/74-rank/joint.md#integer-projection).
With $A_{28}=A_{29}=A_{32}=0$ the simultaneous pinch ranks satisfy
$$
 t_{27}=1,\qquad t_{31}=1+s,\qquad t_{35}=h-s,\qquad \tau=2+h.
$$
The [count at 28](A_28.md#six-exclusions) now gives $g=a+b=30+h-A_{30}$.
By the [involutive source](#h-w) $g\le27+\tau+s$.
The [36-row projection](math/75-h/czerocount.py) onto $(a,b,h,s)$
consists exactly of the integers satisfying
$$
 0\le s\le1,\qquad s\le h\le s+2,\qquad 0\le b\le3-h,\qquad
 \boxed{29+h\le a+b\le29+h+s}.
$$
Thus $a\ge26+2h$. There are 21 quadruples, 16 triples $(a,b,h)$
and 13 pairs. Fixing $h$ to $0,1,2,3$ gives $4,6,4,2$ pairs.
For $b,h\ge0$ with $b+h\le3$ the exact interval in this projection is
$$
 29+h\le a+b\le29+h+\mathbf{1}_{h>0}.
$$
These are necessary conditions. Realization requires additional
homotopy information.

<a id="pairs-by-rank"></a>

### All remaining pairs

A cell lists every $h$ with a witness at the displayed $a,b$.
A dash means the pair is excluded.

| $a$ | $b=0$ | $b=1$ | $b=2$ | $b=3$ |
|---:|:---:|:---:|:---:|:---:|
| 26 | — | — | — | 0 |
| 27 | — | — | 0 | — |
| 28 | — | 0 | 1 | — |
| 29 | 0 | 1 | 1 | — |
| 30 | 1 | 1, 2 | — | — |
| 31 | 1, 2 | 2 | — | — |
| 32 | 2, 3 | — | — | — |
| 33 | 3 | — | — | — |

### The remaining extra rank

The [joint test](math/75-h/xi.md) has rank $A_{30}+A_{32}=A_{30}$.
The two sets of pairs overlap.

| $A_{30}$ | $A_{32}$ | Witnesses | Pairs | Pairs unique to this case |
|---:|---:|---:|---:|---|
| 0 | 0 | 9 | 6 | $(29,2),(31,1),(33,0)$ |
| 1 | 0 | 27 | 10 | $(26,3),(27,2),(28,1),(28,2),(29,0),(29,1),(30,0)$ |

<a id="replay-rank"></a>

### Exact replay of the sharper count

Run from the repository root with assertions enabled.

~~~sh
python3 -B math/75-h/primary21.py
python3 -B math/75-h/c21test.py
python3 -B math/75-h/erjoint.py
python3 -B math/75-h/c21count.py
python3 -B math/75-h/b30cone.py
python3 -B math/75-h/rank38.py
python3 -B math/75-h/y20sig.py
python3 -B math/75-h/w.py
python3 -B math/75-h/count.py
python3 -B math/75-h/i18.py
python3 -B math/75-h/i18count.py
python3 -B math/75-h/czero.py
python3 -B math/75-h/czerocount.py
~~~

The [first normalization](math/75-h/early21.md) compares the two
formulas for a degree-198 obstruction. The [second](math/75-h/x38.md)
uses the extension of a Moore coextension and the primary comparison.
The counts also verify the new inequalities by equality of sets.

## No incoming image at 21

The [incoming calculation](math/75-h/in21.md) proves $i_{21}=0$.
After the earlier obstructions are imposed, only $Z_{12}[2]$
could contribute to the test detecting $X_{21}[18]$. Its residual
test agrees with its $X_{19}[1]$ entry by a signed polynomial
identity. That row vanishes on every lift through 20. This removes
$(27,0)$ even without knowing whether $Z_{12}[2]$ reaches page nine.

## One coefficient for the finite rank at 21

In the [signed calculation](math/75-h/c21test.md) put
$\theta=D(Z_{13}[2],X_{19}[4])$ before changes of lift. It equals
the sum of two fourth-gap entries. For the inclusive degree-200
stages $A_j$ the result is
$$
 c_{21}\le\theta\le i_{18},\qquad
 \dim\operatorname{im}(2A_{27}\to A_{23})=1-i_{18}+\theta.
$$
The [new comparison](math/75-h/erjoint.md) settles $\theta=0$.
For a contradiction suppose $\theta=1$. The
[calibration in degree 186](math/75-h/thetab.md) forces $\beta=1$.
Then the [pure connecting calculation](math/75-h/pureconnect.md)
makes the three readings at $X_{19}[8],X_{20}[4],X_{21}[48]$
equal whenever the tests at $X_{16}[4],X_{17}[2,4]$ vanish.

For a lift of $X_{13}[38]$ through 27, the
[right product](math/75-h/erinput.md) starts at 17.
The [marked fibre](math/75-h/erbridge.md) reads its $R$ image
as the original double, retaining all corrections starting at 12.
The [nine tests](math/75-h/erjoint.hpp) force $X_{21}[48]$ to agree
with the vanishing test at $X_{20}[4]$, a contradiction. This
proves $c_{21}=0$ independently of the later calculation at 18.

### A simultaneous Moore correction

The [joint correction](math/75-h/compat.md) clears the first
obstruction at $L_{16}[2]$ by a pure pinch on
$C_{12}[8]+C_{13}[4]+C_{13}[1]$, where $C,L$ have degrees 186 and
185. The remaining test at $L_{18}[1]$ agrees with $L_{16}[8]$.
After the corrections the only remaining test of this construction
is the bit at $L_{17}[1]$. A nonzero $\theta$ requires its value
to be one on the input $L_{12}[2]$ and zero on all eight auxiliary
inputs in the table there. This condition does not by itself
exclude either value of $\theta$. Run the [checker](math/75-h/compat.py)
from the root with assertions enabled.

The [degree-185 eta comparison](math/75-h/gamma185.md) determines
a first Moore test in the same placement. Its $Sq^1$ coefficient
$D(L_{12}[2],L_{16}[2])$ is $\beta=1+A_2+A_3$. The [incoming calculation](math/75-h/i18.md) gives
$\beta=0$ in this placement. The [degree-194 comparison](math/75-h/d6_194.md)
records further product constraints on the now excluded zero branch.

### The fourth differential in degree 164

The [degree-192 Moore comparison](math/75-h/m38.md) gives
$t_2=1+A_3=d_4^*$, where $d_4^*$ is bit 2 of the fourth differential
from $U(164,11)[4]$ to $U(163,15)$. The comparison uses the separate
symbol $U(192,15)[38]$ on a Moore source. Consequently
$$
                   c_{21}\le\theta\le A_3\le i_{18}.
$$
The equality $A_2+A_3=1$ gives $A_2=d_4^*$.
Exactly one of these two units gives the required entry. The
individual differential remains open.
Run the
[comparison](math/75-h/m38.py) from the root with assertions enabled.

The [primary product check](math/75-h/d164products.py) tests right
multiplication by every stable second-page class of positive filtration
at most 16 with output degree at most 201. All these products on
$U(163,15)[2]$ vanish. The only nonzero product on $U(164,11)[4]$
in this range is the $\sigma$ column $U(171,12)[4]$. This rules out
detecting the target by these primary products. It gives no value
for $d_4^*$. The [six-sphere comparison](math/76-grade18/six.md)
leaves the second obstructions on the two candidate lifts open.

There is also a [test by two short right products](math/75-h/d164nu.md).
For either initial symbol $X_{15}[8]$ or $X_{15}[40]$ take any lift
$x$ on the ordinary relative interval $[15,19]$. Such lifts exist.
On restricting to $[15,17]$, $x\eta$ and $x\nu$ start at 17 with
symbols $d_4^* Z_{17}[4]$ and $(1+d_4^*)U(203,17)[4]$ respectively.
For a lift $z$ of $Z_{15}[2]$ on the same interval, the restriction
to $[15,17]$ has order two for $d_4^*=0$ and four for $d_4^*=1$.
These are relative tests. The value of $d_4^*$ is still open.

A [filtered action by the class $g_2$ in stem 44](math/75-h/d164g2.md)
gives two smaller tests for the same coefficient. On the ordinary
interval $[11,14]$, lift $U(157,11)[4]$ and $U(156,11)[2]$.
For all such lifts, the first obstruction at 15 has bit 4 in degree
156 equal to $d_4^*$, and the second has bit 16 in degree 155 equal
to $d_4^*$. Each symbol lifts through 15 exactly when $d_4^*=0$.
The comparison keeps both endpoints of the relative intervals.

A [comparison on a three-cell source](math/75-h/d138.md)
gives a further test in degree 138. The symbol $U(138,10)[1]$
lifts through 13. Every lift has obstruction
$d_4^*\,U(137,14)[1]$ at 14. The proof keeps the top contribution
of the Cartan formula on the cone of $\eta$.

A [marked comparison on the cone of $(2,\eta)$](math/75-h/thetak.md)
forces both $p=1$ in the common Moore test and the $Sq^2$ entry
$J_{12}[1]\to L_{16}[2]$ to be one if $\theta=1$. In particular
the fourth obstruction from $U(193,14)[3]$ on bit 1 at $U(192,18)$
must vanish in that case. The check uses the same translated
diagram for both copies of the ordinary calculation.

A [joint test on the symbol at 22](math/75-h/z22joint.md)
gives an explicit formula for the obstruction at $X_{34}[2]$
when $z_{23}=0$. It uses three carries and 17 successive unit
entries. Failure of $Z_{22}[2]$ to lift through 34 would leave
8 pairs. The value of this test remains open.

The [degree-137 calculation](math/75-h/d137.md) forces three
third-gap entries to vanish. Every lift of $U(137,10)[8]$ through
13 has obstruction bit 1 at $U(136,14)$ equal to $d_4^*$.
The symbol $U(137,10)[2]$ always lifts through 14 and admits a
Moore extension there. Requiring zero initial top on this Moore
extension is equivalent to $d_4^*=0$.

A [secondary calculation through operation degree 29](math/75-h/v137.md)
shows that $U(137,10)[12]$ always lifts through 14 on the relative
interval starting at 10, with a Moore extension having zero initial
top. The individual units 4 and 8 have the same fourth obstruction
bit $d_4^*$ on $U(136,14)[1]$. Either both lift or neither does.
The [certificate](math/75-h/v137.txt) sums 801 secondary equations.
It fixes the normalized degree-14 entry from $U(123,8)[1]$ to
$U(136,10)[1]$ at one. The [replay](math/75-h/v137.py) combines
that value with six primary equations and the signed projection.

### A test on involutions through 32

In the [filtration-33 calculation](math/75-h/t33.md) write $V$
for the degree-199 image through 21 under $R$ of classes through
31 in degree 200. Every member of $V$ is represented by an
involution through 32. Bit 4 of its obstruction at $T_{33}$ defines
a linear functional $f$ on $V$ whose kernel is precisely the image
from actual classes. Its rank is $A_{32}$. On the subspace with
right $\eta$ product zero through 22 the rank is
$$
              \epsilon=A_{32}-w=1+S_{30}-t_{31},
$$
where $w$ is the last excess in the integer calculation.
Since $w=0$ and $A_{32}=0$, we have $\epsilon=0$ and $f=0$.
Consequently every member of $V$ lies in the image from actual
classes. The branch requiring the [five-sphere source](math/75-h/eh31.md)
for $S_{30}=0$ and $\epsilon=1$ is excluded. The earlier
[obstruction in degree 198](math/78-degree198/) gives
$\tau_6=\tau_{30}=0$ independently.

The [comparison at 33](math/75-h/q33.md) and
[the two Moore parameters](math/75-h/p31.md) give
$R T_{33}[4]=0$, $R X_{31}[5]=0$ and $R X_{34}[6]=Y_{34}[40]$.
For a pure top obstruction 5 the [uncorrected Moore image](math/75-h/nr31.md)
has $f(NRm)=1$. The hypotheses of that test are now impossible.

## Progress after the exclusion at 28

The following earlier calculations restrict the actual
sources of the three missing directions. All intervals in these
statements have inclusive upper endpoints. The bits $i_t$ and $S_t$
refer to the degree-200 slots, and $A_{30},A_{32}$ to the extra
incoming ranks in degree 199.

* **At 34**, [the eleventh differential vanishes](math/75-h/chi_zero.md).
  Thus $\chi=\delta=0$ and $D=1$ in [the factorization](#h-factor).
  Any extra incoming symbol in $X_{34}$ needs a source at or before 22.
  In addition, [every actual class starting at 23 or later is killed
  by two](math/75-h/r23half.md). This last statement uses the
  [five-sphere calculation on the class at 34](math/75-h/hu27.md).
  It removes the entire grade 23 from the list of possible halves
  at 32 and 34.
* **At 32**, [the marked comparison](math/75-h/hbeta.md) excludes
  a degree-201 five-sphere class on $C[21,33]$ with obstruction $Hv$
  at 34, for either value of the stable ninth differential. In
  particular $\pi^*v\ne0$ on $P[21,35]$. This is a relative result.
  An [ordinary source for $i_{32}$](math/75-h/from20.md) must
  start at or before 19.
* **At 30**, use the joint test below. It restricts the location of
  a half even when an involutive source for $A_{30}$ exists.


### Two coordinates on one class

Use the [joint obstruction formula](math/75-h/xi.md).
For a degree-200 class $x$ through 29 let $l$ be bit 1 of
its obstruction at $Y_{30}$ and let $\xi$ be the bit 2 at $Y_{32}$
of its connecting class. The latter is defined even if $l=1$.
The first coordinate is called $D$ in the notes on coevaluation.
It is distinct from the coefficient $D$ in the factorization at 34.
Then
$$
 \operatorname{rank}(l,\xi)=A_{30}+A_{32},\qquad
 \xi|_{F^{20}}=0,\qquad
 A_{32}\le\operatorname{rank}\xi\le i_{34}.
$$
[Through 29](math/75-h/h30invol.md) an involution is detected
by restriction through 23. If $S_{30}=0$,
[one such involution](math/75-h/h30xi.md) has $(l,\xi)=(1,0)$.
Thus $\operatorname{rank}\xi=A_{32}$ in this case.
When there is no extra incoming line at 30, the
[top test](math/75-h/h30B.md) rules out a half starting at 18
or later there. If a half starts at 16 or later,
[the normalized coevaluation](math/75-h/h30N.md) requires $(1,0)$
from a start at 19, where the only candidate symbols modulo known
incoming images are $X_{19}[1]$ and $X_{19}[16]$. The first has
$\xi=0$. In fact [every Moore extension](math/75-h/h30comm.md)
satisfies $\xi(Nm)=0$, even if $\xi(i^*m)=1$. The proof uses the
same factor in two successive symbols of the marked comparison.

### Tracking the second coordinate

In the [same calculation](math/75-h/xi.md#stable-detection-of-the-second-test),
$\xi(x)$ is the obstruction to extending the right $\eta$ product
of the normalized stable Hopf image from filtration 28 through 33.
It is tested on the interval starting at 29. Admitting layer 28
would lose the test. One can equivalently use stabilization of
$Rx$ at the same cutoff. For the five-sphere operation there is
a [comparison retaining both shifts](math/75-h/shifteta.md).

For a stable image starting at 17 or later, the
[reduction from 20](math/75-h/a32nu.md) and the
[product test from 24](math/75-h/a32early.md) leave only
successive tests at 20, 21 and 23. The last two are tests after
the earlier ones have been removed. A partial class starting at
$X_{19}[16]$ has a [relative Moore representative](math/75-h/hmoore19.md)
from grade 19 for its stable image. The stronger Moore condition
starting at 21 in the stable test from 24 does not follow.
The [direct equation on that input](math/75-h/xi27.md)
determines the $Sq^1$ entry on $X_{27}[64]$ using the vanishing
of a double. The resulting obstruction formula still involves
undetermined entries.

The [wider comparison through stem 214](math/75-h/jx19.md)
gives $J X_{19}=0$, $R X_{19}[16]=Y_{19}[23]$ and
$R W_{20}[1]=Z_{20}[40]$ on the primary page.
Thus the Hopf image of $eX_{19}[16]$ is nonzero there even
though its stabilization vanishes.

There is also a [test using a stable half](math/75-h/pdouble.md).
For every involution through 29, apply the Hopf lift to a Moore
extension and evaluate on the two middle cells. After at most
one correction from $Z_{27}[8]$, its stabilization in stem 196
through 27 admits a lift through 29. Every such lift has
obstruction at $S(195,30)[8]$ equal to $\xi$.
For the last input at 19 one may start this half at 19 as well.

For $x$ starting at $X_{19}[16]$, choose the
[stable half with prescribed initial null](math/75-h/pm21.md).
This forces the [remaining contribution from 23](math/75-h/residual23.md)
to vanish. In particular write $T_s=S(195,s)$ and use the
[two stable representatives](math/75-h/a32eta20.md)
$a,b$ with leading symbols $T_{20}[5],T_{21}[3]$ in the original
basis. On subtracting them in order with coefficients $A,B$,
the residual product with $\eta$ through 28 is zero. Hence
$$
          \xi(x)=A e_a+B e_b .
$$
The two coefficients on the right are the respective products
tested at $S(196,28)[16]$. One must use the same choice of $a$
in computing $B$ and $e_a$. The [ν coextension](math/75-h/nuarrival.md)
expresses the two product tests using incoming symbols in
stable stem 199 at 31 and a scalar in stem 194 at 30.
The [signed identities](math/75-h/etaoutput.md) give
$$
      e_a=\beta d,\qquad e_b=d+J.
$$
Here $\beta$ is bit 2 on the chosen $a$ at 21, $d$ is the
correction at $S(193,24)[4]$ of the partial $\nu$ product and
$J$ is a specified Moore row on $b$, all in one placement.
These are local labels. In particular $J$ here is distinct
from left multiplication. The second representative $b$ lifts
through 30, with $e_b$ its test on $S(194,31)[4]$.

The [three simultaneous readings](math/75-h/input19.md)
compute $A,B,A\beta+B$ in a mixed diagram, with an explicit
comparison of the signs and basis choices at 20 and 21.
In particular $B$ is a single scalar from $X_{19}[16]$ to
$S(195,21)[1]$. It is also a $Sq^4$ entry on the ordinary
unit $191[1]$ at 18.

The [Moore extension of the same input](math/75-h/mo31.md)
gives a second simultaneous equation
$$
                  Ad+BJ=0,\qquad
                  \xi(X_{19}[16])=(A(\beta+1)+B)d .
$$
The [stable Moore lift](math/75-h/czero.md) now gives $d=0$ in
this equation, and the [whole-row result](math/75-h/xicollapse.md)
handles all earlier starts.

The [comparison on the input](math/75-h/gauge19.md) identifies
$$
            B=D(S(201,18)[1], S(200,22)[2])
$$
in the stable diagram of the eta projections. This is a scalar
of span four. The [larger stable window](math/75-h/bcols.md)
gives a nonzero third obstruction and fourth entry one,
and constructs the old mask 5 through 28 with no correction
at 21 and zero eta product through 24. In the fixed coordinates
this gives
$$
        B=1,\qquad \beta=0,\qquad J=Ad,\qquad c=(1+A)d.
$$
Thus $d_6(13301)=0$ in the sense of the
[sixth obstruction](math/75-h/beta6.md).
Here $A$ is the first ordinary coefficient of this reduction,
distinct from the extra ranks at 30 and 32.
The [span-three test](math/75-h/bthird.md) now gives
$C(S(188,16)[1],S(192,19)[4])=(1+B)Sq^5$ in a specified stable
window. Hence a nonzero contribution to $\xi$ from $X_{19}[16]$
requires this entire operation to vanish.

The [partial product in degree 194](math/75-h/h30sigma.md) supplies
a lift on $X_{18}[8]$ with both tests zero. A second construction
by [two Moore products](math/75-h/h30alpha.md) gives lifts with
both tests zero for $X_{18}[1]$ and $X_{18}[8]$.

The [projective construction](math/75-h/cp1916.md) isolates
$X_{19}[16]$. After [shifting the projective space](math/75-h/rp22.md)
**every** lift of this symbol through 25 agrees through 22 with
a product by the attaching map of the next cell. The map on the
projective space has prescribed components at 18 and can be
chosen through 22. The assertion gives no lift of the projective
map through 29.

### Earlier sources for the five-sphere test

For the ordinary incoming test at 32 the
[mask 6 at 19](math/75-h/z19six.md) can be removed before
testing the stable prefix. The initial possibilities left at 19
lie in the span of 8 and 16. With $x_8,x_{16}$ the bits on
those two units of $Z_{19}$, the stabilized Hopf image on
$L[17,23]$ equals $(x_8+x_{16})q\nu$, where $q$ is the
specified partial lift of $S(193,19)[1]$. See the
[initial reduction](math/75-h/fz19.md), the
[comparison through 23](math/75-h/fz21.md), and the
[specified null retaining grade 18](math/75-h/fzcal.md).
This does not decide the symbol on grade 25.

For a five-sphere source at 20, the
[comparison on the first stable layers](math/75-h/c20tri.md)
reduces its stable prefix to zero or a specified multiple of $\nu$.
The [compatibility of the initial nulls](math/75-h/c20shift.md),
[calibration at 19](math/75-h/c19cal.md) and
[stabilized comparison](math/75-h/c19sigma.md) track choices
on the first layers. Relevant stable computations include the
[reduction from 18](math/75-h/start18.md), the
[partial $\nu$ product](math/75-h/hnu21.md), and the
[lift from 23 through 33](math/75-h/through23.md).

A [symmetry of the retained equations](math/75-h/ninth_symmetry.md)
changes the proposed stable ninth coefficient. This explains a
limitation of that particular calculation. It does not assign either
value to the differential. The new relative result on $v$ bypasses
this ambiguity.


The [two eta tests](math/75-h/eta25.md) detect the remaining
stable symbol. Every lift of $S(196,25)[2]$ through 27 has
nonzero right $\eta$ product on $L[21,27]$. Through 28 the
second right product gives the nonzero class $S(198,28)[4]$
on $L[24,28]$. A common signed entry controls both an ambiguity
in extending the first test down to 19 and the differential
$d_5$ from $S(199,23)[2]$ to $S(198,28)[4]$. Its value is open.
In particular the chart's permanent cycle at $(198,20)$ lies
in the second images and cannot settle it.


In the opposite direction, [stabilization through 27](math/75-h/sigma27.md)
vanishes on $L[21,27]$ for **every** degree-200 ordinary class
on $B[22,31]$. The proof first accounts for the connecting changes
from 19 and 20 and uses $R$ on the source at 22 to remove the
remaining direction at 23.

Combining these results gives [the joint eta constraint at 20](math/75-h/c20eta.md).
A five-sphere source at 20 hitting $Hv$ at 34 cannot have
boundary zero. In the notation $(\phi c)_{21}=6a+24b$, subtract the
partial $\nu$ product with coefficient $b$. The remaining bits
$d$ on $S(196,23)[4]$ and $x$ on $S(196,25)[2]$ satisfy
$x=(m+j)d+mb(1+\theta)$ in one signed diagram, with coefficients
defined in the note. In particular boundary 6 forces $d=1$.


The [longer comparison](math/75-h/c20term.md) removes the
entire term at 23. For $z$ the specified partial lift from
$S(193,19)[1]$, one has $\sigma c=b\nu z$ on $L[18,23]$.
Consequently for a source hitting $Hv$ the only boundaries
remaining at 21 are **24 and 30**. Both require the same prefix
through 23 and the same correction $x=m(1+\theta)$ at 25.


### A common test at 27 for both products

Take any degree-199 class $y$ through 26. Let $a$ be bit 8 of
its connecting class on layer 27 in degree 198. Here $a$ is a
local test bit. The [right product](math/75-h/eta27.md) and
[left product](math/75-h/j27.md) both admit lifts $x_e,x_J$
through 29, with
$$
\begin{array}{c|ccc}
 &D&\xi&B\\ \hline
 x_e & a&\xi(x_e)&a\\
 x_J & a&0&0
\end{array}
$$
The column $B$ presupposes no extra ordinary incoming direction
at $X_{30}$. It uses the [Moore comparison through the Hopf map](math/75-h/q27.md).
The difference of these products supplies a half at 30 when
$a=1$ and $\xi(x_e)=0$, under the same assumption.

A nonzero $a$ forces $h\le2$. If $2y$ is zero through 21, a
nonzero $a$ even forces the extra ordinary incoming direction
at $X_{30}$. The respective [conditional counts](math/75-h/j27.md#conditional-projection)
at that checkpoint were 23 and 18 pairs. After the marked calculation at 21 they were 16 and 12 pairs. After the comparison at 30 both gave 12 pairs. With $i_{18}=1$ they leave 12 and 8 pairs respectively. Both are conditional.
For $y$ starting at 16 or later, $a=1$ would force $z_{23}=1$.
The [shorter tests](math/75-h/z23short.md) express $z_{23}$ using
fifth, sixth and seventh obstructions in lower degrees.


The [upper ν comparison](math/75-h/nuend.md) gives a necessary
equation for a source from 20 hitting $Hv$. Let $\delta$ be
the stable ninth bit. Normalize the lift from stable stem 193 at
19 through 28 as in that note. Its boundary has symbol
$pS(192,29)[4]$, and the terminal test for its $\nu$ product gives
$$
                  1=G+p\lambda+m(1+\theta)\delta .
$$
Here $G$ is the coordinate at $S(192,32)[8]$ of the specified
boundary in that calculation, and $\lambda$ is a local comparison
coefficient. The equation applies to both remaining boundary masks.
The separate values of these new bits remain open.


For $p=1$ the [bar-kappa product in stem 212](math/75-h/g212.md)
forces an incoming image at $S(212,33)[32]$ from grades 23 through
26. The sum of the tests on bits 1 and 32 vanishes on all
obstructions from grades 27 and above, including the sixth
differential. This conclusion uses a four-row identity with
matching carries.


At grade 26 itself the [double calculation](math/75-h/g212double.md)
shows that any such source must contain bit 1 if it starts there.
In particular bit 64 admits a representative with zero terminal
test. This uses the next two obstructions of its half and their
joint effect on the Moore extension.


### Moving the actual product in the ninth test

Let $\delta$ be the stable ninth coefficient. Multiply the
chosen source through 33 by $\bar\kappa$. The
[two coordinates of its double](math/75-h/g216.md) are now
available on an interval starting at **32**. After the indicated
connecting changes the product is represented by
$y\in\pi_{216}L[32,37]$ with initial mask 0 or 4 and obstruction
$\delta S(215,38)[5]$. Its double is zero through 35 there.
For any representative $b$ of that double on layer 36 one has
$$
 [4]y_{32}=[10]b,\qquad
 [4]y_{32}=0\ \Longrightarrow\ \delta=[72]b.
$$
Thus a nonzero differential requires order four through 36
on this interval. This is a restriction on the product before
adding a correction for its terminal obstruction. It does not
determine the two coordinates of the double.


### The double of the ninth source at 32

There is now a [shorter doubling criterion](math/75-h/double32.md)
on the source itself. For $x$ leading on $S(196,25)[2]$ and
lifting through 33, suppose $2x=0$ on $L[25,31]$.
Every terminal mask $b$ for $2x$ at 32 satisfies
$$
                     \delta=[5]b .
$$
One can choose such a lift with $2x=\delta S(196,32)[4]$
on $L[25,32]$. Thus the stable ninth differential vanishes
exactly when some lift through 33 doubles to zero through 32.
The proof also gives five nonzero fifth differentials, including
$d_5 S(197,27)[2]=S(196,32)[2]$. The two tests at 32 and
the [test on the product](math/75-h/g216.md) at 36 use different
relative groups. In particular vanishing after adjoining earlier
layers cannot be substituted into an arbitrary shorter interval.


The [doubling test for the five-sphere from 19](math/75-h/c20double.md)
works for either value of the stable ninth differential. If a
degree-201 class $c$ on $C[19,33]$ hits $Hv$ at 34, then $\sigma c$
doubles to zero through 31 after adjoining down to grade 16.
Its double through 32 is represented by unit 1 or 4 on $S(196,32)$
with nonzero test $[5]$, even after adjoining **all** earlier layers.
Thus $\sigma c$ must have order four through 32.


### A relative isomorphism on the last two directions

In ordinary stems $200,201,202$ write the units as $X,Z,W$.
The [seventh differential](math/75-h/w23edge.md) is
$$
                    d_7 W_{23}[2]=Z_{30}[4]\ne0 .
$$
As a result, a degree-201 class from 26 lifting through 37 can
be represented from 31 after adjoining down to 23. For such a
representative normalized to $bZ_{31}[2]$ at 31, the
[filtration-37 test](math/75-h/edge37.md) gives
$$
 [256](ez)_{34}=[5](Rz)_{32}.
$$
For a lift through 36 only, the difference is precisely the bit 32
of its obstruction at 37. In particular there is an isomorphism
of two-dimensional relative images
$$
 R:\operatorname{im}\big(\pi_{201}P[31,37]\to\pi_{201}P[23,32]\big)
 \xrightarrow{\ \cong\ }
 \operatorname{im}\big(\pi_{200}P[32,36]\to\pi_{200}P[23,34]\big).
$$
It uses the long lifts. A normalized class with $b=1$ and
$[256](ez)_{34}=0$ maps to $u$. The other generator can be
taken to start at $Z_{32}[4]$. The rank after passing to the
absolute quotient by actual doubles is $S_{32}+S_{34}$. The
relative calculation alone does not determine that rank.


The [six joint projections](math/75-h/l20.md) prove that the
degree-201 source of this isomorphism still has rank two on
adjoining down to 20. Its two generators can be lost as source
classes only by earlier changes. The degree-200 target and its
quotient by doubles require separate tests.

The [right product from 21](math/75-h/e21edge.md) proves
$$
                    2F^{20}G\subseteq F^{34}G .
$$
Thus a half producing a leading double at 32 and an ordinary
source of an extra incoming at 32 both have to start at **19
or earlier**. For the lift of $X_{21}[18]$ the only remaining
coordinate of its double through 34 is $b'u$, with $b'$ the
normalized bit 2 at $Z_{31}$ of its right product.

The [two lifts at 19](math/75-h/l19.md) are on $W_{19}[12]$
and $W_{19}[8]$. Each extends through 32. These exhaust the raw
space through 24, so both source directions above persist to
$[19,32]$. Moreover the [parity test at 18](math/75-h/l18.md)
gives
$$
  \ker\left(L\longrightarrow\pi_{201}B[18,32]\right)
                           \subseteq\langle\lambda\rangle.
$$
Here $L$ is the relative degree-201 source and $\lambda$
is its vector with $b=1$ and $d=0$. The statement at 18 uses
the third connecting class on $V_{15}[8]$, with the known
parameter $p_{1251}=1$, and two cancelling carries at 22.
It leaves open the first coordinate at 18 and the rank after
passing to the absolute degree-200 quotient by doubles.

### The relative test one step farther

There is an [exact exchange between grades 19 and 20](math/75-h/v20.md).
On the three-sphere interval $[20,35]$ the pinch of $v$ belongs
to the span of the pinch of $u$ **if and only if**
$Z_{19}[8]$ has a lift through 31 whose ordinary obstruction at
32 has test $[5]=1$. Indeed the two possible halves starting
at 20 and 21 can be chosen to have the same double through 34
modulo $u$, namely the connecting class of $Z_{19}[8]$ on
$[20,34]$. The proof uses the lift of $W_{18}[32]$ through 30
and the preceding persistence test at 18. This isolates one
ordinary symbol for a relative question. Neither the obstruction
of that symbol nor the absolute rank is decided here.

### A vanishing obstruction at 33

For the [boundary comparison](math/75-h/q31.md), use ordinary
units $Q,T,Y$ in degrees 197 through 199. All three masks
$6,24,30$ at $Y_{21}$ lift through 32. Their well-defined
obstructions $\tau$ on bit 4 of $T_{33}$ satisfy
$$
              \tau_{24}=\tau_6=\tau_{30}=0.
$$
The last two vanishings use the [extension of $\eta$](math/78-degree198/).
The symbol $Y_{21}[24]$ **lifts through 34**.
It lifts through 35 exactly when bit 1 of $Q_{34}$ is zero in
the specified connecting class from degree 198. This tests extension
of the boundary. The left product null required for a five-sphere
source is a separate condition.

### Two well-defined ordinary bits at 19

The [lift and parity calculation](math/75-h/z19lift.md)
removes the existence condition in the exchange. The symbols
in $Z_{19}$ lifting through 31 are exactly $\langle6,8,16\rangle$.
Mask 6 lifts through 34. Let $\theta_8,\theta_{16}$ be the
well-defined tests $[5]$ at $X_{32}$ on the other two units.
The exchange is exactly $\theta_8=1$. Either nonzero bit
forces $S_{32}=0$. In the [relative count](math/75-h/sat.md)
the log orders of the successive losses from $B_{18}(29)$
to $B_{18}(31)$ to $B_{18}(32)$ are
$$
                 j-\alpha,\qquad p-\max(\theta_8,\theta_{16})
$$
where $\alpha=z_{23}$. When $\alpha=0$ every source starting
at 18 or later for the remaining direction at $X_{30}$
has test equal to one fixed bit times $([1]+[4]+[8])Z_{18}$.


### A stable extension through 33

The [shared stable obstruction](math/75-h/theta19.md) now
exists unconditionally. For the normalized partial lift $q$
from $S(193,19)[1]$, the restriction of $q\nu$ through 25 extends
through 33 with obstruction $\varepsilon=G+p\lambda$ at 34.
No five-sphere source is required. For suitable residual bits
$x_i$ on $S(196,25)[2]$ one has
$$
              \theta_i=\varepsilon+x_i\delta,\qquad i=8,16.
$$
Thus a vanishing ninth differential makes the two tests equal.
Here $p$ denotes the first boundary bit of $q$, as in
[the upper calculation](math/75-h/nuend.md), distinct from
$i_{32}$ above. To test this boundary bit, the
[bar-kappa product moves off grade 23](math/75-h/g213.md).
For $p=1$ one of three successive possibilities is required
in stable stem 213, namely mask 3 at 24, unit 16 at 25 or a
symbol containing bit 1 at 26.

For the primary unit $Z_{19}[8]$ the
[low R image](math/75-h/r19eight.md) is zero through 21 on
$B[19,21]$ as soon as the input lifts through 28. In particular
applying $R$ to a lift used for $\theta_8$ does not supply
$X_{21}[18]$. The test compares the lift with the adjusted
left product and retains a single auxiliary layer in the
shifted double.

With the left-product null fixed on the first layer this gives
[a restriction on the correction](math/75-h/theta8eta.md).
For $\theta_8\ne\varepsilon$ **both** stable differentials
$$
 d_5\colon S(199,23)[2]\longmapsto S(198,28)[4],
 \qquad
 d_9\colon S(196,25)[2]\longmapsto S(195,34)[3]
$$
are necessary. In particular the product test on $L[19,27]$
is now sufficient for this implication. No nonzero product
on $L[19,27]$ is assumed.


### A second product criterion for the ninth differential

For a stable lift $x$ from $S(196,25)[2]$ through 33 with
$2x=0$ through 31, the [two product comparisons](math/75-h/k210.md)
place $\nu x$ in filtration 31 on $L[25,33]$ and $\kappa x$ in
filtration 35 on $L[28,37]$. The latter uses a shift by four
followed by adjoining grade 28. Bit 256 of a representative
$y$ from 35 is precisely the ninth coefficient $\delta$.
If $\delta=1$, its double must be nonzero on $L[31,37]$.
The Moore comparison from earlier grades retains a possible
top contribution at 37 from the obstruction to lifting $x$.
The equality $2\kappa=0$ alone does not rule that out.

## Where the proofs stop

The [boundary calculation at 20](#h-at20) leaves precisely the subspace
spanned by masks 6 and 24 as an upper bound at layer 21. In the
[stable reduction from 18](#h-stable19), the bit 2 at 19 can now
be removed. The [extended stable cone calculation](#h-eta18) now tests ordinary $\eta$ products from filtration 18 through 25. The [Moore boundary at 16](#h-a29boundary) and the [mixed comparison at 15](#h-a29source) restrict the putative extra rank at 29 to starts at 13 and 14. The [short lifts and joint tests](#h-a29-exhaustion-of-the-symbols) now exclude both starts.

* **Terminal class $v$.** The [relative result](math/75-h/hbeta.md) now gives $\pi^*v\ne0$ on $P[21,35]$. An earlier source still has to be excluded for an absolute conclusion. The separate [ninth differential](#h-ninth_four) has obstruction $(1+\lambda+\mu)S(195,34)[3]$. Whether these two entries agree remains open.
* **Degree-180 test for $S_{32}$.** A [correction by an involution](#h-right_pinch-adjustment-through-grade-29) makes the sphere source lift through 29 without changing its double. Its [obstruction scalar](#h-right_lambda) factors through stage 21. The [relative half test](#h-right_eta) excludes a half of $\theta_L$ in $Q(18;22,28;29)$, and $\theta_L\in2F^{22}A$ implies $i_{32}=1$. For any of the indicated lifts through 32, the [stabilized Hopf image](#h-gtheta) through 29 is $10366$. Its [hidden product](#h-gk) by $\bar\kappa$ detects $z$ on $[27,34]$. The class $10366$ is [nonzero on $[20,29]$](#h-garrival). An earlier source could still kill it.
* **Class $u$.** The [common Moore obstruction](#h-adj201r) fixes $f=0$. The [calculation of $\chi$](math/75-h/chi_zero.md) gives $D=1$. This settles the [joint test in degree 207](#h-adj201-207). It leaves earlier incoming sources and the possibility of a double. The [stable test on the kappa product](#h-kstable) excludes a relative half on four layers.
* **Class $w$.** [The involutive source](#h-w) is compulsory if $S_{30}=0$. An obstruction to that source would force $S_{30}=1$. The [Moore products](#h-wlift) and [degree-199 test](#h-adj199) give further ways to detect this. No absolute double of the required kind is known.

The nearby proof uses signed coordinates. Bracketed masks label binary sums, and a mask preceding a vector denotes the binary dot product. Coordinates changed for a particular calculation are local to that calculation. Always retain the specified interval endpoints. A result on a relative interval can be lost when earlier layers are admitted.

<a id="three-tests"></a>

## Three additional tests

### The early fibre boundary required by the zero branch

Use $j=i_{30}-1$, $p=i_{32}$, $q=i_{34}$, and let $\delta$ be the incoming rank from 23 at 34 in [the common low stage](#h-sat). Suppose that $v$ is a double through 35. The [relative sign comparison](#h-v) on absolute stages then supplies a degree-201 five-sphere class $c$ through 33 with obstruction $Hv$ at 34. In the accelerated tower write $\phi$ for the fibre boundary and put
$$
 D_t=\operatorname{im}\big(\pi_{201}C_{\le t}
              \xrightarrow{\phi}\pi_{199}A_{\le t}
              \longrightarrow\pi_{199}A_{\le21}\big).
$$
Then
$$
      \boxed{j+p+q>\delta\quad\text{or}\quad
                (\phi c)|_{21}\ne0\text{ in }D_{33}/D_{34}.}
$$
The letters $A,B,C$ in this argument are the two three-sphere towers and the five-sphere tower of the [accelerated sequence](math/74-theory/finite.md).

Indeed, in the absence of the second alternative, subtract a class lifting through 34 from $c$ so its fibre boundary is zero through 21. The [prefix saturation](math/74-rank/prefix.md#vanishing) clears all remaining symbols through 27, since the boundary lifts through 31. Exactness gives an absolute $z$ on $B$ through 28 with $Hz=c$ through 27. To change towers keep the image through 27 of a lift through 28.

If $j+p+q=\delta$, the [common low-stage formula](#h-sat) says $B_{22}(26)=B_{22}(34)$. Thus we may match $z$ through 22 by a class lifting through 34. We may also lift that class through 35 after a change at 33. In fact an obstruction in $X_{35}$ is in the kernel of the map to the absolute stage. This kernel has dimension three, since the seven-dimensional layer has [absolute image of dimension four](#h-cuts). The three second images $2,8,64$ from 33 exhaust it, as in [the relative obstruction at 29](#h-adjhopf-the-relative-obstruction-at-29).

The stabilized Hopf image of the matching class through 25 therefore extends through 34. After subtraction the difference has a lift on $B[23,28]$. This puts $\sigma c|_{25}$ in $D+E$ in [the terminal obstruction argument](#h-c24-the-terminal-obstruction), which is impossible. The symbols $D,E$ there are subgroups of the stable sphere and are separate from the groups $D_t$ above.

A source starting at 21 or later has zero fibre boundary through 21. Thus if $j=p=q=0$, a half cannot exist on $P[22,35]$ even if the proposed stable ninth differential is nonzero. At the 22-pair checkpoint every witness for $(25,4)$ had $h=0$
and ended in $CCC$. This required $D_{33}/D_{34}\ne0$.
The [comparison at 30](math/75-h/b30.md) excludes the pair independently. At the current checkpoint the unique witness for $(26,3)$ has state ISCCC. It requires the same nonzero fibre boundary.

### A rank in degree 199

Use inclusive stages $A_j(n)$ and $I_j(n)=\operatorname{im}(A_{j+1}(n)\to A_j(n))$. Let $L$ be the image of $A_{35}(199)$ through 21. Let $U'$ be the image through 21 of the elements $y\in I_{26}(199)$ with $2y=0$ and $ey=0$ through 26. For $d_*=\dim_{\mathbb F_2}((U'+L)/L)$ one has
$$
 d_*\ \ge\ A_{28}+A_{29}+A_{32}-S_{18}
       =30-g+h-A_{30}\ \ge\ 29-g+h .
$$
The four $A_i$ on this line are the extra outgoing ranks in the [global count](math/74-global/). The equality uses $r=1$ and $S_{21}=1$.

First consider the $R$ images through 21 of degree-200 classes through 27. The directions for $A_{28},A_{29},A_{32}$ remain independent modulo $L$.

1. The [two obstruction tests at 28](math/74-rank/prefix.md#earlier-projection) are unchanged on subtracting a class defined through 35 in degree 199. The tests vanish if the resulting difference is zero through 21. They distinguish the first direction from the other two, whose sources lift farther.
2. For the direction at 29 one can likewise subtract a lift through 35 without changing the [stable connecting class on layers 26 through 34](#h-adjhopf). If the difference is zero through 21, saturation through 25 makes that connecting class zero. This contradicts the nonzero obstruction and works after adding the direction from 32.
3. If the remaining $R$ image from the stage through 31 agreed through 21 with $y$ lifting through 35, the [prefix vanishing proof](math/74-rank/prefix.md#vanishing) applied to the difference would give $2x=ey$ through 31. But $ey$ lifts through 36 and so is actual through 34 by [the finite cutoff theorem](#h-cuts). This contradicts the defining nonactual double in the [prefix quotient](math/74-rank/prefix.md).

All these $R$ images are killed by two. It remains to impose the $e$ test through 26. On these images $e$ computes the finite double. The [finite rank formula](math/75-h/erjoint.md) gives rank $1-i_{18}$ through 23. Its [kernel through 23](math/74-rank/joint.md#finite-doubles-through-27) vanishes through 26. Actual doubles already account for $c_{18}$ dimensions there. Subtracting their actual $R$ preimages changes nothing modulo $L$. Thus imposing zero through 26 costs at most $1-i_{18}-c_{18}=S_{18}$ dimensions.

With [the two exclusions](A_28.md#six-exclusions), the lower
test is $A_{32}-S_{18}\le1$. A bound $d_*\le1$ would therefore
leave the pair list unchanged. The stronger condition $d_*=0$ also leaves the list unchanged now that $A_{32}=0$.

The [involution test at 33](math/75-h/t33.md) also gives
$d_*\ge\epsilon$. Indeed every member of $V\cap\ker e_{22}$ has
a representative through 32 killed by two and with right product
zero through 29. Its restriction therefore lies in $U'$.
The functional $f$ on classes lifting through 32 vanishes on $L$,
since those classes lift through 35. It thus factors through the
image of $V\cap\ker e_{22}$ modulo $L$ and has rank $\epsilon$ there.
In particular $d_*=0$ implies $\epsilon=0$.

### An equivalent order test for the ninth differential

In this paragraph let $k$ denote the permanent cycle for $\bar\kappa$, and use the multiplicative stable tower $L$. Choose $x$ on $L[25,33]$ in stem 196 with symbol 2 by [the explicit lift](#h-at22). Its obstruction at 34 lies in the second kernel $\{0,z\}$ with $z=S(195,34)[3]$. The [page-nine test](#h-v) makes the choice of later corrections immaterial. Use the product $kx$ through 37 on $L[29,37]$. Its obstruction at 38 is zero or $kz=S(215,38)[5]$. By [the third boundary](#h-kstable-a-separate-product-of-the-terminal-class-at-35) one can add a correction $w'$ on $L[35,37]$ with the opposite obstruction, computed on this short interval. Use zero when the obstruction is zero.

Let $N$ denote the subgroup of $\pi_{216}L[35,36]$ generated by the terminal unit $S(216,36)[128]$. For any such correction,
$$
 d_9 S(196,25)[2]=z
 \quad\Longleftrightarrow\quad
 [w'|_{36}]\text{ has order four in }\pi_{216}L[35,36]/N .
$$
Indeed the [checked second columns](math/75-h/kstable.hpp) at 35 force bits 2 and 8 of the symbol of $w'$ to agree. Bit 128 reads exactly bit 1 of the obstruction at 38. In increasing unit order the primary doubling columns from 35 to 36 are
$$
                0,\ 32,\ 0,\ 32,\ 0,\ 0,\ 128,\ 64,\ 128 .
$$
Consequently the double modulo $N$ is bit 128 times the unit 64. The terminal layer injects by minimality, and this two-layer group has exponent at most four. This proves the equivalence. It leaves the order of the correction open. The following reads the columns from the [bundled resolution](math/75-h/lin-high.json.gz).

~~~sh
python3 -B - <<'PY'
import gzip, json
rows = json.load(gzip.open('math/75-h/lin-high.json.gz'))
assert [sum(1 << i for _,_,n,t,i,col in rows if (n,t)==(216,36)
            and any(d==1 and j==k and m&1 for d,j,m in col))
        for k in range(9)] == [0,32,0,32,0,0,128,64,128]
PY
~~~

## Additional consequences and open calculations

**Two products on one input.** The [relative lifts](#h-eta36) and
[the two-product calculation](#h-two_products) give a class
$y$ on $P[31,35]$ with $ey=v$ on that interval and $Jy=2a_4+u$
absolutely through 35. This is a partial class. Its restriction
through 31 has no lift through 36.

**The early quotient.** Put $p=i_{32}$. Restrict the degree-199
kernel of $J$ through 33 to classes lifting through 35 before
projecting to 21, and call the resulting image $D_{33}^\circ$.
The [terminal left product criterion](#h-early_boundary-a-criterion-using-only-the-incoming-rank-at-32) gives
$$
 v\in J(F^{22}I_{34}(199))\quad\Longleftrightarrow\quad p=1.
$$
Thus a double of $v$ when $p=0$ requires
$\dim D_{33}^\circ/D_{34}=1$. The unrestricted quotient
$D_{33}/D_{34}$ has dimension at most two. The [conditional
count](math/75-h/early_boundary.py) requires no change to the
unconditional projection.

**The fourth source has order four.** The [joint cone test](#h-kstable-the-order-of-the-fourth-source)
shows that every relative source on $P[34,37]$ hitting $U(214,38)[48]$
modulo second and third images has order four. Its double cannot
vanish on those four layers. This does not exclude an earlier
boundary or a double that vanishes only on the absolute tower.

**A smaller quotient for the kappa test.** In [the degree-215 test](#h-kappa), let $L'=(\eta\kappa)G|_{34}$ and $M'=\operatorname{im}(A_{38}(215)\to A_{34}(215))$. If $S_{34}=0$ then
$$
               A_{34}(215)/(L'+M')
$$
has a split summand of order two. Indeed restrict the witness at 36 to 34. Its double lies in $L'$ and its obstruction on $[35,38]$ equals $U(214,38)[48]$. This obstruction annihilates both denominator subgroups and is [nonzero modulo doubles](#h-kstable). A linear functional on the quotient modulo doubles taking the witness to one gives the splitting. Excluding that summand would suffice for $h>0$.

**A bound on adjacent doubles.** Write $K_s=B_s(31)/B_s(34)$ as in [the common low-stage calculation](#h-sat). Put $\kappa'=\dim\ker(K_{22}\to K_{21})$ and $\lambda'=\dim\ker(K_{21}\to K_{19})$. The restriction argument there bounds the log-order of $F^{20}B_{22}(31)$ by $2-z_{23}$, with at most one direction at 20, none at 21 and at most $1-z_{23}$ at 22. Its quotient by $F^{20}B_{22}(34)$ has dimension $\kappa'+\lambda'$ by surjectivity of the restriction maps on the $B_s$ and on the $K_s$. The [degree-201 vanishing](#h-adj201) makes the double of any class through 36 depend only on its restriction through 22. Hence
$$
 \dim 2F^{20}A_{36}(201)+\kappa'+\lambda'\le 2-z_{23}.
$$
The available tests permit zero on the first term.

<a id="open-calculations"></a>

### Unfinished calculations excluded from the pair count

The following are leads from finite signed calculations. They require additional checks before being used as premises. Coordinates in different signed diagrams cannot be identified from their numerical labels alone.

* **Stable ninth source.** The [compatible Moore calculation](#h-ninth_moore) expresses the obstruction as $(b+r)S(195,34)[3]$. Here $b$ is the top obstruction bit at $S(194,30)[4]$ and $r$ is the residual bottom coefficient on $S(193,33)[5]$. These local letters are separate from the group multiplicity and the rank fixed in §74. In an [extended signed window](#h-estables) a [new compatible construction](#h-ninth_four) fixes its bottom coefficient to one. In that same calculation the obstruction is
  $$
       (q_U+q_C)S(195,34)[3]=(1+\lambda+\mu)S(195,34)[3].
  $$
  Both $\lambda$ and $\mu$ have filtration gap four. The former is a direct $Sq^1$ entry from $S(200,25)[4]$ to $S(200,29)[2]$. The latter is the unshifted degree-seven entry of Milnor index zero from $S(194,24)[1]$ to $S(200,28)[1]$, on an interval of height two. Only their sum has been identified with an invariant. The ninth differential is nonzero exactly if $\lambda=\mu$.
* **The line detecting $D$.** In the notation of [the degree-207 test](#h-adj201-207), a potential ambiguity comes from $a'=U(206,30)[2]$ with proposed double $U(206,32)[62]$. Adding that double times the bit at $U(206,29)[8]$ would interchange the two candidate lines while acting trivially on associated graded pieces. To use such an ambiguity one has to verify compatibility with the connecting map, beyond the dimensions and the orders of the finite groups.

* **An absolute test at 21.** The [early quotient calculation](#h-early_boundary) identifies the relevant part of $D_{33}/D_{34}$ with a left-product quotient of dimension at most one. In the notation there a proof that $D_{33}^\circ=D_{34}$ would now leave 11 pairs, excluding $(26,3),(29,2)$. That equality remains open.

### Replaying the conditional exclusions

This checks the zero branch and the counts for the proposed adjacent rank bounds. The calculation uses the refined total bound on the zero branch.

~~~sh
python3 -B - <<'PY'
import sys
sys.path.insert(0,"math/75-h")
from w import current_witnesses
rows = list(current_witnesses())
assert len(rows)==36
pairs = {r[0] for r in rows}
zero = {r[0] for r in rows if r[2]==0}
early = {r[0] for r in rows if r[2]==0 and "I" in r[6][2:]}
assert len(pairs)==13 and len(zero)==4 and zero-early=={(26,3)}
assert not any(r[0] in zero-early and r[2] for r in rows)
absolute = {r[0] for r in rows if r[6][3:] not in ("CC","CI")}
assert pairs-absolute=={(26,3),(29,2)}
for bound in [0,1,2]:
    adjacent={r[0] for r in rows if r[5]-int(r[6][0]=="S")<=bound}
    assert pairs-adjacent=={p for p in pairs if sum(p)<29-bound}
first = {r[0] for r in rows if r[4] and (r[6][2]!="S" or (r[5] and not r[7]))}
second = {r[0] for r in rows if r[4] and r[6][2]=="I"}
assert (len(first),len(second))==(9,6)
print(len(early),len(absolute),len(first),len(second))
PY
~~~

<a id="proof-index"></a>

## Proof index

* [The second row vanishes](math/75-h/czero.md) · [Signed replay](math/75-h/czero.py) · [Source audit](math/75-h/czero_data.py) · [13-pair projection](math/75-h/czerocount.py)

* [The incoming line at 18](math/75-h/i18.md) · [Certificate replay](math/75-h/i18.py) · [16-pair projection](math/75-h/i18count.py)

The proof that $\theta=c_{21}=0$ uses the
[coefficient criterion](math/75-h/c21test.md),
[cone](math/75-h/thetak.md), [calibration](math/75-h/thetab.md),
[pure connecting classes](math/75-h/pureconnect.md),
[right product](math/75-h/erinput.md),
[marked fibre](math/75-h/erbridge.md) and
[joint test](math/75-h/erjoint.md).

**Main comparison and the latest result**

- [The two exclusions at 30](math/75-h/b30.md) · [Cone comparison](math/75-h/b30cone.md) · [Simultaneous signed replay](math/75-h/rank38.py)

- [The five source ranges and the six exclusions at 28](A_28.md)
- [Signed placement comparison](A_28.md#a28translation) · [Scalar at 19](A_28.md#test19) · [Obstruction at 20](A_28.md#a28value13)

- [The boundary of a five-sphere source at 20](#h-at20)
- [The new obstruction from filtration 21](#h-at21)
- [A relative half can be moved from 21 to 22](#h-half21)
- [Recovering the high rank from three Moore classes](#h-cuts)

**The three-sphere rank bounds**

- [An involutive source for the obstruction at 30](#h-w)
- [A Moore source representing the two consecutive tests](#h-wlift)
- [Doubles in degree 199 through layer 35](#h-adj199)
- [Doubles in degree 201 through layer 36](#h-adj201)
- [Stabilizing the finite operation R](#h-adjhopf)
- [Stabilization of a partial lift from degree 199](#h-adjhopf24)
- [A source bound for the relative obstruction at 29](#h-a29low)
- [The scalar one step after the primary comparison](#h-mixed_scalar)
- [The stable Hopf comparison in layers 13 through 16](#h-mixed_low)
- [A Moore boundary removes the stable unit 64 at 16](#h-a29boundary)
- [The extra rank at 29 requires a source at 13 or 14](#h-a29source)
- [Two filtration-14 directions that contribute nothing at 29](#h-a29sigma)
- [Five short lifts and their simultaneous Moore comparisons](#h-a29cone)
- [The three remaining directions at 14](#h-a29x14)
- [The eta source on 68 does not supply the last pinch bit](#h-eta68)
- [Removing the filtration-14 symbol of the eta source on 68](#h-betay)
- [A second Moore extension excludes both pinch bits of the alpha input](#h-alpha15)
- [The ordinary sources at 13](#h-a29ordinary)
- [No extra rank at 29](#h-a29)
- [Long lifts in degree 201 and two symbols at 15](#h-a28z15)
- [The inputs at 16 and 17](#h-a28x16)
- [The right product giving mask 272 in degree 200](#h-a28nu15)
- [The five initial symbols at 14](#h-a28sigma14)
- [Determining the last initial symbol at 17](#h-a28x17)
- [The first hidden coefficient at 14](#h-a28mixed14)
- [The stabilized Hopf obstruction in stem 194](#h-b30ob)
- [Relative eta products through 37](#h-eta36)
- [The terminal left product and the early fibre boundary](#h-early_boundary)
- [A right preimage of the terminal class and its left product](#h-two_products)

**The class at 34**

- [An incoming test for the terminal symbol at 34](#h-u)
- [The two late incoming ranks on a common low stage](#h-sat)
- [Factoring the test at 34 through a Moore extension](#h-factor)
- [A common Moore obstruction fixes the coefficient at 31](#h-adj201r)
- [A relative connecting test in stem 207](#h-adj201-207)
- [A primitive obstruction from the right product with $\kappa$](#h-kappa)
- [A four-layer test on the kappa product](#h-kstable)

**The class at 35 and the five-sphere argument**

- [A stable test for the terminal class at 35](#h-v)
- [A restriction on the five-sphere sources in filtration 25](#h-hopf)
- [Replacing a five-sphere source by a Hopf image through 27](#h-v27)
- [The five-sphere source in filtration 23](#h-v23)
- [The second left product at grade 20](#h-vleft)
- [A Moore representative for the grade-22 direction](#h-v22)
- [Excluding five-sphere sources from filtration 23 onward](#h-c24)
- [The stable ninth differential forced by a source at 22](#h-at22)

**Stable and Moore calculations**

- [The stable eta product at the terminal test](#h-period)
- [Lifting the stable filtration-24 source by eta](#h-moore)
- [A compatible Moore formula for the stable ninth source](#h-ninth_moore)
- [A third differential detecting the possible ninth source](#h-sigma3)
- [Signed stable window through stem 205](#h-estables)
- [Two span-four entries for the stable ninth source](#h-ninth_four)
- [The stable square in filtration 22](#h-early)
- [The five-sphere source in filtration 22](#h-period22)
- [Reducing the Hopf preimage from 23 onward](#h-hopf24)
- [An earlier stable right product](#h-eta20)
- [An earlier starting point for the stable eta test](#h-stable19)
- [Stable right products from filtration 18 through the test at 25](#h-eta18)
- [The mixed correction at 25](#h-hopfmix)

**The two right products**

- [Two finite right products for the grade-32 test](#h-right)
- [A single scalar on the degree-180 source](#h-right_pinch)
- [Right products and the temporary class in grade 29](#h-right_eta)
- [The exact obstruction for the sphere product through 31](#h-right_lambda)
- [A hidden product by $\kappa\bar\kappa$ at the terminal test](#h-gk)
- [The hidden stable Hopf image in degree 180](#h-gtheta)
- [Excluding a ninth incoming arrow to 10366](#h-garrival)

---

<a id="h-at20"></a>

## The boundary of a five-sphere source at 20

Use the [relative EHP intervals](math/75-h/hopf.md#two-relative-observations),
the mixed comparison hypotheses of [the left product](math/75-h/vleft.md),
and the [low right-product calculation](math/74-theory/r21.md).
Write $T,Y,X,Z,W$ for the three-sphere layers in degrees 198 to
202. Use the original coordinates unless specified.

Take any class $c$ in degree 201 on $C[20,31]$. Its fibre
boundary on the three-sphere lifts off 20. Denote the resulting
symbol at 21 by $y_{21}=\phi c_{20}$ on page two. Then
$$
             \boxed{y_{21}\in\langle 6,24\rangle.}             \tag{1}
$$
This is a restriction on the actual symbol. Modulo the known
incoming line 20, the two remaining vectors are still independent.

<a id="h-at20-a-two-layer-comparison"></a>

### A two-layer comparison

Use the [relative image groups](math/66-hidden19/#retaining-three-layers)
$$
 Q_{199}(20;21,22;23)\longrightarrow Q_{200}(21;22,23;24)
$$
for $J$ and $e$, with the shifts in [the commuting
comparison](math/74-theory/a29.md#retaining-the-correction).
Both products vanish on $Y_{21}$ on the primary page.
In the target the test $[16]$ on a representative starting at
$X_{23}$ is well defined since the second columns out of $Z_{21}$
miss it. The primary columns from $Y_{22}$ of both products give
$[16]$ on this test. Consequently $[16]\, (J+e)$ there depends
only on $y_{21}$. We compute that on the units $2,4,8,16$ the
values are respectively $1,0,1,0$.

Indeed there is no two-step ordinary path from any of these
four units to $X_{23}[16]$, nor one containing the primary
comparison. Thus the same choice on the first layer and any
extension to the second layer can be used to compare the
secondary scalars as in [the grade-20 test](math/75-h/vleft.md#the-two-equations).
In the signed calculation below the ordinary secondary $Sq^2$
to $X_{23}[16]$ is zero on all four units. It remains to compute
the mixed secondary scalars of $J$.

<a id="h-at20-six-mixed-equations"></a>

### Six mixed equations

Use the notation $A,V,F,G$ of [the left-product
calculation](math/75-h/vleft.md#the-two-equations). Set $w=W_{24}[64]$,
$z=Z_{23}[32]$, $x=X_{23}[16]$, $t=T_{21}[1]$.
Write $G_i$ for the mixed scalar from $Y_{21}[i]$ to $x$,
$g$ for the mixed scalar from $Z_{22}[16]$ to $w$ and $k$
for the mixed $Sq^1$ from $Y_{21}[16]$ to $z$. Let $u$ be
the sum of coefficients at index zero of the degree-four
primary comparison from $t$ to the three units $1,2,4$ in
degree 203 at grade 22.

The following are the equations, with Milnor masks on the
output operations. Each row sums to zero. The last column
includes the signed correction for primary composites.

| Source | Target | Mask | Mixed secondary | Ordinary secondary | Correction |
|---|---|---:|---|---|---:|
| $Y_{21}[2]$ | $w$ | 3 | $G_2$ | 1 | 0 |
| $Y_{21}[4]$ | $w$ | 3 | $G_4$ | 0 | 0 |
| $Y_{21}[8]$ | $w$ | 3 | $G_8$ | 1 | 0 |
| $Y_{21}[16]$ | $w$ | 1 | $G_{16}+g+k$ | $u$ | 0 |
| $t$ | $w$ | 1 | $g$ | $1+u$ | 1 |
| $T_{20}[1]$ | $z$ | 3 | $k$ | 0 | 0 |

The ordinary contributions are from $V$ after $F$.
The three scalar columns from degree 203 at grade 22
each give 1 at $w$. The other nonzero contribution is from
$Ft=Y_{22}[16]$ by the operation-degree-four coefficient
at index zero. For this last term the secondary entry is
taken in the unshifted signed system, including its chosen
section. Its interval has a two-step primary path, so it is
used together with the signed correction in the same system.

For the correction the only primary triples are in the row
from $t$. There are two with $F$ last, through $Y_{22}[16],x$
and $X_{22}[8],x$. The two initial products are $Sq^2 Sq^2$
and $Sq^1$ times the degree-three mask 3. Their secondary
section followed by $Sq^1$ gives 1 at the tested coefficient.
The other two triples, with $F$ first and in the middle,
are through $Y_{22}[16],x$. The two products before the last
arrow are both $Sq^2$. Even a carry of twice that operation
followed by $Sq^3$ gives zero on the test. The [checker](math/75-h/at20.py)
enumerates these paths, evaluates the signed section and groups
the ordinary secondary terms by primary coefficient. In particular
the value of $u$ is immaterial. Adding the last three rows gives
$G_{16}=0$, proving the two-layer comparison.

<a id="h-at20-applying-the-comparison"></a>

### Applying the comparison

Take the lift of the boundary starting at 21 through 31.
Its $J$ image is zero in the displayed target by exactness on
the original relative interval. Put $a=[2]y_{21}$,
$b=[8]y_{21}$ and $c'=[16]y_{21}$. The
[low right-product table](math/74-theory/r21.md#the-early-columns-and-the-right-product)
gives
$$
 y_{21}=2a+4(a+b+c')+8b+16c',\qquad
 [16]\,(ey)_{23}=a+c'.
$$
In that table use zero auxiliary inputs for the readout at 23.
Its change of basis fixes the tested coordinate. The two-layer
comparison gives $a+c'=a+b$, hence $b=c'$, proving (1).
Here the two independent signed diagrams are compared only on
the image groups. No unidentified choices of coordinates on a
second layer are equated.

<a id="h-at20-reproduction"></a>

### Reproduction

Run the driver from the repository root, with assertions enabled.
The two files are self-contained given the existing project data.

    python3 -B math/75-h/at20.py

The primary comparison uses [the same strip as at grade
20](math/75-h/vleft.md#replay). The [ordinary signed check](math/75-h/at20.hpp)
uses §44 with the original basis, stems 188 to 208, grades 18
to 26 and widths $14,13,11$. All 771 ordinary columns are
included. Only unshifted secondary entries are used.

[Back to the proof index](#proof-index)

---

<a id="h-at21"></a>

## The obstruction from filtration 21

Use the [finite EHP construction](math/74-theory/finite.md) and the conventions of [the five-sphere test](#h-hopf). The two three-sphere towers are $A,B$, the five-sphere tower is $C$, and their maps are $J,H$. We use $e$ for right composition with $\eta$. Write $Y,X,Z,W$ for the ordinary three-sphere layers in degrees 199 through 202. Use **the original coordinates**. A mask such as 6 means the sum of units 2 and 4.

Suppose a degree-201 class $c$ on $C[21,33]$ has obstruction $Hv$ at 34, where $v=X_{35}[21]$. Then
$$
 \boxed{d_9 S(196,25)[2]=S(195,34)[3]\ne0.}                 \tag{A}
$$
In particular if (A) fails, $\pi^*v\ne0$ on $P[22,35]$. An absolute half would then need a five-sphere source starting at **20 or earlier**. A source starting at 21 need not lift off 21 in the relative tower. We prove a restriction on its stable obstruction.

<a id="h-at21-two-comparisons-on-the-same-partial-class"></a>

### Two comparisons on the same partial class

This calculation does not assume the proposed obstruction. Choose $x$ starting at $X_{17}[64]$ through 21 with obstruction $Y_{22}[8]$. Choose the lift given by the [signed test](math/75-h/at21.hpp). The right product $ex$ agrees through 19 with the connecting class of $W_{16}[2]$ from $[16,17]$. These choices give
$$
                    Jx=0\quad\text{on }B[17,19].           \tag{B}
$$
This statement only retains the indicated low layers.

Here is the signed input. On the cone of $\eta$ take $X_{17}[64]$ and the auxiliary $W_{16}[2]$. The ordinary rows from the former through 21 are absent. The row at 22 is 8. Through 19 in degree 201 each of the two inputs has just the same contribution $Z_{18}[64]$, so the sum cancels. The checker verifies that the inputs are incomparable, the reached outputs are incomparable, and each contributing interval is direct. Thus these are choices on the same lift by [the joint projection argument](math/42-two-obstructions#why-the-tests-apply-to-a-lift). The auxiliary input lifts to 17. The cone calculation gives equality on $[17,19]$ after including the connecting class from 18. To transfer $x$ use the image through 20 of lifts through 21. Any choice of lift through 21 on the accelerated side has the same page-two obstruction at 22. In particular its restriction through the lower cutoffs used below is fixed.

Use the [relative image groups](math/66-hidden19#retaining-three-layers) with the shifts of [the commuting comparison](math/74-theory/a29.md#retaining-the-correction). In $Q_{201}(17;18,19;20)$ the initial symbol of $Jx$ at 18 is zero. Write $p$ for its symbol at 19. This symbol has no second ambiguity from $W_{17}$. The ordinary and accelerated computations agree on these image groups.

* First take $y$ with symbol $Y_{16}[64]$ through 18. Its second column vanishes and $ey$ has initial symbol $X_{17}[64]$, as in [§34](math/34-doubling#reserving-ten-outgoing-dimensions). In $Q_{200}(16;17,18;19)$ the difference $x-ey$ therefore starts at 18. The primary $J$ image of all of $X_{18}$ lies in $\langle8\rangle$ at $Z_{19}$. Also $Jy$ has zero symbol at 17, so $eJy$ at 19 lies in $eX_{18}=\langle8,16\rangle$. Commutativity $Jey=eJy$ from $Q_{199}(15;16,17;18)$ gives $p\in\langle8,16\rangle$.
* Next use $x$ in $Q_{200}(16;17,18;20)$. Its right product in $Q_{201}(17;18,19;21)$ is the connecting class above. Applying $J$ gives zero in $Q_{202}(18;19,20;22)$. Indeed the $J$ image of the lift of $W_{16}[2]$ through 17 has zero symbol in degree 203 at 17. Correct a first boundary if necessary and take this image from layer 18. Its connecting class vanishes on including layer 18. This uses naturality of the connecting maps and the lower cutoff in $Q$, without any choice of a secondary $J$ column.
* Thus $eJx=Jex=0$ in the last group. The second image from degree 203 at 18 into $W_{20}$ is zero. The original primary $e$ columns on $Z_{19}$ in increasing unit order are $(0,2,2,4,2)$. On $\langle8,16\rangle$ these columns are injective. Hence $p=0$.

The [driver](math/75-h/at21.py) checks both primary maps, the incoming second columns and the signed test. The two comparisons are both needed. The last right product alone kills the vector 6, so it cannot exclude that vector.

<a id="h-at21-keeping-the-null-when-lifting-the-five-sphere-class"></a>

### Keeping the null when lifting the five-sphere class

For any $c$ on $C[21,31]$, the fibre boundary lifts off 21. Its next symbol lies in the raw line at $Y_{22}$ by [the prefix bound](math/74-rank/prefix.md#vanishing). This line is generated by the obstruction of the chosen $x$ by [§60](math/60-targets15#saturation-through-grade-27). Subtract its connecting class if necessary. Any first boundary at 22 can be matched by a change at 21. Remove the remaining symbols through 27 by [saturation from layer 20 onward](#h-v27-the-sources-of-saturation).

This constructs a null of the boundary on $A[17,27]$. On restricting through 20, the chosen null is represented by zero or by $x$, up to changes starting at 20. Indeed the only correction with earlier source was the chosen connecting class from 17. In the [relative connecting square](#h-c24-retaining-the-first-lift), keep the zero lift of $c$ through 20 before applying this null. The compatible lift $z$ on $B[18,28]$ satisfies
$$
 Hz=c\text{ on } C[17,27],\qquad z|_{[17,19]}=0
$$
where the second assertion uses the inclusion at the lower end and (B). At the lower end one may remove first boundaries when choosing lifts. Equivalently (B) is the vanishing of the image from $[18,20]$ through $[17,19]$. If a connecting change from 17 is needed, it extends on the whole tail and preserves the **absolute** Hopf image. Consequently in the absolute group we may use
$$
                   c|_{27}=Hz,\qquad z\text{ on }B[20,28]. \tag{C}
$$

<a id="h-at21-reduction-to-one-moore-product"></a>

### Reduction to one Moore product

For a lift from $Z_{20}$ through 28 the raw symbol is zero or 32. The [rank calculation at 20](#h-sat-restricting-farther-to-grade-19) uses only the tests through 25 for this bound. The unit 32 is the right product of $X_{19}[16]$. Take the lift $t$ of this unit of $X_{19}$ through 27 by [§57](math/57-moore/survival.md). The product $et$ lifts through 28 since its last obstruction vanishes on precomposition. Subtract it if necessary. Its stabilized Hopf image is $e\,\sigma Ht$ through 23, where $\sigma Ht$ starts at least at 18 and is defined through 24. Indeed retain $t$ through 26 as the image of a lift through 27, apply $H$ of shift $-1$, and stabilize. The [primary comparison](math/75-h/at21.py) kills the initial symbol at 18. To obtain a top factor starting at 20, use [the stable reduction from 18](#h-stable19). Its connecting changes preserve the absolute class. The residual symbol at 19, if present, can be subtracted through 23 by a lift with zero $\eta$ product through 23. Thus the product agrees through 23 with $e$ on a factor starting at 20.

For the remainder, [the reductions at 21 and 22](#h-v27-passing-to-a-relative-hopf-preimage) remove everything up to a single possible $Z_{22}[2]$. Subtract the [fixed representative](#h-v22) $z_*$ if that bit is present. There is then a lift from 23 through 28. Its stabilized Hopf image agrees through 23 with a right product on an input starting at 21 by [the Hopf reduction](#h-hopf24-the-stable-projection). In particular
$$
       \sigma c|_{23}=\epsilon\,\sigma Hz_*|_{23}+e u|_{23},
       \qquad u\text{ starting at 20},\qquad \epsilon\in\{0,1\}.
$$
Here $u$ is a stable class in stem 195. All displayed equalities at this point are absolute.

The [truncated Moore argument](#h-at22-truncating-the-moore-product) now applies. It permits a top factor starting at 20 by [the stable cone test](#h-eta20-the-cone-test). The bottom remains zero at 20. Consequently the product clears through 23. At 24 subtract the second images and the [corrected lift](#h-moore). The remaining lift through 33 has to start with the unique potential ninth source modulo the second image, since $S(195,34)[3]$ survives to page nine. This proves (A). For the statement about halves, apply the [relative doubling comparison](#h-v-stable-image-and-the-relative-comparison) with $Q(22;23,35;36)$ and Hopf target $Q(21;22,34;35)$.

<a id="h-at21-replay"></a>

### Replay

Run the following from the repository root.

    python3 -B math/75-h/at21.py

The signed check uses the original §45 chart with stems 184 through 209 and filtrations 14 through 22. It independently verifies that $X_{17}[98]$ lifts through 22 and that its right product, corrected by the same $W_{16}[2]$, has symbol $Z_{19}[6]$. This extra product is unnecessary for (B).

[Back to the proof index](#proof-index)

---

<a id="h-cuts"></a>

## Recovering the high rank from three Moore classes

Use the ordinary minimal tower, its comparison and convergence
hypotheses and the [endpoint theorem](math/73-doubles). Write
$A_j=\pi_{200}P_{\le j}$ with the **inclusive** last layer $j$.
Put $G=\pi_{200}(S^3)_{(2)}$, $T=F^{35}G=F^{38}G$, $W=F^{24}G=F^{30}G$,
$g=a+b$, and $B=2G$. Let $F^s A_j$ denote the kernel of restriction to
$A_{s-1}$. As in the [rank comparison](math/74-rank), put
$$
 h=\dim (W+B)/(T+B)=S_{30}+S_{32}+S_{34}.
$$
Here $S_t$ is one for a surviving dimension unused by doubles and
zero otherwise.

One can use a **single finite group** with no image correction to
recover the two multiplicities. In fact
$$
 \boxed{A_{35}\cong G\oplus (\mathbb Z/2)^3\oplus (\mathbb Z/4)^2,
 \qquad A_{36}\cong G\oplus (\mathbb Z/2)^7.}                    \tag{1}
$$
These are abstract isomorphisms. The natural maps out of $G$ kill $T$.
One can also use the image of the top pinch
$$
 \pi:A_{35}\longrightarrow[M,P_{\le35}],\qquad
 M=S^{199}\cup_2 e^{200},
$$
which has kernel $2A_{35}$ by the cofiber sequence. The smaller tests are
$$
 \boxed{\dim\pi F^{30} A_{35}=5+h,\qquad
        \dim\pi F^{34} A_{35}=3+S_{32}+S_{34}.}                \tag{2}
$$

In the second test there are two independent possible contributions
beyond the compulsory three. For a test with **no** compulsory
contribution take the following elements of $A_{35}$.

* Let $v$ be the image of the terminal symbol $X_{35}[21]$.
* Take $u$ from any relative lift of $X_{34}[6]$ through 37.
* Take $w$ from any relative lift of $X_{30}[3]$ through 37.

The lifts exist by [§52](math/52-high), [§51](math/51-tail) and
[§73](math/73-doubles). Then
$$
 \boxed{\begin{aligned}
 \dim\langle\pi u\rangle&=S_{34},\\
 \dim\langle\pi u,\pi v\rangle&=S_{32}+S_{34},\\
 \dim\langle\pi u,\pi v,\pi w\rangle&=h .
 \end{aligned}}                                                \tag{3}
$$
Using [rank one](math/74-global/rank-one.md) and the [late incoming bound](math/74-theory/a29.md),
$\pi u\ne0$ implies $g\ge28$. Also $\pi v\ne0$ alone implies $g\ge27$, $a\ge24$ and
$b\le4$, while $\pi v=0$ implies $S_{32}=0$ and $g\le32$.
These assertions include the case where $\pi v=\pi u\ne0$.
They follow from (3) and the [joint bounds](math/74-global).
The actual value of $\pi v$ has not been determined.

<a id="h-cuts-two-kinds-of-temporary-doubles"></a>

### Two kinds of temporary doubles

Write $I_j$ for the image of $G$ in $A_j$. By the
[projection theorem](math/51-tail#consequences), $I_{34}$ is the image of
$A_{36}$ and projection identifies $I_{36},I_{35},I_{34}$ with $G/T$.
The restriction $A_{36}\to A_{34}$ has kernel of length eight. Indeed in
each of $X_{35},X_{36}$ there are seven units, three incoming dimensions
and four outgoing dimensions, with no surviving class. For 35 the three
second images are $2,8,64$ in the original basis, and for 36 there are
two second images and one third image. These are the
[known counts](math/51-tail#the-two-fourth-differentials).
There is no first scalar differential. Thus
$$
 A_{36}=I_{36}\oplus F^{35}A_{36},
$$
and the second summand is elementary since the primary double on $X_{35}$
vanishes. This proves the second statement in (1) since $T$ is a split
involution.

For $A_{35}$, the kernel $K=F^{35}A_{35}$ is elementary of rank four
with representatives $1,4,16,32$ at $X_{35}$. The obstruction
$$
           A_{35}\longrightarrow Y_{36}
$$
has rank four. Its kernel $I_{35}+K$ equals the image from $A_{36}$
by the projection theorem and the vanishing first differential. Its
image has the following four generators, using
[§52](math/52-high#targets-through-grade-36),
[§62](math/62-lambda) and [§60](math/60-stable29).

| Class | Initial symbol | Obstruction in $Y_{36}$ |
|---|---|---|
| $a_1$ | $X_{34}[2]$ | $64$ |
| $a_2$ | $X_{33}[2]$ | $7$ modulo $64$ |
| $a_3$ | $X_{33}[128]$ | $128$ modulo $64$ |
| $a_4$ | $X_{29}[4]$ | bit $8$ nonzero |

Use the indicated relative lifts to define the four representatives.
The first three double to the terminal symbols $64,8,32$, respectively.
For the first one this is the primary $Sq^1$ column. For the next two,
the primary double out of 33 is zero. In the interval $[33,35]$ the
second obstruction of each input vanishes, and the direct $Sq^1$
coefficient across two layers is respectively $8,32$. To see this by
the Moore extension test, use the bottom input at 33 and zero on the
top there. Both first obstructions vanish. The second top obstruction
is the displayed operation on the bottom, as every input-output interval
is direct or empty. A change on the bottom at 34 adds at most $64$
by the primary column, and a top change at 34 has zero first scalar.
Equivalently use the upward closure of the single bottom input with
constant null on the top, since the primary column out of 33 into
$X_{34}$ vanishes. After passage to $A_{35}$ the vectors $64,8$
vanish and $32$ is nonzero. Therefore
$$
             2a_1=2a_2=0,\qquad 2a_3=X_{35}[32]\ne0.          \tag{4}
$$

For the fourth class keep **two layers of the obstruction together**.
Let
$$
        \partial:A_{35}\longrightarrow \pi_{199}P[36,37]
$$
be the connecting map. On the latter group the double of a class
with bottom $y\in Y_{36}$ lies in $Y_{37}$ and has symbol
$[8]\,y\,128$ by the primary column. The inclusion of $Y_{37}$ is
injective by minimality. In particular
$$
                         \partial(2a_4)=128 .                  \tag{5}
$$
On $K$ this same connecting map takes values in $Y_{37}$ and is the
second column. Its values on $1,4,16,32$ are $20,4,144,0$, so
$\partial v=128$ and its kernel on $K$ is spanned by $2a_3$.
The nonzero value in (5) shows that $2a_4$ is independent of
$I_{35}$ and $2a_3$. The latter is independent of $I_{35}$ by
projection to $A_{34}$. Also $2a_4\in I_{35}+K$ since it lifts
through 36. It starts above 29, so its $I_{35}$ component comes from
$W$, which is killed by two. Hence $4a_4=0$.

It follows that $A_{35}$ has exponent at most four and
$$
 \ell A_{35}=\ell G+7,\qquad
 2A_{35}=2I_{35}\oplus\langle 2a_3,2a_4\rangle .
$$
This proves the first statement in (1), and also shows that
$\pi$ on $I_{35}$ has kernel precisely $2I_{35}$.
The two extra doubles here need not reduce to two extra doubles
at the preceding stage.

<a id="h-cuts-the-rank-formulas"></a>

### The rank formulas

Under the inclusion of $G/T$ as $I_{35}$ followed by $\pi$, the
images of $W,F^{32}G,F^{34}G$ have dimensions
$h,S_{32}+S_{34},S_{34}$. The four temporary generators above
are independent modulo $I_{35}+K$, with initial grades $34,33,33,29$.
For $s=30,34$, the subgroup $F^s A_{35}$ is generated by
$F^s I_{35}$, $K$, and the temporary generators of initial grade at
least $s$. Indeed the four outgoing classes have independent
leading symbols modulo classes lifting through 36 and corrections
from larger grades. This follows also by counting the
outgoing ranks on the interval starting at $s$. Both extra doubles
belong to $F^{30} A_{35}$. In degree 30 there are three temporary
generators and four terminal units besides the actual image, giving
$h+3+4-2=5+h$.

By (5) the sum $2a_4+v$ belongs to $I_{35}+\langle 2a_3\rangle$.
Its projection through 32 is supported on grade 32, with test
$[5]=1$ before additional boundaries by the
[partial double calculation](math/52-middle). In particular it is
zero through 31 and spans the actual grade 32 if that grade is
nonzero. Thus $\pi v$ is the image of an actual class in $F^{32}G$
and spans the quotient of that image by the image of $F^{34}G$,
since there is no surviving grade 33. Both statements hold if this
quotient is zero. The same projection argument shows that $u,w$
are in $I_{35}+\langle 2a_3\rangle$, since their lifts through 37
make $\partial$ vanish. Their indicated symbols span the respective
quotients for $34,30$ when nonzero. This proves (3).

Finally the three independent contributions to $\pi F^{34}A_{35}$
in addition to $\pi u,\pi v$ are those of $a_1$ and the terminal
units $1,4$. The first has nonzero obstruction at 36, and the other
two have independent obstructions at 37 modulo $128$. These tests
annihilate doubles by (4) and (5), and annihilate $I_{35}$. They
account for all contributions since the remaining terminal units
are generated modulo them by $v$ and $2a_3$. This proves (2).

<a id="h-cuts-verification"></a>

### Verification

Run `python3 -B math/74-theory/cuts.py` from the repository root.
The [signed test](math/74-theory/cuts.hpp) uses the unmodified input and widths
of [§41](math/41-incoming37) for the primary columns, the two direct
secondary doubles and the second columns at 35. The four rank
inputs at $Y_{36}$ and the projection theorem are the results
linked above.

[Back to the proof index](#proof-index)

---

<a id="h-w"></a>

## An involutive source for the obstruction at 30

Use the hypotheses of [the simultaneous pinches](math/74-rank/joint.md)
and their [prefix test](math/74-rank/prefix.md). Put
$G_s=\pi_{200}T_{<s}$, with last layer $s-1$, and
$P_n=S^n\cup_2 e^{n+1}$. The three-sphere group is $G$, and
$W=F^{30}G$. Write $w$ for an actual lift of $X_{30}[3]$ as
in [the test through 35](#h-cuts).
Then $S_{30}$ is the rank of $w$ modulo $2G+F^{32}G$.

There is a restriction on the source of the extra rank $A_{30}$.
If $S_{30}=0$ then some $u\in G_{30}$ satisfies
$$
                2u=0,\qquad \delta_{30}u=Y_{30}[3].
$$
Here $\delta_{30}$ is the obstruction to lifting through 30.
This includes the case where $w$ vanishes on the associated graded.
In particular an extra incoming rank at 30 with no such involutive
source forces $S_{30}=1$.

For the defects and the sum of the three pinch ranks in
[the rank identity](math/74-rank/joint.md#comparing-the-three-images),
this implies
$$
 \boxed{\Delta_1\le A_{29}+A_{30}S_{30},\qquad
            25+\tau\le a+b\le 27+\tau+S_{30}.}
$$
Thus $t_{31}=0$ forces $a+b\le29$, and $\tau=0$ leaves at most
13 pairs. These necessary conditions alone leave all 40 pairs
when the pinch ranks are unspecified.

<a id="h-w-dualizing-the-moore-comparison-on-its-parameter"></a>

### Dualizing the Moore comparison on its parameter

Use the [filtered Moore lift](math/prime2-dec20/powerlift#a-moore-parameter-on-the-input)
of $R$ and the [ordinary transfer](math/55-joint21/power.md#transferring-the-moore-lift).
Write $M$ for the mod-two Moore spectrum. For high $n$, applying
that lift to a map with source $P_n$ gives a map with source
$P_{n-2}\wedge P_1$, stably $\Sigma^{n-1}(M\wedge M)$.
Indeed in the accelerated construction the parameter of the map
$\Omega A\to\operatorname{Map}_*(P_1,B)$ is $P_{n-2}$.
Precompose the result with
$$
                 S^n\longrightarrow P_{n-2}\wedge P_1
$$
given by the suspended coevaluation for $DM\simeq\Sigma^{-1}M$.
This stable map is realized in the indicated dimensions by the
stable range. Denote the resulting operation from Moore source
$P_n$ to sphere source $S^n$ by $L$. It preserves the filtration.

Let $p:P_n\to S^{n+1}$ be the pinch and $i:S^n\to P_n$ the
inclusion. Then
$$
                   L p^*=R.
$$
In fact after the pinch on the old Moore factor the coevaluation
gives the bottom inclusion $S^n\to P_n$ of the new factor.
It is nonzero on degree-$n$ mod-two homology since coevaluation
pairs the bottom and top cells in both orders. This specifies the
map since $\pi_n P_n=\mathbb Z/2$. The bottom restriction of the
comparison is $R$. This argument also works on relative fibres
and their primary maps. No choice of the top part of the
comparison enters the formula.

Write $I_j(K)$ for the image through layer $j$ of maps from $K$
defined through $j+1$. The operation $L$ transfers on these groups
by the same page-two comparison for Moore and sphere sources.
It commutes with the shifted doubling operation
$I_j(K)\to I_{j+1}(K)$ which doubles a lift through $j+1$.
Indeed the lift is unique up to a final elementary layer and
its double always lifts one step farther. This defines a natural
map of image groups across the comparison, as in
[the finite argument](math/74-theory/finite.md#what-passes-through-the-ordinary-comparisons).
For $m$ on $P_n$ retained through $j$, write $x=i^*m$.
In $I_{j+1}(S^n)$ we have
$$
              2\widetilde{L m}
               =L(2\widetilde m)=L p^*(e x)
               =R(e x)=2\widetilde x ,
$$
where tildes denote lifts. The middle identity is the Moore
formula $2\,1_{P_n}=i\eta p$ in the stable range. Right composition
by $\eta$ is the operation $e$ on image groups shifted up by one.
The last equality is [the shifted power identity](math/74-rank/joint.md#finite-doubles-through-27).
In particular the double vanishes since $\widetilde x$ can be
chosen to extend over $P_n$.

<a id="h-w-applying-the-operation-to-an-obstruction"></a>

### Applying the operation to an obstruction

In any of these image groups one may take the obstruction of a
lift through $j+1$ on layer $j+2$, modulo first boundaries.
It is a first cycle by the connecting lift into the tail. A
change in the final lift contributes just a first boundary. Hence
this operation is natural under $L$ and transfers across the same
page-two comparisons. For a sphere source in the minimal tower
the first boundary is zero.

If $S_{30}=0$, the [Moore characterization](math/74-rank/flags.md#why-the-finite-condition-suffices)
gives a map on $P_{200}$ through 29 with upper obstruction
$X_{30}[3]$ and bottom obstruction zero. One can take the
indicated upper symbol exactly, since the ordinary incoming
directions may be supplied by changing the null. In the boundary
case the whole map can be taken to be pulled back along the pinch.
Retain it through 28 and apply $L$. Any lift $u$ through 29 of the
result has zero double by the preceding formula. Its obstruction
at 30 is the primary $L$ on a pure top, hence
$$
           R X_{30}[3]=Y_{30}[3]
$$
by [the primary comparison](math/56-reserve). This proves the
involutive-source assertion.

<a id="h-w-consequences-for-the-earlier-doubles"></a>

### Consequences for the earlier doubles

Let $C$ be the quotient of the restriction images of $G_{28}$
and $G_{32}$ through 19, in that order. By the
[count of crossings](math/74-rank/prefix.md#earlier-projection),
$$
                 \ell C\le A_{28}+A_{29}+A_{30}-z_{23}.
$$
Recall that $\Delta_1$ counts doubles of $G_{28}$ which are
actual images, modulo projected doubles of $G_{32}$. Choose
halves of representatives of a basis of this quotient. Their
binary sums have distinct projections in $C$. Indeed, if a sum
is zero in $C$, subtract a class from $G_{32}$ to make the half
start at 20. Its double then vanishes through 22 by
[the prefix test](math/74-rank/prefix.md#vanishing) and $eR=2$.
That double is still an actual image. The only later possible
symbol for a double through 27 is terminal and disjoint from
the actual image, so the double is zero.

If $A_{28}=1$ there is a further direction in $C$ detected by
the test $[6]$ on the obstruction at $Y_{28}$. The chosen halves
have zero test by [the relative calculation](math/74-rank/relative.md#reading-the-two-ranks).
This test is insensitive to changing the restriction above 19,
by [the two tests at 28](math/60-targets15#why-grade-18-lifts-one-step-farther).

Suppose now $S_{30}=0$ and $z_{23}=0$. The class $u$ just
constructed gives a nonzero element of $C$. Otherwise subtracting
a class from $G_{32}$ would produce the same obstruction at 30
from a source starting at 20. These sources cannot contribute
bit 1 there. Indeed grade 20 is exhausted through 27, grade 21
has zero ninth column, grade 22 is exhausted through 28,
grade 23 has loss $z_{23}$, and the
[projection from later sources](math/70-grade21#the-common-projection-at-26-and-30)
is zero. This direction has zero test at 28 and its double
vanishes through 27. Consequently the binary sums considered
above remain distinct on adjoining this direction. To check a
relation, first apply the test at 28, then the same argument
with the projected doubles, and finally use nonvanishing of
the projection of $u$.

Thus when $S_{30}=0$ we have $\Delta_1\le A_{29}$, also when
$z_{23}=1$ by the original count. When $S_{30}=1$ retain
the prefix bound. This gives the first inequality asserted
above. Substitution in
$$
     28+\tau-(a+b)=(1-\Delta_0)+(A_{29}+A_{30}-\Delta_1)
$$
using $A_{30}\ge1-S_{30}$ and $\Delta_0\le1$ gives the upper
bound. For $t_{31}=0$ the [joint test](math/74-rank/joint.md#integer-projection)
gives $S_{30}=0$ and $h\le1$, so $\tau\le2$.

<a id="h-w-replay"></a>

### Replay

Run the [integer check](math/75-h/w.py) from the repository root with
assertions enabled.

    python3 -B math/75-h/w.py

This leaves 1,366 rows in the [joint enumeration](math/74-rank/joint.py).
For $t_{31}=0,1,2$ the projected pair counts become $21,28,27$.
For $\tau=0,1,2,3,4,5$ they become $13,18,19,17,11,8$.

[Back to the proof index](#proof-index)

---

<a id="h-wlift"></a>

## A Moore source representing the two consecutive tests

Use the ordinary minimal tower of the three-sphere with the hypotheses of
[§52](math/52-middle) and [§73](math/73-doubles). Write $P[i,j]$ for its
relative interval, $A_j(n)$ for the absolute stage group through $j$ in
degree $n$, and $U,T,Y,X,Z$ for the layers in degrees 197 through 201.
Write $M=S^{198}\cup_2e^{199}$, $i$ for its bottom inclusion and
$f:S^{200}\to M$ for a coextension of $\eta$. There are two products
of a map $m:M\to P[27,31]$,
$$
                    x=m f,\qquad y=(m i)\eta .
$$
The two coordinates
$$
     a=[8]T_{27},\qquad b=[1]T_{28}
$$
of the bottom are defined on every such map, and each pair of bits is
attained. In the absolute tower both products vanish through 28.
Their representatives at 29 modulo the known boundaries are
$$
                  (a+b)X_{29}[4],\qquad(a+b)Y_{29}[4].
$$
When $a=b$, their representatives through 30 are
$$
            \boxed{x=aX_{30}[3],\qquad y=aY_{30}[3].}             \tag{1}
$$
In particular the two tests at 30 can be made using products of a
**single map**, even if one or both of the displayed symbols are
incoming. Any $m$ extending through 35 must have $a=b$.

<a id="h-wlift-realizing-the-points"></a>

### Realizing the points

For $a=1$ prescribe
$$
             T_{27}[8],\quad bT_{28}[1],\quad Y_{27}[8]
$$
with the third on the top cell. The only possible obstructions through
31 in the upward closure are on the top cell, at $T_{31}$. The
columns from $T_{27}[8]$ and $Y_{27}[8]$ on units 1 and 2 are both 3,
and cancel. The only remaining outputs are 16 and 32. On these two
bits the corrections $T_{29}[2], T_{30}[8]$ give the two unit
vectors. Their earlier obstructions vanish as well. This constructs
both maps. The other two pairs follow by addition.

The [signed check](math/75-h/wlift.hpp) verifies that the inputs and reached
outputs separately form antichains with all intervals across direct
or empty. For the top obstruction the contributions are $Sq^1$ on
the bottom and the scalar on the top. Thus the table gives lifts
in the upward closure by the
[direct construction](math/60-incoming32#direct-columns-and-partial-lifts).

<a id="h-wlift-computing-the-two-products"></a>

### Computing the two products

For an arbitrary $m$, the following rows force the indicated
relations in order. At each row we have discarded the inputs
previously shown to vanish.

| Obstruction | Sum of input bits |
|---|---|
| $U_{29}[8]$ | $[4]T_{27}$ |
| $U_{30}[1]$ | $[1]T_{27}$ |
| $U_{31}[1]$ | $[2]T_{28}$ |
| $U_{31}[4]$ | $[1]T_{29}$ |
| $T_{31}[1]$ | $[8]T_{27}+[8]Y_{27}$ |

In particular the top has $[8]Y_{27}=a$. There is no predecessor
of $T_{28}[1]$ among the inputs, so $b$ is additive without a choice
of representative.

Use the cone of $\eta$ on the bottom map. In the projection through
30, only $T_{27}[8]$ and $T_{28}[1]$ give bit 4 at $Y_{29}$, and
the former gives 3 at $Y_{30}$. All other outputs are confined to
$Y_{29}[8],Y_{30}[16]$. There is a [second image](math/73-doubles)
on each, from $X_{27}[16],X_{28}[4]$ respectively. A connecting
representative removing 8 cannot change the bit 1 test at 30 by
[§70](math/70-grade21#the-common-projection-at-26-and-30). The raw
symbol there on a lift through 33 is in $\langle3,16\rangle$.
Equivalently the direct column on $X_{27}[16]$ through 30 has
only the output $Y_{29}[8]$.

For $x$ use the cone of $f$, with the top null represented by
auxiliary inputs in $Z$. The contributions from the two Moore
cells are the second Milnor coefficient in degree three and the
$Sq^2$ coefficient respectively. Indeed $Sq^2 Sq^1$ reaches
the last cell from the bottom while $Sq^3$ does not, as in
[the earlier coextension](math/74-global/lift.md#matching-the-lift-through-the-next-layer).
The following are all nonzero columns on the projection, using
scalars for the four auxiliary inputs. At 30 only the units 1, 2
and 8 are tested.

| Input | $X_{28}$ | $X_{29}$ | $X_{30}$ tested part |
|---|---:|---:|---:|
| $T_{27}[2]$ | 2 | 18 | 0 |
| $T_{27}[8]$ | 0 | 8 | 2 |
| $T_{28}[1]$ | 0 | 4 | 0 |
| $T_{28}[4], T_{28}[8], Y_{27}[2]$, each | 0 | 8 | 2 |
| $Y_{27}[4]$ | 8 | 0 | 0 |
| $Y_{27}[8]$ | 0 | 4 | 3 |
| $Y_{28}[8]$ | 0 | 16 | 0 |
| $Z_{25}[8]$ | 10 | 18 | 0 |
| $Z_{26}[1]$ | 2 | 2 | 0 |
| $Z_{27}[1]$ | 0 | 8 | 2 |
| $Z_{26}[2]$ | 0 | 16 | 0 |

Eliminate $X_{28}[8]$ then $X_{28}[2]$ with the first two auxiliary
rows. This also clears $X_{29}[2]$. Use the remaining rows to clear
$X_{29}[8]$ and $X_{29}[16]$. This leaves $a+b$ on $X_{29}[4]$.
When that vanishes, the equal columns to $X_{29}[8]$ and
$X_{30}[2]$ on all inputs other than $Y_{27}[8]$ leave the
tested part $a\cdot3$ at 30. The four omitted bits there are
[known boundaries](math/70-grade21#the-same-coefficient-at-the-incoming-test-at-30).

In both tables the contributing inputs have no predecessors among
the allowed inputs, including all later corrections, and all
reached outputs are incomparable in the tested projection.
All intervals used across are direct or empty. As in
[the product calculation of §73](math/73-doubles#the-test-for-every-lift-from-28),
one keeps the prescribed map on the initial cells and computes
the obstruction on the last cell, projecting to the downward
closure of the indicated tests. The auxiliary inputs are free
to specify there and no earlier obstructions remain. Thus the
same choice of input projections computes all the displayed
outputs for a given lift.

Finally $f$ is zero in reduced cohomology. If $m$ extends through
35, the obstruction to extending it to 36 therefore pulls back
to zero along $f$. The resulting $x$ lifts through 36. This
excludes $a+b=1$ by [the nonzero seventh differential](math/60-stable29).

<a id="h-wlift-verification"></a>

### Verification

Run `python3 -B math/75-h/wlift.py` from the repository root. The
[driver](math/75-h/wlift.py) uses the original ordinary basis, signed widths
and chart input of [§52](math/52-middle/replay.py).

[Back to the proof index](#proof-index)

---

<a id="h-adj199"></a>

## Doubles in degree 199 through layer 35

Write $A_s(n)$ for the ordinary group in degree $n$ through layer $s$
inclusive, $I_s(n)$ for the image from the next layer, and $Y_s,X_s$
for the layers in degrees 199 and 200. Use the hypotheses of the
[finite matching theorem](math/74-theory/matching.md),
the [low product table](math/74-theory/r21.md) and the
[global count](math/74-global). Put $G=\pi_{200}(S^3)_{(2)}$,
$W=F^{30}G$ and $Y=A_{35}(199)$. Denote by $R_{35}$ the composite
of $R$ on actual groups with projection through 35.

The degree-199 summand in the [matching bound](math/74-theory/matching.md#all-adjacent-doubles-lift-at-the-late-cuts)
vanishes already at the earlier cutoff $a=23$. More precisely,
$$
 \boxed{2F^{22}Y=0,\qquad 2F^{19}Y\subseteq R_{35} W,
        \qquad R_{35}F^{32}G=0.}                              \tag{1}
$$
In particular $2F^{19}Y$ has dimension at most $S_{30}$. If $h=0$
then the entire subgroup $F^{19}Y$ is elementary. A nonzero double
here requires
$$
 \boxed{S_{30}=1,\qquad
         A_{30}=0\quad\text{or}\quad
        (A_{30}=1,\ A_{32}=0,\ i_{34}=1).}                   \tag{2}
$$
These conditions give $g\ge27$, $a\ge25$ and $b\le4$.
The argument gives no positive lower bound on this doubling rank.
The vanishing for $F^{22}$ is independent of the low product table.

<a id="h-adj199-the-image-under-the-right-hopf-product"></a>

### The image under the right Hopf product

For $y\in Y$ put $e y\in I_{35}(200)$ by precomposing with $\eta$.
The image lies in $I_{35}$ because the obstruction on the next single
layer pulls back to zero. Equivalently this is the shifted product
of the projection of $y$ in $I_{34}(199)$. On these image groups
$$
                         2y=R(e y)
$$
by the [finite power formula](math/74-theory/matching.md#products-on-the-image-groups),
including at the last layer. We claim
$$
       e F^{22}Y\subseteq F^{32} I_{35}(200),\qquad
       e F^{19}Y\subseteq F^{24} I_{35}(200).                 \tag{3}
$$

For the first inclusion the [short cycle bounds](math/74-rank/prefix.md#vanishing)
and their saturation remove every bottom symbol through 27.
At 28 remove the three incoming directions $1,8,16$.
The [joint table of §73](math/73-doubles#the-test-for-every-lift-from-28)
cancels the product through 31 for every remaining bottom, allowing
all later corrections. This only uses the given partial lift.

For the second inclusion it is enough to work through 23.
At $Y_{20}$ the raw bound of two holds through 22 and is
[attained by incoming images](math/60-targets15#why-grade-18-lifts-one-step-farther).
Thus any difference starting at 20 and lifting through 26 can be
moved to 21. For a difference lifting through 26 we use only the
early part of the [right product calculation](math/74-theory/r21.md#the-early-columns-and-the-right-product).
In detail, the first five tests there give $[1]y_{21}=0$ and
$[1]y_{22}=[4]y_{22}=0$. The product through 22 is zero.
With zero initial auxiliary input, the only possible symbol at
23 is $[16]y_{22}$ times $X_{23}[16]$, by the first row of the
product table. The two corrections at 24 in that table cannot affect
an earlier output. This last symbol is a third boundary from
$Z_{20}[8]$ by [§54](math/54-grade23#what-has-to-be-ruled-out).
In particular this part does not use the longer Moore tests or
their unknown coefficients.

At 19 the [two-dimensional raw bound through 23](math/60-targets15#why-grade-18-lifts-one-step-farther)
is attained by the boundary 8 and the symbol $23+\epsilon 8$ of
$R x$, where $x$ starts on $X_{19}[16]$ and lifts through 27
by [§57](math/57-moore/survival.md). Here we take the image of
$x$ through 26 before applying $R$, which suffices for the
difference just considered. The primary symbol is read modulo
incoming images, so these subtractions work in the absolute
group, even if the given $y$ was zero there.

It remains to check $e R x=2x=0$ through 23. Take the lift of
$x$ through 27. Its double through 20 vanishes with a null
starting at 19, since the primary $Sq^1$ out of $X_{19}$ is
zero. In particular the top at 14 of this Moore extension is
zero. By [§67](math/67-chi) its next obstruction has equal bits
16 and 32. The symbol lifts through 27 since the double does.
The [raw calculation at 21](math/64-eta21#the-correction-in-grade-22)
leaves only the line of 18 for a lift through 28. This applies
here because the double automatically lifts through 28, and its
chosen null through 20 is unchanged. Thus the symbol vanishes.
The remaining layers 22 and 23 of a double with this much lift
are excluded by the [finite endpoint argument](math/74-rank/joint.md#finite-doubles-through-27).
This proves (3).

<a id="h-adj199-removing-the-terminal-ambiguity"></a>

### Removing the terminal ambiguity

Take either $s=32$ or $s=24$ in (3). The projection of $e y$
through 34 lifts through 36, hence agrees with an actual class
$w\in F^sG$ by the [late cutoff comparison](#h-cuts-two-kinds-of-temporary-doubles).
Naturality gives equality of $2y$ and $R_{35}w$ through 34.
Both are projections of actual classes by [finite matching](math/74-theory/matching.md#all-adjacent-doubles-lift-at-the-late-cuts).
They therefore agree through 35 since the second images
[exhaust the raw cycles at $Y_{35}$](math/52-high#targets-through-grade-36).
Also $F^{24}G=W$ by [§73](math/73-doubles#candidate-list).

On $F^{32}G$ the primary $R$ misses bit 2 at $Y_{32}$ by the
[product annihilators](math/74-rank/products.md#rank-and-quotient).
The [second kernel there](math/52-high#a-boundary-at-32-forces-one-at-34)
is generated by $1,12,6$ with $1,12$ already incoming.
The remaining raw cycles at 33 through 35 are all incoming by
the [adjacent count](math/74-outgoing#counting-the-dimensions).
This proves (1). Since there is no surviving layer 31, only the
class at 30 can contribute to $R_{35}W$. A double there contributes
nothing as $R$ kills doubles. This gives the bound by $S_{30}$.

<a id="h-adj199-the-two-possibilities-for-the-image"></a>

### The two possibilities for the image

Choose $w$ to be an actual lift of $X_{30}[3]$.
If $A_{30}=0$, $R w$ is nonzero already at 30 by the
[primary test](math/56-reserve). If $A_{30}=1$, remove its symbol
at 30 and all of 31 using incoming images. A nonzero value of
$R_{35}w$ now requires the symbol $Y_{32}[6]$ modulo $1,12$, so
$A_{32}=0$. Its right product has the test of $X_{34}[6]$
by [§52](math/52-high#a-boundary-at-32-forces-one-at-34).
But $e R w=2w=0$ by [§73](math/73-doubles), so $i_{34}=1$.
This proves (2).

When $A_{30}=0$ the rank can be read through 30. For $19\le t\le22$
consider the rank of the composite
$$
 F^tY\longrightarrow I_{29}(199)
       \xrightarrow{e} I_{30}(200).
$$
It equals $\dim 2F^tY$. Indeed the projection of $e y$ through 30
determines $2y$ by (1) and the terminal argument, and a nonzero
projection gives the nonzero $R$ test at 30. Thus this test uses
only classes known to extend through 35 on the source side.

Finally $S_{30}=1$ and either alternative in (2) give $S\ge1$
and $U\le3$. Also $2+i_{32}+i_{34}-U\ge1$ since one of
$A_{30}$ and $A_{32}$ vanishes and $A_{29}\le i_{32}$.
The [rank-one identities](math/74-global/count40.md#necessary-bounds)
give the inequalities on $g,a,b$ above. The
[integer check](math/75-h/adj199.py) finds 26 of the 40 pairs under (2),
of which 17 also allow the second alternative.
These are conditional counts in the integer model.

Run `python3 -B math/75-h/adj199.py` from the repository root.

[Back to the proof index](#proof-index)

---

<a id="h-adj201"></a>

## Doubles in degree 201 through layer 36

Use $A_s(n)$ for the ordinary degree-$n$ group through layer $s$,
$I_s(n)$ for its image from the next layer and $F^a$ for the kernel
of restriction through $a-1$. Use the hypotheses and products of
[finite matching](math/74-theory/matching.md) and the signed tower
hypotheses of [§41](math/41-incoming37). Write $X,Z,W$ for layers in
degrees $200,201,202$ in the original minimal basis.

The right product by $\eta$ and the finite doubling map satisfy
$$
 \boxed{e F^{24} I_{35}(200)=0\text{ in }A_{36}(201),
            \qquad 2 F^{23} A_{36}(201)=0.}                   \tag{1}
$$
Together with the [degree-199 result](#h-adj199) this gives
$m_a=0$ for $a\ge23$ in the
[matching bound](math/74-theory/matching.md#all-adjacent-doubles-lift-at-the-late-cuts),
independently of the three possible unused high ranks comprising $h$.

By the [finite power formula](math/74-theory/matching.md#products-on-the-image-groups),
$2z=e R(z|_{35})$ for $z\in A_{36}(201)$, and $R$ preserves the
filtration. For $z$ starting at 23 the
[raw third kernel](math/60-incoming32#direct-columns-and-partial-lifts)
in $Z_{23}$ is spanned by $2,8,32$. Their primary $R$ columns at
$X_{23}$ are $0,0,16$, respectively. The last is the
[third boundary](math/54-grade23#what-has-to-be-ruled-out) from
$Z_{20}[8]$. Consequently $R(z|_{35})$ starts at 24 in the
absolute group, reducing the second assertion to the first.

By the [late projection theorem](#h-cuts-two-kinds-of-temporary-doubles)
an element of $F^{24} I_{35}(200)$ agrees through 34 with an
actual class $x\in F^{24}\pi_{200}(S^3)_{(2)}$. The difference
starts at 35. Its right product through 36 is zero because the
primary $Sq^2$ column from every unit of $X_{35}$ is zero.
By [§73](math/73-doubles#candidate-list) the class $x$ starts at
30. Choose a relative lift from 30 with symbol zero or $X_{30}[3]$
by the [four known incoming directions](math/52-middle#the-next-possible-start).

<a id="h-adj201-the-late-raw-cycles"></a>

### The late raw cycles

A symbol of an actual class relative to the start at its layer
is called a raw cycle, including symbols which are zero absolutely.
The following bounds use only incoming sources at 31 or later.
Subtracting their connecting representatives allows us to change
a null while keeping its restriction through 30.

* At $Z_{33}$ the [second kernel](math/41-incoming37#two-classes-on-page-three-one-on-page-four)
  is spanned by $7,32,56$. The last is the second image of
  $W_{31}[4]$. The third test on bit 32 at $X_{36}$ takes value
  one on $Z_{33}[32]$ and zero on $7$, with the second images
  at $X_{36}$ spanned by $4,16$. By [§41](math/41-incoming37)
  the class of $7$ has nonzero fourth differential. Hence the
  raw cycles are exhausted by $56$.
* At $Z_{34}$ the second kernel is spanned by $2,8,16,32$.
  The first is the second image of $W_{32}[4]$. The classes
  $W_{31}[8],W_{31}[16],W_{31}[32]$ have second column zero
  and third columns $8,32,48$ modulo $2$. These exhaust the kernel.
* In $Z_{35}$ the second kernel omits bits $4,16$. On the remaining
  units the third test at $X_{38}$ with mask $66$ reads bit $128$.
  It kills the second images from $Z_{36}$. Thus a raw cycle belongs
  to $\langle1,2,8,32,64,256\rangle$. The last four units are
  [second and third images](math/74-theory/right34.hpp) from
  $W_{33}[2],W_{33}[8],W_{33}[16]$ and $W_{32}[12]$, taking
  the third modulo the second images. Only the projection to
  bits $1,2$ needs a product test.
* At $Z_{36}$ the two output bits $2,64$ at $X_{38}$ each read
  the first input bit. Also $Z_{36}[16]$ has nonzero second
  column by the [bit 32 test](math/74-theory/cuts.hpp).
  Thus the second kernel has dimension at most three. The two
  second images $4,22$ from $W_{34}[16],W_{34}[2]$ and the
  third image $24$ from $W_{33}[64]$ exhaust it.

The extra third tests here on individual units use direct or
empty scalar intervals with second column zero on the input, by
[spherical evaluation](math/23-prime2-compression/compression.md#spherical-evaluation).
The third test at $Z_{35}$ extends by linearity on the second
kernel since each of its displayed units is a second cycle.

<a id="h-adj201-one-common-boundary-projection"></a>

### One common boundary projection

Use the cone $S^{200}\cup_\eta e^{202}$, keeping the chosen bottom
$x$ and taking auxiliary coordinate zero at $W_{30}$. The allowed
$X_{30}$ units do not reach $Z_{31}$ or $Z_{32}$, and no unit of
$X_{31}$ reaches $Z_{32}$. Thus there is a null for $e x$ through
32 with this initial auxiliary coordinate. For instance, take the
upward closure of the allowed bottom units and all subsequent
bottom coordinates, and extend the auxiliary lift there through 32.
There is no top obstruction group there in those layers.

The symbol at 33 of $e x$ is a raw cycle since the bottom class
is actual. Cancel it by the incoming representative above and do
the same at 34. In cone language this changes the chosen null
by auxiliary classes starting at 31 or later. This is possible
because a connecting representative is precisely the change of
symbol given by altering the previous null by its source. The
product at 35 in this new choice of null is again a raw cycle.

Project to $Z_{35}[1],Z_{35}[2]$. Allow both initial bottom units
and **all** $X_s,W_s$ inputs for $31\le s\le34$. Of these only
$$
                   X_{32}[1],\quad W_{31}[32],\quad W_{32}[1]
$$
reach either output. They are incomparable, and every interval to
the two outputs is direct. Thus the
[common projection argument](math/42-two-obstructions#why-the-tests-apply-to-a-lift)
gives the sum of the corresponding columns on those inputs,
using $Sq^2$ from the bottom and the scalar from the auxiliary.
Indeed projecting to the downward closure of the two tests,
one can null outside the upward closure of the allowed inputs.
The initial excluded inputs are zero by choice, and at later
layers all discarded factors have zero group of maps from the
cone. The intersection has only the three input and two output
cells. In particular the two tests use the same input coefficients.

All three columns are the **same** pair $(q,1)$ in the signed
calculation. We need no value for $q$. Since $W_{32}[1]$ has
zero second column, its third image gives precisely this projection
modulo second images. Subtract this connecting class if necessary,
then remove $8,32,64,256$ using the other incoming representatives.
This cancels the product through 35. Its symbol at 36 must again be
a raw cycle, hence is incoming. This proves (1).

<a id="h-adj201-verification"></a>

### Verification

Run `python3 -B math/75-h/adj201.py` at the repository root.
The driver checks $R$ using the [primary comparison](math/60-targets15/upper.py).
The bit 32 test at $X_{38}$ runs in `python3 -B math/74-theory/cuts.py`.
The [checker](math/75-h/adj201.hpp) uses the [primary strip of §49](math/49-targets)
with no ordinary differential chart. The previously used third
boundary on $W_{32}[12]$ can be checked with
`python3 -B math/74-theory/right34signed.py` and the fourth
differential from $Z_{33}[7]$ with
`python3 -B math/41-incoming37/verify.py`.

[Back to the proof index](#proof-index)

---

<a id="h-adjhopf"></a>

## Stabilizing the finite operation R

Use the [accelerated sequence](math/74-theory/finite.md), the comparison
$c$ of the [finite power formula](math/74-theory/power.md) and the
[weighted collection argument](math/74-rank/correction.md). Write
$H_j$ for the second James–Hopf map on loops of the $(j+1)$-sphere.
We use $Q^m[a,b]$ for the relative accelerated group on the looped
$m$-sphere from $a$ through $b$ inclusive. Write $\sigma$ for
sufficiently many suspensions in any of the fixed finite ranges below.

For $y$ starting in layer $a$ of the three-sphere, the two operations
$$
                \sigma R y,\qquad e\sigma H_2 y
$$
agree **after enlarging the relative interval to start at $a-2$**
and dropping two layers at its upper end. This uses $R$ transported
back along $c$ on the [positive-gap images](math/66-hidden19#retaining-three-layers).
We give details with the two ends tracked separately.

<a id="h-adjhopf-insertion-of-the-quaternionic-hopf-map"></a>

### Insertion of the quaternionic Hopf map

Write $A:Q^7_s\to Q^4_{s+1}$ for the free extension of the adjoint
of $\nu_4:S^7\to S^4$, lifted to weight two. Its leading symbol
is $\lambda_3$ by Hopf invariant one. Thus $U=H_3 A$ is an
equivalence on layers and stages. We claim on homotopy groups
including relative intervals that
$$
                      U=1+B H_6,                              \tag{1}
$$
where $B:Q^{13}_{s-1}\to Q^7_s$ is the free extension of the adjoint
of a suspension $E f$ for some $f:S^{12}\to S^6$, lifted to weight
two. Orient $A$ so the identity term has positive sign.

Here is the verification of the change in dimensions from the
[three-colour proof](math/74-rank/correction.md#the-three-colours-in-the-hopf-insertion).
With $L,R$ of degree three and $C=[L,R]$, the three inputs on
the generating six-sphere are $\nu_L,\nu_R,C$. This is the Hilton
formula for pinch after $\nu_4$, since the only mixed term is the
first bracket with Hopf invariant one. All identities on $S^{3k}$
lift in weight $k$ by the dimension estimate (3) there with $d=3$.

The projection lemma there applies to brackets of length $l\ge3$
with sphere coefficients $S^{3k}\to S^{3l}$. Indeed the parity of
the generators is the same. The exceptional square $[C,C]$ now
vanishes by the multiplication on $S^7$. Lifting a coefficient
to weight $\lceil k/l\rceil$ uses the same estimate with $d=3l$.
For the bracket of $\nu_L,\nu_R$ the adjoint decomposition in
$\pi_{13}(S^4\vee S^4)$ uses mixed lengths two through four.
The length-two coefficient in $\pi_{13}S^7$ is a suspension,
since its EHP obstruction is in $\pi_{13}S^{13}$ and the source
is finite. The length-three coefficients in $\pi_{13}S^{10}$
and length-four degrees are suspensions as well. Bracketing one
of $\nu_L,\nu_R$ with a word of length $l\ge2$ first uses the
universal bracket in $\pi_{3l+7}(S^4\vee S^{3l+1})$. The mixed
coefficients have targets $S^{3l+4},S^{3l+7}$ and are suspensions.
Thus this bracket only introduces lengths at least $l+1$.
Bracketing words with sphere coefficients smashes those coefficients.

Consequently all mixed inputs except the bracket of the two Hopf
maps project to zero on free extension by the same descending
induction as in that proof. Its length-two summand is $C f$,
giving exactly $B H_6$. The dimension estimate with $d=6$
makes the weight-two lift of the letter for $B$ unique up to
homotopy. In particular after forgetting its shift it is the
ordinary free map $F(f)$. This proves (1).

<a id="h-adjhopf-the-correction-disappears-on-stabilization"></a>

### The correction disappears on stabilization

For a relative interval $I=[i,j]$ let $I-k=[i-k,j-k]$. An equality
on a larger interval can always be read on a shifted interval by
enlarging at the lower end and projecting at the upper end.
In particular a free map of shift one becomes its unshifted
version this way. All such homotopies may be chosen before passing
to a finite cutoff.

Let $D:Q^5(I-1)\to Q^4(I)$ be the free extension on a weight-two
lift of $\eta_3:S^4\to S^3\subset F(S^3)$. For $z$ in $Q^5(I-1)$
put
$$
                  b=U^{-1} H_3 D z\quad\text{in }Q^7(I-1).
$$
We suppress homotopy degrees. On $I-2$ we have
$$
                U b=F(\eta_3\wedge\eta_3) H_4 z=:b'.
$$
Indeed $H_j$ on the unshifted free maps is natural for the
corresponding smash of the letter map. On $I-3$ this gives
$$
              H_6 b'=F(\eta_3^{\wedge4})H_8 H_4 z=0 .
$$
The smash $S^{16}\to S^{12}$ vanishes since it is in stable
stem four. Its based null extends freely with weight one.
Now (1) gives $U b'=b'$ on $I-2$, so already $b=b'$ there.
Dropping the shift of $A$ and stabilizing therefore gives
$$
                   \sigma A b=\nu\eta^2\sigma H_4 z=0
                        \quad\text{on }I-2,
$$
using stable stem five. Both low vanishings also follow from
the empty positive-stem columns in the ordinary stable second page.

For these uses of suspension, a free extension on a sphere letter
acts after stabilizing and forgetting positive shifts by the
stable homotopy class of the adjoint letter. Indeed the iterated
suspension is obtained by putting the suspension parameters on
each output letter. On the generating sphere this represents
the suspension of the adjoint. For sufficiently many parameters
one can represent the same map by the stable element acting on
parameters alone, leaving the input letter unchanged. A based
homotopy on the generator extends freely, respecting weight one.
This argument also proves the assertion for a stable zero.

<a id="h-adjhopf-returning-along-the-comparison"></a>

### Returning along the comparison

Write $d:Q^4\to B'$ for the free extension of the bottom class
on $S^3$ into the loop group of $BS^3$, so $c=(\Omega d)E$.
Then $d D=q$ with the weight-two shift, by the letter comparison
in the [power calculation](math/74-theory/power.md#a-correction-in-the-left-product).
Also $d A$ is null after dropping its shift, since $\nu_4$ is
the attaching map of the eight-cell of $\mathbb H P^2$.

By finite EHP with $m=3$ the class $D z-A b$ equals $E r$ for
some $r$ on the three-sphere on $I$, since $H_3$ kills the
difference. Hence $c r=q z$ on $I-1$, including on relative
groups. On $I-2$ stabilization gives
$$
                      \sigma r=\eta\sigma z.
$$
Taking $z=H_2 y$ proves the assertion. In terms of
[the image groups](math/66-hidden19#retaining-three-layers),
$r$ represents $R y$ from $Q(i-1;i,j-1;j)$ because $c$ is an
isomorphism on this group. Both stabilized classes can be read
in the image on $[i-2,j-2]$ of classes starting later and extending
one step farther whenever the input has the corresponding extra
room at the top. Equality after restriction is sufficient there.

<a id="h-adjhopf-the-relative-obstruction-at-29"></a>

### The relative obstruction at 29

Use now the hypotheses and notation of
[the terminal test](#h-v), [the late incoming test](math/74-theory/a29.md)
and [the two cuts](#h-cuts). If $y$ is a raw lift
of $Y_{29}[4]$ over the tail, then
$$
             \boxed{\sigma R y=\sigma H_2(e y)
                      =\sigma H_2 v\ne0
                        \quad\text{on }[26,34].}               \tag{2}
$$
Here one takes the input through 37 and uses the image on
$[26,34]$ of classes defined on $[27,35]$ in the stable sphere.
For the first equality apply the preceding result to $I=[29,37]$
and commute the suspended right product with $H_2$ and suspension.

We explain the second equality, retaining the relative lower
end throughout. In $Q(28;29,34;35)$ in degree 199 compare $y$
to $R a_4$, where $a_4$ starts on $X_{29}[4]$ and lifts through
35. Their symbols agree up to $8$ by
[the primary comparison](math/60-targets15/upper.py). Adjust $y$ by
the boundary from $X_{27}[16]$ if needed. This does not change
$\sigma H_2(e y)$ on $[26,34]$, by naturality of the connecting
map. The difference now starts at 30. Indeed representatives
through 35 starting at 29 exist by the definition of the image,
and there are no first scalar boundaries in the minimal tower.

In $Q(29;30,35;36)$ its right product is
$$
                            e y-2a_4 .
$$
The shifted equality $eR=2$ follows from
[the finite correction formula](math/74-rank/correction.md) on
fibres by the [same one-step lift argument](math/74-rank/joint.md#finite-doubles-through-27)
as for absolute cutoffs. The choice at the upper layer dies
under right multiplication or doubling. At the lower end a
connecting change from 28 also dies, since it comes from a
single elementary layer.

The [joint table of §73](math/73-doubles#the-test-for-every-lift-from-28)
gives zero through 31 and zero test $[5]$ at 32 on this product.
In this use both initial parameters of the table vanish and
no auxiliary input below 29 is needed. Since the product lifts
through 34 the symbol at 32 belongs to the second kernel.
Its part with test zero is removed using sources at 29 and 30.
At 33 the removals from 29 or later in
[the late incoming test](math/74-theory/a29.md#retaining-the-correction)
apply as well. Indeed the product lifts through 36, sufficient for
the second and third tests at 33. At 34 the second kernel is
$\langle 1,12,6\rangle$ and $1,12$ are second images.

If the direction $6$ occurs, subtract a raw lift of this direction
with zero $\sigma H_2$ on $[26,34]$. Such a lift is supplied by the
proof of [the late incoming test](math/74-theory/a29.md). Namely
take $J y'$ minus the connecting class from $Z_{28}[8]$ with
its corrections, and remove the second images at 34. The result
lifts over the tail, and after enlarging the interval to start at
28 it is a $J$ image. Its $H_2$ image therefore vanishes from 27.
These removals only use the image of lifts through 37 when
reading the symbols and the final obstruction. In both towers a
change from an earlier source is zero on enlarging the relative
interval to include that source.

The remaining class is terminal at 35 and its obstruction through
37 equals $Y_{37}[128]$. Indeed this is the obstruction of $2a_4$
by [the two cuts](#h-cuts-two-kinds-of-temporary-doubles),
and the other terms lift through 37. The terminal columns in that
calculation make this class $v=X_{35}[21]$ modulo $2,8,64,32$.
The first three are second images from 33. The last is $2a_3$
modulo those second images, by the direct relative double there.
Every double used here has zero $H_2$ after the indicated restriction
by [the finite sign argument](#h-v-stable-image-and-the-relative-comparison).
This proves (2), since $\sigma H_2 v$ survives the incoming tests
through page eight by [the terminal test](#h-v).

<a id="h-adjhopf-an-additional-direction-in-the-early-image-of-r"></a>

### An additional direction in the early image of R

Use $V_s$ as in [the prefix count](math/74-rank/prefix.md), the
image in degree 199 through 21 of $R$ on classes in degree 200
defined through $s-1$. We obtain
$$
             \boxed{\dim V_{28}/V_{32}\ \ge\ A_{28}+A_{29}.}
                                                               \tag{3}
$$
The previous lower bound $A_{28}+\Delta_1$ still applies.

Suppose $A_{29}=1$. Take $x$ defined through 28 with connecting
symbol $Y_{29}[4]$, removing $8$ by the known boundary if needed.
The connecting representative $y$ lifts over the whole tail.
Take $R x$ through 27 using the one-step image. It admits a lift
through 29, since
$$
                        R(Y_{29}[4])=0 .
$$
Indeed $Y_{29}[4]=e(T_{28}[1])$ on page two, so the left side
is the primary double of $T_{28}[1]$ by $Re=2$. Its $Sq^1$
column is zero. Equivalently one may use the primary $R$
comparison directly.

For precision, the connecting obstruction on $Y_{29}$ of a lift
of $x|_{27}$ through 28 is the class in
$Q(28;29,29;30)$, natural under the zero-shift operation $R$.
A change at 28 is a first boundary. Thus the vanishing of its
image proves the claimed lift in the minimal tower. For the
longer interval the same connecting calculation identifies $R y$
on $[26,34]$ with the connecting class of $(R x)|_{25}$.
Indeed take the obstruction into $Q(28;29,36;37)$ first and then
include into $[26,34]$. Changing the lift through 28 again adds
a connecting class from 28, killed by this inclusion. Connecting
maps commute with the filtered maps defining $R$ and with the
comparisons, which are isomorphisms on these image groups.

If $R x$ vanishes through 21, its lift through 29 starts at 22.
The [saturated bounds of the prefix count](math/74-rank/prefix.md#vanishing)
remove every symbol at 22 through 25, since they need only lifts
through $29,23,27,28$ respectively. Thus $(R x)|_{25}=0$.
This contradicts (2) by the connecting description. Subtracting
any class defined through 31 leaves the obstruction at 29
unchanged, so the direction is nonzero modulo $V_{32}$.

Finally if $A_{28}=1$, the extra direction there has nonzero
test $[6]$ on its obstruction at 28. This test vanishes for the
source just used at 29 and for sources defined through 31. It
also vanishes whenever the early $R$ image is zero, by
[the two tests at 28](math/74-rank/prefix.md#earlier-projection).
This proves independence and hence (3).

The argument requires no evaluation of the absolute pinch.
In particular a nonzero relative $\sigma R y$ in (2) can still
be an absolute boundary.

<a id="h-adjhopf-replay"></a>

### Replay

Run the [primary check](math/75-h/adjhopf.py) from the repository root.

    python3 -B math/75-h/adjhopf.py

It reads the $Sq^1$ and $Sq^2$ columns out of $T_{28}[1]$ from
the [ordinary window of §49](math/49-targets). The other inputs are
the relative tests cited above.

[Back to the proof index](#proof-index)

---

<a id="h-adjhopf24"></a>

## Stabilization of a partial lift from degree 199

Write $S(k,s)$ for the stable sphere second page, $Y,X,Z$ for
the ordinary three-sphere layers in degrees 199 to 201 and $C$
for the five-sphere group. Use the [finite EHP hypotheses](math/74-theory/finite.md),
[the early right product table](math/74-theory/r21.md#the-early-columns-and-the-right-product)
and the hypotheses of [the stable terminal test](#h-v).

Take a degree-199 class $y$ starting at layer 21 and defined
through 29. Its stabilization in stem 196 vanishes on $[19,24]$.
Consequently if a class $x$ in degree 200 through 28 has obstruction
$Y_{29}[4]$ and $Rx$ vanishes through 19, then a differential
$$
              d_9 S(196,25)[2]=S(195,34)[3]
$$
is necessary. This is a statement about a sphere differential.
The [five-sphere test](#h-hopf) concerns a source starting at 25
before stabilization.

<a id="h-adjhopf24-a-lift-through-the-fibre"></a>

### A lift through the fibre

First $Jy$ vanishes on $[20,25]$. Indeed the primary $J$ on
$Y_{21}$ is zero, so choose a representative starting at $X_{23}$.
It lifts through 26, hence has symbol in $\langle2,12,16\rangle$
by [the two scalar tests at 26](math/54-grade23#what-has-to-be-ruled-out).
The early right product table gives $ey=0$ on $[20,25]$.
This uses only the tests through 27 on the bottom and the
prescription of auxiliary inputs from grade 20 cancelling the
product through 25. The last equation $d=a+c$ of that calculation
is unnecessary.

By naturality in the suspended parameter, $eJy=Jey$ on $[21,25]$.
One can use [the relative image groups](math/66-hidden19#retaining-three-layers)
throughout. For $ey$ take the product from $Q(19;21,24;25)$ to
$Q(20;22,25;26)$ and then apply $J$. Switching the order agrees
on the retained interval by associativity, as in
[the late comparison](math/74-theory/a29.md#retaining-the-correction).
The product $eJy$ has zero primary column into $Z_{24}$. With
zero auxiliary input at 23 its two tests at $Z_{25}[1,4]$ both
read bit 4 of the symbol at $X_{23}$. A different null from
layer 21 cannot give the pair $(1,1)$ by
[the six projections of §54](math/54-grade23#the-two-coordinates-at-25)
with all earlier inputs zero. Hence the coefficient on 12 is zero.

The remaining units $2,16$ are third images from $Z_{20}$.
Remove them, then remove grades 24 and 25 by
[the page check of §44](math/44-doubling#identifying-the-page).
Only sources at 20 or later are needed. Indeed the two pages are
exhausted by the fourth and fifth differentials, respectively,
and $Jy$ lifts through 30. This proves the relative vanishing.

Use finite EHP on the three-sphere interval $[20,25]$ in the
middle and on $[19,24]$ on either side. It supplies
$$
                 c\in C(201,[19,24]),\qquad \phi c=y.
$$
The vanishing just proved transfers on the image of lifts from
$[22,30]$ into $[20,25]$. Take the representative of $y$ in
the accelerated tower starting at 21. On restricting $c$ through
20 the primary $\phi$ of its symbol at 19 is zero, since the
given lift $y$ is zero on $[19,20]$. By
[algebraic EHP](#h-v23-the-connecting-symbol) this symbol comes
from $H Z_{20}$. The primary stabilization of $H Z_{20}$ is
contained in $\langle16,64\rangle$ in $S(196,19)$.

By the [finite power formula](math/74-theory/power.md),
$2\sigma c=\pm\sigma U y$ where $U=H_1\widetilde\eta$.
We have $\sigma U y=\pm\sigma y$ on $[19,24]$. Indeed
[the correction formula](math/74-rank/correction.md#the-three-colours-in-the-hopf-insertion)
gives $U=1+\epsilon B_2 H_2$ where the stabilized letter of
$B_2$ acts by $\eta^2$. By
[the finite stabilization comparison](#h-adjhopf) on $[21,29]$,
$\eta^2\sigma H_2 y=\eta\sigma R y=2\sigma y$ after restriction.
The last identity is the shifted power formula on the image
groups. Since $4y=0$, either choice of $\epsilon$ gives the claim.

<a id="h-adjhopf24-the-stable-double"></a>

### The stable double

We now have
$$
                   \sigma y=2w\quad\text{on }[19,24],
           \qquad w_{19}\in\langle16,64\rangle .
$$
Here $w$ comes from $\pm\sigma c$. To transfer this statement
one may retain $w$ only through 23, as an image from 24,
and take a lift through 24 in the minimal tower. Doubling kills
the last layer and the result lifts one step farther. At the
lower end one may enlarge the interval to start at 18 when
transferring $w$ and recover a representative from 19, since
a connecting change from 18 doubles to zero. The initial
symbol at 19 is unchanged in page two. Thus the
[relative doubling comparison](#h-v-stable-image-and-the-relative-comparison)
applies.

The early right product table excludes bit 1 at $Y_{21}$ and
the primary stabilization on the other units is zero. Choose a null
of $2w$ through 21 on $[19,21]$. Use the mod-two Moore source
with bottom in stem 196 and auxiliary inputs in stem 197.
Write $w_{s,j}$ and $u_{s,j}$ for the bottom and top coordinates.
The [signed check](math/75-h/adjhopf24.hpp) gives the following successive
projections.

| Output in the stable sphere | Value |
|---|---|
| Stem 196 at $21[4]$, $21[16]$ | $w_{20,1}$, $w_{20,8}$ |
| Stem 195 at $24[2]$ | $w_{21,1}$ |
| Stem 196 at $22[1]$ | $0$ |
| Stem 196 at $22[4]$, $24[4]$ | $w_{20,16}+w_{21,4}+u_{19,16}$ on each |
| Stem 196 at $23[4]$ | $0$ |

The first row uses $w_{19}\in\langle16,64\rangle$. After the
first row vanishes, the second uses the ordinary bottom, which
lifts through 24. After it too vanishes, the last three rows
are one projection on the Moore source. For each projection
all contributing inputs are incomparable and the outputs are
incomparable. Every interval across is direct or empty. This
uses the [common projection argument](math/42-two-obstructions#why-the-tests-apply-to-a-lift)
with the given bottom. In particular the last test at 24 is
valid when the null has been continued through 23.

The symbol of $2w$ at 22 thus misses bit 1. Remove 2 and 8
by the second images from $S(197,20)$. To remove 4 use the direct
third column of $S(197,19)[16]$, which is 6 with zero preceding
column. This extends the null through 22. At 23 the test on bit 4
vanishes. The [source reduction](#h-v-the-next-three-possible-sources)
removes every other allowed unit since $\sigma y$ lifts through
27. Extend the null through 23. The value at $24[4]$ must now
be zero because $22[4]$ is zero for this same null. Again the
other possible units are second images by the cited source
reduction. This proves the assertion through 24.

<a id="h-adjhopf24-application-to-the-prefix"></a>

### Application to the prefix

For a proposed source $x$ of $Y_{29}[4]$, $Rx$ admits a lift
through 29 as in [the prefix proof](#h-adjhopf-an-additional-direction-in-the-early-image-of-r).
If it vanishes through 19, saturation removes the whole symbol
at 20 by [the early calculation](#h-adj199-the-image-under-the-right-hopf-product).
Hence its stabilization vanishes through 24 by the result above.
Its stable connecting class on $[26,34]$ has the terminal symbol
$S(195,34)[3]$ by [the relative obstruction](#h-adjhopf-the-relative-obstruction-at-29).
This forces a ninth source at filtration 25, since on adjoining
that layer the connecting class becomes zero. The possible symbol
is exactly 2 modulo earlier images by the stable source reduction.

[Back to the proof index](#proof-index)

---

<a id="h-u"></a>

## An incoming test for the terminal symbol at 34

Work with the signed tower hypotheses of [§70](math/70-grade21).
Use $V,T,Y,X,Z$ for stems 197 to 201. In the window below let
$D$ denote a direct scalar entry, including zero for an empty
interval. Put
$$
 p=D(T_{21}[1],V_{31}[2]),\qquad
 q=D(Y_{26}[1],Y_{32}[2]),\qquad \chi=p+q .
$$
Here $q$ is the $Sq^1$ entry between equal stems. In this **same**
window, the test of the eleventh differential into $X_{34}$ on
$Z_{23}[32]$ is $\chi$. In particular
$$
             \chi\le i_{34},\qquad \chi+S_{34}\le1 .
$$
The conclusion uses the joint value. The two summands separately
may depend on choices.

<a id="h-u-a-simultaneous-lift"></a>

### A simultaneous lift

Use the inputs $a=Z_{23}[32]$ and $b=Z_{27}[4]$. They are
incomparable and their joint upward closure misses all of $Z_{24}$
and $Z_{25}$. Within this closure all stem-200 outputs through 31
are incomparable and the intervals across are direct or empty.
Both scalar columns have exactly one nonzero coordinate, namely
$X_{30}[32]$. Thus $a+b$ lifts through 31 in that closure by the
[upward closure argument](math/52-middle#two-products-with-the-same-leading-symbol).

For a lift beginning with $a$ and zero at grades 24 and 25, project
to the outputs in the following table. Include **every** stem-201
correction from 26 onward. The [signed check](math/75-h/u.hpp) shows that
the contributing inputs form an antichain, the outputs do too,
and all intervals across are direct or empty. The
[common projection](math/42-two-obstructions#why-the-tests-apply-to-a-lift)
therefore uses the same coordinates for all the rows. The asterisks
are unused. Every omitted input has zero column.

| Input | $28[2]$ | $29[8]$ | $29[16]$ | $30[16]$ | $30[32]$ | $30[64]$ | $31[2]$ | $32[1]$ | $32[4]$ | $34[2]$ |
|---|---|---|---|---|---|---|---|---|---|---|
| $a$ | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | $1+p$ |
| $26[1]$ | 1 | 0 | 0 | 0 | 0 | * | * | 0 | * | * |
| $26[2]$ | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | * |
| $27[1]$ | 0 | 1 | 0 | * | 1 | 0 | * | 0 | 1 | * |
| $b$ | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | $1+q$ |
| $27[8]$ | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | * |
| $28[8]$ | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 |
| $29[1]$ | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 |
| $30[1]$ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | * |

The first seven tests force every displayed input except $a,b$
and the final input to be zero. They also force the coefficient
on $b$ to be one. The two tests at 32 consequently agree. Thus
the obstruction at 32 has $[5]=0$. It is a raw cycle, so all of it
can be cleared by the [second and third images](math/52-middle#passing-to-the-grade-model)
from grades 29 and 30. At 33 every raw obstruction can likewise
be cleared from grade 29 onward by the [incoming calculation](math/74-theory/a29.md#retaining-the-correction).
In particular these corrections preserve the zero conditions at
grades 24 and 25. Now $32[1]$ also vanishes, forcing the last
input to be zero, and $34[2]$ reads $1+p+1+q=\chi$.

The earlier incoming space at 34 is precisely $\langle1,12\rangle$
by [§65](math/65-incoming34), and bit 2 detects the quotient inside
the second kernel. By [§60](math/60-incoming32) every possible
nonzero eleventh incoming differential here has a representative
with symbol 32 at grade 23. The calculation applies even if that
symbol has become a boundary, in which case it forces $\chi=0$.
It does not address longer incoming differentials.

<a id="h-u-equivalent-entries-and-replay"></a>

### Equivalent entries and replay

The signed equations in this window also give
$$
\begin{aligned}
p&=D(X_{22}[8],Y_{32}[2])=D(Y_{22}[16],Y_{32}[2])\\
 &=1+D(X_{23}[16],Y_{34}[32])=1+D(Y_{22}[16],T_{33}[4]),\\
q&=D(Y_{26}[2],Y_{32}[2])=D(X_{24}[2],Y_{32}[2])=D(X_{27}[2],X_{34}[2]).
\end{aligned}
$$

    python3 -B math/75-h/u.py

The [driver](math/75-h/u.py) takes the [§70](math/70-grade21) window,
removes grade 20, and appends grade 34 from [§73](math/73-doubles).
It uses the same three changes of basis as §70, including the
replacements at $X_{21},X_{23},Y_{28}$. The inputs consist of
2,789 primary columns and 75,346 arrows in stems 173 through 214.
The primary degree limit is 27, the secondary degree limit is 24,
and the retained widths from gap two decrease by two from 22 to 4.
Use the finite stable replacement of §70 shifted to these grades
and the [same Moore comparison at span four](math/70-grade21/stage.hpp).

[Back to the proof index](#proof-index)

---

<a id="h-sat"></a>

## The two late incoming ranks on a common low stage

Use the [ordinary tower and endpoint hypotheses](math/73-doubles),
the [finite comparison](math/74-theory/finite.md) and the
[global notation](math/74-global). In degree 201 write
$$
 B_s(t)=\operatorname{im}\big(\pi_{201}P_{\le t}
                    \longrightarrow \pi_{201}P_{\le s}\big)
 \qquad(t\ge s)
$$
using inclusive cutoffs. Put $p=i_{32}$, $q=i_{34}$, $j=i_{30}-1$.
Let $\epsilon$ be the seventh incoming rank from $Z_{23}$ at
$X_{30}$ and $\delta$ the eleventh from $Z_{23}$ at $X_{34}$.

The following groups are elementary. The entries are their dimensions.
$$
\boxed{
\begin{array}{c|ccc}
 & B_s(26)/B_s(34)&B_s(31)/B_s(34)&B_s(33)/B_s(34)\\\hline
 s=23 & j+\epsilon+p+q & p+q & q\\
 s=22 & j+p+q-\delta & p+q-\delta & q-\delta
\end{array} }
$$
In fact $B_s(26)=B_s(29)$ for both cutoffs.
Thus $p=q=1$ requires two independent classes already through 23,
even modulo doubles of **all** classes lifting through 26.
A single terminal source at 23 can account only for the second rank.
Even modulo [all doubles at 23](#h-sat-quotienting-by-all-doubles-at-the-low-cutoff)
the rank is $p+q-\delta$. The same low calculation supplies a
[Moore extension through 34](#h-sat-a-prescribed-moore-extension-from-grade-23)
with prescribed top through 25.

<a id="h-sat-the-relative-count"></a>

### The relative count

For a fixed $s$, the order lost from $B_s(t-1)$ to $B_s(t)$
is the order of the full incoming space at $X_t$ divided by the
order of the incoming space from grades strictly after $s$.
Indeed the difference between two lifts from a fixed low class
comes from $P[s+1,t-1]$, as in the [restriction argument](math/74-rank/relative.md#orders-and-consequences).

For $s=23$ the images at 27, 28 and 29 are all accounted for by
the second and third columns from 24 or later. Through this range
the ranks are $4,3,2$ by [§70](math/70-grade21#the-same-coefficient-at-the-incoming-test-at-30).
The incoming space at 30 contains $16,32,64$ from 27 and 28
and 4 from 23 or later by [§44](math/44-doubling/through28.md#a-fourth-incoming-direction-at-30).
The last of these contributes $\epsilon$ to the loss at $s=23$.
The only additional direction is 3, which requires a source at
22 or earlier by §70. At 31 only 6 is possible, supplied from 29
by [§52](math/52-middle#the-next-possible-start).
At 32 the four known dimensions are supplied from 29 and 30,
and the [ninth differential vanishes](math/70-grade21). At 33
[the calculation at 29](math/74-theory/a29.md#retaining-the-correction)
exhausts the incoming space by sources at 29 and 31. At 34
the second images are $1,12$ and every additional direction needs
a source at 23 or earlier by [§65](math/65-incoming34).
The corresponding losses are $j+\epsilon,0,p,0,q$.
For $s=22$ only $\epsilon$ and $\delta$ drop out.

For the two losses from 23 itself one can use literal symbols
8 and 32 respectively. The [removal at 23](math/60-incoming32#remaining-possibilities-at-grades-21-through-23)
leaves only their span after the connecting symbol with bit 2.
The unit 32 lifts through 31 by [§70](math/70-grade21), through 32
by the same calculation and through 33 by the exhaustion just used.
If 8 lifts through 30 it is a boundary by the same removal argument.
Thus any eleventh differential can be tested on 32 alone.

<a id="h-sat-the-exponent"></a>

### The exponent

Take $z\in B_{23}(26)$ and choose a lift through 29. The obstruction
at 30 can be changed by $16,32,64$ without changing $z$.
To remove 4 use the lift with symbol $Z_{23}[8]$ of §44.
This change can affect $z$ itself, but it preserves $2z$ since it
is terminal through 23. Write $x\in\pi_{200}P[30,34]$ for the
connecting class of the resulting lift. The connecting representative
extends over the tail and has symbol 0 or 3 at 30.

The [relative calculation in §52](math/52-middle#the-next-possible-start)
gives a lift of 3 with zero double through 34 on this interval.
After subtracting it the difference starts at 31, with symbol
0 or 6 by the tests through 34. The latter is removed by the
connecting class from $Z_{29}[1]$, changing only the chosen lift
through 29. At 32 the second kernel is supported on $1,4,8,64,256$.
Its double through 34 can have only the terminal coordinate 1,
which is a second image from $Z_{32}[1]$ inside the interval.
Corrections from 33 have zero primary double. These are exactly
the upward closure and column tests in §52. Hence the adjusted
$x$ doubles to zero *in the relative group*. Exactness lifts
$2z$ through 34. Projection gives the result at 22 as well.

<a id="h-sat-removing-products"></a>

### Removing products

Put $K=B_{23}(31)/B_{23}(34)$ and $K'=B_{23}(33)/B_{23}(34)$.
For products at this cutoff use $e,J$ on the one-step image through
22 as in [the finite matching calculation](math/74-theory/matching.md#products-on-the-image-groups).
All classes below are restricted to that image before multiplication.

* If $A_{32}=1$, take $x_{32}$ through 31 with connecting
  symbol $Y_{32}[6]$. The class $ex_{32}$ spans $K'$ and
  $Jx_{32}$ is zero there.
* If $A_{29}=1$, take $x_{29}$ through 28 with connecting
  symbol $Y_{29}[4]$. Then $ex_{29}$ spans $K/K'$.
  If also $A_{30}=1$, one can choose $x_{29}$ so that
  $Jx_{29}$ spans $K'$. In particular these two products of
  the same low class form a basis of $K$.

Here $x_{29},x_{32}$ denote partial lifts in degree 200.
To justify the product assertions retain the connecting classes
on relative intervals. For a partial lift through $t-1$ use
$$
 Q_{199}(23;t,33;36)\longrightarrow Q_{200}(24;t+1,34;37)
 \qquad (t=29,32)
$$
in the [relative image notation](math/66-hidden19#retaining-three-layers).
The right side maps into $\pi_{200}P[24,34]$. The connecting
map into the latter identifies the obstruction of the product
through 23, modulo lifts through 34. For this identification
project the partial lift through 22 and use its given extension
up to $t-1$. The connecting class starts at $t$ and extends
over the whole tail. After multiplying, the product is defined
through $t$ and its connecting class starts at $t+1$. On the
accelerated tower this is naturality of the shifted map for $J$.
For $e$ lift off the initial obstruction layer using its vanishing
on a single layer. The choice of null is immaterial on enlarging
to the interval from 24. These are exactly the comparison-invariant
images in §66, so both calculations pass through page-two comparisons.
The relative symbols at 32 and 34 are nonzero in this interval
precisely when they are nonzero modulo the listed internal images
from 24 or later.

For $t=32$ use the [right calculation](math/52-high#a-boundary-at-32-forces-one-at-34)
and the [left calculation](math/74-theory/j34.md#using-the-relative-interval).
The former leaves 6 modulo $1,12$ at 34. The latter already removes
the class on the interval starting at 31. Both calculations use
raw lifts over the tail. For $t=29$ the [right calculation](math/52-middle)
uses only corrections from 28 or later and gives the test $[5]=1$
at 32.

For the left product at 29 one must account for the subtraction
at 30 in the [comparison of the two products](math/74-theory/a29.md#retaining-the-correction).
When $A_{30}=1$ both 3 and 16 are incoming symbols at 30.
Change $x_{29}$ by the restriction of a partial lift through 29
with the required connecting symbol at 30. This allows precisely
the normalization $y'-et$ starting at 31 in that proof, with
$y'$ still connecting. The subtracted lift has zero bit 1 at 31
by the [through-36 test](math/73-doubles#coordinates-through-36).
The rest of that proof now applies directly to $y'$. The correction
at 28 and all later removals take place above 23. The remaining
symbol through 34 is 6 modulo $1,12$, as claimed. This use of
$A_{30}$ avoids assuming that a class which vanishes on the
absolute tower already vanishes on the relative interval.

Consequently when $S_{30}=0$, so that $A_{30}=1$, after removing
the indicated product classes the remaining dimension of $K$ is
$$
                 p-A_{29}+q-\max(A_{29},A_{32}).
$$
After also removing the possible terminal source from 23 the
answer becomes $p-A_{29}+q-\max(A_{29},A_{32},\delta)$.
In particular, in the simultaneous case $A_{29}=A_{32}=1$ one
has $Jx_{29}=ex_{32}$ modulo the classes which lift through 34.
These equalities in finite quotients alone do not rule out the
simultaneous case.

<a id="h-sat-restricting-farther-to-grade-19"></a>

### Restricting farther to grade 19

Let $K_s=B_s(31)/B_s(34)$, so $K=K_{23}$. The kernel of
$K\to K_{19}$ is generated by at most three classes.

* A right product $e x$ with $x$ initially $X_{19}[16]$.
* One class with symbol $Z_{22}[2]$, possible only if $z_{23}=0$.
* The terminal class with symbol $Z_{23}[32]$, of rank $\delta$.

In fact the first product belongs to $K$ without a condition on
the additional ranks. If $P$ is the span of that product in $K$,
then
$$
     \dim\ker(K/P\to K_{19})\le 1-z_{23}+\delta .
$$
When $A_{29}=A_{32}=1$ and $S_{30}=0$ the preceding calculation
already gives the whole kernel inside the span of $ex_{29},Jx_{29}$.

To see this, first lift $X_{19}[16]$ through 27 by
[the saturated count](math/57-moore/survival.md). Normalize its
connecting symbol at 28 by removing $1,8,16$ using the partial
lifts from 25, 24 and 22 of [§60](math/60-targets15#reading-the-signed-rows)
and [§44](math/44-doubling/through28.md). The resulting $x$ has
unchanged symbol at 19. Its right product starts at $Z_{20}[32]$
by the primary $Sq^2$ column, checked in the [driver](math/75-h/sat.py).
Its obstruction on $[28,31]$ is the right product of the connecting
class. The [two-column cancellation](math/73-doubles#the-test-for-every-lift-from-28)
kills this product using auxiliary inputs at 27, 28 and 29. In
particular a lift through 31 exists after changing the product
from 27 on. This preserves the product through 23.

Represent a class in the kernel by a lift through 31. After
subtracting a class lifting through 34 it starts at 20. At
$Z_{20}$ there are six units, and the third images into $X_{23}$
already have rank two by [§54](math/54-grade23#what-has-to-be-ruled-out).
Of the remaining four directions, three independent ones fail by
25 by [§35](math/35-comparisons#testing-an-entire-space-of-symbols).
Hence the raw space through 31 has dimension at most one, and
the product just constructed exhausts it. Subtract that lift as
necessary. At 21 the page-five group is zero and at 22 all but
the single unit 2 can be removed using connecting representatives,
by [§60](math/60-incoming32#remaining-possibilities-at-grades-21-through-23).
If $z_{23}=1$ this unit fails at 30 by [§70](math/70-grade21#the-same-coefficient-at-the-incoming-test-at-30).
Finally the kernel at 23 alone was counted above. Each removal
preserves the restriction class modulo lifts through 34, apart
from the explicitly listed generators.

<a id="h-sat-independent-restrictions-in-degree-200"></a>

#### Independent restrictions in degree 200

Let $\rho$ be the rank of the ninth differential from $X_{19}$
into $Y_{28}$. In degree 200 form
$$
 C=\frac{\operatorname{im}(\pi_{200}P_{\le28}\to\pi_{200}P_{\le18})}
          {\operatorname{im}(\pi_{200}P_{\le33}\to\pi_{200}P_{\le18})}.
$$
Choose the partial classes $x_{29},x_{32}$ above whenever
$A_{29},A_{32}$ respectively are nonzero. Their restrictions
generate a subgroup of $C$ requiring at least
$$
           A_{29}+\max(0,A_{32}-\delta)-2+\rho+z_{23}
$$
generators. In particular, if $\rho=z_{23}=1$, any extra arrival
at $Y_{29}$ needs a source at 18 or earlier. Under the same
two conditions and $\delta=0$ this also holds for $Y_{32}$.
Both extra arrivals then require independent restrictions.

Indeed $ex_{29}$, when present, is nonzero in $K/K'$ and
$ex_{32}$, when present, spans $K'$. After projection to $K_{22}$
these products have joint rank $A_{29}+\max(0,A_{32}-\delta)$.
A relation among the restrictions in $C$ permits subtracting a
class through 33 so that the combination starts at 19. This
subtraction leaves the products unchanged in $K_{22}$ since the
product of the subtracted class lifts through 34.

The modified combination lifts through 28. If $\rho=1$ it has
zero bit 16 at 19 by the [two tests at 28](math/60-targets15#why-grade-18-lifts-one-step-farther).
Indeed every direction with that bit zero misses both tests,
and the only remaining obstruction is detected by those tests.
The sole primary right column from $X_{19}$ to $Z_{20}$ is on
bit 16. Thus the product starts at 21 when $\rho=1$, and at
least at 20 otherwise. By the preceding calculation all such
products in $K_{22}$ have joint rank at most
$(1-\rho)+(1-z_{23})$. This proves the bound by taking the
quotient by their span. Passage to binary relations is valid
since $2e=0$ at these cutoffs.

<a id="h-sat-a-prescribed-moore-extension-from-grade-23"></a>

### A prescribed Moore extension from grade 23

Let $P_n=S^n\cup_2 e^{n+1}$ and take any raw lift $x$ of
$X_{26}[2]$ over the tail, initially supported on $[26,\infty)$.
Consider maps
$$
                     P_{200}\longrightarrow P[23,t]
$$
with prescribed bottom $x$. Such a map specifies a null of $2x$
on this interval. On $[23,25]$ the bottom is fixed at zero, so
the top there is a class of $\pi_{201}P[23,25]$.

**Extension lemma.** Suppose the map exists through $t=30$
with top symbol 40 at 23. Then there is a map through $t=34$
with the same bottom and the **same top through 25**.
In particular this applies to the top prescription $40,0,8$
of the [signed calculation](#h-factor), in its own coordinates.
The extension through 34 may change the top from 26 onward.

<a id="h-sat-a-low-double-with-one-unspecified-coordinate"></a>

#### A low double with one unspecified coordinate

Let $z$ be any relative lift of $Z_{19}[2]$ through 25.
Such lifts exist by the [seventh differential](math/44-doubling#identifying-the-page).
In the ordinary group through 23 we have
$$
              2z|_{\le23}=Z_{23}[32+\lambda\,8],
              \qquad \lambda\in\mathbb F_2.                  \tag{1}
$$
We retain the two possible values to allow every choice of lift.

Work in the signed diagram of [§42](math/42-two-obstructions).
Read the two bits 2 and 16 of the ordinary obstruction at $X_{23}$
and the two bits 1 and 4 at $X_{25}$. The
[four rows of §44](math/44-doubling#a-common-set-of-corrections)
apply to a lift through 25 without using the fifth test at 26.
Writing $u_i$ for the correction at $Z_{20}[i]$, the first row
forces $u_1=u_4$. The second now gives $u_8=u_{16}$, and the sum
of the last two gives $u_8=0$.

Double the same lift through 23 using $P_{201}$ with auxiliary
inputs $W_{19}[16]$ and $W_{20}[1]$. The [joint check](math/75-h/sat.hpp)
keeps the four ordinary tests and all Moore obstructions through
23. The contributing inputs are incomparable, and so are the
reached outputs. The intervals across are direct or empty.
No auxiliary input is above another input. Thus the ordinary
constraints apply with the same $u_i$ on the Moore top. Explicitly,
restrict to the upward closure of all allowed inputs. The fixed
bottom can be taken there since the complementary factors of
stem 201 have prescribed value zero at 19 and none occur later.
Projecting to the predecessors of the listed tests now gives
the common coordinates, as in [the test with prescribed bottom](math/73-doubles#the-test-for-every-lift-from-28).
Use $Sq^1$ on the bottom and scalars on the top.
The input $Z_{19}[2]$ together with the two auxiliary units
has zero column sum through 22 and sum 32 modulo 8 at 23.
The columns on $u_1,u_4$ agree away from the last bit 8.
The only other possible contributions away from this bit come
from $u_8,u_{16}$, both forced zero. Therefore the Moore top
extends through 22 with terminal obstruction as in (1).

<a id="h-sat-a-lift-on-the-relative-interval"></a>

#### A lift on the relative interval

Normalize the connecting symbol of $z$ at 26 to the literal
unit 2 by the three third images from $Z_{23}$. This changes
$z|_{\le23}$ at most by a terminal element, preserving (1).
Write $x_0$ for the resulting connecting class on $[26,34]$.
Then
$$
           2x_0=\partial Z_{23}[32+\lambda\,8]
                        \quad\text{on }[24,34],              \tag{2}
$$
where $\partial$ connects from the single layer 23.
Indeed restriction and connecting commute, and the absolute
connecting map from the tower through 23 agrees with this one
on the terminal subgroup.

Every raw lift $x$ as in the lemma has the same double on
$[24,34]$. The difference from $x_0$ starts at 27 and extends
over the tail. All its possible symbols at 27, 28 and 29 can
be removed by connecting classes from 24 or later, by the
[exhaustion above](#h-sat-the-relative-count). These changes vanish on
$[24,34]$. At 30 the symbols $16,32,64$ are removable the same
way. The symbol 4 is supplied by the connecting class from 23
of §44, whose double vanishes in $[24,34]$ since this connecting
map has elementary domain. For a remaining symbol 0 or 3 the
[exponent argument](#h-sat-the-exponent) gives zero double after a
correction from 29, again invisible in $[24,34]$.

Thus (2) holds with $x$ in place of $x_0$. It gives a Moore
extension through 34 with top symbol $32+\lambda\,8$ at 23.
Indeed a null of $2x$ on $[23,34]$ with prescribed loop on 23
exists exactly when the connecting class of that loop equals
$2x$ on $[24,34]$. This is the [relative null argument](math/74-rank/shared.md#a-common-representative-of-the-last-double).
The loop has order dividing two, so either convention for the
connecting map gives the same criterion.

<a id="h-sat-keeping-the-top-through-25"></a>

#### Keeping the top through 25

Compare the resulting null through 30 with the prescribed one
of the lemma, holding the bottom fixed. Their difference is an
element $d\in\pi_{201}P[23,30]$ with symbol 0 or 8 at 23.
The restriction of $d$ through 25 lifts through 34.

* If the symbol is 8, its lift through 30 makes it an incoming
  boundary by [§60](math/60-incoming32#remaining-possibilities-at-grades-21-through-23).
  Remove its connecting representative, which lifts over the tail.
* At 24, $E_7(Z_{24})=0$ by [the same calculation](math/60-incoming32#the-last-direction-at-grade-24).
  Every symbol lifting through 30 is consequently a boundary
  and can be removed in the same way.
* At 25 the possible symbols are in $\langle5,32\rangle$.
  The [lift of the entire remaining space](math/65-incoming34#nulling-the-product-through-grade-34)
  extends through 34.

Adding the three lifts gives the required lift of the restriction
of $d$. Modify the null through 34 by this element. Its restriction
through 25 is now the prescribed null, proving the lemma. Moreover
(1) can be represented by the literal symbol 40 in the situation
of the lemma, since any difference of 8 is a connecting symbol.

<a id="h-sat-quotienting-by-all-doubles-at-the-low-cutoff"></a>

### Quotienting by all doubles at the low cutoff

Write $A_s=\pi_{201}P_{\le s}$. For $s=22,23$ and
$26\le t\le34$ restriction induces an isomorphism
$$
 \boxed{\quad
 \frac{B_s(t)+2A_s+B_s(34)}{2A_s+B_s(34)}
      \ \xrightarrow{\ \cong\ }\
 \frac{B_{s-1}(t)}{B_{s-1}(34)} .
 \quad}                                                     \tag{3}
$$
In particular the two late incoming ranks give $p+q-\delta$
independent classes at 23 modulo **all** doubles and lifts through
34. This is also a rank on the Moore source by the cofiber
sequence for the pinch $P_{200}\to S^{201}$.

First, $2B_{22}(23)\subseteq B_{22}(34)$. To see it, choose a lift
through 23 and make it lift through 26 without altering its double
through 22. At 24 all possible incoming symbols are supplied by
$Z_{22}[1]$, $Z_{21}[1]$ and $Z_{20}[2]$ by the
[earlier images and fourth image](math/25-prime2-filtration24).
At 25 use the [two fifth images](math/35-comparisons), with
representatives starting at 20 in $\langle2,5,24\rangle$.
At 26 use the three third images from 23 and the lift of
$Z_{19}[2]$ through 25. For the latter use (1).
For the sources at 20 and later the needed doubling columns are
in the [same signed check](math/75-h/sat.hpp).

More explicitly, on a lift from grade 20 the top through 22
with no auxiliary inputs reads
$$
       Z_{21}\colon 2u_{16},\qquad
       Z_{22}\colon 24(u_1+u_4).
$$
These are masks. There is no contribution from 21.
For $u_{16}=1$ the auxiliary $W_{17}[1]$ clears $Z_{21}[2]$
and contributes only a multiple of 10 at 22, removable by
$W_{20}[1]$. This uses the common projection of the contributing
inputs to the reached outputs as in (1), extending the bottom
by zero below 20. All the stated corrections therefore preserve
the double through 22. The resulting lift through 26 and
[the exponent calculation](#h-sat-the-exponent) prove the inclusion.

Also $2A_{22}$ restricts into $B_{21}(34)$. Indeed, to reach
$B_{22}(23)$ it suffices to clear the two incoming symbols at
$X_{23}$ using $Z_{20}[1]$ and $Z_{20}[8]$ by [§54](math/54-grade23).
Both have zero double through 21 by the same calculation.

Thus $2A_s$ always projects into $B_{s-1}(34)$ for the two
values of $s$. The induced map in (3) is onto by definition.
For injectivity subtract a lift through 34 to arrange a
representative starting at $s$. At 23 it is represented by
a combination of 8 and 32 after the [removal of bit 2](math/60-incoming32#remaining-possibilities-at-grades-21-through-23),
since it lifts through 26. Both are doubles. Indeed the same
direct check gives $2Z_{20}[2]=Z_{23}[8]$ through 23 on a lift
through that stage, and (1) gives 32 modulo 8. At 22 the only
possible symbol left is 2 by the same removal argument.
It too is a double. Use $Z_{20}[1]$ with top corrections
$W_{19}[16]$ and $W_{20}[1]$, giving $24+16+10=2$ by mask
addition. This proves (3).

For $t=31$ let $\kappa$ count the one possible dimension lost
on restricting from $K_{22}$ to $K_{21}$. Then
$\kappa\le1-z_{23}$ by [the earlier test](#h-sat-restricting-farther-to-grade-19).
The rank measured by the pinch at 22 is $p+q-\delta-\kappa$.
The remaining kernel on projecting to $K_{19}$ is spanned
by the single right product from $X_{19}[16]$.

<a id="h-sat-reproduction"></a>

### Reproduction

Run the signed test with assertions enabled.

    python3 -B math/75-h/sat.py

The [driver](math/75-h/sat.py) uses the original ordinary data, widths and
signed hypotheses of [§42](math/42-two-obstructions/replay.py).
It repeats the [ordinary test of §44](math/44-doubling/late.hpp)
in the very same computation. The extension lemma uses no
compatibility of higher coordinates between this calculation and
the separate [test through 30](#h-factor).

[Back to the proof index](#proof-index)

---

<a id="h-factor"></a>

## Factoring the test at 34 through a Moore extension

Use the hypotheses of the [extension lemma](#h-sat-a-prescribed-moore-extension-from-grade-23)
and the single signed diagram of the [eleventh differential](#h-u).
All entries below use this diagram, including its basis changes.
Write $\langle A,B\rangle$ for the **sum** of the direct entries
from the list $A$ to the list $B$ over $\mathbb F_2$. Use scalar
entries for a stem drop of one and $Sq^1$ for equal stems. Put
$$
\begin{aligned}
 L&=(Z_{23}[8],Z_{25}[8],Z_{26}[1],Z_{27}[1],X_{26}[2],X_{27}[2]),\\
 D&=\langle L,(X_{30}[64],X_{31}[2],X_{32}[4])\rangle,\\
 f&=\langle X_{29}[4],Y_{34}[32]\rangle .
\end{aligned}
$$
Then the test $\chi$ of [the incoming calculation](#h-u) satisfies
$$
                  \boxed{\chi=1+(1+f)D.}                       \tag{1}
$$
In particular $i_{34}=0$ requires $D=1$ and $f=0$.
The same is true of $S_{34}=1$. The value $D=0$ would
force $i_{34}=1$, leaving 32 pairs in the §74 integer projection.
The current calculation does not decide this condition.

<a id="h-factor-a-prescribed-top-through-30"></a>

### A prescribed top through 30

Take a raw lift $x$ of $X_{26}[2]$ over the tail as in the
[extension lemma](#h-sat-a-prescribed-moore-extension-from-grade-23).
Such a lift exists by taking the connecting class from $Z_{19}[2]$
and removing the other units at 26 by the third images from 23.
Extend its restriction through 30 over the mod-two Moore source
with bottom in degree 200. The top prescription through 25 is
$Z_{23}[40],0,Z_{25}[8]$. Start by adding $Z_{26}[1],Z_{27}[1]$.

The [check](math/75-h/factor.hpp) uses the bottom test $Y_{29}[8]$
and every top obstruction through 30. On the bottom test only
$X_{27}[16]$ contributes, so that coordinate is zero.
The initial bottom and prescribed top including the additions
cancel on all top tests except possibly $X_{30}[64]$.
Of all bottom changes starting at 27, only $X_{27}[16]$
can affect a top test before 30, and at 30 they affect
only $16,32,64$. Cancel the latter three coordinates with the
three unit columns from $Z_{27}[8],Z_{27}[4],Z_{28}[8]$
respectively. These columns have no earlier contributions.

Here and below use the [common projection with prescribed bottom](math/73-doubles#the-test-for-every-lift-from-28).
In this first check no top input is preceded by another input,
the contributing predecessors are incomparable, as are the
reached outputs, and every interval across is direct or empty.
Thus one can keep the bottom fixed and take the indicated
auxiliary inputs with all other free top coordinates zero.
This gives the desired extension through 30. The extension lemma
gives one through 34 with the same top through 25. We no longer
prescribe anything on the top above 25.

<a id="h-factor-two-sums-on-a-single-projection"></a>

### Two sums on a single projection

Use the following ten tests in the given order.
$$
 R=(X_{28}[2],X_{29}[8],X_{29}[16],X_{30}[16],X_{30}[32],
 X_{32}[1],Y_{31}[32],Y_{29}[8],Y_{31}[64],Y_{30}[16]).
$$
Include the outputs of the two sums
$$
\begin{aligned}
 B&=(X_{30}[64],X_{31}[2],X_{32}[4]),\\
 E&=(X_{30}[64],X_{31}[2],X_{34}[2],Y_{31}[8],Y_{34}[32],Y_{32}[8]).
\end{aligned}
$$
Allow every bottom change from 27 and every top change from 26.
The reached inputs form an antichain, as do the outputs, with
all intervals across direct or empty, so the same coordinates apply
to all these tests. The top-to-bottom intervals are empty.
Take as reference $C$ the inputs of $L$ together with
$Z_{23}[32],Z_{27}[4]$. This has the prescribed initial data
and vanishes on $R$. Subtract it from the actual extension.
The only changes contributing on $R$ have these columns, in order.
An asterisk denotes an unused entry.

| Input | Column |
|---|---|
| $Z_{26}[1]$ | `1000000000` |
| $Z_{27}[1]$ | `010**00000` |
| $Z_{26}[2]$ | `0010000000` |
| $Z_{27}[8]$ | `0001000000` |
| $Z_{27}[4],X_{27}[32]$ | `0000100000` |
| $Z_{30}[1]$ | `0000010000` |
| $X_{27}[2]$ | `0000101000` |
| $X_{27}[16]$ | `0010101110` |
| $X_{27}[64]$ | `0001100010` |
| $X_{28}[4]$ | `0000100011` |

Reading the last four tests first forces all the displayed
bottom changes except $X_{27}[32]$ to vanish. The first six
then force all the displayed top changes to vanish except for
$Z_{27}[4]$, which agrees with $X_{27}[32]$.

The [signed calculation](math/75-h/factor.hpp) now gives
$$
\begin{array}{c|cc}
 & B & E\\\hline
 C & D & 1+\chi\\
 X_{27}[32]+Z_{27}[4]&0&0\\
 X_{29}[4]&1&1+f\\
 \text{every other change with zero column on } R&0&0 .
\end{array}
$$
For the first row the code uses the formula
$\chi=\langle Z_{23}[32]+Z_{27}[4],X_{34}[2]\rangle$.
Writing $m$ for the coefficient at $X_{29}[4]$ in this projection,
both sums must vanish, so
$$
                 m=D,\qquad 1+\chi+(1+f)m=0 .
$$
This proves (1). In particular $D$ is forced on the prescribed
Moore lift even though the bottom could have varied on $X_{29}[4]$
if only a shorter lift had been needed.

<a id="h-factor-a-shorter-scalar"></a>

### A shorter scalar

The row $f$ agrees with the $Sq^1$ entries from $T_{28}[1]$
to $T_{33}[4]$, from $Y_{27}[8]$ to $Y_{32}[2]$ and from
$U(197,26)[1]$ to $U(197,31)[2]$. The [second Moore calculation](#h-adj201r)
proves that this common coefficient is zero. Now write $U(n,s)$
for the ordinary three-sphere layer in stem $n$ and filtration $s$.
The [same diagram](math/75-h/factor.hpp) gives two direct scalar expressions,
$$
\begin{aligned}
 D &= \langle U(207,25)[2],U(206,32)[32]\rangle,\\
 \chi &=1+D=\langle U(207,23)[32],U(206,32)[32]\rangle .
\end{aligned}
$$
The latter equality uses (1). These direct entries use the fixed
signed coordinates. There is no claim that either entry is a
differential on a surviving class of stem 207.

Run these checks from the repository root.

    python3 -B math/75-h/sat.py
    python3 -B math/75-h/adj201r.py
    python3 -B math/75-h/factor.py

The latter includes [the incoming calculation](math/75-h/u.hpp) before
the new tests. The coefficient $D$ remains unevaluated.

[Back to the proof index](#proof-index)

---

<a id="h-adj201r"></a>

## A common Moore obstruction fixes the coefficient at 31

Use the [ordinary window through 34](#h-u) with its indicated
minimal basis. Write $V,T,Y$ for stems $197,198,199$.
For inputs in the same stem as an output, $D$ reads the direct
$Sq^1$ entry, zero for an empty interval. In that window we have
$$
 \boxed{r=D(V_{26}[1],V_{31}[2])=D(T_{28}[1],T_{33}[4])=0.}
$$
We transfer a relative Moore class, including its two coordinates
of obstruction in the next layer. No values of individual higher
operations need to be identified across windows.

<a id="h-adj201r-a-prescribed-pair-of-coordinates"></a>

### A prescribed pair of coordinates

Let $M=S^{198}\cup_2 e^{199}$ and write $P[i,j]$ for the ordinary
minimal relative tower with both endpoints included. In the
ordinary minimal basis there exists
$$
               m:M\longrightarrow P[28,32]
$$
with bottom $T_{28}[1]$ and zero top in the initial layer, such
that the obstruction to extending through layer 33 has
$$
                   V_{33}[1]=1,\qquad T_{33}[4]=0.             \tag{1}
$$
Here the first test reads the bottom of the Moore space and the
second reads the top. In particular the bottom need not lift
through 33. We retain the **full layer** of obstruction in the
fixed GEM coordinates when comparing the two calculations.
Each factor reads a unique mod-two cohomology class of $M$.
We use the [finite stable replacement and primary changes of basis](math/23-prime2-compression/compression.md#stable-layers)
of the common ordinary resolution of [§73](math/73-doubles).
One can fix this replacement on the whole larger range first,
restricting its primary matrices for each signed calculation. The
changes at $X_{21},X_{23}$ are below the relative start and the
change at $Y_{28}$ is common to both. In particular both calculations
use the same projection onto the two layer-33 factors, including
on a Moore source.

For the construction, begin with bottom inputs $T_{28}[1],T_{30}[8]$
and top input $Y_{29}[2]$. Allow three additional top inputs
$Y_{29}[1],Y_{30}[4],Y_{30}[8]$. Test all $V,T$ outputs through
32 and the two cells of (1). These are exactly the obstruction
stems for maps from $M$, with $Sq^1$ on the bottom-to-top entries
and the scalar on the two diagonal blocks.

The [small signed calculation](math/75-h/adj201r-lift.hpp) verifies that
the sum of the three initial columns vanishes through 32 outside
the three top coordinates $T_{32}[1,4,8]$ and has the values (1).
The three additional columns vanish on all the same coordinates,
including (1), and give $5,4,8$ at $T_{32}$. Thus the three
remaining coordinates can be canceled.

To realize these choices, take the upward closure of the six
allowed input cells. They form an antichain. The reached tests
also form an antichain and every interval across is direct or
empty. Within that closure the reached tests therefore have only
input cells as strict predecessors. Prescribe the six coordinates
just chosen, including any zeros. By the
[common projection argument](math/42-two-obstructions#why-the-tests-apply-to-a-lift)
the obstruction at each reached test is exactly its indicated
column sum. Other cells through 32 have zero obstruction group.
This constructs a lift with the two specified tests, which maps
to the required relative class.

<a id="h-adj201r-reading-the-same-class-through-34"></a>

### Reading the same class through 34

In the window of [the eleventh differential](#h-u), allow the
prescribed bottom $T_{28}[1]$ and every correction through 32
in both input stems. Project to $V_{31}[4],V_{33}[1],T_{33}[4]$.
The [joint check](math/75-h/adj201r.hpp) gives the following columns, with
all other columns zero.
$$
\begin{array}{c|ccc}
 & T_{28}[1] & T_{29}[1] & T_{30}[1]\\\hline
 V_{31}[4]&0&1&0\\
 V_{33}[1]&1&0&1\\
 T_{33}[4]&r&1&1
\end{array}
$$
It checks also that the first entry in the last row agrees with
the stated entry between the $V$ cells. Again the contributing
inputs and tested outputs are antichains with only direct or empty
intervals across, so the three rows use the same corrections.
The first row vanishes since $m$ lifts through 32. The second is
one by (1). These two facts force both displayed corrections to
be zero. The last row is therefore $r$ and is zero by (1).

<a id="h-adj201r-replay"></a>

### Replay

Run `python3 -B math/75-h/adj201r.py` for the prescribed relative
class. This uses 1,711 primary columns and 28,601 arrows of the
ordinary resolution in stems 182 through 211 and layers 27 through
36, with the ordinary chart restricted from [§70](math/70-grade21).
The primary limit is 27, the secondary limit is 20 and the
retained widths decrease by two from 19 to 7. The calculation
uses the [Boolean reductions](math/67-chi/refine.hpp).

Run `python3 -B math/75-h/adj201r-read.py` for the three simultaneous
tests in the window of [the incoming test at 34](#h-u).

[Back to the proof index](#proof-index)

---

<a id="h-adj201-207"></a>

## A relative connecting test in stem 207

Use the [signed diagram](#h-u) and [factorization](#h-factor),
including the proof that $f=0$. Write $A_s=U(207,s)$,
$B_s=U(206,s)$ and let $P[i,j]$ denote the inclusive relative
interval. On the connecting map
$$
 \delta:\pi_{207}P[25,28]\longrightarrow\pi_{206}P[29,32]
$$
restrict the domain to classes with $A_{25}[1]$ coordinate zero.
Every image $y$ has $B_{30}[2]$ coordinate zero. Write $b_{s,m}$
for the coefficient of the indicated unit $B_s[m]$ in the fixed
signed coordinates and put
$$
 L(y)=b_{29,2}+b_{29,16}+b_{30,8}+b_{30,16}+b_{32,32}.
$$
Then the joint image of $(b_{29,8},L)$ is exactly the line
$$
                     \boxed{\langle(1,D)\rangle},
                  \qquad D=1+\chi .
$$
In particular an image on which these two tests differ forces
$i_{34}=1$. The assertion concerns the five-term sum on every
allowed connecting class. The single coordinate at 32 can change
under varying the partial lift.

<a id="h-adj201-207-coordinates-and-proof"></a>

### Coordinates and proof

For the seven factors in these tests, including $B_{30}[2]$,
take the downward closure in $P[29,32]$. The only relation from
a stem-206 factor to one of them is the direct interval from
$B_{30}[2]$ to $B_{32}[32]$. There is no stem-207 predecessor.
Consequently on the kernel of $b_{30,2}$ the remaining coordinates
are additive and unambiguous. Indeed, project first to the
predecessors. Once the $B_{30}[2]$ coordinate vanishes, all
strict predecessors of the six tests have zero input on the
sphere. There is no ambiguity in the null from a stem-207 cell.
The six factors themselves are incomparable.

Denote the input bits by $a_{s,m}$. In the [joint check](math/75-h/adj201-207.hpp)
include all allowed coordinates through 31. The only contributing
obstruction rows through 28 and the first test in 29 are
$$
\begin{array}{c|l}
 B_{28}[2] & a_{25,2}+a_{25,4}+a_{25,8}\\
 B_{28}[8] & a_{26,2}\\
 B_{29}[8] & a_{25,2}+a_{26,2}.
\end{array}
$$
The first two vanish. Conversely the initial symbol $A_{25}[6]$
with zero other inputs lifts through 28 by the
[upward closure calculation](math/60-incoming32#direct-columns-and-partial-lifts).
This realizes $b_{29,8}=1$.

Now discard $A_{26}[2]$. None of the remaining inputs reaches
$B_{30}[2]$, so the connecting class lies in the indicated kernel.
On the five tests of $L$ the sum of the entries is $1+D$ on
$A_{25}[2]$, one on $A_{25}[4]$ and $A_{25}[8]$, and zero
on every other allowed input. Here $D$ is the direct entry from
$A_{25}[2]$ to $B_{32}[32]$. Both calculations use antichains of
contributing inputs and outputs, with only direct or empty intervals
across. Thus the [common projection](math/42-two-obstructions#why-the-tests-apply-to-a-lift)
reads the five coordinates on the same representative. Equivalently
one projects the connecting construction to these factors, keeping
all changes of the lift and any auxiliary null through 31. The
first vanishing row leaves $L(y)=D a_{25,2}$, proving the formula.

The [driver](math/75-h/adj201r-read.py) includes this check in the same
window as the Moore tests. Run it with
`python3 -B math/75-h/adj201r-read.py`.
The result does not determine $D$ or identify $L$ across changes
of the signed diagram.

[Back to the proof index](#proof-index)

---

<a id="h-kappa"></a>

## A primitive obstruction from the right product with $\kappa$

Use the ordinary tower and stable right comparison of
[the finite right products](#h-right), the stable chart hypothesis
there, and the [accelerated comparisons](math/74-theory/finite.md).
Let $P[a,b]$ be the relative tower with both endpoints included,
$A_j(n)=\pi_n P_{\le j}$ and $G=\pi_{200}(S^3)_{(2)}$.
Use $i_{34}$ and $S_{34}$ as in [the cut test](#h-cuts).
Write $u$ for an actual lift of $X_{34}[6]$. Define
$$
 D=\pi_{214}P[36,38],\qquad k=U(214,38)[48]\in D .
$$
The right factor is $\kappa$ in stable stem 14 detected by $d_0$.
Then **$k\ne0$**. In particular this last product of
[the short product table](math/74-theory/j34.md#other-short-primary-products)
survives to page three.

Consider the connecting map
$\partial:A_{36}(215)\to\pi_{214}P[37,38]$ and let $\delta$
be its composite with inclusion into $D$. Put
$$
 L=(\eta\kappa)G\big|_{36}\subseteq A_{36}(215),\qquad
 B=A_{36}(215)/L .
$$
The subgroup $L$ consists of actual products and $\delta$ descends to
$B$. With $B[2]=\ker(2:B\to B)$, we have
$$
 \boxed{\begin{aligned}
 S_{34}=0 &\ \Longrightarrow\ k\in\delta(B[2]),\\
 i_{34}=1 &\ \Longrightarrow\ k\in\delta(A_{36}(215)[2]).
 \end{aligned}}
$$
Every such witness is **nonzero modulo doubles**, even after
quotienting by $L$. It therefore generates a split summand of
order two in the respective group. In particular failure of the first test forces
$S_{34}=1$, hence $h\ge1$ and $a+b\ge28$ by the cut test.
The statement leaves the two images to be determined.

<a id="h-kappa-the-stable-hopf-test"></a>

### The stable Hopf test

Use $S(n,s)$ for the stable second page in stem $n$ and filtration
$s$. Write $e_j$ for the monomial of **zero-based index** $j$ in
the indicated group of the bundled stable chart. Bracketed numbers
on the unstable page and on the Lin resolution continue to be masks.
Write $\sigma H$ for the stabilized Hopf comparison with shift $-1$
in filtration.

The [primary check](math/74-theory/j34.md) gives
$\sigma H X_{34}[6]=4$ modulo 16 in the Lin basis of $S(195,33)$.
In this basis the $h_1$ columns are $(0,0,8,0,0)$ by the primary
resolution. In the chart's monomial basis the only nonzero $h_1$
column is the last one. Thus $\sigma H X_{34}[6]$ has coordinate
4 set in the monomial indexing. The $d_0$ products of the five
monomials are $0,0,e_3,e_4,e_5+e_6$ in $S(209,37)$.
By the short product table the unstable product is the symbol of
$k$. Naturality for right composition gives
$$
                  \sigma H k=e_5+e_6 \pmod{\langle e_3,e_4\rangle}.
                                                        \tag{1}
$$
Here right composition takes place in the suspended source.
Equivalently apply the Hopf comparison to a lift of the product
formed with the four-step stable Adams representative of $\kappa$.

By [the algebraic EHP identities](math/74-theory/j34.md#why-the-stable-fifth-source-cannot-occur-on-the-five-sphere),
$h_0\sigma H=0$ on page two. The following table gives the stable
columns from $S(210,35)$, using $e_j$ in the appropriate target of
each operation. Let $Q=d_2e_8$.

| Input | $h_0$ | $d_2$ |
|---|---|---|
| $e_0$ | $e_5$ | $e_6$ |
| $e_1$ | $0$ | $e_4$ |
| $e_2$ | $0$ | $e_3$ |
| $e_3,e_4,e_5$ | $0$ | $0$ |
| $e_6$ | $e_6$ | $e_6$ |
| $e_7,e_8$ | $e_7$ | $Q$ |

In particular $d_2$ on $\ker h_0$ misses coordinate 5. An incoming
second differential on $k$ would give a stable second differential
on (1) from this kernel. This proves nonvanishing in $D$, since
minimality leaves only that incoming image on the terminal layer.
The raw lift over the tail comes from the right product itself.

The stable class alone cannot give the same test on every page.
In fact it is zero on page five. The [stable calculation](math/74-theory/stable34.md)
writes $\sigma H X_{34}[6]$ as the fifth differential of Lin mask
16 at $S(196,28)$ modulo second images. This source spans the
$h_0$ image there. In the chart that image is generated by $e_4$,
whose $d_0$ product vanishes. Apply the Leibniz rule on page five.

<a id="h-kappa-a-moore-extension-with-its-bottom-fixed"></a>

### A Moore extension with its bottom fixed

Put $C=S^{214}\cup_2 e^{215}$ with pinch $p:C\to S^{215}$. Choose a
stable Adams lift of $\kappa:S^{214}\to S^{200}$ of filtration four.
Its projection into the tail of the source resolution starting at
two is killed by two **in that tail**. Indeed the chart in stem 14
has no survivors above four, so $2\kappa=0$ absolutely. A connecting
class from grades zero and one representing this double would have
to start with $h_4$ in stem 15 at grade one, since there is no
degree-zero source. But $d_2h_4=h_0h_3^2\ne0$ at grade three,
whereas the double vanishes even through grade four. This argument
also applies before minimization. Any grade-one input must first
be a first cycle, and first boundaries can be removed by connecting
representatives.

Thus the chosen projection extends over $C$ in the tail from two.
Call the absolute extension $\beta$. Pair the extension with the
relative lift representing $u$ from grade 34. This gives
$$
 \lambda\in[C,P[36,38]],\qquad
 \lambda|_{S^{214}}=k,\qquad
 \lambda_{\rm abs}=u\beta\big|_{38}.                          \tag{2}
$$
For clarity, use the same four maps of a stable Adams resolution as in
[the filtration shift](#h-right-filtration-shift-and-the-last-obstruction).
Keep the intermediate spectra at steps one through four on finite
skeleta of strictly decreasing dimensions, all above 216. The
extension at step two can be chosen with bottom the projection from
step four, by homotopy extension. All these maps are in the
Freudenthal range. Pull the relative $u$ back along the first two
maps, lifting off one layer at each step since each map kills mod-two
cohomology. Pull this lift back along the extension. On the bottom
one can use the other two maps and again lift off two layers. Their
final symbol is the primary product $X_{34}[6]d_0$, giving exactly
the image of the terminal class in (2).

At grade 36 the Moore symbol in (2) is a top pinch. Its value is zero
or $X_{34}[6] h_0h_4$. Indeed in the source resolution the grade-two
symbol of the extension has zero bottom. The top contribution comes
from $S(15,2)=\langle h_0h_4\rangle$ by the coefficient sequence
on page two. The primary right product on the top is natural for
the pinch. In the target minimal tower this specifies the actual
top entry, since there is no first boundary on that entry by the
vanishing $Sq^1$ from $U(214,35)$ to $U(214,36)$.

The possible top entry is removable. Put $t=U(201,33)[12]$.
By the [short second calculation](math/74-theory/right34.hpp),
$d_2 t=X_{34}[6]h_0$, and the primary column $t h_0$ vanishes.
Consequently
$$
                d_2(t h_4)=X_{34}[6]h_0h_4 .
$$
This uses the right action on the second page, including the
$d_2 h_4$ term, which vanishes after multiplication by $t$.
Subtract the indicated connecting lift from $[34,35]$ on the top
pinch if necessary. This preserves both the bottom and absolute
values in (2). We now have a lift
$\lambda'\in[C,P[37,38]]$ with the same absolute value and with
bottom mapping to $k$ in $D$.

<a id="h-kappa-the-primitive-witness"></a>

### The primitive witness

If $S_{34}=0$, write $u=2x+v$ with $x\in G$ and $v\in F^{38}G$.
The term $v\beta$ vanishes through 38 by filtration. The Moore
identity $2_C=i\eta p$ gives
$$
                 \lambda'_{\rm abs}=p^*\rho,\qquad
                 \rho=x\kappa\eta\big|_{38}\in A_{38}(215).
$$
For $i_{34}=1$ take $x=0$, since then $u$ itself lies in $F^{38}G$.

View $\lambda'$ as this absolute map with a null on restriction
through 36. The null on the bottom sphere is a loop giving
$y\in A_{36}(215)$ with $\partial y=\lambda'|_{S^{214}}$
up to sign. The top compatibility gives $2y=\rho|_{36}$ up to
sign. Indeed the mapping space out of $C$ is the homotopy fibre of
doubling the mapping space out of $S^{214}$. In this model the
pinch has constant bottom and loop $\rho$, so the double of the
loop in the bottom null is precisely that loop at the lower cutoff.
This proves the two assertions about $\delta$. Finally the double
of every element of $\pi_{214}P[37,38]$ is zero by the primary
$Sq^1$ from $U(214,37)$ to $U(214,38)$. Thus $\partial$ kills
$2A_{36}(215)+L$, whereas the displayed witness has $\delta y=k\ne0$.
The splitting follows by composing $\partial$ with any linear test
nonzero on that image in the elementary group $\pi_{214}P[37,38]$.

<a id="h-kappa-separating-incoming-classes-from-halves"></a>

### Separating incoming classes from halves

There is a smaller quotient for the case $i_{34}=0$. Put
$$
 I=\operatorname{im}(A_{33}(201)\to A_{32}(201)),\qquad
 K:I\to A_{36}(215)
$$
for the right product by $\kappa$ with four filtration shifts, using
[the same image argument](#h-right-filtration-shift-and-the-last-obstruction).
Then
$$
               L\subseteq K(I),\qquad
               \delta K(I)=i_{34}\langle k\rangle .
$$
The first inclusion uses the actual right product by $\eta$ before
$\kappa$. For the equality choose a representative through 33.
Its obstruction at $X_{34}$ is in $\langle1,12,6\rangle$.
The four-step product has a lift through 37 and its obstruction
at 38 is the product of that symbol with $d_0$. This follows by
pulling back the connecting class along the desuspended factor,
one layer at a time. The units $1,12$ are second images and remain
second images after multiplication by $d_0$, hence disappear in $D$.
The remaining direction occurs precisely when $i_{34}=1$ by
[the incoming calculation](math/65-incoming34).

Thus when $i_{34}=S_{34}=0$, the witness gives a split summand
of order two even in $A_{36}(215)/K(I)$. Indeed $\delta$ kills
both $K(I)$ and doubles, and $2y\in L$. One can use a linear test
on $\operatorname{im}\delta$ taking value one on $k$.


<a id="h-kappa-a-further-test-over-three-layers"></a>

### A further test over three layers

One unknown stable column gives a simultaneous necessary condition
for two different ways of losing the product.
$$
 \boxed{\big(k\in2D\ \text{or a third incoming on }k\big)
       \quad\Longrightarrow\quad
       Q=e_5\text{ in } S(209,37).}
$$
Here $Q=d_2(h_0 x_{210,34})$ in the stable chart.
A third incoming also requires
$d_2 x_{211,34}=e_5+e_7$ modulo $\langle e_3,e_4\rangle$ at
$S(210,36)$. These tests do not assert a value for the unspecified
column.

Use the [coherent Moore lift](math/74-theory/a29.md#a-coherent-moore-lift)
$F$ with $p_M F=\sigma H$ and target
$M=\operatorname{fib}(2:V\to V)$ for the stabilized tower $V$.
Write $i_M:\Omega V\to M$. On the first-page complexes the cross
term from $V$ to $\Omega V$ induces $h_0$ on page two.

Suppose first that $k=2x$ in $D$. We may use this equality on the
accelerated interval $[36,38]$. Indeed use the [relative image
groups](math/66-hidden19#retaining-three-layers)
$Q(35;36,37;38)$ for $x$ and $Q(36;37,38;39)$ for the equality.
Doubling induces the one-step map between these groups by the
same elementary-layer proof as for right $\eta$ there. The product
$k$ comes from a tail lift, and its transferred terminal symbol
is the same page-two class. A representative of the transferred
first group through 38 therefore has double equal to that terminal
class in the accelerated interval.

In $M[35,37]$ we now have $Fk=i_M\eta\,\sigma H x$ by the Moore
identity. Both sides lift off 35, the first starting at 37 and the
second at 36. Their difference in $M[36,37]$ is a connecting class
from a single layer $m$ at 35. Set $w=p_M m$. Its first column
vanishes since the right term is a pinch. Its second column is
(1), by projection to $V$. Applying the first-page cross term to
the equality on layer 36 gives
$$
                h_0[w]=h_1\sigma H[x_{36}]
                         \quad\text{at }S(210,36).             \tag{3}
$$
Indeed $d_1 m$ is the inclusion of the primary $\eta$ symbol.
The $h_1$ image from $S(209,35)$ is generated by $e_6+e_7$, and
only the monomial $h_1x_{208,34}$ contributes.

For a third incoming take its representative on grades 35 and 36,
with connecting lift equal to $k$ on $[37,38]$ after adjustment
from 36 by a second column. Apply $F$ to get $m$ on $[34,35]$
connecting to $Fk$ on $[36,37]$. Its projection at grade 34 lies
in $\ker h_0$ at $S(210,34)$ and is a second cycle. That kernel
is spanned by $e_3$ with $d_2e_3\ne0$. Thus the initial Moore symbol
on page two is $i_M z$, $z\in S(211,34)$, defined modulo
$h_0S(211,33)=\langle e_5\rangle$. Set its $e_5$ coordinate to zero.

Lift $z$ through 35, subtract its inclusion from $m$, and remove
any first boundary at 34 by subtracting a connecting representative
from 33. The remainder lifts to a single layer at 35. Project
this layer to $w$ in $V$. As above $d_1 w=0$, $d_2[w]$ is (1),
and now the cross term gives
$$
                          h_0[w]=d_2z.                           \tag{4}
$$
Indeed the first obstruction of the remainder on 36 is the
inclusion of the second obstruction of the lift of $z$.

For either case put $a=w_0$, $b=w_6$, $c=w_7+w_8$ in monomial
coordinates on $S(210,35)$. Then
$$
 h_0[w]=a e_5+b e_6+c e_7,\qquad
 (a+b)e_6+cQ=e_5+e_6\pmod{\langle e_3,e_4\rangle}.
$$
In particular $c=1$. Since $e_8$ is an $h_0$ multiple, $Q$ lies
in $h_0 S(209,36)=\langle e_5,e_6\rangle$. In (3) this forces
$(a,b)=(0,1)$. In (4) the coordinate of $z$ on $e_0=x_{211,34}$
must be one since the other four possible units have second columns
in $\langle e_3,e_4\rangle$. Thus $h_0d_2z=d_2h_0z=e_2+e_3$,
using the second column on $e_5$ in $S(211,35)$.
But $h_0^2[w]=a e_2+(b+c)e_3$, forcing $(a,b)=(1,0)$.
In either case $Q=e_5$, as asserted.

<a id="h-kappa-replay"></a>

### Replay

    python3 -B math/75-h/kappa.py

The [checker](math/75-h/kappa.py) reads the Lin resolution, the
[primary strip](math/41-incoming37) and the stable chart bundled
with [the cut-37 calculation](math/32-prime2-dec26-cut37-lemmas).
It changes the chart's product columns from the staircase basis to
the monomial basis. For the second columns, a specified second image
has zero outgoing column, and staircase entries known to lift past
the second differential have zero second column. An unspecified
second column is kept free, following the
[Lin–Wang–Xu staircase convention](https://arxiv.org/pdf/2412.10876#page=13).

[Back to the proof index](#proof-index)

---

<a id="h-kstable"></a>

## A four-layer test on the kappa product

Use the assumptions, right product $k=U(214,38)[48]$ and coherent
Moore lift $F$ of [the kappa calculation](#h-kappa). Write
$S(n,s)$ for the Lin basis of the stable sphere, and $P[a,b]$ for
the ordinary three-sphere interval including both ends.
There is a further relative exclusion
$$
  \boxed{k\notin 2\pi_{214}P[35,38].}
$$
In particular $k$ survives to page four. If it is hit on page
four, every source $y$ on $P[34,37]$ has **order four** and satisfies
$$
             \boxed{[16]\,\sigma H y_{34}=1\quad\text{in }S(210,33).}
$$
Here a bracket before a symbol means a binary dot product. This
does not exclude an earlier source in the tower or decide the
[absolute test on $S_{34}$](#h-kappa-the-primitive-witness).

<a id="h-kstable-two-stable-columns"></a>

### Two stable columns

By [the primary test](math/74-theory/j34.md) the stabilized Hopf
image of $X_{34}[6]$ is 4 modulo 16 in $S(195,33)$. The columns
of the product by $d_0$ in this basis are $0,0,32,8,16$.
Hence the symbol $p_M Fk=\sigma H k$ in $S(209,37)$ has bit
32 equal to one. Use the [signed tests](math/75-h/kstable.hpp) in the
same basis. All lists are in increasing unit order.

| Source | Second columns |
|---|---|
| $S(210,35)$ | $0,8,0,16,0,64,0,64,64$ |
| $S(210,34)$ | $128,192,128,2$ |
| $S(211,33)$ | $0,16,80,4$ |

In particular the second image at $S(209,37)$ has rank three.
In the [chart calculation](#h-kappa-the-stable-hopf-test) the
three forced monomials $e_3,e_4,e_6$ already give this rank.
Therefore $Q\ne e_5$, regardless of the identification of the
two bases. This rules out both alternatives of the
[three-layer test](#h-kappa-a-further-test-over-three-layers).
We give a stronger argument for halves below.

<a id="h-kstable-a-half-from-35"></a>

### A half from 35

Suppose $k=2x$ on $[35,38]$. Pass to the accelerated interval
by the same [image comparison](#h-kappa-a-further-test-over-three-layers)
using $Q(34;35,37;38)$ and $Q(35;36,38;39)$.
Then on the stable Moore interval $[34,37]$ one has
$$
                    Fk=i_M\eta\,\sigma H x .
$$
The left side starts at 37. The primary symbol of $\sigma Hx$
at 34 lies in $\ker h_0$. In $S(209,34)$ the $h_0$ columns are
$2,0,8,0,0$ and the $h_1$ columns are $288,0,1,0,0$. Thus
$\eta\,\sigma Hx$ starts at 36. Choose this lift off 35 on the
sphere before applying $i_M$.

The difference of the two sides on $[36,37]$ is consequently
a connecting class from a Moore element on $[34,35]$. Its
projection to the sphere has initial symbol $a$ at $S(210,34)$,
second differential zero and obstruction with bit 32 set at
$S(209,37)$. The second kernel at 34 is the line on 5. The
symbol cannot vanish since no second image from 35 contains
bit 32. Thus $a=5$. But a Moore lift through 35 requires
$h_0 a=0$. The $h_0$ columns at 34 are $32,256,128,0$,
giving $h_0a=160$. This contradiction proves the exclusion.

Here a Moore element in $\operatorname{fib}(2:V\to V)$ is a
sphere element with a chosen null of its double. Its leading
symbol on the sphere must be a first cycle to extend over the
next layer. The first obstruction on the null is $h_0$ modulo
first boundaries, exactly as in the three-layer test. This
also explains why removing the layer at 35 on the sphere before
inclusion matters.

<a id="h-kstable-the-fourth-differential"></a>

### The fourth differential

A fourth incoming on $k$ gives a source through 37 from 34
whose terminal obstruction is $k$, after changing later lifts to
match the representative. Applying $F$ gives a stable Moore
element over $[33,36]$ whose projected sphere element has
obstruction $\sigma Hk$ at 37. Only the sphere restriction through
36 and the null of its double through 35 are needed. These can
also be read in the minimal diagram. For the null use the
restriction through 35 of a lift through 36. For the terminal
obstruction a change in the sphere lift at 36 gives only a first
boundary. Any connecting changes from 32 extend over the tail.

Write $x_{s,j}$ for bit $j$ in the sphere stem 210 at grade
$s$ in this diagram. Compute the obstruction to extending the
sphere element on the bottom and the obstruction to extending the
null on the Moore top. These use scalars on the same cell and
$Sq^1$ from bottom to top.

| Test | Value |
|---|---|
| Top $S(210,35)[32]$ | $x_{34,1}$ |
| Top $S(210,35)[256]$ | $x_{34,2}$ |
| Top $S(210,35)[128]$ | $x_{33,16}+x_{34,4}$ |
| Bottom $S(209,36)[8]$ | $x_{33,4}$ |
| Bottom $S(209,37)[32]$ | $q x_{33,4}+x_{34,2}+x_{34,4}$ |

The coefficient $q$ is not needed. Include every stem-210 input
from 33 through 36 and every auxiliary stem-211 input from 33
through 34. The [checker](math/75-h/kstable.hpp) verifies that the
contributing inputs form an antichain, as do the five outputs,
and that every interval across is direct or empty. The
[common projection](math/42-two-obstructions#why-the-tests-apply-to-a-lift)
therefore uses the same inputs in all rows. Only the bottom is
needed beyond 35, since the projection of a Moore element to
the sphere is independent of the chosen null. The first four
entries vanish. The last is one, which forces $x_{33,16}=1$.

<a id="h-kstable-the-order-of-the-fourth-source"></a>

### The order of the fourth source

**Every** $y\in\pi_{215}P[34,37]$ with terminal
obstruction $k$ at 38 has order four. The statement also applies
if the obstruction is $k$ modulo second images from 36 and third
images from 35. Those images have stable Hopf projection with bit
32 zero at 37. For second images this follows from the second
columns of $S(210,35)$. For a third image apply the preceding
five tests to a source starting one grade later, with both
grade-33 inputs zero. This gives zero on the last row.

Suppose $2y=0$. Pass to the accelerated tower using
$Q(33;34,36;37)$ for the source and $Q(34;35,37;38)$ for its
double, as in [the three-layer test](#h-kappa-a-further-test-over-three-layers).
A representative $y'$ through 37 on $[34,37]$ still has zero double
on that interval. Indeed doubling kills a change on the last
elementary layer and has the indicated one-step shift. Its target
image group is a subgroup of the group on $[34,37]$. Moreover,
the obstruction of $y'$ at 38 is preserved on page two. A change
at 37 adds a first boundary, while a connecting change from 33
extends over the tail.

Write $x=\sigma H y'$ on the stable interval $[33,36]$.
The coherent Moore comparison now gives
$$
              0=2F y'=i_M\eta x .
$$
Consequently $\eta x=2z$ for a sphere element $z$ in stem 211
on $[33,36]$, by exactness of the fibre of doubling.
Also $2x=0$ by projection of the Moore lift. Transfer $x,z$ by
$Q(32;33,35;36)$ and both equalities by $Q(33;34,36;37)$.
As above, the equalities hold for representatives through 36
in the minimal stable interval $[33,36]$. The obstruction of
$x$ at 37 retains bit 32 by the page-two comparison. This uses
only comparisons on images and does not transfer raw nullhomotopies
between finite stages.

The null of $2x$ supplies the previous Moore tests, forcing
$x_{34,4}=1$. To read the other equality, extend the pair $(x,z)$
on $S^{210}\vee S^{211}$ over the cone of
$(\eta,-2):S^{211}\to S^{210}\vee S^{211}$, in stable notation.
The entries to the new cell use $Sq^2$ from the first sphere,
$Sq^1$ from the second and the scalar from the auxiliary
stem-212 inputs. At $S(211,36)[4]$ the entire row is
$$
                       x_{34,4}+q z_{33,8}.
$$
Here $z_{33,8}$ is bit 8 of $z$ at grade 33. The second
obstruction of $z$ at $S(210,35)[4]$ is exactly $z_{33,8}$,
so it is zero. The new row therefore cannot vanish.

The [same check](math/75-h/kstable.hpp) includes every stem-212 auxiliary
through 35 and every stem-211 input through 35. The two added
outputs and the preceding five still have incomparable contributing
inputs, incomparable outputs and only direct or empty intervals
across. The two extensions can be taken together by attaching
both new cells to the same wedge, with the Moore cell attached
only to the first sphere. A homotopy of the common restriction
extends over either cone, so this gives the same $x_{34,4}$ in
both tests. The inputs for the Moore null and those for $z$
are independent even where their stems agree.

This contradicts $2y=0$. The relative [exponent bound](math/74-theory/finite.md)
on accelerated fibres, applied to the same representative and
its shifted double, gives $4y=0$ in the ordinary interval as well. More explicitly,
the double on $[34,37]$ is already in $Q(34;35,37;38)$.
Multiplication by two on this group commutes with the comparison,
so its vanishing on the accelerated representative proves the claim.
This leaves open sources beginning before 34 and
halves in the absolute stage whose doubles lie in the subgroup
of actual products.

<a id="h-kstable-a-separate-product-of-the-terminal-class-at-35"></a>

### A separate product of the terminal class at 35

For the [stable ninth test](#h-at22), let $g$ denote the permanent
cycle representing $\bar\kappa$. Its product with
$z=S(195,34)[3]$ is $S(215,38)[5]$. This product is already a
third boundary. The input $S(216,35)[128]$ has zero second
column and direct third column 5. All corrections from 36 have
second column in $\langle48\rangle$. The bit 1 of the third
obstruction is precisely bit 128 of the input, and that bit is
also bit 64 in the primary double in $S(216,36)$. Thus testing
$gz$ alone does not exclude a ninth differential on $z$.

<a id="h-kstable-data-and-replay"></a>

### Data and replay

Run these commands from the repository root.

    python3 -B math/75-h/kappa.py
    python3 -B math/75-h/kstable.py

The [driver](math/75-h/kstable.py) reads [the primary strip](math/75-h/lin-high.json.gz)
in stems 193 through 216, grades 27 through 40, with primary
operation degree at most 21. The widths are $16,15,13,11,9,7$.
It checks the overlapping rows against the existing resolutions,
the primary square through degree 22 and the indicated products
by chain lifts. The signed equations use no chart rows.

The strip is a truncated re-encoding of the sphere resolution
in Weinan Lin's [Adams resolution data](https://zenodo.org/records/7865526)
under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Each row gives the database id, index at fixed filtration, stem,
filtration, index in bidegree, then triples of operation degree,
target index in bidegree and binary Milnor coefficients. The
first retained filtration has empty columns. Coefficients outside
the strip are omitted. As for the other stable calculations the
identification with a resolution is an input assumption.

[Back to the proof index](#proof-index)

---

<a id="h-v"></a>

## A stable test for the terminal class at 35

Use the [ordinary and accelerated comparisons](math/74-theory/finite.md),
the [finite sign argument](math/74-outgoing/finite-hopf.md) and the signed
sphere and chart hypotheses of [§41](math/41-incoming37/stable.md).
Write $P[a,b]$ for the ordinary relative interval including both
endpoints and $S(n,s)$ for the stable sphere second page in the Lin
resolution. Use the [terminal class](#h-cuts)
$v=X_{35}[21]$ and the pinch $\pi:S^{199}\cup_2 e^{200}\to S^{200}$.

The class $\sigma H v$ has symbol $S(195,34)[3]$, and this symbol
is nonzero on **page nine**. In particular
$$
          \boxed{\pi^*v\ne0\quad\text{in }
          [S^{199}\cup_2e^{200},P[27,35]].}
$$
Consequently an absolute equality $v=2x$ through 35 would require
an incoming differential of length at least nine on $S(195,34)[3]$.
If $x$ starts at 27 or later, any relative representative of $v-2x$
must use a connecting class from grade 26 or earlier to vanish.
This leaves open both the absolute pinch and $S_{32}$.

<a id="h-v-stable-image-and-the-relative-comparison"></a>

### Stable image and the relative comparison

Use the comparison followed by the Moore pinch as in
[§52](math/52-high#a-stable-pinch-excludes-the-sixth-differential).
The two retained top labels at $M(196,34)$ read the two units at
$S(195,34)$. Each reads one on $X_{35}[21]$ by the
[comparison equations](math/75-h/v.py). The second columns out of $S(195,34)$
are $8,8$, so the second kernel is the line on 3. In the
[staircase](math/41-incoming37/stable.md#relation-with-the-staircase)
the level-9980 label 15042 spans this line since the other label
has a nonzero second differential. Thus the outgoing tests through
page eight vanish.

Use the [image groups of §66](math/66-hidden19#retaining-three-layers).
The class $v$ belongs to $Q(27;28,35;36)$ by minimality. Applying
$\sigma H$ lands in the sphere group $Q(26;27,34;35)$.
Its terminal symbol is read modulo incoming symbols from 26 or
later. The calculation below proves that the class there is nonzero.

For precision a half in $P[27,35]$ need only lift through 35,
even though the image group for its double uses 36. Restrict it to
$Q(26;27,34;35)$. Doubling takes this group to
$Q(27;28,35;36)$, by the same argument as for the right product
in §66. Namely take a representative on $[27,35]$. Its double
lifts through 36 and off 27 because both the obstruction and the
initial layer are elementary. Two representatives differing by a
class starting at 35 have the same double through 35. A connecting
change from layer 26 also doubles to zero, since this layer too is
elementary. This construction commutes with the tower comparisons,
so its image has zero $H$ by the finite sign argument. Consequently
$v$ cannot be such a double, proving the relative pinch claim by
the cofiber sequence.

The same argument at the absolute cutoffs uses
$I_{34}\to I_{35}$ for doubling, as in
[the finite comparison](math/74-theory/finite.md#what-passes-through-the-ordinary-comparisons).
If the absolute pinch vanishes, the terminal symbol of $\sigma H v$
must then be an incoming boundary in the sphere. The use of $H$
before taking the pinch matters. On the sphere itself the terminal
symbol 3 is already the double of a lift of $S(195,32)[1]$ through
34. Its second column and primary double vanish, and the two direct
$Sq^1$ entries at 34 are both one. The Moore extension on the
interval $[32,34]$ with zero auxiliary input thus reads exactly 3,
by [the same test as for the temporary doubles](#h-cuts-two-kinds-of-temporary-doubles).

<a id="h-v-reducing-the-sources-at-26-and-27"></a>

### Reducing the sources at 26 and 27

The signed [sphere tests](math/75-h/v.hpp) give the following second columns
in increasing unit order.

| Source | Columns |
|---|---|
| $S(196,26)$ | $0,0,0,2,0,0$ |
| $S(196,27)$ | $0,32,0,32,0$ |
| $S(196,28)$ | $2,0,16,0,0$ |
| $S(196,29)$ | $0,0,2,4,0$ |
| $S(197,24)$ | $2,0,0,0,32$ |
| $S(197,25)$ | $0,0,0,0,0,16$ |
| $S(197,26)$ | $0,8,0,0$ |

Remove incoming symbols by subtracting connecting lifts, which are
available on every further layer. At 26 the second kernel modulo
second images is spanned by $1,4,16$. Their third columns are
$1,16,0$ respectively, modulo the second image 32. Each input has
zero second column and all third entries are direct or empty.
Only 16 remains. Its direct scalar at $S(195,30)[4]$ is one and
no correction at 27 or 28 contributes. This uses the
[joint projection rule](math/42-two-obstructions#why-the-tests-apply-to-a-lift)
on that output. Thus there is no remaining contribution from 26.

At 27 remove the second image 16 and the third image 4 from
$S(197,24)[4]$. The latter has zero second column and the asserted
direct third column. The remaining second kernel is spanned by
$1,10$. On mask 10 the two columns to $S(195,29)$ agree on 32, whose
$h_0$ image is zero. Thus the [third test](math/23-prime2-compression/compression.md#spherical-evaluation)
has no carry. Its value is $8+16$ modulo the second images $2,16$.
This is nonzero and in the $h_0$ image, since the latter has columns
$0,8,16,0,0,0,32$ from $S(195,29)$.

There is a second independent third image by the chart arrow
$13849\to14219$. To verify independence without identifying the
two chart bases, the second images in the chart are 14217 and
14218. The three independent labels 14218, 14221, 14222 are
$h_0$ products. They exhaust that image by the rank just computed.
Label 14219 is independent of the sum of the two spaces. Thus the
entire remaining two-dimensional source has been exhausted.

<a id="h-v-the-last-six-pages"></a>

### The last six pages

At 28 remove the second image 8 and the direct third image 2 from
$S(197,25)[1]$. Only 16 remains in the second kernel. Its fifth
differential is nonzero by [the stable fifth test](math/74-theory/stable34.md).
Hence a lift through 33 can be taken to start at 29.

On every such lift, bit 4 at 29 vanishes by the second columns.
Bit 1 vanishes by testing $S(195,33)[2]$. Only this initial bit
contributes, with coefficient one, on direct or empty intervals.
Finally the scalar entries into $S(195,34)[1]$ from 29 through 32
are direct or empty and zero except possibly on the two excluded
inputs $S(196,29)[1,4]$. Projection to the predecessors of this
output as above gives zero on the actual obstruction. It cannot
represent mask 3. This proves the page-nine assertion.

<a id="h-v-the-next-three-possible-sources"></a>

### The next three possible sources

In the stable resolution coordinates there is a further reduction if
the source can be represented starting at 22 on mask 2, or starting
at 23 or later. The signed second columns in increasing unit order are

| Source | Columns |
|---|---|
| $S(197,20)$ | $2,0,0,8$ |
| $S(197,21)$ | $0,0,8,0$ |
| $S(197,22)$ | $1,2,0,0,0,16$ |
| $S(197,23)$ | $0,8,0$ |
| $S(196,23)$ | $0,12,0,0$ |
| $S(196,24)$ | $0,0,0,4,0$ |
| $S(196,25)$ | $2,0,0,0$ |

Thus $S(196,22)[2]$ is the second boundary of $S(197,20)[1]$.
After subtracting this connecting class, remove the second image 8
at 23. The second kernel now has generators 1 and 4. On these the
direct scalar test at $S(195,27)[1]$ reads 1 and 0 respectively,
and every entry from 24 or 25 is zero on a direct or empty interval.
Hence bit 1 cannot occur on a lift through 33.

If 23 is zero, remove the second images $1,2,16$ at 24. Its second
kernel leaves only mask 4. If this too vanishes, remove the second
image 8 at 25. Its second kernel leaves $2,4$. At $S(195,29)[4]$
the direct or empty entries from these inputs are 0 and 1 respectively,
and no entry from 26 or 27 contributes. This rules out bit 4 at 25.
The projection rule used above applies at both fourth tests.

It follows that such a source hitting 3 at 34 must, after subtracting
connecting classes, lead on one of
$$
           S(196,23)[4],\qquad S(196,24)[4],\qquad S(196,25)[2].
$$
These are alternative leading symbols. This argument imposes no
claim that the three corresponding differentials exist.
For a source starting at 25 on the five-sphere, see the
[additional Hopf test](#h-hopf). The test there uses the
restriction on the source before stabilization.

<a id="h-v-replay"></a>

### Replay

Run the two signed checks from the repository root.

    python3 -B math/74-theory/stable34.py
    python3 -B math/75-h/v.py

The [new driver](math/75-h/v.py) uses the sphere window of the first driver
extended down to grade 16, the primary Moore comparison and the bundled
staircase. It uses no chart constraints in the signed equations.

[Back to the proof index](#proof-index)

---

<a id="h-hopf"></a>

## A restriction on the five-sphere sources in filtration 25

Use the hypotheses and coordinates of the [terminal test](#h-v)
and [finite EHP comparison](math/74-theory/finite.md). Write
$T,Y,X,Z$ for the ordinary three-sphere layers in degrees
$198,199,200,201$, $C(n,s)$ for the five-sphere second page in
absolute degree $n$, and $\sigma$ for stabilization.

Suppose $c\in C(201,25)$ lifts through layer 30. Then
$$
   \boxed{\sigma c=0\pmod{\text{incoming images in } S(196,25)}.}
                                                               \tag{1}
$$
Consequently the five-sphere symbol $H v\in C(200,34)$ of
$v=X_{35}[21]$ cannot be hit through the ninth differential.
In particular the terminal pinch is nonzero on the larger interval
$P[26,35]$. The argument does not evaluate the ninth differential
on arbitrary stable classes.

<a id="h-hopf-two-relative-observations"></a>

### Two relative observations

Work on the accelerated tower, suppressing the adjunctions.
The sequence $A\to B\to C$ denotes the fibre sequence with
$A,B$ the three-sphere towers and arrows $J,H$. Index both ends
by their usual layer and shift the middle one up by one. Thus at
a cutoff $j$ the sequence is
$$
             A_{\le j}\longrightarrow B_{\le j+1}
                       \longrightarrow C_{\le j}.
$$
The same convention applies to intervals. On the homotopy of
individual layers we have a short exact sequence. The boundary
$\phi$ on page two is the connecting map for the corresponding
first complexes. In particular
$$
 C(201,25)\xrightarrow{\phi}Y_{26}\xrightarrow J X_{27}
$$
is exact, and $\ker\phi$ is the image under $H$ of $Z_{26}$.

On a class lifting through an interval $[s,t]$, take the fibre
boundary on the interval and lift off layer $s$. This is possible
because that boundary vanishes on layer homotopy. The next symbol
modulo first boundaries is $\phi$, by the
[two-layer description](math/74-theory/j34.md).
The same description commutes with $d_2$. Indeed, for a first
cycle lifted through $s+1$, take its obstruction on the tail
starting at $s+2$. Its fibre boundary lifts off $s+2$, so the
boundary of the original lift extends through $s+2$. The
obstruction at $s+3$ reads $\phi$ on the original obstruction.
Changing the earlier lifts adds only first boundaries. This is
also the filtered boundary argument applied to the square of
cutoff and fibre maps. Right composition by $\eta$ commutes with
all these comparisons in its shifted filtration.

We use the same square in the other direction. Take $x$ in degree
200 on $A$ through 24, and let $b$ in degree 201 on $B$ through
27 agree with $Jx$ through 25. The equality and the canonical null
of $HJ$ give $H b$ a null through 24. Retain this null to get
$$
              z\in\pi_{201} C[25,26].
$$
Its boundary in $\pi_{199} A[25,26]$ is, up to sign, the
obstruction of $x$ to lifting through 26. To see this, represent
the global fibre by pairs consisting of a point on $B$ and a
path trivializing its image on $C$. The extension of the first
coordinate is $b$. Extending the path from the smaller cutoff
is precisely the problem represented by $z$. Its boundary
therefore measures the stated obstruction. In particular if
$x$ already lifts through 25, $\phi[z_{25}]$ is its obstruction symbol
at 26. In this formulation $x$ need not
represent a nonzero absolute class. When working absolutely a
choice of lift of the obstruction off 25 is needed, and changing
that choice adds a first boundary.

<a id="h-hopf-the-first-test-on-the-adjacent-input"></a>

### The first test on the adjacent input

The symbol $y=\phi c$ lifts through 30. The
[grade-26 tests](math/49-targets/ranks.hpp) use at most layer 30
and bound the space of such symbols by three dimensions. The
[second and third images](math/57-moore/survival.md) already give
three, so
$$
                y\in\langle4,16,32\rangle\subset Y_{26}.
$$
In fact $16$ itself has a preimage $c_{16}$ lifting through 27
with zero stabilization. Choose $\beta\in C(200,24)$ with
$\phi\beta=T_{25}[32]$, using $J T_{25}[32]=0$. Put
$c_{16}=\eta\beta$, where $\eta$ denotes right composition.
The primary product on this unit is $Y_{26}[16]$. Its $d_2$
vanishes by the following calculation. The second column on
$T_{25}[32]$ is zero, hence $d_2\beta$ is $H$ of a class on
$Y_{27}$. All primary right products on $Y_{27}$ land in
$\langle X_{28}[8]\rangle$, and this unit is $J Y_{27}[4]$.
It follows that $d_2 c_{16}=0$. Every column of the primary
stable product $S(195,24)\eta$ vanishes by the
[signed calculation](math/75-h/hopf.hpp).

Represent $y$ by a connecting class. Take a linear combination
$x$ of the lifts of $X_{23}[1], X_{23}[8]$ through 25 and a
correction on $X_{24}[2]$. Their obstructions at 26 are $4,32$
modulo $16$, and $16$ respectively. Choose the coefficients to
give $y$ exactly. In the next argument retain $x$ on the
relative interval $[23,25]$ and write $y'$ for its obstruction
on the tail from 26.

On the primary page $J X_{23}[8]=0$ and $J X_{23}[1]$ is zero or
$Z_{24}[8]$. The latter possibility is excluded by $d_3$.
Indeed $J$ kills $Y_{26}[4,16]$, whereas the third column of
$Z_{24}[8]$ has bit 1 on $X_{27}$ and every second image misses
it. Thus $Jx$ begins at 25 after a first boundary has been
removed. Such a removal uses a connecting class from 23, which
extends over the tail and does not change the next obstruction.

Let $p$ denote this symbol at 25. We claim
$$
                       p\in\langle5,8,32\rangle.               \tag{2}
$$
Its second column at 27 is zero by $Jy=0$, so $p$ is in the
span of $1,4,8,32$. Its third column at 28, modulo the second
images from 26, has bit 1 equal to the sum of bits 1 and 4 of
$p$. But on $B[27,28]$ this obstruction is $J y'$ by naturality.
To bound the latter, lift $c$ through 27 and apply the fibre
boundary on $[25,27]$. It starts at 26 and its $J$ image vanishes
on $B[26,28]$. It agrees with $y'$ at 26 modulo first boundaries.
After removing such a boundary, the remaining difference at 27
can only change the last symbol by $J Y_{27}$, which has bit 1
zero. A class supported at 28 which vanishes on $B[26,28]$ is an
incoming class through page two. These images from $Z_{26}$
are spanned by 2. This proves (2), including the effect of
choosing the lift off the initial layer.

In particular $J X_{24}[2]=Z_{25}[8]$. The primary calculation
allows an extra bit 4, and (2) applied to $x=X_{24}[2]$ with
$c_{16}$ rules it out. Only the lift through 27 was used for (2).

<a id="h-hopf-correcting-the-obstruction-at-28"></a>

### Correcting the obstruction at 28

In the accelerated interval $B[25,27]$ one can use a lift
$b_8$ of $Z_{25}[8]$ to change the obstruction at $X_{28}$
by exactly 8 on the second page. Its stabilized Hopf image
through 25 vanishes already on the interval $S[24,25]$.
Here is the argument keeping track of the terminal correction.

Choose $q$ on $A[24,25]$ leading on $X_{24}[2]$. Then $Jq$ on
$B[25,26]$ has obstruction at 27 given by $JY_{26}[16]$, zero
on the second page. A change at 26 removes the first boundary,
giving $b_8$ through 27. Its third column is 8 modulo the second
image spanned by 2. If needed, add a lift of $Z_{26}[1]$ through
27 to remove 2. Any remaining first boundary is adjustable at 27.

This choice agrees with $Jq$ through 25. Use the second relative
observation above with $q|_{24}$. The resulting class on
$C[25,26]$ has symbol mapping by $\phi$ to $Y_{26}[16]$, so it
differs from $c_{16}$ on that page by $H Z_{26}$. Both have
zero stabilization by the preceding test and the
[primary comparison](math/75-h/hopf.py). The possible first boundary at
25 vanishes on $S[24,25]$. This argument allows a change at 26
which need not itself be a first cycle.

<a id="h-hopf-reading-the-stabilized-preimage"></a>

### Reading the stabilized preimage

The [right product from 23](math/60-incoming32#an-eta-product-from-grade-23)
gives a class $b_5$ through 27 on $Z_{25}$ with bits 1 and 4
both one. It starts at 25, and its second column vanishes.
The same calculation supplies a connecting class $b_{32}$
with symbol 32. Modify $x$ by $X_{24}[2]$ if required, and
modify $c$ by the same multiple of $c_{16}$. Then the resulting
symbol (2) agrees with a combination $b$ of $b_5,b_{32}$.
Its absolute class agrees with $Jx$ through 25. Indeed all
first boundaries used to match the representatives become
zero in that group.

Use the second relative observation with this $b$ and the
restriction of $x$ through 24. We obtain $z$ on $C[25,26]$ with
$\phi[z_{25}]$ the modified $y$. Thus $[z_{25}]$ differs from
the modified $c$ by $H Z_{26}$, whose stabilization is zero
by the primary comparison.

The absolute class of $\sigma H b_{32}$ is zero. For $b_5$ use
$\sigma H b_5=\eta\,\sigma H x_5$, with $x_5$ the lift of
$X_{23}[12]$ in the cited calculation. We detail the interval
used to remove the initial layer of this product. The
[primary comparison](math/75-h/hopf.py) gives
$$
       \sigma H X_{23}[12]=0,\qquad
       \sigma H Z_{25}[5]=\sigma H Z_{25}[32]=0.
$$
It also vanishes on $Z_{25}[8]$ since this is $J X_{24}[2]$.

Use the [relative image groups](math/66-hidden19#retaining-three-layers)
$Q(21;22,24;25)$ and $Q(22;23,25;26)$ on the stable sphere.
The first contains $\sigma H x_5$ and the second contains its
right product by $\eta$. In the first group choose a representative
starting at 23 by the vanishing on $X_{23}[12]$. Its product
starts at 24 with at most bit 4, the only primary right column
from $S(195,23)$. But in the second group the same class is
$\sigma H b_5$, whose symbol at 24 is zero by the three
vanishings on $Z_{25}$. The only incoming images at 24 from
22 or later are second images in $\langle1,2,16\rangle$ by the
[sphere columns](math/75-h/v.hpp). Hence bit 4 also vanishes before
taking the quotient.

In the minimal stable tower use the constant auxiliary null on
the cone of $\eta$ at the initial layer. Every interval from
$S(195,23)$ and $S(195,24)$ to $S(196,25)[2]$ is direct or
empty, and every corresponding $Sq^2$ entry vanishes in the
[signed test](math/75-h/hopf.hpp). The preceding primary obstruction
has just been shown to vanish. Thus the product admits a
representative at 25 with bit 2 zero. In more detail the cone
calculation keeps the given bottom lift, with zero auxiliary
input at 23. A change on the auxiliary cell at 24 has zero
first scalar, and every correction to the bottom at 24 is
included in the test. Passing to absolute groups can add an
earlier incoming symbol at 25. This is why the conclusion in
(1) is taken modulo the incoming images.

Consequently the test on $\sigma c$ is zero modulo incoming
images. For a lift through 30, the only direction that could
remain in $S(196,25)$ modulo incoming images is bit 2, by
[the stable source reduction](#h-v). Hence (1) follows.
A ninth incoming on $H v$ would have this kind of source,
contradicting the nonzero stabilized image through page eight.
The same relative argument as in [the terminal test](#h-v),
using $H$ before stabilization, now applies one layer farther
down, to $P[26,35]$.

<a id="h-hopf-replay"></a>

### Replay

Run `python3 -B math/75-h/hopf.py` at the repository root. The
test uses the ordinary chart of §44, the left product and
stabilized Hopf comparison equations of §74, and a short signed
stable interval. The third column from $X_{23}[8]$ uses the
[additional signed check in §44](math/44-doubling/through28.md).

[Back to the proof index](#proof-index)

---

<a id="h-v27"></a>

## Replacing a five-sphere source by a Hopf image through 27

Use the [finite EHP sequence](math/74-theory/finite.md), the
[relative conventions](#h-hopf-two-relative-observations) and
the [saturation through 27](math/57-moore/survival.md).
Write $A,B$ for the two copies of the three-sphere tower and
$C$ for the five-sphere tower in that sequence. Intervals use
the original layer numbers on each tower. Write $Y,X,Z$ for
the three-sphere second pages in degrees $199,200,201$.

For a class $c$ of degree 201 on $C[23,31]$, the absolute
restriction through 27 has the form
$$
  \boxed{c|_{27}=H z,\qquad
      z\in\pi_{201} B[22,28],\qquad z_{22}=0\text{ or }2.}       \tag{1}
$$
Here the right side also maps to the absolute group. The
comparison includes classes that start later than 23.
The symbol 2 in (1) is an outstanding possibility.

<a id="h-v27-the-sources-of-saturation"></a>

### The sources of saturation

The [counts through 27](math/57-moore/survival.md) give the following
lower bounds on losses with source at least 20.

| Source $X_s$ | 20 | 21 | 22 | 23 | 24 |
|---|---:|---:|---:|---:|---:|
| Losses by 27 | 3 | 5 | 2 | 2 | 2 |

All 14 losses land at $Y_{23}$ through $Y_{27}$. In particular
the second columns out of $X_{20}$ are zero. The raw cycle bounds
in this target range, from the [prefix tests](math/74-rank/prefix.md#vanishing),
are $1,3,3,3,4$ and sum to 14. They require at most the cutoff 31.
It follows that every raw cycle in this range lifting through 31
is a sum of connecting symbols with source at least 20.
For clarity, the independent differential images are counted in
each target in increasing order of the page. Each can be represented
by a raw symbol by taking a source through the preceding cutoff
and its connecting class on the tail. These symbols are independent
because on each successive page their images are independent
modulo the previous ones. They attain the bound in each layer.

<a id="h-v27-passing-to-a-relative-hopf-preimage"></a>

### Passing to a relative Hopf preimage

Take $\phi c$ on $A[23,31]$. Its single-layer image at 23 vanishes,
so choose a lift starting at 24. Its initial symbol at 24 can be
removed by the preceding count. Choose the corresponding source
through 23 starting at 20 or later and subtract its connecting
class through 31. This preserves the image on $A[20,31]$ by exactness
of the interval sequence. The same operation successively removes
the symbols at 25, 26 and 27. A first boundary used to match a
symbol is itself removed by a connecting class from the preceding
layer, also at least 20. Thus $\phi c=0$ on $A[20,27]$.

By exactness on accelerated intervals, $c$ on $C[20,27]$ lifts to
$B[21,28]$. Use the [reductions at 21 and 22](math/60-incoming32#remaining-possibilities-at-grades-21-through-23).
The third column of $Z_{21}[1]$ is nonzero modulo second images
and $Z_{21}[2]$ is a connecting class from degree 202 at 17.
Remove the latter if present. At $Z_{22}$ bit 1 is excluded by
the second test. The second and third images span $10,4,16$,
so choose the remaining symbol to be 0 or 2. Subtraction of these
connecting representatives preserves the absolute class, proving
(1). This last step is why (1) asserts agreement on the absolute
group.

[Back to the proof index](#proof-index)

---

<a id="h-v23"></a>

## The five-sphere source in filtration 23

Use the [accelerated finite EHP sequence](math/74-theory/finite.md),
the [algebraic EHP comparison](math/74-theory/lambda.md), and the
hypotheses of the [stable source test](#h-v). Write $U(n,s)$ for
the three-sphere second page, $C(n,s)$ for the five-sphere second
page and $S(k,s)$ for the stable second page in stem $k$. Write
$X,Y,T,Z$ for $U$ in degrees $200,199,198,201$ respectively.

Suppose $c$ is a symbol in $C(201,23)$ lifting through 26. Then
$$
       \boxed{\sigma c\in\langle S(196,23)[8]\rangle
               =\operatorname{im} d_2|_{S(197,21)}.}             \tag{1}
$$
In particular a five-sphere source starting here cannot give the
stable leading source $S(196,23)[4]$ of the [three possible
sources](#h-v-the-next-three-possible-sources). After subtracting
a stable connecting class one must still consider later leading
symbols. Equation (1) alone does not exclude them.

<a id="h-v23-the-connecting-symbol"></a>

### The connecting symbol

On page two use the exact sequence
$$
 Z_{24}\xrightarrow H C(201,23)\xrightarrow\phi Y_{24}
                    \xrightarrow J X_{25}.
$$
As in the [test at 28](math/74-theory/j34.md), the finite connecting
map $\phi$ preserves the cutoffs and is zero on homotopy of each
single accelerated layer, because $H$ is onto on layers. Acting
on an interval $[s,s+1]$ gives the displayed page-two operation
of shift one, by reading the symbol at $s+1$ modulo first
boundaries. For a lift through a higher cutoff $t$ its image lifts
through $t+1$. Indeed the obstruction on the next layer is the
image of an obstruction under that zero layer map. A representative
starting at $s+1$ can be used throughout by lifting off the zero
at $s$.

In particular $\phi c$ lifts through 27. Its possible symbols are
contained in $\langle4,8,16\rangle$. The [ordinary second
columns](math/44-doubling/ordinary28.txt) at $Y_{24}$ are
$0,12,0,0,0$. The same data give zero third differential on
$4,8,16$. The [raw test](math/49-targets/ranks.hpp) at $T_{26}[8]$
and $T_{27}[2]$ rules out the remaining unit 1 through 27.
Thus no sum containing 1 can lift either.

We also need
$$
                  \phi d_2 c'=d_2\phi c'
                    \quad(c'\in C(202,21)).                  \tag{2}
$$
Represent $c'$ on $[21,22]$ and take its obstruction on $[23,24]$.
The first symbol of this obstruction represents $d_2 c'$. Applying
the finite connecting map gives, up to sign, the obstruction of
the image of the representative on $[21,22]$, by naturality for
the two cutoff sequences. It starts at 24. Its terminal symbol
modulo first boundaries reads $\phi d_2 c'$. Equivalently extend
the image of the original representative through 23, possible
by the preceding argument, and read its obstruction at 24.
The difference between extensions is a last-layer class at 23,
changing the result only by a first boundary. This second reading
is $d_2\phi c'$, proving (2).

<a id="h-v23-three-comparison-lifts"></a>

### Three comparison lifts

The [primary checks](math/75-h/v23.py) give
$$
 \begin{array}{c|c|c}
  x & Jx & \text{operation on }x \\ \hline
  X_{22}[2]&0&d_2 x=Y_{24}[4]\\
  T_{23}[4]&0&h_1 x=Y_{24}[16]\\
  U(196,23)[1]&0&h_2 x=Y_{24}[24].
 \end{array}
$$
For the first line choose $c'\in C(202,21)$ over $x$ under
$\phi$. Equation (2) gives a preimage of $Y_{24}[4]$ by taking
$d_2 c'$. Its stabilization is a second boundary.

For the last two lines choose preimages of $x$ in $C(200,22)$ and
$C(198,22)$ under $\phi$. Multiply by $h_1$ and $h_2$ on the
right. These products commute with $\phi$ by the short exact
sequence of lambda complexes, since all maps before taking the
boundary respect right multiplication. Both products stabilize
to zero. The primary columns from $S(195,22)$ by $h_1$ and
$S(193,22)$ by $h_2$ to $S(196,23)$ are identically zero.

The three resulting images $4,16,24$ span $\langle4,8,16\rangle$.
Any other choice with the same $\phi$ image differs by $H Z_{24}$,
whose stabilization is zero by the primary Hopf comparison.
The [signed second columns](#h-v-the-next-three-possible-sources)
now give (1).

<a id="h-v23-replay"></a>

### Replay

Run the following from the repository root.

    python3 -B math/75-h/v23.py
    python3 -B math/75-h/v.py

The [first driver](math/75-h/v23.py) uses the [§73 left-product
equations](math/73-doubles/left.cc) through input degree 203 and
filtration 36. It retains the [§60 resolution](math/60-targets15/upper.py)
through operation degree 12. For square equations of degrees
13 through 16 it uses only squares whose bottom input has degree
at least 183 and filtration at least 10. The primary data of
§§45, 44 and 49 cover every intervening entry there. The driver
adds no gauge equations. It also extends the [§74 primary Hopf
comparison](math/74-theory/j34.py) to degree 201 and checks the
ordinary columns and the stable right products.

[Back to the proof index](#proof-index)

---

<a id="h-vleft"></a>

## The second left product at grade 20

Use the ordinary three-sphere tower with $Y,X,Z$ in degrees
$199,200,201$. Use $Jx=\eta_3 Ex$ with the filtered comparison
of [§73](math/73-doubles) and the signed mixed hypotheses of
[§15](math/15-prime2-comparison). A mask in front of a vector
is a binary dot product.

Let $x$ start at $X_{20}[1]$ and be defined through 21.
Then $Jx$ through 22 admits a representative starting on $Z_{22}$
and satisfies
$$
                  \boxed{[10]\,(Jx)_{22}=0.}
$$
The test is the sum of the bits 2 and 8, so it kills the three
connecting masks $10,4,16$. The same primary calculation gives
$$
                 [4]J y=[4]y,\qquad y\in Y_{25},
$$
where the left side is read on $X_{26}$. In particular it gives
$0,0,1$ on the three masks $1,2,12$.

<a id="h-vleft-the-two-equations"></a>

### The two equations

Write $A$ for the primary ordinary arrows, $V$ for their signed
secondary entries, $F$ for the primary comparison for $J$ and
$G$ for its mixed secondary entries. In ordinary indexing an
arrow of $A$ or $V$ from degree $n$ to $m$ has operation degree
$m+1-n$. For $F$ or $G$ this degree is $m-1-n$.
Their grade increases are respectively $1,2,1,2$.

Take the mixed equations from $X_{20}[1]$ to units $4,16$
of degree 203 at grade 23. Retain the second Milnor coefficient
in operation degree three, dual to $\xi_2$. The
[primary calculation](math/75-h/vleft.py) gives these facts.

* On the source the only ordinary primary arrow through degree
  203 goes to degree 203 with operation degree four.
* Into the two outputs, the ordinary primary arrows from degrees
  at least 200 come respectively from $Z_{22}[2]$ and $Z_{22}[8]$,
  each with coefficient mask 2 in degree three. The second
  output also has an arrow of degree four from $X_{22}[2]$.
* Both the scalar and operation-degree-one columns of $F$ on
  $X_{20}[1]$ vanish. The scalar columns from every $X_{21}$
  have both bits 2 and 8 zero on $Z_{22}$.

In particular only the two asserted entries of $G$ contribute
on summing the two equations. No term with two ordinary primaries
and one primary comparison can contribute a secondary correction.
Such a path would require total operation degree four. If it
starts with an ordinary primary, that arrow already uses four
and the other ordinary arrow uses at least one. If it starts
with the comparison, the comparison uses at least two and the
last arrow at least three. Thus neither the signed correction
nor a carry from primary composites enters here.

For the terms with an ordinary secondary entry before $F$,
only degrees 199 through 202 can intervene. In the signed
coordinates of the [ordinary test](math/75-h/vleft.hpp) **all** these
entries from $X_{20}[1]$ vanish. For a secondary entry after
$F$, only intermediate degrees 203 and 204 need consideration.
At 203 the product is a multiple of $Sq^1 Sq^2=Sq^3$, whose
second Milnor coefficient is zero. At 204 the secondary entries
are scalars from the second differential. The columns of the
three units at grade 21 are $20,0,20$, each giving equal bits
on the two tested outputs. They cancel independently of the
operation-degree-three entries of $F$.

This proves the claimed equality for the mixed secondary entry.
For the interpretation on a lift, there is no intermediate
primary path in either order to the two tested scalar outputs.
The leading scalar comparison is zero, and a change on the next
input layer contributes neither bit by the third primary fact.
Thus the [two-layer reading of the signed comparison](math/74-global/bridge.md#five-signed-equations)
applies to every choice of $x$.

<a id="h-vleft-the-two-inputs-at-grade-21"></a>

### The two inputs at grade 21

For a lift through 22 starting on either $X_{21}[1]$ or
$X_{21}[32]$, the product $Jx$ has zero symbol at 22 and
$$
                       \boxed{[4]\,(Jx)_{23}=0.}
$$
Indeed the primary comparison is zero on both units. Every
$X_{22}$ has primary comparison missing $Z_{23}[4]$, so a change
of lift does not affect the assertion.

Write $T,W$ for degrees 198 and 202. Use three mixed equations
ending on $W_{24}[16]$, taking the coefficient dual to
$\xi_1^d$ in each of the indicated degrees $d$. Since $d$ is a
power of two, any product of two operations of positive degree
has zero coefficient here. Write $g_1,g_{32}$ for the hidden
scalars to $Z_{23}[4]$ on the two inputs and $h$ for the mixed
secondary scalar from $Z_{22}[16]$ to $W_{24}[16]$.
The terms involving $G$ are given in the last column.

| Input | $d$ | Terms |
|---|---:|---|
| $X_{21}[1]$ | 2 | $g_1$ |
| $X_{21}[32]$ | 2 | $g_{32}+h$ |
| $T_{21}[1]$ | 4 | $h$ |

To check these terms, the only ordinary primary predecessors of
the output in degree at least 198 are $X_{23}[4]$ and $Z_{23}[4]$.
The latter has operation $Sq^2$. The primary arrows from the
inputs to $Z_{22}$ in the indicated coefficients are respectively
$0,16,16$.

There is no contribution from $V$ before the primary comparison.
The scalar second columns on the three inputs vanish, and the
primary comparison has zero scalar to $W_{24}[16]$ on all $Z_{23}$.
After the primary comparison the scalar second columns from degree
203 at grade 22 are $64,64,64,0,0$. The only remaining term comes
from $JT_{21}[1]=Y_{22}[16]$. The [signed check](math/75-h/vleft.hpp) gives
zero on its secondary $Sq^4$ coefficient to $W_{24}[16]$.

For completeness, no three-step primary path reaches this test.
The [driver](math/75-h/vleft.py) verifies the following intermediate cells.

* For two ordinary arrows first, the only possible intermediates
  just before the comparison are $X_{23}[16]$ and $Z_{23}[32]$.
  Both comparison entries to the tested output vanish.
* For the comparison in the middle, the ordinary first step can
  reach only $Y_{22}[16],X_{22}[8],Z_{22}[16]$ in degrees at most
  201. From these no comparison reaches either primary predecessor
  of the output.
* For the comparison first, the two primary predecessors of the
  output have only $Y_{22}[1]$ as earlier predecessor of degree
  at least 199. None of the three comparison columns reaches it.

Thus the three sums in the table vanish. The hidden scalars have
the claimed value, with no intermediate primary path to either
scalar test, giving the assertion for every lift.

<a id="h-vleft-what-changes-for-a-five-sphere-source-at-22"></a>

### What changes for a five-sphere source at 22

Use the [finite EHP intervals](#h-hopf-two-relative-observations).
There is a class $c$ on $C[22,27]$ in degree 201 whose fibre
boundary on $A[22,27]$ admits a representative starting at
$Y_{25}[12+\epsilon]$, for some bit $\epsilon$. In particular
the test $[4]J$ there is **one**. No change by the obstruction
of a class starting at $X_{21}$ and lifting through 24 can
alter this bit. The construction only gives a lift through 27.

First the same two degree-three equations used at $X_{20}[1]$
give the opposite result on $X_{20}[2]$. Its scalar comparison
is zero and
$$
                    [10]\,(Jx)_{22}=1
              \qquad (x_{20}=X_{20}[2]).
$$
Here are the changes to those equations.

* The first ordinary primary can now have degree three, to
  $W_{21}[4]$, with coefficient $Sq^3$. Its product with a mixed
  scalar does not contribute to the coefficient dual to $\xi_2$.
  All ordinary first arrows otherwise have degree at least four.
  The only possible three-step correction would require two
  ordinary primaries of degrees three and one followed by a scalar
  comparison from $W_{22}$. All those scalar entries to the tested
  units vanish.
* Before the comparison, the ordinary secondary columns into
  degrees 199 and 200 vanish. In degree 201 a $Sq^2$ entry would
  be followed by $Sq^1$, contributing zero to the test. In degree
  202 the last comparison again vanishes.
* After the comparison the new contribution comes from its
  operation-degree-one column. This is $Sq^1$ on $W_{21}[4]$
  alone. The secondary $Sq^2$ entries from this unit to the two
  outputs are 1 and 0. The product $Sq^2 Sq^1$ has coefficient
  one on $\xi_2$.

The higher degree cases of the first calculation are unchanged.
As before the scalar test has no intermediate primary path.

In the [signed ordinary diagram](math/75-h/vleft.hpp) prescribe together
$$
           X_{20}[2],\quad X_{21}[2],\quad X_{21}[32],
                 \quad X_{22}[2].
$$
In the upward closure the inputs are incomparable and so are
the reached outputs in degree 199 through 25. All intervals
across are direct or empty. The obstruction through 24 is zero
and at 25 it is 12 modulo 1. This gives a class $x$ through 24.
For arbitrary degree-200 inputs from 21 through 24 the rows to
$Y_{24}[8]$ and $Y_{25}[4]$ agree, with the same direct projection
conditions. Therefore if a correction starting at 21 lifts through
24 its obstruction misses $Y_{25}[4]$.

Now take $z$ of the [Moore construction](#h-v22) through 28.
The symbol of $Jx$ at 22 has bit 1 zero by the second test
since it extends through 25. By its computed parity it differs
from $Z_{22}[2]$ by a combination of $10,4,16$. Change $z$ by
the [connecting representatives](math/60-incoming32) for these
masks, obtaining agreement with $Jx$ through 22.

Use the [interval argument](#h-hopf-two-relative-observations)
with the specified null of $H Jx$ through 21. It gives $c$ as
claimed, with boundary represented by the connecting class of
$x$. In passing to the accelerated intervals retain $x$ through
23 and $z$ through 27 as images of lifts through the next layer,
and take any such lifts. Changing the last layer of $x$ changes
its obstruction at 25 only by a first boundary. The low agreement
is on the retained images. On $B[23,25]$ the difference $z-Jx$
has obstruction with bit 4 at $X_{26}$ by the primary calculation
on $Y_{25}$. The only input from 23 onwards contributing to this
bit is $Z_{23}[4]$, with coefficient one. Equivalently this is
the third column, with zero second image on the tested bit.
Thus the possible initial $H Z_{23}$ term at 22 does involve
bit 4 for this representative. The example does not determine
whether this five-sphere class can continue through 33.

<a id="h-vleft-replay"></a>

### Replay

Run the following from the repository root.

    python3 -B math/75-h/vleft.py

The [driver](math/75-h/vleft.py) uses the same primary $J$ equations and
high strip as [the test at 23](#h-v23-replay), without gauge
conditions on $F$. For the signed secondary entries it uses
[§44](math/44-doubling) in the original basis on stems 183 to
209 and grades 18 to 28 with widths $17,16,14,12,10$.

[Back to the proof index](#proof-index)

---

<a id="h-v22"></a>

## A Moore representative for the grade-22 direction

Use the ordinary relative three-sphere tower $B$ and the letters
$T,Y,X,Z,W$ for the units in degrees 198 through 202,
as in the [Hopf preimage calculation](#h-v27).
Write $P=S^{199}\cup_2e^{200}$ and let $f:S^{201}\to P$ be a
coextension of $\eta$. The following construction gives a lift
on $B[22,28]$ for the remaining symbol $Z_{22}[2]$ there.

There is a map $m:P\to B[20,24]$ with bottom $y$ starting at
$Y_{21}[1]$ and with obstruction on the next layer
$$
         (\delta m)_{25}=(T_{25}[16],0).
$$
The product $m f$ has zero symbol through 21 and initial symbol
$Z_{22}[24]$. It extends through 28. To change the symbol to 2,
add connecting representatives from $W_{19}[16]$ and $W_{20}[1]$,
with masks 16 and 10 by the [doubling calculation](#h-sat).
Their absolute images are zero.

<a id="h-v22-the-chosen-inputs"></a>

### The chosen inputs

Use the signed diagram with changes $X_{21}[16]\mapsto18$
and $X_{23}[4]\mapsto12$. Prescribe in the upward closure the
following units, with a bit $a$ chosen below.

| Cell | Inputs |
|---|---|
| Bottom | $Y_{21}[1],Y_{22}[1],aY_{24}[2]$ |
| Top | $X_{20}[1],X_{21}[2]$ |

Apply the [direct lifting argument](math/60-targets15#reading-the-signed-rows).
The [checker](math/75-h/v22.hpp) verifies incomparability of these inputs
and, separately, of the reached tests. Every interval across
is direct or empty. Use scalar entries to the same cell and
$Sq^1$ entries from bottom to top. The bottom and top obstruction
rows through 24 vanish. At 25 they give $(16,0)$, and the bottom
row at 26 gives $12(a+b)$ for some bit $b$ independent of $a$.
Take $a=b$. These are joint projections so that in addition the
obstruction on $[25,27]$ can use only the following units.
In particular the bits 1 and 8 on $Y_{26}$ are one and zero.

| Grade | Bottom | Top |
|---|---|---|
| 25 | 16 | none |
| 26 | none | $1,2,4,16,32$ |
| 27 | $1,2,8$ | all |

For the last bottom restriction, $T_{27}[4]$ lies outside the
upward closure. The value on $Y_{26}[1]$ uses the same direct
projection as at 25.

To compute the product through 22 use the
[Moore cone convention](#h-wlift-computing-the-two-products).
The top contributes by $Sq^2$ and the bottom by the second
Milnor coefficient of degree three. With zero auxiliary input
the joint projection gives zero through 21 and 24 at 22.

<a id="h-v22-continuing-the-product"></a>

### Continuing the product

The obstruction to extending the product is $(\delta m)f$ on
$[25,28]$ up to sign. The grade-28 component of $\delta m$
itself can be omitted since $f$ is zero on primary cohomology.
Use the same cone calculation with the degrees lowered by one
and permit auxiliary inputs at $Z_{25}[2],Z_{25}[8],Z_{26}[1]$.
On the support in the preceding table, only three output bits
are reached. The contributing inputs form an antichain, as do
the outputs, and the intervals across are direct or empty.
The following table gives the three obstruction columns and the
possible auxiliary corrections.

| Input | $X_{27}[32]$ | $X_{28}[8]$ | $X_{28}[2]$ |
|---|---:|---:|---:|
| $Y_{26}[2]$ | 1 | 0 | 0 |
| $Y_{27}[4]$ | 0 | 1 | 0 |
| Each of $T_{27}[1],T_{27}[2]$ | 0 | 0 | 1 |
| $Z_{25}[2]$ | 1 | 0 | 1 |
| $Z_{25}[8]$ | 0 | 1 | 1 |
| $Z_{26}[1]$ | 0 | 0 | 1 |

All other contributions are zero. Choose the last three inputs
successively to kill the three entries. This supplies the required
null and lift through 28. In particular the $Z_{25}[2]$ correction
is the bit 2 of the displayed top obstruction at 26.

<a id="h-v22-initial-stable-projection"></a>

### Initial stable projection

The primary stable Hopf comparison $\sigma H$ is zero on
$X_{20}[1]$, $Y_{21}[1]$, $Y_{24}[2]$ and $Z_{23}[4]$.
Thus $\sigma Hm$ through 23 has a representative starting at
20 with zero bottom at 20. Indeed $m$ is top-only through 20, so
the grade-19 symbol vanishes. On the bottom the first possible
symbol at 20 is the primary image of $Y_{21}[1]$. One can keep
this zero bottom when removing grade 19 by using a top-only null
there. These initial comparisons do not evaluate the later
bottom bit of the [stable product test](#h-eta20).

<a id="h-v22-replay"></a>

### Replay

Run the [driver](math/75-h/v22.py) from the repository root.

    python3 -B math/75-h/v22.py

The signed check uses the data of [§44](math/44-doubling), stems
183 to 209, grades 18 to 28 and widths $17,16,14,12,10,8,6$.
For the [§74 comparison](math/74-theory/j34.py) it uses degree
201 and grade 35, retaining the original degree-12 equations and
adding degrees 13 through 16 with bottom degree at least 183
and grade at least 10 as in the [primary test at 23](#h-v23).
There are no gauge conditions on the comparison.

[Back to the proof index](#proof-index)

---

<a id="h-c24"></a>

## Excluding five-sphere sources from filtration 23 onward

Use the [finite EHP sequence](math/74-theory/finite.md), the notation
and hypotheses of the [Hopf calculation](#h-hopf), and the
[signed left product](#h-vleft). For $v=X_{35}[21]$, the symbol
$H v$ in $C(200,34)$ receives **no incoming differential of length
at most eleven**. In particular
$$
 \boxed{\pi^*v\ne0\quad\text{on the ordinary interval }P[24,35].}
$$
This is relative. The proof also gives a necessary condition one
layer earlier. For a source starting at 22, subtract the
[connecting class at 22](#h-period22) if needed to put the initial
symbol in the form $H\zeta$, with $\zeta\in Z_{23}$. Then
$$
                        [4]\zeta=1
$$
is necessary for that source to hit $H v$. Here and below brackets
preceding a symbol denote a binary dot product.

<a id="h-c24-retaining-the-first-lift"></a>

### Retaining the first lift

Suppose $c$ of degree 201 on $C[22,33]$ has obstruction $H v$
at 34. The connecting subtraction above extends over the tail
and preserves the obstruction. Write $e=[4]\zeta$. A source starting at 23 has a choice
with $\zeta=0$ and therefore $e=0$.

Use accelerated intervals, writing $A,B$ for the two three-sphere
towers, with $J:A\to B$ raising the cutoff by one and $H:B\to C$
lowering it by one. Choose $z_0$ on $B[23,24]$ lifting $c$
through 23 with initial symbol $\zeta$. Indeed a first cycle
representing $\zeta$ lifts one step. Its Hopf image can be matched
on layer 22 by changing the representative by a first boundary,
using surjectivity of $H$ on the preceding layer. The remaining
difference at 23 is covered by surjectivity on the last layer.

Retain this lift when taking the fibre boundary of $c$. It gives
a relative class $y$ of degree 199 on $A[24,33]$ with
$$
                Jy=\partial z_0\quad\text{on }B[25,34]
$$
up to sign. Here $\partial$ denotes the obstruction to extending
over the indicated tail. This is the
[relative connecting square](#h-hopf-two-relative-observations).
In a fibre model the two coordinates of $y$ are the obstruction
to extending $z_0$ and the null of its Hopf image furnished by
$c$. In particular a choice of null for this obstruction in $A$
gives a lift of $c$ in $B$ compatible with that null.

<a id="h-c24-clearing-the-symbol-at-24"></a>

### Clearing the symbol at 24

The [raw bound](#h-v23-the-connecting-symbol) gives
$y_{24}\in\langle4,8,16\rangle$. Use the following
[signed columns](math/75-h/c24.hpp) to choose $x_0$ of degree 200
on $A[21,23]$ with obstruction $y_{24}$.

| Input | Obstruction at 23 | Obstruction at 24 |
|---|---:|---:|
| $X_{22}[2]$ | 0 | 4 |
| $X_{21}[1]$ | 0 | 8 |
| $X_{21}[32]$ | 0 | 16 |

The last column uses the displayed choices of lifts. A first
boundary at 24 is adjustable on layer 23. Thus
$y-\partial x_0$ lifts off 24 to a class $y'$ on $A[25,33]$.

The [two mixed tests at 21](#h-vleft-the-two-inputs-at-grade-21)
show that $Jx_0$ starts at 23 after a first boundary is removed
and misses bit 4 there. This also holds for any contribution from
$X_{22}$. Therefore $z_0-Jx_0$ starts at 23 with bit 4 equal to $e$.
The [third columns from 23](math/60-incoming32#direct-columns-and-partial-lifts)
are $1,0,4,0,8,0$ with zero second ambiguity. Hence
$$
                [4]\,(Jy')_{26}=e.
$$
Indeed on $B[25,26]$ this product is the obstruction of
$z_0-Jx_0$, with a possible sign change on the summands.
Lifting the equality off 25 changes its symbol only by a first
boundary. A change to the lift at 24 contributes a second column
from $Z_{24}$, all of which vanish.

By [the primary left product](#h-vleft) this gives
$[4]y'_{25}=e$. The [direct test](math/75-h/c24.hpp) on $T_{28}[16]$
reads the sum of bits 4 and 8 of $Y_{25}$, with no contribution
from grades 26 or 27. As $y'$ lifts through 28,
$$
                          [8]y'_{25}=e.                      \tag{1}
$$

<a id="h-c24-specifying-the-hopf-preimage"></a>

### Specifying the Hopf preimage

By [saturation through 27](#h-v27-the-sources-of-saturation),
$y'$ vanishes on $A[20,27]$. Choose a null there. Restricted
through 24 it gives a class $x$ of degree 200 on $A[20,24]$
with $\partial x=y'|_{[25,27]}$ up to sign. The same null gives
a lift $z$ of degree 201 on $B[21,28]$ satisfying
$$
       H z=c\text{ on }C[20,27],\qquad
       z|_{[21,22]}=J(\widetilde x|_{[20,21]}).        \tag{2}
$$
Here $\widetilde x=\pm x\pm x_0$ through 23, where $x_0$ is
extended by zero below 21. To see compatibility, enlarge the
interval down to 20 and modify the initial lift $z_0$ through
24 by $Jx_0$ with the appropriate sign. Its obstruction over $c$
is now represented by $y'$ extended by zero at 24 in $A$.
The chosen null changes
this modified lift through 24 by the fibre inclusion applied to
the loop of the null through 23, namely $J(x|_{[20,23]})$.
This is the path description of the connecting square above.
On restriction through 22, $z_0$ is absent. The summand
$x_0$ has zero symbol at 20 and its product misses bits 2 and 8
at 22. Only those bits will be used.

Write $u_i$ for bit $i$ of $x$ at 20. The
[joint projection of §53](math/53-joint#the-common-obstruction)
with zero initial input at 19 gives the rows at
$Y_{23}[1],Y_{24}[4],Y_{25}[8]$ as
$$
                     u_2+d,\qquad d+w_2,\qquad w_2 .
$$
Here $d$ sums bits 2 and 16 at 21 and $w_2$ is bit 2 at 22.
The direct projection applies to the obstruction at 25 before
quotienting by any second or higher images. To transfer this
calculation retain $x$ through 23 in $Q(19;20,23;24)$ as in
[§66](math/66-hidden19#retaining-three-layers). A different
last layer changes the obstruction at 25 only by a first boundary.
A connecting change from 19 extends over the entire tail.
The first two entries vanish by the lift through 24 and the
third is $e$ by (1). Consequently $u_2=e$.

<a id="h-c24-the-other-early-bits"></a>

### The other early bits

Remove $X_{20}[8]$ if present by subtracting the
[connecting representative from $Z_{17}[2]$](math/55-joint21#applying-the-same-normalization-to-a-half)
from $x$ and its $J$ image from $z$. It extends over the tail
and $HJ=0$.

If $X_{20}[4]$ is present, take a lift $t$ of this unit through
25 by [§42](math/42-two-obstructions#why-the-tests-apply-to-a-lift).
Its obstruction at 26 is removable using the
[three images from 23 and 24](#h-hopf-the-first-test-on-the-adjacent-input).
Thus take $t$ through 26. The obstruction of $Jt$ at 28 is
in $\langle 2,8\rangle$ by the [primary columns](math/75-h/vleft.py)
of $J$ on $Y_{27}$. Remove 8 if necessary by the
[correction starting at 25](#h-hopf-correcting-the-obstruction-at-28)
and 2 by a lift of $Z_{26}[1]$. The latter has zero stabilized
Hopf image through 25 by [the primary calculation](math/75-h/hopf.py).
The former also has zero stabilized Hopf image through 25,
including the possible change of lift on layer 26, by the cited
correction argument. Any first boundary at 28 is adjustable at 27.
Subtract the corrected lift through 28 from $z$ and $t$ from $x$.
The absolute equality $\sigma H z=\sigma c$ through 25 is preserved.
No equality of the unstabilized images after this change is needed.

<a id="h-c24-a-single-representative-at-22"></a>

### A single representative at 22

The remaining input at 20 belongs to $\langle1,2\rangle$.
Its $J$ image vanishes at 21. The [secondary left product](#h-vleft)
on the first unit gives zero on the mask 10, and
[the same test on the second unit](#h-vleft-what-changes-for-a-five-sphere-source-at-22)
gives one. Every correction at 21 misses the test. Thus
$$
                   [10]z_{22}=u_2=[4]\zeta=e.
$$
For transfer of the calculation use the [image groups of §66](math/66-hidden19#retaining-three-layers)
$$
         Q(19;20,21;22)\xrightarrow{J} Q(20;21,22;23).
$$
A second image from $W_{20}$ at 22 is a multiple of 10 and
does not affect this test. Since $z$ lifts through 28, bit 1 at
22 vanishes by the second column 57. Thus $z_{22}$ differs from
$e Z_{22}[2]$ by a sum of $10,4,16$, all of which are
[connecting symbols](math/60-incoming32#remaining-possibilities-at-grades-21-through-23).

Fix the [Moore representative](#h-v22) $z_*$ of $Z_{22}[2]$
through 28. Subtract $e z_*$ and the connecting symbols to obtain
$z'$ on $B[23,28]$. In the absolute stable group through 25 we have
$$
                  \sigma c=e\,\sigma H z_*+\sigma H z'.       \tag{3}
$$
In particular the same $z_*$ works for every source at 22.
The [short interval example](#h-vleft-what-changes-for-a-five-sphere-source-at-22)
realizes the exceptional bit through 27. This does not prove a
lift through 33.

<a id="h-c24-the-terminal-obstruction"></a>

### The terminal obstruction

Let $E$ be the subgroup of the absolute stable group in stem
196 through 25 consisting of restrictions from 34. Let $D$
be the image there under $\sigma H$ of degree 201 on $B[23,28]$.
Every element of $D$ which extends through 33 belongs to $E$.
Indeed the [Hopf reduction from 23](#h-hopf24) uses the lift of
the preimage through 28 and, in its stable argument, only the
stable restriction through 25 and its lift through 33.
Subtracting an element of $E$ first gives the same assertion
for $D+E$.

If $\sigma c$ through 25 belonged to $D+E$, it would therefore
extend through 34. Subtracting this extension from $\sigma c$
through 33 would give a stable source starting at 26 with obstruction
$S(195,34)[3]$, contrary to [page-nine survival](#h-v).
Equation (3) therefore requires both
$$
            \boxed{e=1,\qquad \sigma H z_*|_{25}\notin D+E.}
$$
This proves the necessary condition at 22 and rules out all
sources from 23 onward. Finally use the
[relative doubling argument](#h-v-stable-image-and-the-relative-comparison)
on $Q(24;25,35;36)$ with $H$ taking values in
$Q(23;24,34;35)$ on the five-sphere. The terminal image is
nonzero by the exclusion just proved, whereas $H$ vanishes
on doubles. This proves the relative pinch assertion. The
earlier incoming problem on the absolute tower remains open.

<a id="h-c24-replay"></a>

### Replay

Run the following at the repository root, together with the
replays linked in the [Hopf reduction](#h-hopf24-replay).

    python3 -B math/75-h/c24.py
    python3 -B math/75-h/vleft.py
    python3 -B math/75-h/period22.py
    python3 -B math/75-h/v22.py

The [first driver](math/75-h/c24.py) uses the original §44 coordinates
on stems 183 to 209 and layers 18 to 28, with widths
$17,16,14,12$.

[Back to the proof index](#proof-index)

---

<a id="h-at22"></a>

## The stable ninth differential forced by a source at 22

Use the comparisons of [the terminal test](#h-v), with $L$ the
stable sphere tower and $C$ the accelerated five-sphere tower.
Write $v=X_{35}[21]$ and $z=S(195,34)[3]$.

Suppose that a class of degree 201 on $C[22,33]$ has obstruction
$H v$ at 34. Then in the stable sphere spectral sequence
$$
             \boxed{d_9 S(196,25)[2]=z\ne0.}
$$
In particular, this is necessary for a half of $v$ on the ordinary
interval $P[23,35]$. Independently of this hypothesis, the proposed
source has a lift through 33. Neither its survival against earlier
incoming arrows nor its ninth differential is assumed here.

<a id="h-at22-truncating-the-moore-product"></a>

### Truncating the Moore product

By [the reduction to a single representative](#h-c24-a-single-representative-at-22),
the stabilized class through 25 is the sum of $\sigma H z_*$
and $\sigma H z'$ for some $z'$ on $B[23,28]$. Only the restriction
through 23 will be used. The [Hopf reduction](#h-hopf24-the-stable-projection)
writes the second summand as an ordinary right $\eta$ product on
a class starting at 21. This part of that reduction uses the lift
of $z'$ through 28 and does not require a separate lift of its
stabilization through 33.

The [construction of $z_*$](#h-v22) agrees absolutely through 24
with $m f$, where $m$ is defined through 24 on the Moore source
and $f$ is the coextension of $\eta$. Its auxiliary changes start at
25. Consequently through 23 the sum above is a single Moore product
$M f$ in the stable tower. Here $M$ is the stable image of $m$ with
the ordinary $\eta$ factor added on the top pinch. By the
[initial comparisons](#h-v22-initial-stable-projection) we may start
at 20 with bottom zero at 20.

More precisely, use the restriction of $m$ through 23 with its
given lift through 24. The comparison lowers the cutoff by one,
so the stabilized Moore factor is needed in the image through 22
of the stage through 23. Choose any such lift through 23.
Precomposition by $f$ on this restriction is independent of
the last layer because $f$ is zero on mod-two cohomology.
This is the [image-group argument](math/66-hidden19#retaining-three-layers)
for a right product applied to the Moore source. Thus the computation
does not require extending $m$ over its obstruction at 25.

Use the [stable cone test](#h-eta20-the-cone-test) just through
23. Its change on the Moore top and its two auxiliary choices
clear the product through 22. The test on $S(196,23)[4]$ is zero.
All these tests use only inputs of grades at most 22. Lift the
difference from the absolute source through 33 using the specified
null through 22. The [source reductions](#h-v-the-next-three-possible-sources)
now remove the second image at 23 and exclude the other free bit,
so we can start at 24. Subtract the second images there and the
[corrected lift of mask 4](#h-moore) through 34.

The remaining source starts at 25. Up to a second image only
mask 2 can occur on a lift through 33. It must occur since a
source from 26 or later cannot hit $z$. The same observation
excludes any earlier incoming image on that symbol if it hits $z$.
This proves the displayed differential. For the half statement
apply the [relative doubling argument](#h-v-stable-image-and-the-relative-comparison)
to $Q(23;24,35;36)$, now with Hopf target $Q(22;23,34;35)$.

<a id="h-at22-a-lift-of-the-proposed-source-through-33"></a>

### A lift of the proposed source through 33

Use the signed stable calculation and changes of basis in
[the lift from 24](#h-moore). In stem 196 prescribe the following
five inputs. The table gives all nonzero rows of the obstruction
through 30 in stem 195, together with bit 1 at 32.

| Input | 29 | 30 | Bit 1 at 32 |
|---|---:|---:|---:|
| $25[2]$ | $16+32a$ | $2+4b+8a$ | $q$ |
| $26[4]$ | $16$ | $0$ | $r$ |
| $26[16]$ | $0$ | $4$ | $t$ |
| $27[2]$ | $32$ | $8$ | $u$ |
| $28[1]$ | $0$ | $2$ | $w$ |

The letters are direct scalar entries in the same signed diagram.
The [checker](math/75-h/moore.hpp) verifies that these inputs and the
reached outputs separately form antichains. Every interval across
is direct or empty, with no output preceding an input. It also
reduces the Boolean polynomial
$$
                  q+r+bt+au+w=0.
$$
Thus the coefficients $1,1,b,a,1$ lift through 30 with the
indicated bit at 32 zero. No correction at 29 or later reaches
that bit, by the same projection as in the lift from 24.

At 31 the second kernel is spanned by 2 and 4, both second images
from 29. At 32 bit 2 is excluded by the second column. Bit 8 is
excluded by the direct test on $S(194,36)[16]$, which has no other
contributing input from 32 onward. Clear bit 4 by the second
column on $S(196,30)[1]$.

At 33 the direct test on $S(194,36)[1]$ reads $x_1+e x_2$ for
some coefficient $e$. Correct with $S(196,29)[1]$, whose columns
through 32 vanish and whose first two bits at 33 are $e,1$.
The remaining bits 4, 8 and 16 are [incoming](math/74-theory/stable34.md)
from 28 or later. This finishes the lift.

<a id="h-at22-replay"></a>

### Replay

Use the linked earlier checks and run the following from the
repository root.

    python3 -B math/75-h/eta20.py
    python3 -B math/75-h/moore.py

[Back to the proof index](#proof-index)

---

<a id="h-period"></a>

## The stable eta product at the terminal test

Write $L[i,j]$ for the stable sphere tower on grades $i$ through
$j$ inclusive. We use the signed comparison hypotheses of
[§41](math/41-incoming37/stable.md), with the same Lin coordinates.
Let $z$ denote the terminal image of $S(195,34)[3]$. This is the
[stable test for the pinch of $v$](#h-v).

There is an exact product formula. Take any class $y$ on $[30,34]$
in stem 194 whose initial symbol is $a\cdot1+b\cdot68$ in $S(194,30)$,
where $a,b\in\mathbb F_2$. Then
$$
         \boxed{\eta y=b z\qquad\text{on }[28,34].}             \tag{1}
$$
Every such symbol admits a lift. The same conclusion holds on
enlarging further to $[27,34]$ if the symbol differs by a sum of
second and third incoming images. Indeed connecting classes on
$[30,34]$ from $[27,29]$ realize these changes and become zero on
adjoining that interval. The image of $z$ on $[27,34]$ is nonzero
by [the stable test](#h-v). The formula on $[28,34]$ for the
specific symbol $69$ is independent of chart differentials.

Consequently if a class with $b=1$ maps to zero under $\eta$ at the
absolute cutoff 34, $z$ must be an absolute incoming image. Conversely
if its product is nonzero there, the pinch of $v$ is nonzero and
$h\ge1$ by [the rank formulas](#h-cuts). This leaves
the absolute product open.

<a id="h-period-simultaneous-cone-lifts"></a>

### Simultaneous cone lifts

Use the cone of $\eta$ with bottom degree 194 and top degree 196.
Prescribe bottom inputs in stem 194 and auxiliary top inputs in
stem 196. The two obstruction stems are 193 and 195. On an interval
of height one the bottom and top scalar entries and the cross
$Sq^2$ entry compute these obstructions. In each of the simultaneous
tests below the prescribed cells are incomparable. In their upward
closure through 34, every cell of either obstruction stem strictly
above an input has height one from each input it is above. These
obstruction cells are incomparable and none precedes another input.
The [signed check](math/75-h/period.hpp) verifies all these assertions, including
zero entries.

Thus one can prescribe the input symbols together and work in their
upward closure. The obstructions in that closure add as displayed
since every interval being evaluated is direct or empty. This is the
[same lifting argument](math/60-targets15#reading-the-signed-rows)
on both cells. If only a terminal top obstruction remains, the bottom
restriction exists through 34 and its $\eta$ product is represented by
this top obstruction. Indeed the top data through 33 give a null of
the attaching composite through 33. Its discrepancy on extending
the bottom to 34 represents the composite on the full interval, by
the cofiber sequence. A top input never imposes a bottom value.

First work on $[29,34]$. Let $\alpha$ be the scalar on
$S(195,33)[2]\to S(194,36)[1]$. Use either or both of the following
prescriptions. Each entry gives a mask in the indicated stem.

| Prescription | Bottom 30 | Bottom 31 | Top 29 | Top 30 |
|---|---:|---:|---:|---:|
| $P$ | 68 | 0 | 4 | 1 |
| $Q$ | 1 | 4 | 1 | 0 |

Use $A,C,D,E,U,V$ for the obstruction coordinates in the following
table. All other coordinates vanish for both prescriptions and for
each of the four corrections. The table gives the corrections,
with $\rho$ a common undetermined coefficient.

| Output | Bottom 31 unit 1 | Bottom 32 unit 1 | Top 31 unit 1 | Top 31 unit 2 |
|---|---:|---:|---:|---:|
| $A=S(193,33)[2]$ | 1 | 0 | 0 | 0 |
| $C=S(193,34)[4]$ | $\rho$ | 1 | 0 | 0 |
| $D=S(195,33)[8]$ | 0 | 0 | 1 | 0 |
| $E=S(195,33)[16]$ | 0 | 0 | 0 | 1 |
| $U=S(195,34)[1]$ | 0 | 0 | 0 | 0 |
| $V=S(195,34)[2]$ | $\rho$ | 1 | 0 | 1 |

The signed relations give
$$
 U(P)=(V+C+E)(P)=\alpha,\qquad
 U(Q)=(V+C+E)(Q)=1+\alpha .
$$
Eliminate $A,C,D,E$ in that order. This gives terminal top values
$\alpha z$ and $(1+\alpha)z$. In particular $P+Q$ gives $z$
without determining $\alpha$.

The same check detects $z$ on $[29,34]$ directly. Among all stem-196
inputs there, only $S(196,29)[4]$ and $S(196,29)[1]$ can contribute
to $U$. Their coefficients are forced to vanish by the tests on
$S(195,31)[2]$ and $S(195,33)[2]$, respectively. The intervals
to all three tests are direct or empty, so the
[joint test rule](math/42-two-obstructions#why-the-tests-apply-to-a-lift)
applies.

<a id="h-period-removing-all-later-bottom-changes"></a>

### Removing all later bottom changes

The map
$$
       \eta:\pi_{194}L[31,34]\longrightarrow\pi_{195}L[28,34]
$$
vanishes. To see this, the bottom unit 1 at 31 has nonzero second
column $A$, and the bottom unit 1 at 32 has nonzero second column
$C$. Both facts are in the correction table. It therefore suffices
to produce individual lifts at 31 of units $2,4,8$, then at 32 of
unit 2, then at 33 of all units, each having zero product after
adjoining the earlier grades. Subtracting these successively leaves
a terminal bottom class whose product vanishes on the elementary
layer.

* For unit 2 at 31 add bottom unit 1 at 32 and top unit 2 at 31.
  All obstructions vanish.
* For unit 4 at 31 take top units $16$ at 28, $4,8$ at 29 and
  $1$ at 31. The only possible nonzero coordinates are $E,V$,
  and their coefficients coincide. Remove both by top unit 2
  at 31. This correction uses the same fifth arrival as
  [the stable pinch at 33](math/74-theory/stable34.md).
* For the other listed units all obstructions vanish with no
  auxiliary inputs.

These are separate cone lifts using the same direct interval checks.
Thus the product formula for the chosen prescriptions holds for
every lift after adjoining grade 28.

<a id="h-period-identifying-the-third-scalar"></a>

### Identifying the third scalar

The signed rows give zero second column on $S(195,33)[2]$ and
no third entry outside bit 1 of $S(194,36)$. Its third differential
is nonzero by a short product identification in the
[stable staircase](math/32-prime2-dec26-cut37-lemmas/verify_cut37.py).
Indeed multiplication by $g\in S(20,4)$ starting at $S(115,17)$
has the following successive matrices, listing columns as masks.

| Input | Columns |
|---|---|
| $S(115,17)$ | $1,0$ |
| $S(135,21)$ | $1,0,2,0$ |
| $S(155,25)$ | $2,4,8,16$ |
| $S(175,29)$ | $1,2,8,16,0$ |

Thus the image of $g^4$ is the line on unit 2. The chart records
the four successive products on labels
$2530,4518,7079,10368,14825$ and a nonzero third differential
from 14825 to 15234. This gives $\alpha=1$ without identifying
unrelated basis entries. It proves (1).

Run `python3 -B math/75-h/period.py`. The [replay](math/75-h/period.py)
uses the stable primary resolution on stems 151 through 198 and
grades 23 through 37, primary limit 21 and widths
$16,15,13,11,9,7,5$.

[Back to the proof index](#proof-index)

---

<a id="h-moore"></a>

## Lifting the stable filtration-24 source by eta

Use the stable sphere tower $L[i,j]$ with inclusive endpoints and the
signed hypotheses of [§41](math/41-incoming37/stable.md). Let $S(n,s)$
denote the Lin second page in stem $n$ and grade $s$. Then
$$
 \boxed{S(196,24)[4]\text{ lifts to }\pi_{196}L[24,34].}
$$
This removes the tenth differential from the possible incoming
arrows to [the terminal test](#h-v). In particular, a source in the
stable tower starting at 24 or later can hit $S(195,34)[3]$ only
if one starting on $S(196,25)[2]$ can. This deduction uses
the second boundaries at 24 and the source reductions in that test.
It does not require that a lift at 24 before stabilization admit
this same correction.

Write $z$ for the terminal image of $S(195,34)[3]$.

<a id="h-moore-normalizing-the-obstruction-in-degree-194"></a>

### Normalizing the obstruction in degree 194

Suppose $x$ is a class of degree 195 on $[21,29]$. Its connecting
class $y$ in degree 194 is defined on $[30,34]$. Let $b$ be the
coefficient on the unit 4 in its initial symbol. Then
$$
              \eta y=bz\quad\text{on }[27,34].
$$
In fact the second columns from $S(194,30)$, in increasing unit
order, are $0,1,0,0,6,0,0,16,0$. Hence only the units
$1,4,8,32,64,256$ can occur. Subtract second images 8 and 256
from units 1 and 8 at $S(195,28)$, then the third image 96 from
unit 8 at $S(195,27)$. The last has zero second column and its
third column is direct. These connecting classes become zero upon
adjoining $[27,29]$ and preserve $b$.

Now test the lift of the remaining symbol on $S(193,34)[8]$.
The only nonzero entries from grades 30 and later are ones from
the units $4,32,64$ at 30. All tested intervals are direct or
empty, so the [joint projection](math/42-two-obstructions#why-the-tests-apply-to-a-lift)
gives equality of the remaining bits 4 and 64. The symbol has
the form $a\cdot1+b\cdot68$, and the assertion follows from
[the terminal eta calculation](#h-period), including its treatment
of arbitrary later corrections.

The connecting homomorphism commutes with composition by $\eta$,
up to sign, which has no effect on the terminal layer. Thus after
altering $\eta x$ by a class on $[27,29]$, its obstruction
through 34 can be taken to be exactly $bz$. Indeed the kernel of
the map from $[30,34]$ to $[27,34]$ consists of connecting
images from $[27,29]$.

<a id="h-moore-producing-the-class-through-29"></a>

### Producing the class through 29

Use the following units or sums in stem 195. The notation in this
table uses the original resolution basis.

| Input | $X$ | $B$ | $C$ | $E$ | $J$ | $A$ |
|---|---:|---:|---:|---:|---:|---:|
| Grade | 23 | 24 | 25 | 25 | 21 | 23 |
| Mask | 17 | 4 | 2 | 1 | 2 | 8 |

For the signed calculation replace unit 1 in grade 23 by mask 17,
unit 2 in grade 24 by 6, and unit 4 in grade 25 by 12. These changes
are in stem 195 only. Thus all six inputs are individual cells, and
the [checker](math/75-h/moore.hpp) verifies their incomparability.

Use two separate prescriptions. The first uses $X,B,C,E$. The table
gives all obstruction bits through 27, omitting zero rows, then bits
1 and 4 at 28 and bit 4 at 30. Letters in the body denote scalar
entries of the same signed calculation, with no assumed values.

| Output in stem 194 | $X$ | $B$ | $C$ | $E$ |
|---|---:|---:|---:|---:|
| Grade 27 bit 16 | $u$ | 1 | 0 | 0 |
| Grade 27 bit 4 | $v$ | 0 | 1 | 0 |
| Grade 28 bit 1 | $w$ | 0 | 0 | 1 |
| Grade 28 bit 4 | $w$ | 0 | 0 | 1 |
| Grade 30 bit 4 | $q$ | $q_B$ | $q_C$ | $q_E$ |

The second prescription uses $J,A$. Its complete columns through 28
are $p,1$ on grade 26 bit 4 and $1,0$ on grade 28 bit 8. At grade
30 bit 4 the two entries are zero.

For each prescription take the upward closure of the inputs. All
intervals from the inputs to the specified obstruction cells through
27 and on the indicated bits at 28 and 30 are direct or empty. The
tested cells in the closure are incomparable, and none precedes an
input. Thus one can prescribe the input symbols simultaneously.
This uses the [direct lifting argument](math/60-targets15#reading-the-signed-rows).
The first prescription with coefficients $1,u,v,w$ lifts through
27 with bits 1 and 4 zero at 28. The second with coefficients $1,p$
lifts through 27 with obstruction 8 at 28.

The remaining bits of the first obstruction at 28 must lie in
$\langle8,16\rangle$. Indeed the second columns on $S(194,28)$
are $0,8,0,0,0$, and a connecting class must be in their kernel.
Add the second lift as needed and use the second column on
$S(195,26)[2]$ to clear bit 16. At 29 the second columns of
$S(194,29)$ are $4,32,0$, so only bit 4 is possible. Clear it
by the second column on $S(195,27)[4]$. This gives $x$ through 29.

To evaluate grade 30 bit 4 of its obstruction, restrict to the
downward closure of that output. No stem-195 input at 26 through
29 belongs to it. In the upward closure of the six initial inputs
every path to this output from an initial input is direct. Thus
the later nulls and all three corrections at 28 and 29 leave the
projected scalar of the first prescription unchanged. In particular
$$
                  b=q+u q_B+v q_C+w q_E.
$$

<a id="h-moore-the-nonlinear-relation-and-the-product"></a>

### The nonlinear relation and the product

The signed equations imply
$$
                 q+u q_B+v q_C+w q_E=0.
$$
For this test it matters that monomials in the elimination represent
products of Boolean coefficients. Form the four terms in that ring,
reduce their sum by the pivot equations, then distribute the
abbreviations occurring in the remaining products. The resulting
polynomial is identically zero. The [checker](math/75-h/moore.hpp) verifies
this identity with no specialization of the coefficients.

It remains to read the product of $x$ before the correction on
$[27,29]$. On the cone of $\eta$ use the six inputs above on the
bottom and a possible auxiliary top input $S(197,22)[1]$.
Through 24 the only nonzero top projections are the following.
The cross entries are the $Sq^2$ coefficients.

| Output in stem 196 | $X$ | $J$ | Auxiliary |
|---|---:|---:|---:|
| Grade 24 bit 1 | 0 | $t$ | 1 |
| Grade 24 bit 4 | 1 | 0 | 0 |

The direct test with incomparable inputs and outputs applies here
as in [the terminal product calculation](#h-period).
Choose the auxiliary coefficient to cancel bit 1. Thus the product
has a representative starting at 24 with mask 4. In this same
gauge there is no extra input on $S(196,25)[2]$. More generally,
neither $S(196,23)[4]$ nor $S(196,25)[2]$ has any predecessor in
stems 195 and 197 from grade 20, or in stem 196 from grade 22,
up to the grade of the test. This includes all the prescribed cells.
Take the zero initial auxiliary null at grade 21. This observation
is about this choice of representative, with no separate claim of
a canonical coordinate on arbitrary two-layer lifts.

Since $b=0$, change the product on $[27,29]$ as above and extend
through 34. More explicitly, the restriction through 23 is still
zero with the prescribed null. The exact sequence for the interval
then lifts the result into $L[24,34]$ using this same null, so its
grade-24 mask is unchanged.

<a id="h-moore-replay"></a>

### Replay

Run the following from the repository root with assertions enabled.

    python3 -B math/75-h/period.py
    python3 -B math/75-h/moore.py

The [second driver](math/75-h/moore.py) uses the Lin primary resolution on
stems 145 through 198 and grades 14 through 36, primary degree
limit 21 and widths $18,17,15,13,11,9,7,5,3$. It checks the inverse
basis change before running the signed calculation. No staircase
equations are added to that calculation.

[Back to the proof index](#proof-index)

---

<a id="h-early"></a>

## The stable square in filtration 22

Use the sphere and chart hypotheses of the [terminal test](#h-v),
including the chart's primary products. Numbers with five or fewer
decimal digits used as chart labels below refer to the bundled
staircase. We prove
$$
       \boxed{d_{12}\colon S(196,22)\longrightarrow S(195,34)
               \text{ has zero image}.}
$$
In fact every symbol in the source lifts through filtration 34.
Here a lift is relative to filtration 22, so an earlier incoming
boundary also supplies a lift. This removes filtration 22 from the
possible leading filtrations for the stable obstruction to the pinch.
The argument does not exclude sources starting earlier.

<a id="h-early-the-filtration-used-for-the-square"></a>

### The filtration used for the square

Use the ordinary mod-two stable Adams cosimplicial resolution
$E^\bullet$ of the sphere by smash powers of $H\mathbb F_2$.
Take the commutative filtered ring spectrum
$$
       R_p=\operatorname{Tot}(\tau_{\ge p}E^\bullet).
$$
The structure follows from the maps on connective covers under
smash and the lax symmetric monoidal structure on totalization.
Work equivalently with its graded ring over the graded sphere
polynomial algebra on $\lambda$ of degree $(0,-1)$. Multiplication
by $\lambda$ lowers $p$ by one. Write $H=R/\lambda$, $N=R/\lambda^2$.
Both quotients can be taken by base change along the corresponding
truncated polynomial algebra, with powers past the cutoff sent to
the basepoint of the graded monoid. Their underlying modules are
the cofibres of the indicated powers. A shift $[a,b]$ adds $a$
to the homotopy degree and $b$ to the grading.

We use the following indexing facts.
$$
   \pi_{n,p}H=S(n,p-n),\qquad
   d_j(R)=d_{j+1}(\text{Adams}).
$$
Indeed the layer is the totalization of the Eilenberg–Mac Lane
spectra on the degree-$p$ homotopy cosimplicial groups, with the
usual cobar product. Its degree-zero graded piece is $H\mathbb F_2$,
so $H$ is an $H\mathbb F_2$-algebra.

Here is the finite comparison for the indexing. Write $s=p-n$.
A lift through $p+d-1$ on $R$ and a lift through column $s+d$
in the ordinary totalization tower give the same possible leading
symbols modulo first boundaries. Use the common rectangle with
columns $s,\ldots,s+d$ and homotopy degrees $p,\ldots,p+d-1$,
taking columns by the fibre between partial totalizations.
The normalized cell in column $k$ and homotopy degree $t$ is
concentrated in degree $t-k$. For the column interval one can
discard $t<p$ without changing $\pi_n$ and lift back over
$t\ge p+d$ since those cells are at least $n$-connective.
For the row interval, columns below $s$ have degrees at least $n+1$
and columns above $s+d$ have degrees at most $n-2$. Thus the
rectangle maps onto $\pi_n$ of this row interval. The possible
leading ambiguity from the lower columns is precisely a first
boundary. These comparisons use finite row intervals, for which
the high-column tails tend to arbitrarily negative degrees.

For the differential take columns $s,\ldots,s+d+1$ and rows
$p,\ldots,p+d$. A lift on the preceding columns, restricted to
these rows, has obstruction in the last column at its top row.
Equally, it extends across the last column on the preceding rows,
whose last-column cells lie below degree $n-1$. The obstruction
to adding the top row then has the same representative at the
corner, up to sign. This is the connecting square of the two
restrictions. Passing to row homotopy takes the class modulo
first boundaries. In particular the first connecting map on $H$
is the ordinary $d_2$. For incoming images through length $d+1$
at $(n,p)$ one can also compare the kernels on the corner of
columns $s-d-1,\ldots,s$ and rows $p-d,\ldots,p$. Extra lower
rows have degrees at most $n$, extra upper rows at least $n+1$,
extra lower columns at least $n+2$, and extra upper columns at
most $n-1$. Thus the kernel on that corner agrees in the two
towers after taking first homology.

A second boundary $b$ always has a lift to $R$ annihilated by
$\lambda$, by the connecting map from $H$. We will also use
$$
    \ker(\pi_{n,p}N\to\pi_{n,p}H)
      = \lambda\big(\pi_{n,p+1}H/\operatorname{im}d_2\big).
                                                               \tag{1}
$$
These statements hold for the same reductions of any $R$-module,
with its own first connecting map.

<a id="h-early-the-root-and-its-moore-extension"></a>

### The root and its Moore extension

At $(196,22)$ the first three labels $12895,12896,12897$ are
respectively a second boundary, a fourth boundary and a permanent
cycle. The fourth is the square of label $1530$ at $(98,11)$.
Its root supports the chart arrow $d_6(1530)=1711$. Take a lift
$x\in\pi_{98,109}(R/\lambda^5)$ of the root and let
$y\in\pi_{97,114}R$ be its obstruction. In $H$ its symbol is zero
or $1711=gz$ where $z=e_0[B_4]\in S(77,13)$. Below one can use
$z=0$ in the zero case. Choose a lift to $R$ of the permanent
cycle $g\in S(20,4)$.

In fact $2y=0$ in $R$. The element $2x$ starts one layer higher.
In successive filtrations $12,13,14,15$ the available symbols
of stem 98 are as follows.

| Filtration | Second noncycles | Symbols lifting to $R$ |
|---|---|---|
| 12 | 1566 | 1565 |
| 13 | 1596 | |
| 14 | 1649 | 1647, 1648 |
| 15 | | 1679 |

Here $1565$ is a third boundary. All other entries on the right
are permanent cycles. In each row the noncycle would obstruct the
lift within the given interval. Subtract lifts of the other symbols
one row at a time. This lifts $2x$ to $R$ and proves the claim.
Thus $y$ extends to $\widetilde y\colon V[97,114]\to R$, with
$V$ the mod-two Moore spectrum, using free $R$-modules implicitly.
The extension in $H$ is unique since $S(98,16)=0$.
In particular it equals $g\widetilde z$, taking the extension
of $z$ with zero top component in the mod-two splitting of $V$.

<a id="h-early-a-representative-of-the-square-obstruction"></a>

### A representative of the square obstruction

For a module $A$ put
$$
   D(A)=S^1_+\wedge_{C_2}(A\otimes_R A)
       =\operatorname{cofib}(1-\tau\colon A\otimes_R A
                                      \to A\otimes_R A),
$$
with antipodal action on the circle and interchange $\tau$.
There is a multiplication $D(R)\to R$ from collapse of the circle.
This construction commutes with extension of scalars, and a scalar
shift by $\lambda$ on input gives $\lambda^2$ on output.

Here are details of a class $q$ in degree 195 of
$D(V[97,0])$, first constructed over the sphere. Use cells $a,b$
of dimensions 97 and 98 with $\partial b=2a$. Write $s$ on
a tensor for the suspended cells in the cofiber, with
$\partial(su)=u-\tau u-s\partial u$. The cycle
$$
                    s(a a)-b a
$$
is realized by a sphere on the 195-skeleton, by the cellular
boundary to the bottom sphere. Choose any such realization.
Set
$$
        Q=D(\widetilde y)_*q\in\pi_{195,228}D(R),
        \qquad w=\mu_*Q\in\pi_{195,228}R .
$$
Then $w$ is the obstruction to a lift of $x^2$ through grading 227.

To verify this, attach a cell $c$ of dimension 98 at grading 109
to the two cells at grading 114 by $\partial c=\lambda^5 a$.
Map this module to $R$ by $\widetilde y$ and the null of
$\lambda^5 y$ representing $x$. In its square $D$ the cells with
$c$ have grades 218 and 223, the others 228. Equivalently do this
construction first over the filtered sphere. At cutoff from below
218 the underlying cell attachment is $\partial c=a$, so the
three-cell spectrum is equivalent to $S^{98}$. Its $D$ is
196-connective, and $q$ on the part from 228 therefore bounds
a relative class in degree 196. Its coefficient on $c c$ is odd.
Indeed an integral cellular filling of the given representative is
$$
                   c c-s(c a)-b c .
$$
Two fillings differ, after adjustment on the part from 228,
by an absolute cycle. The degree-196 homology of the full $D$
is generated by $(b-2c)^2$, whose $c c$ coefficient is four,
and cellular boundaries have zero $c c$ coefficient. Mapping the
relative class to $R$ by multiplication now gives leading symbol
$x^2$ and obstruction $w$ as asserted.

<a id="h-early-factoring-the-obstruction-at-the-two-relevant-gradings"></a>

### Factoring the obstruction at the two relevant gradings

Let $M$ be the cofiber of $g\colon R[20,24]\to R$, with
$j\colon R\to M$, and put $L=D(M)/D(R)$. We use the
two-step filtration of $L$ with submodule and quotient
$$
  B=R[21,24]\oplus R[22,24],\qquad
  T=V[42,48].
                                                               \tag{2}
$$
Indeed, in the tensor square the two mixed cells are interchanged,
giving the two cells of the free circle after applying $D$. The
last cell of the tensor square has interchange of degree $-1$,
giving the Moore spectrum. The connecting map $T\to\Sigma B$
on projection to the second summand is, up to sign, the top-cell
pinch followed by $g$. To see the coefficient, denote the new
cell by $e$, with attaching map $g$, and the two mixed cells by
$u=e\otimes 1$ and $v=1\otimes e$. The boundary of $e e$ in the
mixed pair is $(v-u)g$. Adding $(su)g$ kills this boundary.
The boundary of $s(e e)$ modulo twice this corrected cell has
mixed term $-s(u+v)g$, a single free-circle generator times $g$.
To see this at the level of spectra, before taking the circle
construction the mixed pair is coinduced from one cell. Thus
the equivariant attaching map is determined by its projection
to that cell, namely $g$ up to sign. It factors as $g$ on
the mixed cells after the coinduction unit. For the latter map
the claimed projection is the degree-one transfer just computed
on the top cell. The bottom cell is one dimension below the
target sphere, so the degree determines the map from the Moore
spectrum modulo two. The composite
$B\to L\to\Sigma D(R)\to\Sigma R$ is $g$ on the first
summand and zero on the second, using the splitting by circle
collapse.

The element $Q$ modulo $\lambda^2$ has a preimage
$$
                r\in\pi_{196,228}(L\otimes_R N)
$$
under the connecting map. We specify its reduction modulo
$\lambda$. Null $j\widetilde y$ modulo $\lambda$ by
$\widetilde y=g\widetilde z$ and the cone on $g$.
Such a null, including the chosen homotopy, is equivalent to a
factorization $j\widetilde y\simeq\lambda b$ in $M$. Applying
$D$ gives a null modulo $\lambda^2$ and hence the stated preimage.
Its reduction is obtained by applying $D$ to the chosen null
modulo $\lambda$. Indeed the factor $D(\lambda)$ is the scalar
$\lambda^2$, zero in the truncated monoid, compatibly with
reduction to the first quotient.

Coning $jg$ and applying $D$ defines a map
$$
             f\colon\Sigma D(R[20,24])\longrightarrow L .
$$
By the preceding choice, $r$ modulo $\lambda$ is the image under
$f$ of the suspended $D(\widetilde z)_*q$, with grading shifted
by 48. The two components of $f$ are defined over $R$. On the
bottom summand $R[41,48]$ it factors as $g$ into the first
summand of $B$, followed by inclusion. Indeed on the zero-skeleton
of the circle the null of $(jg)\otimes(jg)$ can contract just the
first factor, by deforming the diagonal path in the square of
the two nulls. Denote the other component of $f$ by $t$.

Over $H$ the two components of $D(\widetilde z)_*q$ are
$P(z)\in S(155,25)$ and $z^2\in S(154,26)$, where $P$ is the
degree-one operation of the circle on the square. Explicitly the
Moore top maps to zero, leaving the suspended tensor generator.
Projection by circle collapse gives $P$, and the projection to
the suspended summand gives the ordinary square. For a product
$ab$ the Cartan formula here is
$$
                    P(ab)=P(a)b^2+a^2P(b).
$$
This follows by using the same circle for the two squares and
then multiplying. In mod-two homology its degree-one diagonal
is the sum of the two primitive terms. The sign suspensions
are trivial over $H\mathbb F_2$.

We now show that the reduction of $r$ is a first connecting
image in the module $L$. Its two terms are the inclusion of
$gP(z)$ from $B$ and $t z^2$. The square $z^2$ is a second
cycle. At $(154,26)$ the labels are $7081,7082$, the first a
second boundary and the second a second noncycle. Thus the
term $t z^2$ is a connecting image by naturality.

For the other term write $z=e_0[B_4]$.

* $P(e_0)$ is zero or $m$ at $(35,7)$. The square $[B_4]^2$
  is a second cycle and hence in the span of $2992,2993$ at
  $(120,18)$. Label $2992$ is an $h_0$ multiple, so its product
  with $m$ belongs to the $h_0$ image at $(155,25)$, spanned by
  $7078$. Label $2993$ is $k x_{91,11}$. The product $m k$
  is killed by $h_1$, so at $(64,14)$ it belongs to the span
  of $679$. Multiplying that label by $x_{91,11}$ gives
  $7077+7078$.
* $e_0^2$ belongs to the span of $d_0 g$ at $(34,8)$.
  Multiplication by $g$ on $(121,17)$ lands in the span of
  $5060$, and $d_0$ on this label gives $7077+7078$.

Consequently $P(z)$ belongs to the span of $7077,7078$.
Their $g$ products are $10364+10365$ and $10364$ respectively,
the second images from $10176,10175$. This proves the assertion
on the reduction of $r$.

<a id="h-early-removing-the-last-possible-component"></a>

### Removing the last possible component

Subtract from $r$ the reduction of a connecting lift in
$\pi_{196,228}L$, annihilated by $\lambda$. This subtracts from
$w$ an actual first connecting image on $R$, again annihilated by
$\lambda$. Call the remainders $r'$ and $w'$. Now $r'$ has zero
reduction in $H$.

Project $r'$ to $T$ and then its top cell. The result is in
$\pi_{153,180}N$, reduces to zero in $H$, and is killed by $g$
by (2). By (1) the only possible generator of the kernel of
reduction is $\lambda$ times $7214$ at $(153,28)$, since the
other label $7213$ is a second boundary. Its product by $g$ is
$\lambda$ times $10571$, nonzero since the only second image at
$(173,32)$ is $10570$. Thus the top projection vanishes.
The remaining projection to $T$ comes from
$\pi_{154,180}N$ and its reduction on the bottom cell vanishes,
since multiplication by two in $H$ is zero. As $S(154,27)=0$,
(1) shows that the whole projection to $T$ is zero.

We can therefore lift $r'$ from $B$. In particular $w'$ modulo
$\lambda^2$ is $g u$ for $u\in\pi_{175,204}N$. The reduction
of $u$ belongs to the kernel of $g$ on $S(175,29)$. In order
$10364,\ldots,10368$ the products are
$$
                 0,\quad14822,\quad14821,\quad14823,\quad14825 .
$$
The kernel is generated by the second boundary $10364$.
Remove its connecting lift from $u$ if needed, and the corresponding
$g$ multiple from $w'$. The latter change is again an actual class
annihilated by $\lambda$.

The remaining reduction modulo $\lambda^2$ is $\lambda$ times
a $g$ multiple from $S(175,30)$. That image is spanned by
$15043$ at $(195,34)$, with nonzero second differential to
$15233$. It cannot represent the leading symbol of an actual
lift to $R$, even modulo second boundaries. Thus the remainder
vanishes modulo $\lambda^2$.

In all, $w$ differs from a class divisible by $\lambda^2$ by
classes in the kernel of $\lambda$. These are precisely
corrections to the obstruction from grading 227, by exactness.
They preserve the leading symbol at 218. The square therefore
lifts through grading 229. By the finite comparison with $p=218$
and $d=12$, this is a lift through ordinary column $22+12=34$.
In particular the obstruction at $(195,34)$, of grading 229, is
zero modulo earlier incoming images.

<a id="h-early-replay"></a>

### Replay

Run `python3 -B math/75-h/early.py` from the repository root
to check the [chart data](math/75-h/early.py), including the monomials and
products used in the Cartan argument.

[Back to the proof index](#proof-index)

---

<a id="h-period22"></a>

## The five-sphere source in filtration 22

Use the hypotheses and Lin coordinates of [the stable test](#h-v)
and the [finite EHP comparison](math/74-theory/finite.md).
Write $C(n,s)$ for the second page of the five-sphere in absolute
degree $n$ and $S(k,s)$ for the stable second page in stem $k$.
For stabilization $\sigma$ one has
$$
  \boxed{\sigma C(201,22)\subseteq
   \langle S(196,22)[2], S(196,22)[8]\rangle
    =d_2 S(197,20).}
$$
This holds on the whole second page. In particular the stable
symbols $1,4$ are absent before imposing any lifting conditions.

The page-two exact sequence reads
$$
 Z_{23}\xrightarrow H C(201,22)\xrightarrow\phi Y_{23}
     \xrightarrow J X_{24},
 \qquad
 C(202,20)\xrightarrow\phi X_{21}\xrightarrow J Z_{22}.
$$
The [primary checks](math/75-h/period22.py) show that $J X_{21}[2]$
is supported on $Z_{22}[4]$. But $\sigma H Z_{22}[4]$ has bit
2 in $S(196,21)$, so $H J=0$ forces $J X_{21}[2]=0$.

Choose $b\in C(202,20)$ with $\phi b=X_{21}[2]$. The
[compatibility of the boundary](#h-v23-the-connecting-symbol)
and the [second column](math/44-doubling/ordinary28.txt) give
$$
            \phi d_2 b=d_2 X_{21}[2]=Y_{23}[1].
$$
This is the single unit of $Y_{23}$. Hence every element of
$C(201,22)$ differs from a multiple of the five-sphere boundary
$d_2 b$ by $H z$ for some $z\in Z_{23}$. On the six units of
$Z_{23}$ in order, the stable columns of $H$ are
$0,0,2\epsilon,0,2,2$ for some $\epsilon\in\mathbb F_2$.
Both types of summands therefore stabilize to
second boundaries by the [stable second columns](#h-v-the-next-three-possible-sources).

In particular a lift of such a symbol may be adjusted by a genuine
five-sphere connecting class to have its leading symbol in
$H Z_{23}$. After stabilization one can remove the entire leading
symbol by a stable connecting class. These two removals take place
in different towers. A later stable symbol left by the second
removal need not arise from a five-sphere class starting later.

Run `python3 -B math/75-h/period22.py` for the primary comparison
checks. They use the original coordinates at $X_{21}$, with
primary degree limit 12.

[Back to the proof index](#proof-index)

---

<a id="h-hopf24"></a>

## Reducing the Hopf preimage from 23 onward

Use the hypotheses and notation of the [Hopf preimage](#h-v27),
the [terminal test](#h-v) and [finite comparison](#h-hopf).
Write $W$ for the three-sphere layer of degree 202 and $L$ for
the stable tower. The right product $e$ is precomposition by
the suspended $\eta$.

Suppose the class $c$ of [the preimage calculation](#h-v27) has
a lift through 33. Assume its absolute restriction through 27
has the form $H z$ with $z$ on $B[23,28]$. Then the absolute
restriction of $\sigma c$ through 25 extends through 34.
Consequently the obstruction of $c$ at 34 cannot be $H v$,
where $v=X_{35}[21]$. The hypothesis on $z$ here excludes the
additional possibility $Z_{22}[2]$ in that calculation.

<a id="h-hopf24-two-incoming-directions-at-grade-24"></a>

### Two incoming directions at grade 24

Use the signed window of [the incoming test at 34](#h-u). We first
show that $X_{30}[4]$ cannot occur in the obstruction of a lift
starting at $Z_{24}$ and defined through 29. Use the following
ordered list of eight tests.
$$
 X_{27}[1,4,8,32],\quad X_{28}[1,8,2],\quad X_{30}[4].
$$
Allow all $Z$ coordinates at grades 24 through 29. The
[checker](math/75-h/hopf24rows.hpp) verifies that the contributing inputs
and the tested outputs each form an antichain and every interval
across is direct or empty. The tests use the same coordinates by
the [joint projection argument](math/42-two-obstructions#why-the-tests-apply-to-a-lift).

On the first seven tests there is a lower triangular submatrix
with ones on the diagonal. Its columns in order are
$$
 Z_{24}[4,2],\quad Z_{25}[16,2,1,8],\quad Z_{26}[1].
$$
All eight tests vanish on each of the following vectors.
$$
 Z_{24}[7]+Z_{25}[3],\qquad Z_{24}[12],\qquad Z_{25}[5].
$$
They also vanish on every unit at 26 or later other than
$Z_{26}[1]$. The three vectors are independent by their
respective nonpivot bits $Z_{24}[1], Z_{24}[8], Z_{25}[4]$.
Together with the later units they span the kernel of the first
seven tests. These seven vanish on a lift through 29, so the
eighth vanishes as claimed.

Now apply [the last direction at grade 24](math/60-incoming32#the-last-direction-at-grade-24).
There a lift of $W_{19}[17]$ through 22 can have only 0 or 8
as obstruction on $Z_{23}$. The latter case would give a lift
starting at $Z_{24}$ through 29 with bit 4 on $X_{30}$. Hence
the former holds. The fifth image of $W_{19}[17]$ and the third
image of $W_{21}[2]$ exhaust the raw third kernel at $Z_{24}$.

<a id="h-hopf24-the-raw-symbols"></a>

### The raw symbols

For every $z$ as above, take a degree-200 class $x$ on the
three-sphere starting at 21 or later and defined through 26,
and a further degree-200 class $q$ on $A[24,25]$, such that
$$
                    z=e x +J q  \quad\text{through 25}
$$
in the absolute group. The difference through 26 thus has a
representative starting at 26. The following list suffices for
$x$, with the $J$ correction specified below.

| Start of $z$ | Start of $x$ |
|---|---|
| $Z_{23}[8]$ up to 32 | $X_{21}[8]$ |
| $Z_{23}[32]$ | $X_{22}[8]$ |
| $Z_{25}[5]$ up to 32 | $X_{23}[12]$ |

For the first row take the [lift of $X_{21}[8]$ through 25](math/42-two-obstructions#why-the-tests-apply-to-a-lift).
It extends through 26 after corrections starting at 23. Indeed
at $Y_{26}$ the [raw bound](math/49-targets) is three,
exhausted by the [second and third images](math/57-moore/survival.md)
from 24 and 23.

The product extends through 27. Its primary symbol at 22 is
zero. Take zero initial auxiliary coordinate at $W_{21}$ on
the cone of $\eta$. The [direct $Sq^2$ test](math/75-h/hopf24.hpp)
from $X_{21}[8]$ to $Z_{23}$ gives 8. No correction at
$X_{22}$ reaches bit 8. On that layer the only nonzero primary
products are $X_{22}[2,8]$ to $Z_{23}[16,32]$ respectively.
The product lifts through 27, so bit 16 is absent by the
[third columns](math/60-incoming32#direct-columns-and-partial-lifts).
Thus we have the first row up to 32.

For the extension through 28 its obstruction on $X_{28}$ can
be taken in the line on 8. Indeed this is the primary product
of the remaining obstruction at $Y_{27}$ by the
[one-step obstruction rule](#h-right-filtration-shift-and-the-last-obstruction)
and the [right columns](math/75-h/hopf.py). To clear 8 if needed, use
$Z_{25}[8]=J X_{24}[2]$ from the [preceding calculation](#h-hopf).
Choose a lift of $X_{24}[2]$ through 25. Its $J$ image through
26 extends through 27 since $J$ kills the second column
$Y_{26}[16]$. At 28 its obstruction is 8 modulo the second
image 2, which can itself be removed by a correction at 26.
This extra term has zero stabilized Hopf image through 25 by
the [relative correction argument](#h-hopf-correcting-the-obstruction-at-28).

To remove the remaining bit 32 the second product uses the [lift through 27](math/44-doubling/through28.md#a-lift-through-27)
and the primary column to $Z_{23}[32]$. The last product is
the [relative product through 32](math/60-incoming32#an-eta-product-from-grade-23).
At $Z_{23}$ remove the connecting class with bit 2 from
[the calculation through 22](math/60-incoming32#remaining-possibilities-at-grades-21-through-23).
This leaves only the two products in the first rows.

At $Z_{24}$ remove the two connecting directions proved above.
This leaves $Z_{25}$, where
the only possibilities are 5 and 32 and their sums. The unit 32
is incoming and the last row of the table gives the remaining
direction. All changes by connecting classes are made in the
absolute group with representatives through 28.

<a id="h-hopf24-the-stable-projection"></a>

### The stable projection

By the [Hopf comparison](math/75-h/hopf.py) the stabilized Hopf map is zero
on $Z_{26}$. Consequently
$$
          \sigma c=e u\quad\text{through 25},\qquad u=\sigma Hx.
$$
Here $u$ has a representative starting at 21, since the primary
comparison vanishes on $X_{21}[8]$. To track cutoffs, the sum
$x$ is defined through 26. Thus $u$ is defined through 25.
The product with $e$ is ordinary precomposition on these
absolute groups. The corrected left product disappears after
applying $\sigma H$ by the same relative correction argument.

On the sphere cone of $\eta$, the primary right product from
$S(195,21)$ lands in the line $S(196,22)[2]$. Cancel this by the
second column of $S(197,20)[1]$. The product has zero obstruction
on $S(196,23)[4]$ and $S(196,25)[2]$ in the following precise
sense. Take the bottom lift defining $u$. Every contributing
input to those tests in stem 195 from 21 onward or stem 197
from 20 onward is absent in the [signed calculation](#h-moore).
No stem-196 cell from 22 up to the respective target precedes
either test. Consequently, while removing earlier symbols by
changing the auxiliary null in degree 197, both projected
obstructions are zero. The statement also applies to the
difference after subtracting the particular lift at 24 in the
cited calculation. Through 25 that lift too is given by a right
$\eta$ product on a bottom starting at 21 with the indicated
choice of auxiliary null.

More explicitly, the product through 25 has a lift through 33
since $\sigma c$ does. After clearing level 22 use
[the stable reductions](#h-v-the-next-three-possible-sources).
The only possible leading unit at 23 after incoming subtractions
would be 4, excluded by the first zero test. Remove the second
images at 24 and then subtract the [lift through 34](#h-moore)
if bit 4 is present at 24. Thus the remaining class starts
at 25. Its only possible leading unit after incoming
subtractions would be 2, excluded by the second zero test.
These changes through 25 use only auxiliary coordinates at 20 or
later and the specified bottom changes. Hence the absolute class
through 25 extends through 34.

If the obstruction of $c$ were $H v$, subtract such an extension
from the stabilization through 33 and lift the difference off 25.
This gives a stable source starting at 26 with obstruction
$S(195,34)[3]$, contrary to [the terminal test](#h-v).

<a id="h-hopf24-replay"></a>

### Replay

Run the following at the repository root.

    python3 -B math/75-h/hopf24.py
    python3 -B math/75-h/hopf.py
    python3 -B math/75-h/factor.py
    python3 -B math/75-h/moore.py

The first test uses the ordinary data of §44, replacing unit 16 by
mask 18 at $X_{21}$ and unit 4 by mask 12 at $X_{23}$. It reads
the stable right product in the unmodified Lin resolution. The
test of eight ordinary rows is included in the third command.
The final command checks the common stable cone projection in the
same window used to lift the surviving unit at 24.

[Back to the proof index](#proof-index)

---

<a id="h-eta20"></a>

## An earlier stable right product

Use the hypotheses of the [stable test](#h-v) and the signed
diagram with basis changes of [the lift at 24](#h-moore).
Write $L$ for the stable tower. Take the Moore spectrum
$M=S^{194}\cup_2 e^{195}$ and a coextension $f:S^{196}\to M$
of $\eta$, as in [the two products](#h-wlift).

Suppose $m$ on $M$ is defined on $L[20,25]$, with zero bottom
symbol at 20. Suppose the absolute image of $m f$ through 25
extends through 33. Then the only possible remaining test on
this product for extension through 34 is the coordinate
$$
                     \beta=[1]S(194,24)
$$
of its **bottom** in this signed diagram. More precisely, the
product can be reduced, modulo classes extending through 34,
to a source starting at 25 with symbol
$\beta\,S(196,25)[2]$ modulo the second image.
In particular if $m$ comes entirely from the top, any such
product extends through 34. This permits ordinary $\eta$ products
from filtration 20 in the [stable argument](#h-hopf24-the-stable-projection).

<a id="h-eta20-removing-the-fourth-image-before-composing"></a>

### Removing the fourth image before composing

The unit $S(196,16)[1]$ admits a lift through 19. Its direct
entries on stem 195 through 19 are zero, and the entry to
$S(195,20)[8]$ is one. The outputs reached in this list
are incomparable and all the tested intervals direct or empty,
by the [checker](math/75-h/eta20.hpp). Lift in its upward closure and take
the connecting class from 20 onward. The indicated bit is one,
and a correction from 17 or 18 contributes zero to that bit.
It suffices here that this is a connecting class.

Add its pullback on the top cell to $m$ if necessary, so that
the top bit 8 at 20 equals the bottom bit 8 at 21. This operation
preserves the bottom and changes nothing on the absolute tower.
The bottom coordinate at 24 used below is read on the prescribed
bottom. No bottom input from 21 onward precedes that coordinate.

<a id="h-eta20-the-cone-test"></a>

### The cone test

Use the [Moore cone convention](#h-wlift-computing-the-two-products).
The three input stems are 194 on the bottom, 195 on the top
and 197 on the auxiliary cell. Their entries to stem 196 use,
respectively, the second degree-three Milnor coefficient, $Sq^2$
and the scalar. Test all of 21 and 22, and bits 4 at 23 and 2 at 25.
Allow every correction on the bottom from 21 and on the other
cells from 20. The contributing predecessors form an antichain
and so do the reached outputs, and every interval across is
direct or empty. The only nonzero contributions are as follows.
In the table each summand denotes the specified input bit.

| Output | Sum |
|---|---|
| $S(196,22)[1]$ | $S(194,21)[8]+S(195,20)[8]$ |
| $S(196,22)[2]$ | $S(194,21)[4]+S(195,20)[2]+S(195,21)[4]+S(197,20)[1]$ |
| $S(196,22)[8]$ | $S(197,20)[8]$ |
| $S(196,25)[2]$ | $S(194,24)[1]$ |

The first sum vanishes by the chosen change on the top.
Use the two auxiliary coordinates to make the other sums at
22 zero. Both auxiliary inputs start at 20, with no predecessor
among the inputs. Thus there is a null through 22.
No stem-196 cell from 22 up to either of the later tested outputs
precedes it. As in the [Hopf argument](#h-hopf24-the-stable-projection)
we can therefore read the two later tests as earlier obstructions
are cleared, including the changes from connecting classes.

By the [stable leading symbols](#h-v-the-next-three-possible-sources),
the zero test at 23 eliminates the possible source there.
At 24 remove the second images and the
[lift of the remaining unit](#h-moore). That lift is itself
a right product through 25 on a bottom starting at 21 in
stem 195 with auxiliary changes at 20 or later. It can be
subtracted on the Moore top without changing the bottom test.
The remaining class has the indicated bit at 25. The only
other symbol there compatible with the lift through 33 is a
second image. This proves the assertion.

The calculation makes no claim that a particular partially
defined Moore map extends through 25, or that its last coordinate
vanishes. The use of an actual map through 25 avoids a choice
of null on the obstruction at that layer.

<a id="h-eta20-replay"></a>

### Replay

    python3 -B math/75-h/eta20.py
    python3 -B math/75-h/moore.py
    python3 -B math/75-h/v.py

[Back to the proof index](#proof-index)

---

<a id="h-stable19"></a>

## An earlier starting point for the stable eta test

Use the hypotheses of [the stable test](math/75-h/v.md). Suppose a stable
stem-195 class $t$ starts at 18 and lifts through 24. On passing
to the absolute tower one may move $t$ to 19 with symbol zero
or $S(195,19)[4]$. The product $\eta t$ clears through 22 with
zero remaining test at $S(196,23)[4]$. Thus a summand of this
kind on the Moore top is allowed in the [argument from 22](math/75-h/at22.md).

<a id="h-stable19-proof"></a>

### Proof

On a lift from 18 the direct scalar tests on $S(194,20)[8]$
and $S(194,22)[2]$ read bits 1 and 2 of the initial symbol,
respectively. Each has exactly one predecessor in the input
stem. Thus only bits 4 and 8 remain at 18. The unit
$S(196,15)[32]$ lifts through 17 with obstruction at 18
equal to 4 up to 8. Its signed entries to the lower tests
are zero and all the reached outputs are incomparable. The
second column on $S(196,16)[2]$ gives 8. Remove the two bits
at 18 by these connecting classes. The direct test at
$S(194,21)[4]$ now forces bit 1 at 19 to vanish.

To remove bit 2 at 19, take $A=S(196,15)[4]$,
$B=S(196,15)[32]$ and $C=S(196,16)[2]$. Use the
[signed check](math/75-h/stable19.hpp) on all outputs in stem 195 through
19. Up to the unused bit 4 at 19 the only possible rows are

| Input | $18[4]$ | $18[8]$ | $19[2]$ |
|---|---:|---:|---:|
| $A$ | $p$ | $q$ | $1+p$ |
| $B$ | 1 | $r$ | 1 |
| $C$ | 0 | 1 | 0 |

Here $p,q,r$ are local binary coefficients. The inputs and reached
outputs form separate antichains, with all intervening intervals
direct or empty. The sum $A+pB+(q+pr)C$ therefore lifts through
18 and has obstruction at 19 equal to 2 up to 4. Subtract its
connecting class if necessary. This changes nothing absolutely.

For unit 4 there is **no path** to any stem-194 or stem-196
output through 23 in the signed diagram. Lift this unit in its
upward closure on the cone of $\eta$ with zero initial auxiliary
coordinate. The two absent output stems are exactly those of
the bottom and the product obstructions. Thus it has a lift
through 23 whose product vanishes through 23.

Subtract this particular lift through 23 if necessary.
The difference starts at 20. Apply the
[stable cone test](math/75-h/eta20.md#the-cone-test) to this difference,
using the auxiliary choices through 22. The product through 23
is unchanged because the subtracted lift has zero product there.
This argument does not extend the cone calculation to 25.

<a id="h-stable19-replay"></a>

### Replay

Use the linked cone test for the rows from 20 on and run

    python3 -B math/75-h/stable19.py

[Back to the proof index](#proof-index)

---

<a id="h-hopfmix"></a>

## The mixed correction at 25

Use the [primary Hopf comparison](math/74-theory/j34.md#primary-comparison-and-replay)
and the ordinary and stable signed towers of [§33](math/33-secondary)
and [§41](math/41-incoming37/stable.md). Write $F=\sigma H$,
$U(n,s)$ for the ordinary layer in absolute degree $n$ and
$S(k,t)$ for the stable layer in stem $k$. We use the original
coordinates, with $Y=U(199,-)$ and $Z=U(201,-)$.

Write $F_0$ for the primary operation matrix from $U(-,s)$
to $S(-,s-1)$ and $F_1$ for the next operation matrix, from
$U(-,s)$ to $S(-,s)$. For a pair of cells
$U(n,s),S(k,t)$ the operation degree is $k+5-n$. A subscript
in parentheses on an operation denotes a zero-based Milnor
coefficient. All identities below hold jointly, before choosing
values of any free parameters.

On the [Moore representative](#h-v22) the auxiliary null at
$Z_{25}[2]$ gives the following cancellation.
$$
\boxed{
  F_1(Z_{25}[2],S(196,25)[2])
  = [Sq^2] F_0(Y_{26}[3],S(196,25)[2]).
}
\tag{1}
$$
More generally let $p$ be the mask of the top obstruction at
$Y_{26}$ in [the product lift](#h-v22-continuing-the-product)
and $r$ its bit 2. Its bit 8 is zero. The primary comparison
to the displayed output vanishes on $Y_{26}[1,4,16,32]$. Thus
the right side of (1) with $p$ replacing 3 is $r$ times the
original right side. The auxiliary correction there is precisely
$r Z_{25}[2]$, so the sum of those two contributions vanishes.
This statement leaves open the separate bottom coordinate in
the [stable product test](#h-eta20) and any mixed contribution
from the bottom obstruction at $T_{25}[16]$.

For the auxiliary term in (1) take a representative starting on
$Z_{25}[2]$ and restricted through 26. Its stabilized Hopf
symbol at 24 vanishes. The test at 25 is exactly the scalar in
(1). Indeed the primary comparison on $Z_{26}$ vanishes there.
There is no primary two-arrow path through an intermediate
cell between the indicated input and output, since a primary
ordinary or stable arrow has positive operation degree and the
total degree for this comparison is zero. Thus the secondary
operation reads the coordinate directly on the sphere, without
a choice of an earlier nonzero null. The other term in (1) is
the cross entry from the Moore top to the auxiliary cell.
The map there is the cone of the right product $\eta$ after
collapsing the bottom, so it reads $Sq^2$.

<a id="h-hopfmix-the-comparison-equation"></a>

### The comparison equation

Truncate the two towers in the common stable range, using the
[finite stable replacement](math/23-prime2-compression/compression.md#stable-layers).
Only two successive arrows on either tower are needed.
Let $d_U,d_S$ be the primary arrows and $V_U,V_S$ their signed
secondary matrices in the section convention of §33. Read the
mixed entry of the three-arrow identity, using one comparison
and two ordinary or stable arrows. In the rows below it is
$$
              d_S F_1 + F_1 d_U = V_S F_0 + F_0 V_U .           \tag{2}
$$
To see this directly, form the filtered mapping cylinder, or
equivalently total the source and target with the comparison as
the off-diagonal arrow. Reindex so that the comparison advances
one step. On two successive steps its mixed track is the
commuting homotopy between $F_0d_U$ and $d_SF_0$ with the
section subtracted. This is $F_1$. On three steps the two ways
of composing the nulls give the secondary identity. Terms from
the tracks entirely on the source and target give $F_0 V_U$ and
$V_S F_0$. In general one must include the correction for the
three primary arrows. For the five pairs used below the checker
finds **no** primary triple path, in any of the orders
$F_0 d_U d_U$, $d_S F_0 d_U$, $d_S d_S F_0$. In particular
the correction is zero with either sign convention for the
totalization. All entries of (2) are then in the mod-two
Steenrod algebra.

One may use the signed diagrams separately on the two towers.
Indeed a change of secondary coordinates on either side
transports the mixed track as well. The calculation below
requires just the ordinary signed equations for the unshifted
secondary entries. It imposes no gauge on them or on the
primary comparison.

<a id="h-hopfmix-seven-rows"></a>

### Seven rows

Each number in the last column selects one coefficient, with
index 0 denoting the ordinary square. All masks in the other
columns are single-cell bit weights.

| Input | Output | Coefficients |
|---|---|---|
| $U(195,23)[2]$ | $S(194,24)[1]$ | 0, 1 |
| $U(198,23)[1]$ | $S(194,24)[1]$ | 0 |
| $U(198,23)[4]$ | $S(194,24)[1]$ | 0 |
| $U(195,24)[8]$ | $S(196,25)[2]$ | 0, 1 |
| $U(199,24)[2]$ | $S(196,25)[2]$ | 1 |

Adding the first four rows of (2) gives a second identity
$$
 F_1(Y_{24}[2],S(194,24)[1])
   = [Sq(0,1)] F_0(U(196,25)[3],S(194,24)[1]).
$$
Adding all seven leaves only the single coefficient on the left
of (1). For the right side, the checker groups the terms by the
free labels in the primary comparison, retaining also the constant
term. Each coefficient is a linear expression in one of the
secondary matrices. Reducing them individually gives exactly
the primary operation on the right of (1).

<a id="h-hopfmix-replay"></a>

### Replay

Run the following from the repository root.

    python3 -B math/75-h/hopfmix.py

The [checker](math/75-h/hopfmix.py) keeps all primary comparison solutions
of operation degree through 12, using degree 202 and layer 27 as
upper cutoffs. The signed secondary equations through degree 7
use the [ordinary strip](math/44-doubling) on stems 189 through 203
and layers 20 through 28 and the stable resolution on stems
188 through 197 and layers 20 through 27. The stable input retains
stem 198 for intermediate terms, since a last scalar can lower the
stem by one. On the ordinary side
only constant second columns are imposed. The stable side uses
no chart equations.

[Back to the proof index](#proof-index)

---

<a id="h-right"></a>

## Two finite right products for the grade-32 test

Use the ordinary tower, signed comparison, stable chart and convergence
hypotheses of [§73](math/73-doubles) and the right action of
[§60](math/60-products15). Both entries for $X_{32}[5]$ in
[the primary product table](math/74-rank/products.md) give **actual
products through the finite cut**. The second uses a two-cell source.

Write $P_j=P_{\le j}$ for the inclusive stage, $G=\pi_{200}(S^3)_{(2)}$
and $B=2G$. Use the two choices
$$
 L=S^{180},\qquad K=S^{183}\cup_\eta e^{185}.
$$
For $C=L,K$ put $d_L=30$, $d_K=31$ and set
$$
 D_C=\operatorname{im}\big([C,P_{d_C}]\longrightarrow[C,P_{28}]\big)
$$
with filtration induced by restriction. There are homomorphisms
$$
 \Phi_C:D_C\longrightarrow G/F^{34}G
$$
given by right composition, with
$$
 \Phi_C(F^{28}D_C)=F^{32}G/F^{34}G,\qquad
 \Phi_C(F^{20}D_C)\subset F^{30}G/F^{34}G.
$$
In the first equality the following classes $\theta_C$ map to the
same generator, possibly zero.

| Source | Grade-28 symbol | Right factor |
|---|---|---|
| $L$ | $U(180,28)[2]$ | $\bar\kappa$ |
| $K$ | bottom $U(183,28)[1+p_{1085}\cdot2]$, top chosen below | coextension of $\eta\kappa$ |

Let $z=\Phi_C(\theta_C)$. Then
$$
 \boxed{\dim\langle z\rangle=1-i_{32},\qquad
 \dim\langle z\bmod (B+F^{34}G)\rangle=S_{32}.}
$$
Here the latter quotient is taken **inside the actual image** in
$\pi_{200}P_{32}$. Doubling in the whole finite group would give a
zero test by the [temporary half at 29](math/52-middle).

For either source, $\theta_C\in 2D_C$ forces $S_{32}=0$ and
$h\le2$. The stronger premise $\theta_C\in2F^{20}D_C$, including
$\theta_C=0$, forces $i_{32}=1$ by $2F^{24}G=0$.
For the sphere source a [single scalar on $\pi_{180}P_{28}$](#h-right_pinch)
gives the same implications on a larger subgroup.
In particular $S_{32}=1$
requires both source classes to be nonzero modulo doubles. The numbers
of [late projected pairs](math/74-global/late_signatures.csv) allowing
$i_{32}=1$, $S_{32}=0$, $S_{32}=1$ are respectively 31, 38, 27.
The source divisibilities have not been determined.

<a id="h-right-a-stable-coextension-with-bottom-symbol-e0"></a>

### A stable coextension with bottom symbol $e_0$

The stable chart has permanent $g$ in $(20,4)$, giving $\bar\kappa$.
The entry $e_0$ in $(17,4)$ supports $d_2e_0=h_1^2d_0$.
Let $\kappa$ be detected by $d_0$. Then $2\kappa=0$ since there is
no surviving higher grade in stem 14. Also $\eta^2\kappa=0$.
Indeed this product lies in filtration at least seven by the second
differential. The only remaining possibility in stem 16 is $Pc_0$,
whose $\eta$ product $h_1 Pc_0$ survives. But $\eta^3\kappa=0$ since
$\eta^3$ is divisible by two in the stable 3-stem.

Choose $\alpha:S^{200}\to K$ projecting to $\eta\kappa$. Its existence
follows by the stable cofiber sequence, in the Freudenthal range.
It has Adams filtration four with symbol the bottom inclusion of
$e_0$. To check this, the coefficient sequence on page two for
$K$ has connecting map $h_1$. The bottom contribution in stem 17
before grade four is zero, since its only possible class
$h_1^2h_4$ comes from $h_1h_4$. In grade four the bottom contribution
is exactly $e_0$. Any earlier leading class, or any grade-four
class projecting nontrivially to the top, would project to a raw
cycle of stem 15 in grade at most four. No incoming arrow to these
grades is possible, since stem 16 has only $h_1h_4$ in grades at
most two, and it survives. This contradicts the top filtration five.
Finally the class $h_1d_0$ of $\eta\kappa$ is the unique possible
representative of that top element at grade five, since both classes
in $(15,5)$ survive. It cannot be a grade-five projection from $K$
since $h_1(h_1d_0)\ne0$ on page two. This proves the claim.

<a id="h-right-filtration-shift-and-the-last-obstruction"></a>

### Filtration shift and the last obstruction

Use the [relative image argument](math/66-hidden19#retaining-three-layers)
four times. A stable factor of filtration four can be written as
four maps trivial on mod-two cohomology using a stable Adams
resolution of the target of the factor. Use finite skeleta of
decreasing dimensions, for example 203, 202, 201 for the three
intermediate sources. Each restricted map still induces zero in
cohomology since its target skeleton is larger than its source.
The maps and their desuspensions are in the stable range.

Each precomposition advances both cutoffs by one. In the absolute
image from $P_d$ through $P_b$ with $b<d$, precompose a representative
through $d$ and lift to $d+1$ since the obstruction in a single
GEM pulls back to zero. A difference starting at $b+1$ lifts off
that layer on composition, giving independence through $b+1$.
The same argument works on relative starting grades. Hence the
four maps send the image from $P_{31}$ through $P_{28}$ to the
image from $P_{35}$ through $P_{32}$.
On initial symbols the iterated connecting map is the primary
right product, as in [the stable right comparison](math/prime2-dec20/identities/adjacent.md).
For $\alpha$ this first restricts to the bottom of $K$ and then
uses $e_0$, by naturality of the page-two pairing.

The same rule applies to the obstruction at the next layer. Indeed
take the connecting lift of the original obstruction on the tail
starting at $d+1$. Pull it back along the desuspended factor and
lift off $d+1$ using the null chosen to extend through $d+1$.
By naturality of the fiber sequence this gives the connecting lift
for the extension. Its initial symbol is the one-step connecting
product, up to first boundaries. Iterating gives the four-step
product. The final ordinary sphere layer has zero first differential.

In particular the obstruction at $Y_{36}$ to the product through
35 is obtained from the following columns in increasing bit order.

| Connecting input on the desuspended source | Product in $Y_{36}$ |
|---|---|
| $U(179,32)$ via $g$ | $1,2,4,32,64,128$ |
| bottom $U(182,32)$ via $e_0$ | $32,64,128$ |

Both miss bit 8. By [§52](math/52-high#targets-through-grade-36)
and [$\lambda=1$](math/62-lambda), every such raw obstruction lies
in $\langle7,64,128\rangle$. All three directions are removable by
changing the lift at 33 and 34. Thus the product through 32 is in
the image of $P_{36}$, which is the actual image by
[§51](math/51-tail#consequences). This identifies the target with
$G/F^{34}G$ since $F^{33}G=F^{34}G$. The filtration bound from 20
follows since $F^{24}G=F^{30}G$.

<a id="h-right-the-sphere-input-and-a-further-extension"></a>

### The sphere input and a further extension

The [ordinary chart](math/70-grade21/ordinary.txt) gives second
columns $2,0,0,0$ on $U(180,28)$ and zero third columns on $2,4,8$
modulo $\langle2,4\rangle$. The incoming second and third directions
are $4,8$. In particular the page-four term is the line on $2$.

In fact every grade-28 class lifting through 31 lifts through **32**.
The first row of the obstruction table is injective, so every obstruction at
$U(179,32)$ belongs to $\langle7,16,32\rangle$. The other columns
needed here are

| Input | $g$ product |
|---|---|
| $U(180,28)$ | $2,4,8,64$ |
| $U(180,29)$ | $2,4,16,32,64,128,0$ |
| $U(180,30)$ | $1,4$ |

The second columns at $X_{34}$ are zero on 1 and 64 on 4.
Thus $d_2$ at $U(180,30)$ has columns $0,16$ by injectivity.
The ordinary chart gives zero second columns on $1,32$ at
$U(180,29)$. Their $g$ products are $2,128$ at $X_{33}$,
with third columns $7,128$ modulo 64. Naturality and the same
injectivity now force third columns $7,32$ modulo 16 on the
two inputs. This removes the entire obstruction by changes
in grades 29 and 30, preserving the class through 28.

<a id="h-right-lowering-the-sphere-cutoff-to-30"></a>

### Lowering the sphere cutoff to 30

For the sphere input the product is in the actual image through 32
even when the input lifts only through **30**. The additional
primary columns are

| Input | Factor | Output columns |
|---|---|---|
| $U(179,31)$ | $g$ | $1,2,4,8,0$ |
| $U(178,30)$ | $h_1$ | $0,16,0,0,0,0$ |
| $U(178,30)$ | $g$ | $2,0,4,8,32,0$ |
| $U(177,32)$ | $g$ | $1,2,4,16,32$ |
| $U(198,35)$ | $h_1$ | all zero |

Take the connecting lift $y$ of the input, starting at $U(179,31)$.
Its $g$ product starts at $Y_{35}$, whose raw cycles are
$\langle23,2,4\rangle$ by [§52](math/52-high#targets-through-grade-36).
Thus $y_{31}\in\langle2,4,16\rangle$. Remove $2,4$ by changing
the sphere input at $U(180,29)$ on units $2,4$ respectively.
The class through 28 is unchanged. We need only treat the case
$y_{31}=16$.

Let $w$ start on $U(178,30)[2]$. It has zero $g$ product on
page two, so $d_2w=0$ by injectivity of $g$ at $U(177,32)$.
Take $w$ through 32. Its $\eta$ product starts with $16$ at
$U(179,31)$. In the notation of
[§66](math/66-hidden19#retaining-three-layers), use
$$
  w\in Q(28;30,31;32;S^{178}),\qquad
  (w\eta)\bar\kappa=(w\bar\kappa)\eta
                \in Q(33;35,36;37;S^{199}).
$$
The right hand side vanishes. Indeed $w\bar\kappa$ starts at 35,
and the primary $\eta$ column on that grade is zero.

Here is a verification of the interchange in this formula.
Move the suspended $\eta$ past one factor $f$ at a time in the
four-step shift. At each interchange the current group is
$Q(c;a,b;d;-)$ with $c=a-2$, $d=b+1$. After the two shifts
one compares on $[a,d+1]$, so the choices lifting off the first
two layers disappear. Through $d$ ordinary composition commutes
by naturality in the suspended source. For the extra layer consider
the obstruction $u$ in the classifying GEM at $d+1$. The two
extensions use the null of $u$ after the first pullback, pulled
back once more. Changes of that null vanish after the second
pullback, since both factors are trivial on mod-two cohomology.

To compare the two nulls write the source as $A\wedge S^m$,
$f=f'\wedge 1$ and the other factor as $1\wedge\eta_m$.
The high suspensions allow a common $m\ge3$, by desuspending the
finite skeleta in the stable range. For each GEM coordinate write
$u=u'\times\iota_m$ using the reduced external product and the
fundamental class on $S^m$. Choose nulls of $u'f'$ and
$\iota_m\eta_m$. The reduced external product of these two
homotopies is a square of maps with two constant sides. Its
other two sides are exactly the two nulls being compared. This
proves equality through $d+1$, and hence in the shifted image
group. The comparison also works at the ends of the sequence
using the stable identifications of suspended spheres.

Now $y-w\eta$ starts at 32 through grade 33. Its $\bar\kappa$
product starts at 36 with bit 8 zero by the table at $Y_{36}$.
It represents $y\bar\kappa$ in the indicated $Q$ group, which
is the image in the relative interval $[33,36]$. The ambiguity
on passing back to $[35,36]$ comes from connecting classes on
$[33,34]$. For two representatives starting at 36 their difference
therefore has symbol in the incoming space from 33 and 34,
$\langle7,64,128\rangle$. Equivalently the intervening null at
35 is unique up to the zero first differential from $X_{35}$.
It follows that the product through 34 lifts through 35 with
obstruction at 36 missing bit 8. The same corrections at 33
and 34 as before put its projection through 32 in the actual
image. This proves the asserted cutoff for $D_L$.

<a id="h-right-the-two-cell-input"></a>

### The two-cell input

Write $p=p_{1085}$ in the ordinary chart. On $U(183,28)$ the
second columns are $0,0,8,0$ and the third columns on $1,2$
are $p\cdot4,4$ modulo $\langle40\rangle$. Hence
$x=1+p\cdot2$ lifts through 31 on the bottom.

The [signed check](math/75-h/right_cone.hpp) gives the following extension
to $K$. Use bottom $x$ and initially zero top at 28. Both first
obstructions vanish. The only possible second obstruction on
the top is bit 16 at $U(184,30)$, from the bottom unit 2.
If present, cancel it by the ordinary second column of the top
unit $1$ at $U(185,28)$. Choose a lift through 30 whose bottom
extends through 31. This is possible since changing the bottom
at 29 has zero first obstruction on the top, and the top inputs
do not affect the bottom.

At 31 the entire top obstruction is removable. In increasing
order the changes
$$
 U(185,29)[1],\quad U(183,29)[1],\quad
 U(183,29)[16],\quad U(183,29)[32]
$$
have top second columns $1,2,4,8$ and zero bottom second column.
Each starts at 29 with zero first obstruction. For the bottom
changes the signed check reads $Sq^2$ to the top and scalar
entries to the bottom. All intervals to these outputs are direct
or empty, so these values are realized by the
[upward closure argument](math/60-incoming32#direct-columns-and-partial-lifts).
This constructs $\theta_K$ for either value of $p$.

Finally the $e_0$ columns on $U(183,28)$ are $4,8,272,64$ in
$X_{32}$. The two products thus give $4+p\cdot8$ and $4$.
They agree with each other and with 1 modulo the
[known incoming space](math/52-middle#passing-to-the-grade-model)
$\langle13,8,64,256\rangle$. This proves the image and rank
claims, also when the last direction is hit. The quotient by
actual doubles gives the middle summand of
[$h=S_{30}+S_{32}+S_{34}$](#h-cuts).

<a id="h-right-verification"></a>

### Verification

Run both commands from the repository root.

    python3 -B math/75-h/right.py
    python3 -B math/75-h/right_cone.py

The first uses the [chain lifts of §74](math/74-rank/primary.py)
in the upper strip through stable internal degree 24 and checks
the chart entries and pair counts. The second checks the direct
columns on the cone in a signed window of 828 primary generators.

[Back to the proof index](#proof-index)

---

<a id="h-right_pinch"></a>

## A single scalar on the degree-180 source

Use the [finite right products](#h-right) and the [stable
comparison of §60](math/60-stable29/) on the relative image groups
of [§66](math/66-hidden19/#retaining-three-layers). For
$A=\pi_{180}P_{28}$ write $A'$ for the image from stage 29.
For $x\in A$ first choose $x'\in A'$ differing from $x$ by an
involution in $F^{26}A$, allowing zero. The adjustment below
proves existence. Write $y$ for the connecting lift starting at
$U(179,30)$ of a lift of $x'$ through 29.
Define
$$
 \lambda(x)=[5]y_{30},\qquad D=\ker(\lambda:A\to\mathbb F_2).
$$
The formula is independent of both choices, as proved below. In particular $D$ contains the group $D_L$
of the preceding note. In fact any raw final cycle $v$ at $U(179,30)$ satisfies
$$
           [16]v=0,\qquad [5]v=[32]v.
$$
So $\lambda(x)$ can be read on the single bit 32.

For $x\in D$ the shifted product $x'\bar\kappa$ through 32 agrees
**through 31** with an actual class in $G$. Its double through 32
is therefore an actual double. In particular, with $\theta_L$
represented by $U(180,28)[2]$,
$$
 \boxed{\begin{aligned}
 \theta_L\in2D&\ \Longrightarrow\ S_{32}=0,\quad h\le2,\\
 \theta_L\in2F^{20}D&\ \Longrightarrow\ i_{32}=1.
 \end{aligned}}
$$
Equivalently $S_{32}=1$ requires $\theta_L$ to generate a split
order-two summand of $D$, which has index at most two in $A$.
If $S_{32}=1$ and $\theta_L\in2A$, every half has $\lambda=1$
and every involution of $A$ has $\lambda=0$. In that case the
connecting lift after adjustment of every half has initial symbol in
$36+\langle2,8\rangle$. These conditions leave open the value
of the rank.

<a id="h-right_pinch-adjustment-through-grade-29"></a>

### Adjustment through grade 29

There is a splitting $A=A'\oplus E$ with $E\subset F^{26}A$
elementary of rank three. Indeed the obstruction at $U(179,29)$
is a raw final cycle. The $g$ columns are $1,2,4,8,32,0$ at
$Y_{33}$, where the [raw cycle space](math/60-targets15/#the-possible-targets-from-23)
is $\langle 2,8\rangle$. Thus the obstruction belongs to
$\langle2,8,32\rangle$. By the [ordinary chart](math/70-grade21/ordinary.txt)
the units $1,2$ at $U(180,27)$ have second columns $8,40$, and
unit 1 at $U(180,26)$ has zero second column and third column 2
modulo $8,40$. Take lifts in the relative interval through 28 of
these three symbols. They double to zero there. Indeed out of
each of these inputs all intervals into stem 180 through grade 28
are direct or empty, with zero $Sq^1$ coefficient in the
[signed check](math/75-h/right_eta.hpp). Use a null in the Moore extension
test with zero auxiliary input, as in the
[direct double argument](math/74-theory/cuts.md#two-kinds-of-temporary-doubles).
For the lift from 26 the second obstruction on the bottom is
zero, and every change at 27 has zero primary double. These
three lifts give the asserted splitting by their independent
obstructions. The same argument works on any relative interval
starting at or before 26, and preserves twice the given class.

Changing the adjusted element $x'$ changes the lift through 29
by a class starting at 26. From degree-180 inputs in grades 26
to 29 all intervals to $U(179,30)[32]$ are direct or empty, with
zero scalar by the same check. Thus the bit 32 of its obstruction vanishes by the
upward closure argument. This also covers changes of the last
layer alone. By the raw bound below, $[5]$ equals this bit, so
$\lambda$ is well defined and additive. In fact it factors through
restriction to stage 25. In what follows use the adjusted half
whenever a lift through 29 is taken.

<a id="h-right_pinch-the-stable-test-in-stem-174"></a>

### The stable test in stem 174

Use $S(n,s)$ for the stable sphere layer in Lin coordinates. Then
$$
       d_4 S(174,29)[1]=d_4 S(174,29)[4]=S(173,33)[8].
$$
Indeed, in the [signed calculation](math/75-h/right_stable.hpp) every
scalar interval from either input to stem 173 through grade 33 is
direct or empty. All entries are zero except possibly the fourth
entries on 4 and 8. For input 4 these two entries coincide respectively with
the second entries on 1 and 4 from $S(193,33)[1]$ to $S(192,35)$.
Those values are zero and one by the
[known second column](math/60-stable29/#the-stable-source-one-stem-lower).
Thus a lift in the upward closure gives exactly 8.

For input 1 the fourth column differs from the corresponding
column of $S(172,31)[4]$ by precisely 8. This latter input has
only direct or empty scalar intervals through 35 and vanishing
columns before 35. Its fourth column must be zero since the
whole raw cycle space at $S(171,35)$ vanishes. Indeed the chart
has three independent second arrows from 10754, 10755 and 10756
to 10910, 10911 and 10912, and the remaining class 10753 has a
fourth arrow to 11271. Even an incoming symbol on the second
page would lift over the entire tail and hence be a raw cycle.

There is no second or third ambiguity. Here are the complete rows
in the [sphere chart](data/resolutions/PI200_section217_certificate.zip).
Use only the explicit differentials and their ranks.

| Position | Chart arrow | Page |
|---|---|---|
| $(174,30)$ | $10181\to10369$ | 2 |
| $(174,30)$ | $10370\to10900$ | 4 |
| $(174,30)$ | $10371\to10570$ | 2 |
| $(174,31)$ | $10180\to10569$ | 3 |

In particular the third differential from grade 30 and the
second from grade 31 vanish. The raw final cycles at 30 and 31
are exhausted by the two incoming arrows, both from $S(175,28)$.
No identification of chart vectors with Lin units is used.

<a id="h-right_pinch-moving-the-stable-test-to-the-ordinary-tower"></a>

### Moving the stable test to the ordinary tower

Write $\chi$ for the comparison followed by stable pinch, taking
$U(n,s)$ to $S(n-5,s-1)$. At $U(179,30)$ its columns are
$$
                     1,0,1,0,2,4.
$$
The [check](math/75-h/right_stable.py) follows the top Moore generator IDs
and solves the triangular comparison equations. In particular
$v_{29523}=1+v_{29522}=0$ over the binary field.

The $g$ columns from the same input to $Y_{34}$ are
$13,1,4,8,16,0$. Their span intersects the
[raw cycle bound](math/52-high/#targets-through-grade-36) in
$\langle1,4,8\rangle$. Indeed the raw cycles are generated by
$1,4,72,64$ and a vector with bit 32 set. Thus bit 16 of
$y_{30}$ must be zero. The pinch then has only coordinates 1
and 4, which must agree by the fourth differential above. This
argument applies to every raw final cycle. In particular
$\chi(y_{30})=0$ for $x\in D$.

If $2x=\theta_L$ then $2x=2x'$ extends through 31, so the grade-31
symbol of $2y$ lies in the second image from $U(180,29)$.
Indeed compare twice the chosen lift through 29 with the restriction
of that extension. Their difference is supported at 29. This
second image is $\langle2,4\rangle$ by the ordinary chart,
while the primary $h_0$ columns on $U(179,30)$ are
$16,0,0,0,0,0$. Hence $[1]y_{30}=0$. When $\lambda(x)=1$,
bits 4 and 32 are both set, giving the claimed coset.

Take the connecting lift on the full tail. Its image in
$$
       Q(29;30,32;33;S^{179})
$$
therefore has zero stable pinch in the corresponding stable
$Q(28;29,31;32)$ in stem 174. To see this, represent the image
on the tail starting at 29, through at least grade 34. Its
grade-29 symbol vanishes. Successively remove the grade-30
and grade-31 symbols by the two incoming arrows from grade 28.
A lift through grade 34 suffices for the outgoing tests in the
table. The corrections disappear on enlarging to start at 28.

The comparison commutes with right composition on these image
groups. At the accelerated stages it is natural on suspended
sources, and the one-step rule of [§66](math/66-hidden19/#retaining-three-layers)
applies before and after the comparison. For a shift by four
iterate the rule on finite skeleta as in [the preceding note](#h-right-filtration-shift-and-the-last-obstruction).
Consequently $\chi(y\bar\kappa)$ is zero on the stable interval
$[32,35]$, and in particular on $[31,35]$.

The sphere product through 33 has connecting lift $y\bar\kappa$
starting at $Y_{34}$. Its initial vector in $\langle1,4,8\rangle$
can be removed by the second columns of $X_{32}$.
Every raw obstruction at $Y_{35}$ can be removed from $X_{33}$.
These corrections do not change the product through 31. Their
connecting images vanish on enlarging the ordinary interval to
$[32,36]$, so their stable pinches vanish on $[31,35]$.
The remaining obstruction at $Y_{36}$ thus pinches to a stable
incoming direction at $S(194,35)$ from grades at least 31.
By [§60](math/60-stable29/#the-stable-target-at-35) this cannot have
bit 2. Since the pinch reads bits 8 and 16 at $Y_{36}$, which
agree on the second kernel, the remaining obstruction misses bit 8.
It can be removed by changes at 33 and 34. Now apply the
[projection theorem](math/51-tail/#consequences).

For clarity, the comparison here only needs image groups.
A class on a relative interval starting at 34 which extends over
the tail can be transferred using a group starting at 33, then
restricted to the group starting at 32. The latter restriction
is enlargement at the lower end. Both groups are unchanged by
the page-two comparisons. A residual class starting at 36 is
read in just the same way, using its initial symbol and then
enlarging the interval. This avoids any identification of raw
finite stages across those comparisons.

Finally the difference at 32 belongs to the elementary terminal
layer, so doubles agree there. The product through 32 is additive
on $A'$ using one extra layer through 29, and $2x'=2x$.
If $x\in F^{20}D$ then $x'\in F^{20}A'$ as well, so the
actual class obtained above starts at least at 24 and doubles to
zero by [§73](math/73-doubles/). This proves the two implications.

<a id="h-right_pinch-verification"></a>

### Verification

Run the three commands from the repository root.

    python3 -B math/75-h/right.py
    python3 -B math/75-h/right_stable.py
    python3 -B math/75-h/right_eta.py

[Back to the proof index](#proof-index)

---

<a id="h-eta18"></a>

## Stable right products from filtration 18 through the test at 25

Write $L$ for the stable sphere tower in the conventions of
[the terminal test](#h-v) and $S(n,s)$ for its second page.
Assume the signed hypotheses of [the lift at 24](#h-moore).
Suppose that $t$ is a stem-195 class on $L[18,25]$ and that the
absolute restriction of $\eta t$ through 25 extends through 33.
Then
$$
              \boxed{\eta t|_{25}\text{ extends absolutely through }34.}
$$
In particular the
[stable obstruction at 29](#h-adjhopf-the-relative-obstruction-at-29)
cannot arise from a degree-200 source starting at 19 or later.

<a id="h-eta18-a-relative-moore-lift-of-a-partial-double"></a>

### A relative Moore lift of a partial double

We give the argument for spectra. Let $F\to E\to B$ be a fibre
sequence, $M=S^{194}\cup_2 e^{195}$, $p:M\to S^{195}$ the pinch
and $f:S^{196}\to M$ any coextension of $\eta$. Suppose
$t\in\pi_{195} E$ maps to $2x$ in $\pi_{195} B$. There is a map
$m:M\to F$ such that
$$
       m|_{S^{194}}=\pm\partial x,\qquad
       (M\xrightarrow m F\longrightarrow E)=t p .
$$
In fact null the image of $t p$ in $B$ by the standard null
of $2p$ followed by $x$, using the given homotopy to $2x$.
In the cofiber sequence this null, restricted to the bottom
sphere, represents a loop of degree one up to sign. This follows
also by writing the pinch as the collapse of the target of
$2:S^{194}\to S^{194}$ and using the cone coordinate to move
across the two successive maps. The restriction of the homotopy
to $2x$ is constant there. This gives the stated bottom in the
homotopy fibre. In particular $m f$ maps to $\eta t$.

By [the earlier reduction](#h-stable19) we may take $t$ to start
at 19 with symbol zero or 4. The connecting changes used there
preserve the absolute class and extend over the whole tail.
Use
$$
             L[20,25]\longrightarrow L[18,25]\longrightarrow L[18,19].
$$
Take $x$ zero or the lift of $S(195,18)[1]$ in its upward closure
through 19. Its double through 19 has symbol 4 by the primary
$Sq^1$ column. The lift exists by minimality.
The bottom $b$ of the resulting Moore map starts with zero or
$S(194,20)[8]$, by the second differential. Moreover
$$
                         b_{24,1}=0 .                         \tag{1}
$$
Here subscripts give filtration and unit mask in the signed
diagram of [the checker](math/75-h/eta18.hpp). There is no path from
$S(195,18)[1]$ to $S(194,24)[1]$. Take the connecting representative
in the same upward closure, which therefore misses this cell.
We may keep that bottom map fixed by the homotopy extension property.

<a id="h-eta18-the-extended-cone-test"></a>

### The extended cone test

In addition to the inputs of [the stable cone test](#h-eta20)
allow $S(194,20)[8]$ on the bottom. Write $c$ for the Moore top
in stem 195 and $a$ for the auxiliary input in stem 197 in the
cone on $f$. The only nonzero tests on all outputs through 22,
on $S(196,23)[4]$ and on $S(196,25)[2]$ are
$$
\begin{array}{c|l}
22[1]&b_{20,8}+b_{21,8}+c_{20,8}\\
22[2]&b_{21,4}+c_{20,2}+c_{21,4}+a_{20,1}\\
22[8]&a_{20,8}\\
25[2]&b_{24,1}.
\end{array}
$$
The contributing inputs and reached outputs form separate
antichains and the intervals across are direct or empty.
No allowed input precedes the bit in (1). As in the
[ordinary coextension](#h-wlift-computing-the-two-products),
the columns use the second Milnor coefficient in degree three,
the $Sq^2$ coefficient and the scalar, respectively.

Add the pinched connecting class from $S(196,16)[1]$ to the
Moore top if necessary. Its bit 8 at 20 is one by
[the fourth image](#h-eta20-removing-the-fourth-image-before-composing).
This clears the first row without changing the absolute product.
Use the auxiliary bits to clear the next two. No stem-196 cell
from grade 22 on precedes either later tested output. Thus the
test at 23 and the last row remain zero during the
[removals at 23 through 25](#h-eta20-the-cone-test).
In particular the correction of a possible unit 4 at 24 comes
from an ordinary right product on the Moore top, leaving the
bottom unchanged. The remaining symbol at 25, modulo second
images and subject to the lift through 33, can only be 2.
It is excluded by (1), proving the claim.

<a id="h-eta18-applying-the-test-at-29"></a>

### Applying the test at 29

Suppose that $x$ on the three-sphere tower through 28 starts
at 19 or later with obstruction $Y_{29}[4]$. Its stabilized
Hopf image $t=\sigma Hx$ is defined through 25 with start at
least 18. For the comparison first retain $x$ through 27 as
the image of a lift through 28, then apply $H$ with shift $-1$.
By [stabilization of the finite operation](#h-adjhopf),
$\eta t$ agrees through 25 with the stabilized $R$ image.
Its stable connecting class on $[26,34]$ is
$S(195,34)[3]$ by the relative obstruction computation there.
Thus the class through 25 extends through 33 but fails through
34, contrary to the test just proved.

<a id="h-eta18-replay"></a>

### Replay

Run the signed check in the same primary basis, window and
widths as [the lift of mask 4](#h-moore).

    python3 -B math/75-h/eta18.py

[Back to the proof index](#proof-index)

---

<a id="h-half21"></a>

## A relative half can be moved from 21 to 22

Use the hypotheses of [the finite power identity](math/74-rank/correction.md),
the [low right-product calculation](math/74-theory/r21.md), and
[the grade-21 calculation](math/64-eta21/). Write $Y,X,Z$ for the ordinary
three-sphere layers in degrees 199 through 201. For the terminal
class $v=X_{35}[21]$ we have
$$
 \boxed{v\in 2\pi_{200}P[21,35]\quad\Longleftrightarrow\quad
        v\in 2\pi_{200}P[22,35].}
$$
Thus already a half on $P[21,35]$ forces the
[stable ninth differential](#h-at21)
$d_9 S(196,25)[2]=S(195,34)[3]$.
The argument applies to every class supported at 25 or later
in place of $v$ in the displayed equivalence.

<a id="h-half21-reading-a-double-through-23"></a>

### Reading a double through 23

In [the relative image notation](math/66-hidden19/#retaining-three-layers)
use
$$
 Q_{200}(20;21,30;31)\xrightarrow{R}Q_{199}(20;21,30;31)
         \xrightarrow{e}Q_{200}(21;22,31;32).
$$
The composite is shifted doubling. Indeed on the accelerated
towers choose a representative through $[21,31]$ and apply the
finite identity on this fibre. Use the zero-shift comparison $c$
back to the three-sphere as in [the product argument](math/74-theory/matching.md#products-on-the-image-groups).
Through $[21,31]$ a connecting change from the single layer at 20
is killed by either doubling or the right product. So is a change
on the last layer at 31. Both results lift off 21 and through 32
since single layers are elementary and $e$ kills them. This proves
the equality on image groups and transfers it to the ordinary tower.

For any $x$ on $P[21,31]$, the initial symbol is zero or 18
by the grade-21 calculation. Its primary $R$ image is respectively
zero or 20 by [the Moore comparison](math/55-joint21/power.md).
For a representative $y$ of this $R$ image on $P[21,31]$ the
[low table](math/74-theory/r21.md#the-early-columns-and-the-right-product)
with zero auxiliary input gives
$$
       [16](ey)_{23}=[2]y_{21}+[16]y_{21}.
$$
Here $ey$ vanishes through 22 and the table uses the same tested
bit in both bases. The bit is well defined on the group through
$[21,23]$ because $d_2 Z_{21}=0$. Hence $2x$ vanishes through
$[21,23]$ only if $x_{21}=0$.

<a id="h-half21-keeping-the-terminal-equality"></a>

### Keeping the terminal equality

Take $2x=v$ on $P[21,35]$. By the preceding test $x$ lifts to
$x'$ on $P[22,35]$. Its initial symbol there is zero or 4 by
[the third kernel and sixth test](math/44-doubling/through28.md#the-next-obstruction).
The [short signed check](math/75-h/half21.hpp) gives a Moore extension on
$X_{22}[4]$ through 24. Indeed all intervals from this input to
the obstruction cells in stems 199 and 200 through 24 are direct
or empty. Both scalar and $Sq^1$ entries, respectively, are zero.
Work in the upward closure of this input. The reached obstruction
cells are incomparable by the direct-interval check and all other
cells have zero obstruction group, so the one prescribed input
suffices, as in [the relative lift at 22](math/44-doubling/through28.md#a-lift-through-27).
Any difference from this lift starts at 23, where all primary
doubling columns vanish. Thus $2x'=0$ through $[22,24]$.

The difference $v-2x'$ on $P[22,35]$ is connecting from a
single layer $Z_{21}$. Its restriction through 24 vanishes, so its
source lifts through $[21,24]$. The [third test and incoming
calculation](math/60-incoming32/#remaining-possibilities-at-grades-21-through-23)
exclude bit 1 on this source and give a connecting lift on
$Z_{21}[2]$ over the whole tail. Consequently the difference is
zero on $P[22,35]$ as required. Inclusion proves the converse.

<a id="h-half21-replay"></a>

### Replay

Run from the repository root.

    python3 -B math/75-h/half21.py

The [driver](math/75-h/half21.py) uses the 771 columns and ordinary chart of
[the boundary test at 20](#h-at20-reproduction) in original coordinates.

[Back to the proof index](#proof-index)

---

<a id="h-ninth_moore"></a>

## A compatible Moore formula for the stable ninth source

Use the [signed stable hypotheses](math/41-incoming37/stable.md) and
the single basis and window of [the lift from 24](#h-moore).
Write $R,B,T,X$ for stable layers in stems $193,194,195,196$,
and $L[i,j]$ for the stable interval with both endpoints retained.
For instance $B_{24}[1]=S(194,24)[1]$. All coefficients are binary.
Put $z=T_{34}[3]$.

Let $M=S^{194}\cup_2 e^{195}$ and take a coextension
$f:S^{196}\to M$ of $\eta$. We will construct one Moore map
$m:M\to L[21,29]$ and a lift $F$ of its bottom to $L[21,32]$.
Use the same bottom identification throughout. Define

* $b$ as the bit 4 of the top obstruction at $B_{30}$, using $F$
  to lift the bottom through 30,
* $r$ as the bit 1 of the obstruction of $F$ at $R_{33}$.

Then the obstruction of a lift of $X_{25}[2]$ through 33 is
$$
                      \boxed{(b+r)z.}                         \tag{1}
$$
By the [page-nine result](#h-v), this is independent of later
corrections. If $b+r=1$, the source survives to page nine and hits
$z$. If $b+r=0$, the symbol lifts through 34, whether or not it is
itself an earlier incoming image.

<a id="h-ninth_moore-the-common-initial-data"></a>

### The common initial data

Use the following inputs, with $K$ on the auxiliary cell of the
cone of $f$. In the table, $a,t,c,p,v$ are entries or sums of
entries in the same signed diagram.
$$
\begin{array}{ll}
 U=B_{24}[1],& V=B_{26}[2],\qquad W=B_{27}[1],\\
 C=T_{25}[2],& E=T_{25}[1],\qquad J=T_{21}[2],\qquad A=T_{23}[8],\\
 K=S(197,22)[1].&
\end{array}
$$

| Output | $U$ | $V$ | $W$ | $C$ | $E$ | $J$ | $A$ | $K$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $R_{29}[1]$ | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| $R_{29}[32]$ | $a$ | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| $B_{26}[4]$ | 0 | 0 | 0 | 0 | 0 | $p$ | 1 | 0 |
| $B_{27}[4]$ | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| $B_{28}[1]$ and $B_{28}[4]$ each | $t$ | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| $B_{28}[2]$ | $a$ | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| $B_{28}[8]$ | $a+c$ | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| $X_{24}[1]$ | 0 | 0 | 0 | 0 | 0 | $v$ | 0 | 1 |
| $X_{25}[2]$ | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| $X_{25}[4]$ | 0 | 0 | 0 | 0 | 0 | $p$ | 1 | 0 |
| $B_{30}[4]$ | $q_U$ | 0 | $q_W$ | $q_C$ | $q_E$ | 0 | 0 | 0 |

All unlisted outputs through 29 on $R$, through 28 on $B$ and
through 25 on $X$ vanish. The [checker](math/75-h/ninth_moore.hpp) verifies
that the inputs and reached outputs are separate antichains,
that no output precedes an input and that all intervals across
are direct or empty. The $B$ outputs use $Sq^1$ on the bottom
and the scalar on the top. The $X$ outputs use the second Milnor
coefficient of degree three on the bottom, $Sq^2$ on the top and
the scalar on $K$, by the [Moore cone rule](#h-wlift).

Prescribe the coefficients
$$
                   1,\ a,\ 1,\ 1,\ t,\ c,\ cp,\ cv.
$$
The [upward closure construction](math/60-incoming32/) gives the
Moore map through 28, with bottom lifting through 29. The same
prescription gives a null of its $f$ product through 24 with
remaining symbol exactly $X_{25}[2]$. Indeed work on the cone
through 24, then retain the Moore cells through 28, and finally
extend the bottom through 29. On the cone the auxiliary cell
imposes no condition on the two original cells. The two late
bottom inputs at 26 and 27 can therefore be prescribed unchanged.

<a id="h-ninth_moore-extending-the-bottom-and-the-null"></a>

### Extending the bottom and the null

Extend this bottom through 32. At each step use the fact that a
connecting class lifts on the entire remaining tail. All kernels
needed below follow from the second columns in increasing bit order.

| Source | Second columns |
|---|---|
| $R_{30}$ | $2,48,0,0$ |
| $R_{31}$ | $0,1,0,0,48,0$ |
| $R_{32}$ | $0,0,0,48,0$ |
| $R_{33}$ | $4,0,4,48$ |

At 30 the test on $S(192,33)[8]$ reads only bit 4. At 31 the
tests on $S(192,34)[2]$ and $S(192,35)[8]$ read bit 1 and the
sum of bits 1 and 8. At 32 the test on $S(192,36)[8]$ reads the
sum of bits 2 and 4. These are direct or empty intervals including
all later corrections, so the [projection rule](math/42-two-obstructions/)
applies. The following corrections have the indicated second images,
exhausting the remaining possibilities.

| Output grade | Corrections on $B$ | Images on $R$ |
|---|---|---|
| 30 | $28[2]$ | 8 |
| 31 | $29[1],29[2]$ | $4,32$ |
| 32 | $30[2],30[16],30[128]$ | $1,6,16$ |
| 33 | $31[1]$ | 2 |

Use the last correction as well. This gives $F$ with obstruction
$r\cdot5$ at 33. All bottom changes start at 28. Any change there
is terminal for the original Moore map and can be made on its
bottom, keeping the earlier map.

To check compatibility, take the Moore map through 28 with this
new bottom and specify $F$ as bottom lift through 32. Its obstruction
from 29 through 32 now has a representative supported on the top
cell. Equivalently, null the restriction of the connecting class
to the bottom using $F$ and take the induced map from the quotient
cell. Thus the initial top obstruction at $B_{29}$ is in the kernel
of the second columns $4,32,0$. Remove its only possible bit 4 by
adding the top input $T_{27}[4]$ with second column 4. This changes
no bottom data. The null on the top consequently extends through
29, giving $m$ with the chosen lift $F$.

In the projection to $B_{30}[4]$ no bottom cell from 28 through
29 and no top cell from 26 through 29 precedes the output. Thus
neither this correction nor the intervening nulls change the direct
test. In the signed coordinates we obtain
$$
                      b=q_U+q_W+q_C+tq_E.                    \tag{2}
$$

To read $r$, write $r_U,r_V,r_W$ for the scalar entries from
$U,V,W$ to $R_{33}[1]$, using the unshifted pair entry for $U$.
There are no predecessors among bottom inputs from 28 through
32. The intervals from $V,W$ are direct or empty. From $U$ the
only middle cells are $R_{29}[2]$ and $R_{30}[4]$. The first
arrow to each is zero on $U$, and neither has a predecessor
among $V,W$. Both intermediate nulls are unique in this spherical
evaluation. The [compressed pair rule](math/27-prime2-fifth/)
therefore has no section or carry contribution and gives
$$
                      r=r_U+a r_V+r_W.                       \tag{3}
$$
Here $F$ can be taken in the bottom upward closure of $U,V,W$
through 27. The antichain prescription ensures this by restricting
the initial map to the bottom, or by building the bottom first
and imposing the listed top nulls. All changes to the bottom
thereafter start at 28. Restricting to the predecessors of the
output thus preserves the chosen three inputs.

<a id="h-ninth_moore-composing-the-obstruction"></a>

### Composing the obstruction

Let $D$ be the connecting map of $m$ on $L[30,34]$, with source
$\Sigma^{-1}M$. Its bottom has a representative supported on
$[33,34]$, using $F$, and starting with $r\cdot5$ at $R_{33}$.
On that short interval either bottom unit 1 or 4 admits a Moore
extension because its primary $Sq^1$ to grade 34 vanishes.
An arbitrary terminal bottom change also extends. Choose such a
Moore extension $D_0$ with this bottom. Its composite with the
desuspended $f$ is exactly $rz$ on $[33,34]$. The two degree-three
columns are 1 and 2, and every $Sq^2$ column from $B_{33}$ is zero.

Subtract $D_0$ from $D$, keeping the same identification of the
bottom from $F$. This difference factors through the top as a
class $y$ in stem 194 on $[30,34]$. Its initial bit 4 is $b$,
since the subtracted extension starts at 33. The product formula
of [the lift from 24](#h-moore-normalizing-the-obstruction-in-degree-194)
applies to this $y$. Its proof needs only a lift on $[30,34]$.
It gives $\eta y=bz$ after adjoining grades 27 through 29.

Consequently the connecting class of $m f$ becomes $(b+r)z$ on
$[27,34]$. The difference on $[30,34]$ is a connecting image
from $[27,29]$. Change the product by the corresponding class
there and lift through 33 with obstruction $(b+r)z$ at 34.
The prescribed null through 24 is unchanged. Keeping it gives
the required class on $[25,33]$ and proves (1).

<a id="h-ninth_moore-scope-and-replay"></a>

### Scope and replay

Run from the repository root with assertions enabled.

    python3 -B math/75-h/period.py
    python3 -B math/75-h/moore.py
    python3 -B math/75-h/ninth_moore.py

The last checker also verifies a limitation of this particular
signed calculation. The entry $r_U$ is a free scalar in the final
linear solve for the span-nine operations. All other entries in
(2) and (3) occur at strictly smaller spans. For fixed lower data,
varying this free variable and the corresponding dependent
span-nine entries preserves the equations of this solve. This
does not assert that either assignment is topologically realizable.
The equality $b=r$ is still open.

[Back to the proof index](#proof-index)

---

<a id="h-a29low"></a>

## A source bound for the relative obstruction at 29

Use the notation of [the relative obstruction](#h-adjhopf-the-relative-obstruction-at-29)
and the signed hypotheses of [the stable test](#h-v). Suppose that $x$ is
a degree-200 lift through 28 with connecting symbol $Y_{29}[4]$.
Then **$x$ cannot start at 17 or later**. If it starts at 16, the
stabilized Hopf image $t=\sigma H_2x$ must have symbol
$$
                   S(195,16)[64]
$$
after the connecting changes described below. The bound concerns the
start of the partial class, without assuming a permanent representative.

<a id="h-a29low-stable-lifts-starting-at-17"></a>

### Stable lifts starting at 17

Write $T_s=S(195,s)$, $D_s=S(194,s)$ and $U_s=S(196,s)$ in this
section, in the original sphere basis. Every class in stem 195 on
the stable tower from 17 through 25 agrees **absolutely** with one
starting at 20. In fact it suffices to lift through 22 to move the
starting point. All the changes are connecting classes, defined over
the whole tail.

Here are the [signed tests](math/75-h/a29low.hpp). At each indicated start
the target has exactly one predecessor in the input stem, with
scalar entry one.

| Start | Test | Excluded bit |
|---:|---|---:|
| 17 | $D_{20}[1]$ | 1 |
| 17 | $D_{19}[2]$ | 2 |
| 18 | $D_{20}[8]$ | 1 |
| 18 | $D_{22}[2]$ | 2 |
| 19 | $D_{21}[4]$ | 1 |

The units $U_{14}[2,16,32]$ have no earlier scalar outputs and give
respectively $8,4,16$ at $T_{17}$. This removes 17. For the next
two layers the scalar entries from the indicated inputs through
19 in stem 195 are zero except as follows.

| Input | $T_{18}[4]$ | $T_{18}[8]$ | $T_{19}[2]$ | $T_{19}[4]$ |
|---|---:|---:|---:|---:|
| $U_{15}[4]$ | $p$ | $p$ | $1+p$ | $p$ |
| $U_{15}[16]$ | 0 | 1 | 0 | 1 |
| $U_{15}[32]$ | 1 | 1 | 1 | 0 |
| $U_{16}[2]$ | 0 | 1 | 0 | 0 |

The inputs and reached outputs are separate antichains and every
interval across is direct or empty. Thus one may use the columns
simultaneously by [the projection argument](math/42-two-obstructions/#why-the-tests-apply-to-a-lift).
In particular the last two inputs remove both remaining bits at 18.
For 19 one can take the second input plus the fourth to obtain unit
4. The first plus $p$ times the third gives 2 up to 4. Both sums
cancel at 18. The exclusions and removals exhaust all three layers.

<a id="h-a29low-the-relative-condition-at-16"></a>

### The relative condition at 16

Suppose $t$ starts at 16 and $2t$ vanishes on including layer 15.
The direct tests $D_{18}[1]$ and $D_{18}[8]$ exclude bits 1 and 2.
The test $D_{18}[16]$ then excludes bit 8. The second image from
$U_{15}$ into $T_{17}$ is zero, so the primary double in $T_{17}$
must vanish. On the remaining inputs it reads the sum of bits
16 and 32 in the coordinate 16. Hence the initial symbol lies in
$$
                 \langle4,48,64,128\rangle .
$$
The second columns of $U_{14}[4]$ and $U_{14}[8]$ give 244 and 240.
The direct column $U_{12}[64]$ gives 128 with zero earlier scalar
entries through 15. Modulo these three incoming directions the
remaining symbol is zero or 64. These are now absolute changes,
after use of the relative condition. A zero symbol permits all
the removals from 17 on.

<a id="h-a29low-applying-the-comparison"></a>

### Applying the comparison

Use [the image groups](math/66-hidden19/#retaining-three-layers).
For a start $s$ of $x$ retain $Q(s-1;s,27;28)$ and apply $\sigma H_2$,
which shifts the four cutoffs down one. At $s=17$ the initial
primary column is zero on the entire layer. Thus the image has a
representative from 17 through 25. The same conclusion for any
later start follows by including 17 before applying the map.

For $s=16$ the primary column is again zero. To keep the relative
condition, first take the representative from 16 on the accelerated
side and apply $\sigma H_2$ there. Its image from 15 is killed by
two on that interval by [the sign argument](math/74-outgoing/finite-hopf.md).
Its symbol at 15 is a first boundary. Subtract a connecting class
from the single elementary layer 14 to clear it. This class itself
is killed by two, so the adjusted image is still killed by two
from 15. Transfer using $Q(15;16,25;26)$ to obtain exactly the
relative condition used above.

Thus, unless the stated bit at 16 remains, $t$ through 25 can be
represented absolutely from 20. By [stabilization of the finite
operation](#h-adjhopf), the stable connecting class of $\eta t$
on $[26,34]$ is $S(195,34)[3]$, zero through 33 and nonzero at 34.
But the [stable product test from 20](#h-eta20) then extends
$\eta t$ through 34. This contradiction proves the bound.

<a id="h-a29low-replay"></a>

### Replay

The stable window has stems 170 through 198 and grades 8 through 24.
The primary Hopf computation uses the same comparison as the
[source test at 23](math/75-h/v23.py).

    python3 -B math/75-h/a29low.py

[Back to the proof index](#proof-index)

---

<a id="h-b30ob"></a>

## The stabilized Hopf obstruction in stem 194

Use the assumptions and conventions of [the relative obstruction at 29](#h-adjhopf-the-relative-obstruction-at-29).
Write $L$ for the stable sphere tower, $B_s=S(194,s)$, $T_s=S(195,s)$
and $z=T_{34}[3]$. If $y$ is a lift of $Y_{29}[4]$ over the tail,
then, modulo connecting classes from 27 onward, its stabilized Hopf
image on $[27,34]$ has a representative from 30 with symbol
$$
                        B_{30}[68+\epsilon],\qquad
                        \epsilon\in\mathbb F_2.
$$
In particular if $A_{29}=1$ then **one of 68 or 69 is incoming**
in the stable sphere at $B_{30}$. In this case a lift through 29
with this obstruction cannot be represented absolutely through 25
by a class starting at 17 or later.

<a id="h-b30ob-the-relative-statement"></a>

### The relative statement

First take $\sigma H_2 y$ in $Q(27;28,34;35)$ by retaining the
input through 35 with a lift through 36. Its primary symbol in
$B_{28}$ is zero by the [primary check](math/75-h/b30ob.py), so we can
represent it from 29. At $B_{29}$ the second columns $4,32,0$
leave only unit 4. Remove it by the second image of $T_{27}[4]$.
At $B_{30}$ use the [normalization in degree 194](#h-moore-normalizing-the-obstruction-in-degree-194)
to obtain $a\cdot1+b\cdot68$. The second images come from 28 and
the third image from 27. Each change therefore preserves the
class on $[27,34]$.

By [the terminal product](#h-period) the $\eta$ product is $bz$ on
$[27,34]$. On including 26 the same product equals $z$ by the
[relative calculation](#h-adjhopf-the-relative-obstruction-at-29),
which gives $\sigma H_2(e y)=z$ and commutes the right product with
$\sigma H_2$. Since $z$ is nonzero on $[26,34]$ by [the stable
incoming test](#h-v), this forces $b=1$.

<a id="h-b30ob-when-the-class-is-incoming"></a>

### When the class is incoming

If $A_{29}=1$, choose $y$ as the connecting class of a degree-200
input through 28. In particular $y$ maps to zero in the absolute
image through 35 of lifts through 36. So does its stabilized Hopf
image at the corresponding cutoffs by naturality. Its normalized
representative $b'$ from 30 is therefore zero in the absolute
tower through 34. By exactness there is an absolute $t$ in stem 195
through 29 whose full connecting class on $[30,34]$ is $b'$. In
particular its obstruction at 30 is the asserted mask.

The connecting class of $\eta t$ restricted through 25 is the image
of $\eta b'$ on $[26,34]$, hence is exactly $z$. Thus $\eta t$
through 25 extends through 33 but fails through 34.
The [stable removal from 17](#h-a29low-stable-lifts-starting-at-17)
and [product test from 20](#h-eta20) exclude any representation
of $t$ through 25 starting at 17 or later.

<a id="h-b30ob-replay"></a>

### Replay

The only new input is the primary check.

    python3 -B math/75-h/b30ob.py

[Back to the proof index](#proof-index)

---

<a id="h-eta36"></a>

## Relative eta products through 37

Use the ordinary signed and comparison hypotheses of
[§73](math/73-doubles/), with the inclusive relative intervals and
positive-gap image groups of [§66](math/66-hidden19/#retaining-three-layers).
Write $V_s,T_s,Y_s,X_s$ for the ordinary layers in degrees
$197,198,199,200$, respectively. There are relative lifts
$$
                 Y_{32}[6]\text{ through }36,\qquad
                 Y_{31}[3]\text{ through }35.                 \tag{1}
$$
There is also a lift $y$ of $Y_{29}[4]$ through 35 with
$[1]y_{31}=1$ for which **both** $ey$ and $Jy$ through 35
admit lifts through 37. More precisely, for the same input in
$Q(28;29,34;35)$ both shifted products in $Q(29;30,35;36)$
lie in the image of $Q(29;30,35;37)$. None of these assertions
requires an absolute survivor at the input or output.

<a id="h-eta36-two-small-spaces-of-obstructions"></a>

### Two small spaces of obstructions

A raw cycle at $Y_{37}$ lies in $\langle4,16,128\rangle$.
Indeed the [raw bound of three](math/49-targets/#grades-20-through-37)
is attained by the second images $20,4,144$ from
[$X_{35}$](math/74-theory/cuts.md#two-kinds-of-temporary-doubles).
In particular bits $8,32,64$ vanish.

The primary right eta product of $T_{35}$ is zero. In increasing
unit order the secondary $Sq^2$ columns to $Y_{37}$ are
$$
                          4,24,16,32,64,4 .
$$
These are direct or empty intervals by the [signed check](math/75-h/eta36.hpp).
Use the [three-layer composition argument](math/52-high/#a-boundary-at-32-forces-one-at-34)
on a raw cycle. On the intermediate layer the top primary
obstruction is zero and there is no first scalar, so there is no
carry. The only correction comes from the primary column out of
$T_{36}$, which reads bit 128 into bit 128. Thus the product,
represented starting at 37, has bits $8,32,64$ equal respectively
to bits $2,8,16$ at $T_{35}$. It is itself raw, by lifting off the
initial layers of the right product. Consequently
$$
            Z_\infty(T_{35})\subseteq\langle1,4,32\rangle.   \tag{2}
$$

At $T_{36}$ the second rows on bits $1,8,64$ in $V_{38}$
are the masks $4,108,196$. Thus on a raw cycle, bit 4 is zero,
bits 64 and 128 agree, and bit 32 is the sum of bits 8 and 64.
The primary left product $J$ to $Y_{37}$ on units
$1,2,8,16,32,64,128$ has respective columns
$0,0,\epsilon,4,32,0,128$, where $\epsilon\in\langle4,16\rangle$,
by [the primary check](math/75-h/eta36.py). It takes raw cycles to raw
cycles by the shifted map of towers. This uses the initial
page-two symbol before any incoming second images. The forbidden
bit 32 of the output therefore gives
$$
        Z_\infty(T_{36})\subseteq\langle1,2,16,200\rangle,
        \qquad [8]=[64]=[128]\text{ on this space}.            \tag{3}
$$
In particular (2) and (3) apply to connecting obstructions,
since a connecting lift extends over the whole tail.

<a id="h-eta36-the-lifts-in-1"></a>

### The lifts in (1)

For $Y_{32}[6]$ use the two indicated units, with optional
corrections $Y_{33}[4],Y_{33}[16]$. All input cells form an
antichain. In their upward closure the reached $T$ outputs
through 35, together with bits 1 and 2 at 36 if reached, form
an antichain with direct or empty intervals from the inputs.
Thus the [direct lift argument](math/60-incoming32/#direct-columns-and-partial-lifts)
applies with the same choices throughout. The two initial columns
are zero through 33 and both give 8 at 34. At 35 both miss
bit 32 and the two corrections give exactly 1 and 4. By (2)
these suffice to make the entire obstruction zero. At 36 all
four inputs miss bits 1 and 2. The
[through-36 test](math/73-doubles/#coordinates-through-36)
makes bit 8 zero for any such partial lift. By (3) only bit 16
can remain. This is the second column on $Y_{34}[2]$, so a
correction gives the desired lift.

For $Y_{31}[3]$ use the two initial units and the optional
corrections $Y_{32}[8],Y_{33}[4],Y_{33}[16]$. The same direct
interval conditions hold for the outputs through 35. The initial
units miss every output through 33. Both read one on bit 2 at
34 and apart from that can reach only bit 8 there. The first
correction has precisely this column 8. All three miss bit 32
at 35. Now use (2) and the last two corrections as above.

For use with products, the latter window also checks zero primary
right product on both initial units at 31 and secondary $Sq^2$
column $X_{33}[32]$ on each. The unit $Y_{33}[32]$ has zero
second differential, zero primary right product and secondary
$Sq^2$ column $X_{35}[32]$. These are direct columns before
any corrections on the intermediate layer.

<a id="h-eta36-simultaneous-products-from-29"></a>

### Simultaneous products from 29

Take $R a_4$ in $Q(28;29,34;35)$, with $a_4$ the
[partial class](math/74-theory/cuts.md#two-kinds-of-temporary-doubles)
starting on $X_{29}[4]$ through 35. Its symbol at 29 is
$4+\epsilon8$ by the [primary comparison](math/60-targets15/upper.py).
Subtract the boundary from $X_{27}[16]$ if needed, as in
[the relative test at 29](#h-adjhopf-the-relative-obstruction-at-29).
Use a representative on $[29,35]$. The coordinate $[1]y_{31}$
is additive here and unaffected by connecting changes from 28
by the [predecessor check](math/73-doubles/#coordinates-through-36).
Add the second lift of (1) if needed to make it one.
The obstruction at 36 now has bit 8 zero by that same test.
As in (3), after a correction from $Y_{34}[2]$ the residual
obstruction is in $\langle1,2\rangle$.

On these two units both primary products $J,e$ vanish. To see
why this gives the asserted endpoints, use the connecting test
$$
   Q(c;a,b;b+1)\longrightarrow Q(b+1;b+2,b+2;b+3).
$$
Take a representative through $b+1$ and read the obstruction at
$b+2$ on page two. A change at $b+1$ gives a first boundary,
and a connecting class from $[c,a-1]$ extends through all higher
layers. Conversely a first boundary is removed by changing
the layer $b+1$. Thus the kernel consists precisely of the image
from $Q(c;a,b;b+2)$. The test is natural for shifted tower maps
and page-two comparisons. In particular it commutes with $J$
on passing through the accelerated tower. For $e$ one can also
take the connecting obstruction on the two layers $[36,37]$
directly. Its product there is the primary right column on
the lower symbol. Vanishing allows a lift through 37, and the
chosen null on the initial layer can be kept. This proves the
claim about both products.

<a id="h-eta36-replay"></a>

### Replay

    python3 -B math/75-h/eta36.py

The left test uses the comparison of [§73](math/73-doubles/left.cc)
through grade 36 with the same operation limit 12. The signed
tests use the unmodified primary input of [§41](math/41-incoming37/)
on grades 29 through 41, then the [§73 input](math/73-doubles/end.py)
restricted to stems 182 through 211 and grades 28 through 36.
Only the latter test uses chart rows. No undetermined signed
coefficient is transferred between the two windows.

[Back to the proof index](#proof-index)

---

<a id="h-early_boundary"></a>

## The terminal left product and the early fibre boundary

Use the [finite sequence](math/74-theory/finite.md), the
[finite cuts](math/74-theory/cuts.md) and the hypotheses of the
[stable test](#h-v). Write $A,B,C$ for the two three-sphere
towers and the five-sphere tower, with $J:A\to B$ of shift one
and $H:B\to C$ of shift minus one. Use the accelerated stages for
the exact sequences. Write $I_s$ for the image from stage $s+1$
through $s$ and $F^i$ for the kernel of restriction through $i-1$.
As usual $K=F^{35} I_{35}(200)$ is elementary of rank four and
$v=X_{35}[21]$. In degree 199 let
$$
 D_t=\operatorname{im}\big(\ker J_t\longrightarrow A_{\le21}\big),
 \qquad
 D_{33}^\circ=\operatorname{im}
 \big(\ker J_{33}\cap\operatorname{im}(A_{\le35}\to A_{\le33})
                 \longrightarrow A_{\le21}\big).
$$
Here $\ker J_t=\operatorname{im}\phi_t$ by the finite sequence.
Put $p=i_{32}$ and $q=i_{34}$ as in the [common low stage](#h-sat),
where $\delta$ is the contribution to $q$ from grade 23.

<a id="h-early_boundary-the-relevant-quotient"></a>

### The relevant quotient

There is a natural isomorphism
$$
 \boxed{\frac{D_{33}^\circ}{D_{34}}\cong
 \frac{K\cap JI_{34}(199)}{K\cap J(F^{22}I_{34}(199))}.}       \tag{1}
$$
This quotient has dimension at most one. It is nonzero precisely
when $v$ is in the numerator but outside the denominator.

In fact $\ker J_{34}$ lifts through 35. Its obstruction on the
next layer maps to zero under $J$, which is injective on accelerated
layers. This gives $D_{34}\subseteq D_{33}^\circ$. For a preimage
$y\in I_{34}(199)$ of an element of $K$, the restriction of $y$
through 33 lies in $\ker J_{33}$. Its restriction through 21 is
therefore in $D_{33}^\circ$, and all of that subgroup is obtained
this way. Changing the preimage changes the restriction by an
element of $D_{34}$. Conversely any such change can be made,
by the one-step lift just proved. The restriction lies in $D_{34}$
exactly when the preimage can be taken in $F^{22}$. This proves (1).

The [terminal left columns](math/74-theory/finite.md#rank-consequences-for-degree-200)
put $X_{35}[4],X_{35}[32]$ in the denominator. On the basis
$1,4,16,32$ of $K$ the stable images under $\sigma H$ at $S(195,34)$
are $1,0,2,0$, respectively, by the [primary check](math/75-h/early_boundary.py).
The two second columns out of $S(195,34)$ are both 8 by
[the stable test](#h-v). A terminal class that vanishes absolutely
has a connecting representative, hence has zero second column.
Since $HJ=0$, the numerator is contained in
$\langle X_{35}[4],X_{35}[32],v\rangle$. This proves the dimension
and generator assertions.

The full quotient $D_{33}/D_{34}$ is elementary as well. In fact
every element of $\ker J_{33}$ lifts through 34 by injectivity on
accelerated layers. Twice that lift belongs to $\ker J_{34}$ since
$2J=0$. For the difference between the two quotients, the
obstruction to extending the lift through 35 is defined modulo
the second images from $Y_{33}$. The [one-step obstruction
rule](math/74-theory/power.md#an-incoming-space-in-degree-198)
computes precisely the class in this quotient, including its
vanishing criterion for the existence of a lift through 35.
Its values on $\ker J_{33}$ are raw final cycles at $T_{35}$
modulo $\langle1,4\rangle$. By the [raw bound](#h-eta36) these cycles
are contained in $\langle1,4,32\rangle$, giving
$\dim D_{33}/D_{33}^\circ\le 1$, hence
$\dim D_{33}/D_{34}\le 2$. This bound uses the rank on the
domain of the restriction to 21, so it requires no independence
of the obstruction from the choice of representative there.

In particular, if $v$ is a double through 35, its preimage exists by
[finite exactness](math/74-theory/finite.md#what-passes-through-the-ordinary-comparisons).
The element in the left side of (1) can be computed from any
degree-201 class $c$ on $C$ through 33 with obstruction $Hv$ at
34. It is $(\phi c)|_{21}$ modulo $D_{34}$. Indeed use a
representative of $v$ on the terminal layer and a null of its
absolute Hopf image through 34. The pair gives $y$ in the fibre
with $Jy=v$. Restricting the null through 33 gives one such $c$,
with fibre boundary $y|_{33}$ up to sign. This is the
[relative connecting square](#h-hopf-two-relative-observations).
All other choices differ by a class lifting through 34. A first
boundary in the obstruction can be absorbed by changing the
last layer of $c$.

There is also a formula using actual homotopy. Let $g_{32}$ denote
the actual component of $2a_4+v$ through 35, so
$$
         g_{32}=2a_4+v+\epsilon 2a_3,\qquad \epsilon\in\{0,1\}.
$$
This is the component in the image of $G/T$ in the
[cut calculation](math/74-theory/cuts.md#the-rank-formulas).
If $v$ is a double through 35, $g_{32}$ is an actual double in
that image by the same calculation. For any actual $x$ with
$2x|_{35}=g_{32}$ the class of $v$ in (1) is
$$
                         (Rx)|_{21}\pmod{D_{34}}.              \tag{2}
$$
Indeed $JRx=2x$ on actual groups. The
[involution lift](math/74-theory/square.md#a-lift-of-a-double-by-an-involution)
gives preimages under $J$ of $2a_4,2a_3$ starting at 29 and
33, respectively. Adjusting $Rx$ by these terms gives a preimage
of $v$ with the same restriction through 21. No equality $JR=2$
on arbitrary finite groups is used.

<a id="h-early_boundary-removing-the-incoming-rank-at-30"></a>

### Removing the incoming rank at 30

We claim
$$
          v\in J(F^{22} I_{34}(199))\quad\Longrightarrow\quad
                            p+q>\delta .                       \tag{3}
$$
Choose a preimage $y$ and lift it through 35. By
[prefix saturation](math/74-rank/prefix.md#vanishing) all its
symbols through 27 can be removed. Thus take its representative
on $A[28,35]$ and form $a=Jy$ on $B[29,36]$. This agrees with
$v$ absolutely through 35. There is consequently a degree-201
class $z$ on $B$ through 28 with
$$
                  \partial z=a-v\quad\text{on } B[29,35].    \tag{4}
$$
We first show that $z|_{22}\in B_{22}(31)$ in the notation of
[the common low stage](#h-sat). This means exactly that $a$
vanishes in $B[23,31]$.

* Work first with the image $Q(28;29,35;36)$ of
  [the relative comparison](math/66-hidden19/#retaining-three-layers).
  Use an ordinary representative on $[29,36]$. Its symbol at
  29 lies in $\langle8,16\rangle$ by the
  [seventh differential](math/60-stable29/) and the
  [page-four calculation](math/52-middle/). Remove those symbols
  by the connecting classes from 26 and 27
  [used at 29](math/70-grade21/#the-same-coefficient-at-the-incoming-test-at-30).
  They vanish in $B[24,35]$.
* The remaining symbol at 30 is a combination of $3,4,16,32,64$
  by the [third tests](math/52-middle/#the-next-possible-start).
  Its primary $R$ image is zero in $A[24,30]$. Indeed $R=qH$
  after the classifying-space comparison and $HJ=0$ on the
  accelerated intervals. Apply this to $Q(24;29,30;36)$ and
  pass through the relative comparisons. The removals just made
  do not change this image. On the terminal symbol the image is
  $3$ modulo 16 for the input 3 and a multiple of 16 on all
  other inputs by [the primary tests](math/56-reserve/).
  Bit 1 of $Y_{30}$ cannot occur in a boundary on $[24,30]$
  by [the common projection at 26 and 30](math/70-grade21/#the-common-projection-at-26-and-30).
  Thus the coefficient of 3 is zero.
* Remove $4,16,32,64$ by the
  [four incoming classes](math/44-doubling/through28.md#a-fourth-incoming-direction-at-30)
  starting at 23 or later. At 31 the remaining symbol is 0 or 6
  since the lift exists through 34. Remove 6 by the connecting
  class from $Z_{29}[1]$, as in [the same third tests](math/52-middle/#the-next-possible-start).

All removals are invisible on $B[23,31]$, which is enough to
prove the assertion. The last comparison only uses the image
of $[29,36]$ in $[23,31]$. In particular no vanishing in an
ordinary relative group is inferred solely from vanishing in
an absolute group.

Now if $p+q=\delta$, then $B_{22}(31)=B_{22}(34)$.
Choose $z_0$ through 34 matching $z$ through 22. It may be taken
through 35 after changing the lift at 33. Indeed the absolute
incoming space at $X_{35}$ has dimension three, exhausted by
the second images $2,8,64$ from 33. This adjustment can also be
made directly by the positive-gap comparison of the restriction
images $B_{22}(34)=B_{22}(35)$.

Applying $\sigma H$ to (4) and restricting the obstruction problem
to the prefix through 25 gives
$$
     \partial\big((\sigma H z)|_{25}\big)=\sigma Hv
                         \quad\text{on }L[26,34],             \tag{5}
$$
where $L$ is the stable tower. Here $Ha=0$ on the indicated
relative interval, and the terminal class is independent of sign.
The right hand side is nonzero by [page-nine survival](#h-v)
and zero through 33. On the other hand $z-z_0$ through 28 has
a representative on $B[23,28]$ and $\sigma H z_0$ extends through
34. Thus $(\sigma Hz)|_{25}$ lies in $D+E$ in the
[terminal obstruction argument](#h-c24-the-terminal-obstruction).
Every such element lifting through 33 lifts through 34. This
contradicts (5) and proves (3).

<a id="h-early_boundary-a-criterion-using-only-the-incoming-rank-at-32"></a>

### A criterion using only the incoming rank at 32

With the [late lifts](#h-eta36), (3) strengthens to
$$
   \boxed{v\in J(F^{22}I_{34}(199))\quad\Longleftrightarrow\quad
                              p=1.}                             \tag{6}
$$
First suppose that the stable Hopf image of $u$ through 34 is
zero on $L[26,34]$. If $p=0$ then $B_{22}(31)=B_{22}(33)$, so we can match
$z$ by $z_0$ through 33. Its obstruction over $[34,35]$ extends
over the entire tail. At $X_{34}$ its symbol lies in
$\langle1,12,6\rangle$ by [the incoming bound](math/65-incoming34/).
Remove the first two directions by second images from 32.
If needed subtract $u$ through 37. The remaining difference
starts at 35 and lifts through 37. Its symbol at 35 lies in the
kernel of the second column, spanned by $2,8,64,32$ by
[the cut calculation](math/74-theory/cuts.md#two-kinds-of-temporary-doubles).
These all have zero stable Hopf column. For this calculation take
the image of $[34,37]$ in $[27,35]$, changing the lift by
connecting classes from 32, and then use $\sigma H$ to $[26,34]$.
Thus $\partial((\sigma H z_0)|_{25})=0$ on $L[26,34]$. The
same contradiction with (5) proves the forward implication.

For the stable vanishing take the [lift](#h-eta36) of $Y_{32}[6]$
through 36. Its right product $e$ through 35 admits a lift over
37 by the one-step rule. The [right product calculation](math/52-high/#a-boundary-at-32-forces-one-at-34)
gives $X_{34}[6]$ on lifting off layer 33. Its difference from
$u$ again starts at 35 and lifts through 37, hence has zero stable
Hopf column. But $\sigma H$ of this right product equals
$\eta\,\sigma H$ of the original lift by naturality.
It is zero by the [stable vanishing](#h-period-removing-all-later-bottom-changes)
from $L[31,34]$ to $L[28,34]$, hence also to $L[26,34]$.
Use the image of $[31,34]$ in $[30,33]$ to evaluate the shifted
stable product. This uses neither a preferred representative
through 34 nor a comparison of unshifted raw groups.

For the converse take the [lift](#h-eta36) of $Y_{29}[4]$ through
35 with bit 1 set at 31 in the coordinates of [§73](math/73-doubles/),
whose left product lifts through 37. The
[left product calculation](math/74-theory/a29.md#retaining-the-correction)
gives $Jy=u$ absolutely through 34. To justify this use of the
calculation, the lift of $y$ through 35 already covers the three
relative image groups there. The through-36 test on $y$ is used
to obtain bit 1 at 31, supplied here by the choice of lift.
The removal at 33 uses only the lift of $Jy$ through 36, since
the third columns detect the two remaining losses. The coherent
Moore argument uses $y$ only through 33. Finally the lift of $Jy$
through 37 makes its difference from $u$ through 35 a multiple
of $2a_3$ by the [cut calculation](math/74-theory/cuts.md).
Consequently $u\in J(F^{29}I_{34}(199))$.

If $p=1$ there is no surviving grade 32 or 33 and $g_{32}$ is
supported on grade 34 through 35. That actual image has dimension
at most one and is spanned by $u$ modulo $2a_3$. The two temporary
doubles have left preimages from 29 or later, proving the converse.
In particular $F^{22}$ in (6) can equally be replaced by $F^{29}$.
Combining (1) and (6) with finite exactness gives
$$
  \boxed{D_{33}^\circ\ne D_{34}\quad\Longleftrightarrow\quad
       p=0\ \text{and}\ Hv=0\ \text{absolutely through 34}.}
$$

<a id="h-early_boundary-consequences-for-doubles"></a>

### Consequences for doubles

If $v$ is a double through 35 and $p=0$, (1) and (6)
show that $D_{33}^\circ/D_{34}$ has dimension one and that (2)
is its generator for every actual half of $g_{32}$. In particular
every such half starts at most at 19 by
[the prefix vanishing](math/74-rank/prefix.md#vanishing).
A half starting at 22 or later even on the relative interval would
supply a preimage in $F^{22}I_{34}$ by the
[filtered involution lift](math/74-theory/square.md#a-lift-of-a-double-by-an-involution).

An upper bound $D_{33}^\circ=D_{34}$ would consequently exclude
every row whose last two letters are $CC$ or $CI$. These rows
require $p=0$ and $v$ a double by the [pinch ranks](math/74-theory/cuts.md).
The [rank replay](math/75-h/early_boundary.py) gives 36 pairs under this
condition, including 22 on the zero branch. It also checks the
intermediate count of 37 pairs obtained by excluding $CC$ alone.
No such upper bound on $D_{33}^\circ$ is assumed.

Run the following from the repository root.

    python3 -B math/75-h/early_boundary.py

[Back to the proof index](#proof-index)

---

<a id="h-two_products"></a>

## A right preimage of the terminal class and its left product

Use the [relative lifts](#h-eta36), the [finite cuts](math/74-theory/cuts.md)
and the [left product criterion](#h-early_boundary). Let $e$ be
right composition by the suspended Hopf map and $J$ the shifted
left product. We use ordinary inclusive intervals $P[a,b]$, with
comparisons through [relative image groups](math/66-hidden19/#retaining-three-layers)
when needed. Then there exists a class $y$ of degree 199 on
$P[31,35]$ whose initial symbol is $Y_{31}[3]$ and which satisfies
$$
      \boxed{ey=v\quad\text{in }\pi_{200}P[31,35],\qquad
             Jy=2a_4+u\quad\text{absolutely through }35.}      \tag{1}
$$
The two equations use the same input in $I_{34}(199)$ on passing
to absolute stages. In particular
$$
            v\in e(F^{31}I_{34}(199)),\qquad
            v\notin e(F^{32}I_{34}(199)).                       \tag{2}
$$
The restriction of $y$ through 31 has no absolute lift through 36.
No vanishing of the pullback of $v$ to the Moore source is inferred
from membership in the right image.

<a id="h-two_products-the-right-product"></a>

### The right product

Start with the [lift of $Y_{31}[3]$](#h-eta36-the-lifts-in-1).
Its obstruction $r$ at $T_{36}$ has bit 8 set by the
[through-36 test](math/73-doubles/#coordinates-through-36).
It is a raw final cycle, so bits 64 and 128 are also set by
[the raw bound](#h-eta36-two-small-spaces-of-obstructions).
The primary right product of $r$ is $Y_{37}[128]$. Thus
$$
                        \partial(ey)=Y_{37}[128]               \tag{3}
$$
over $[36,37]$. Indeed the product on the two-layer obstruction
is its primary right column, and a change at 36 gives no first
scalar in ordinary coordinates. Equivalently use the
[one-step rule](#h-right-filtration-shift-and-the-last-obstruction).
For any $y$ starting at 32 or later, in contrast, the same test
makes bit 8 of its obstruction zero and hence (3) zero. The
[terminal obstruction](math/74-theory/cuts.md#two-kinds-of-temporary-doubles)
of $v$ is 128, proving the exclusion in (2).

By the [three-layer composition test](math/52-high/#a-boundary-at-32-forces-one-at-34)
the product $ey$ starts at 34. Its primary column at 32 is zero,
the two secondary columns at 33 both equal 32 by the
[direct check](#h-eta36-the-lifts-in-1), and the primary columns
out of 32 vanish. The product lifts through 36, so its symbol at
34 is in $\langle1,12,6\rangle$. Subtract the connecting classes
from $Z_{32}$ for $1,12$, invisible on $[31,35]$. Remove 6 if
needed by subtracting the right product of the
[lift of $Y_{32}[6]$ through 36](#h-eta36) from $ey$.
This means changing $y$ by that lift through 35. The correction
to $ey$ lifts through 37, so (3) remains unchanged.

The resulting product is supported at $X_{35}$. The second
columns there imply that its symbol differs from 21 by a
combination of $2,8,64,32$. The first three are second images
from $Z_{33}$ and vanish in the interval. To remove 32 adjust
$y$ by a lift of $Y_{33}[32]$ through 35. The second column on
this unit is zero, the primary right column vanishes and the
secondary right column is $X_{35}[32]$ by the same direct check.
Use zero on the intermediate bottom layer for the lift, or
remove any primary addition of 64 by the indicated second images.
This proves the first equality of (1).

A lift of $y|_{31}$ absolutely through 36 would give a relative
representative starting at 31 and lifting through 36. Its symbol
can differ by an incoming boundary, but no such boundary has
bit 1 by [§62](math/62-lambda/). The
[through-36 test](math/73-doubles/#coordinates-through-36)
again gives bit 8 nonzero on its obstruction at 36, a contradiction.

<a id="h-two_products-matching-the-left-product"></a>

### Matching the left product

Take $y'$ from the [simultaneous lift at 29](#h-eta36-simultaneous-products-from-29)
and make the normalization in the
[comparison of the two products](math/74-theory/a29.md#retaining-the-correction)
before using $y'$. This subtracts the necessary multiples of
$R(X_{30}[3])$ and the connecting class from $X_{28}[4]$. Their
left images lift through the tail and vanish absolutely, and
the two subtractions miss bit 1 at 31. In particular the
normalized left product still lifts through 37 and agrees with
$u$ absolutely through 34. Consider
$$
                         b=Jy-2a_4-Jy'.
$$
This difference is taken first in the image on $[29,35]$ of
$[30,36]$. The products are defined there by retaining their
inputs in $Q(28;29,34;35)$. Its Hopf image is zero on $[28,34]$.
For the left products this is the finite exact sequence on fibres.
For $2a_4$ use [the relative sign argument](#h-v-stable-image-and-the-relative-comparison)
without stabilization. On the accelerated interval $[29,35]$
one may represent the shifted double by the unshifted double of
the original lift there.

We verify that $b$ starts at 33 after adjoining 29, keeping the
lower endpoint. Retain the class $b_0$ on $[29,32]$ given by
the connecting lift of $Z_{28}[8]$ in the
[comparison of the two products](math/74-theory/a29.md#retaining-the-correction).
That calculation puts $Jy'=b_0$ through 32 on this interval.
The [partial double calculation](math/52-middle/#removing-the-boundary-and-allowing-all-corrections)
shows that $2a_4-b_0$ starts at 32 on the same interval, with
test $[5]=1$. Indeed the matching of the two symbols 64 at 30
uses the very same boundary, and the argument for the corrections
uses only layers from 30 onward. The sign of $b_0$ is immaterial
here. The double of any representative of $Z_{28}[8]$ through
29 has a representative on 29 whose connecting image
vanishes on $[29,32]$.

By [the left columns](math/73-doubles/#finishing-the-comparison)
$Jy$ has initial symbol $X_{32}[12]$, also with $[5]=1$.
The difference at 32 lifts through 34, and the kernel of this
test in the second kernel is exhausted by boundaries from 29
and 30 by [§52](math/52-middle/#passing-to-the-grade-model).
This proves the stated vanishing through 32. The calculation
uses $Q(29;30,32;34)$, precisely the relative image group in
the left product comparison.

Starting at 33, the two third losses are excluded since $b$
lifts through 36. The remaining directions $8,32,64$ are removed
by the [connecting lifts from 29 and 31](math/74-theory/a29.md#retaining-the-correction).
Use the ordinary representative lifting through 36. At 34 remove
$1,12$ by the second boundaries from 32. A remaining symbol 6
would make $H X_{34}[6]$ vanish on the five-sphere interval
$[28,33]$, since the Hopf image of $b$ is zero there. This is
impossible by [fifth-page survival](math/74-theory/j34.md). Thus
$b$ starts at 35. In this last test take the image of $[34,36]$
in $[29,34]$ and then apply $H$. The change of lower endpoint
to 29 preserves all the removals used above.

Absolutely $b$ is consequently in $K\cap JI_{34}(199)$. By
[the terminal calculation](#h-early_boundary-the-relevant-quotient)
it belongs to the span of $4,32,v$. Its obstruction over $[36,37]$
misses bit 128. Indeed $Jy'$ lifts through 37, $2a_4$ has
obstruction 128, and the obstruction of $Jy$ is $Jr$ with bit
128 set by [the primary columns](#h-eta36-two-small-spaces-of-obstructions).
Only $v$ in this list has that bit. Consequently $b$ lies in
the span of $4,32$. The absolute product $Jy'$ agrees with $u$
modulo 32 by [the left product criterion](#h-early_boundary).
Finally adjust $y$ by terminal inputs $Y_{34}[2],Y_{34}[16]$.
Their [left products](math/74-theory/finite.md#rank-consequences-for-degree-200)
span $4,32$ modulo second images, and their [primary right products](math/75-h/early_boundary.py) vanish. They lift
through 35 by minimality. This proves (1).

<a id="h-two_products-an-absolute-intersection-test"></a>

### An absolute intersection test

Let $P=I_{34}(199)$, and $Q$ be the image of degree 200
through 35 in degree 200 through 34, namely $I_{34}(200)$.
Equations (1) give
$$
  v\in 2A_{35}(200)\quad\Longleftrightarrow\quad
                   y|_{34}\in RQ+\ker(e:P\to I_{35}(200)).
$$
This follows from $eR=2$ on the image groups
[with the endpoint shifts](math/74-theory/matching.md#products-on-the-image-groups).
The entire coset in this test matters. If $p=0$, then $Jy$
already has a nonzero test $[5]$ through 32, whereas $ey$ is
zero there. Thus a proof that $JR=eR$ on these finite images
would exclude $y$ itself from $RQ$ in that case. It would not
by itself decide the intersection with the coset.

[Back to the proof index](#proof-index)

---

<a id="h-sigma3"></a>

## A third differential detecting the possible ninth source

Write $L[i,j]$ for the inclusive stable interval. The Lin coordinates
have
$$
 d_3 S(189,24)[13]=S(188,27)[18]\ne0,\qquad
 h_3 S(189,24)[13]=S(196,25)[2].
$$
The first equality also holds with input mask 5. Its $h_3$ product
is mask 10, which agrees with 2 modulo the second image.
In fact no second cycle with $h_3$ product congruent to 2 modulo
the second image can lift through 27.

For the last assertion one may avoid checking each alternative
by using the signed columns. The second columns from $S(189,24)$
and $S(189,25)$ are all zero. The $h_3$ columns at 24, in increasing
unit order, are
$$
                   10,0,0,8,0,0 .
$$
On the third tests with output bits 2 and 4, the first input column
has sum of coordinates one, and all other columns have sum zero.
Here every individual second column is zero, so there is no carry.
There is no second image at the target.

Here is the more precise determination on masks 5 and 13. Let $a$
be the third entry from $S(188,27)[4]$ to $S(187,30)[1]$.
Its second column and all its other third entries vanish.
On masks 5 and 13 at $S(189,24)$ the signed third column is
$a\cdot18+(1+a)\cdot4$. In particular the same $a$ occurs
in all these tests.

To identify $a$, the two successive multiplication matrices for
$g$ from $S(148,19)$ and $S(168,23)$ have columns $1,0,0,0$
and $4,16$. Thus the image of $g^2$ is the line on 4 at
$S(188,27)$. The chart has successive nonzero products on labels
5565, 8370, 12349. It records a third differential from 12349 to
12762. Hence $a=1$. This uses no identification of unrelated chart
vectors with Lin coordinates.

<a id="h-sigma3-the-resulting-sigma-product"></a>

### The resulting sigma product

Take any $y\in\pi_{189}L[24,26]$ with initial mask 13, and write
$w\in\pi_{188}L[27,34]$ for its connecting class. Such a $y$ exists
by the second columns. Then $w$ begins with mask 18, and its product
with $\sigma$ satisfies
$$
 [\sigma w]_{[26,34]}=
 \begin{cases}
  z & \text{if }d_9 S(196,25)[2]=z,\\
  0 & \text{if the prescribed symbol extends through 34}.
 \end{cases}
$$
Here $z$ is the image of $S(195,34)[3]$ on $L[26,34]$, which is
nonzero by the page-nine test. The source can be an earlier
boundary in the second case.

Indeed $\sigma y$ is zero on the initial elementary layer. Lift
it to $L[25,26]$ using the null of its grade-24 restriction.
Its initial symbol is the primary product above, independent of
the null by minimality. The connecting class of this relative
product on $L[27,34]$ is $\sigma w$ up to sign by naturality of
the cofiber sequence. Upon adjoining layer 26, the connecting
map factors through the restriction of the source to layer 25.
The explicit lift of that symbol through 33 thus gives the same
connecting class on $L[26,34]$. Its obstruction at 34 is zero
or $z$. Both have order dividing two, so signs do not affect
the displayed alternative.

The conclusion concerns these connecting lifts. It does not
assert the same product on every lift of mask 18.

[Back to the proof index](#proof-index)

---

<a id="h-estables"></a>

## Signed stable window through stem 205

The [driver](math/75-h/estables.py) uses the signed hypotheses of
[the sphere calculation](math/41-incoming37/stable.md).
The window has stems 172 through 205 and grades 17 through 36.
The three elementary basis changes are exactly those of
[the Moore calculation](math/75-h/moore.py). Within each grade order the
cells by stem and then by Lin index. Use primary degree through
21, the pair algebra through degree 22 and widths
$17,16,14,12,10,8,6,4,2$ in the
[extended solver](math/42-two-obstructions/). No chart equations
are inserted. All scalar and higher-operation identities compared
within this window must use the same run.

<a id="h-estables-primary-input-and-reconstruction"></a>

### Primary input and reconstruction

The [extra columns](math/75-h/lin-e.json.gz) extend
[the existing resolution](data/resolutions/lin38.res)
by 620 generators in stems 199 through 205, grades 17 through 36.
There are 90 additional columns in stems 195 through 198 used only
for checking the overlap.

The data are a truncated re-encoding of Weinan Lin's
[Adams resolution data](https://zenodo.org/records/7865526),
licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
The public [sphere archive](https://zenodo.org/records/7865526/files/S0_Adams_resolution.csv.zip?download=1)
is the source for both the low and high grades. The extraction used
selected byte ranges of the compressed archive. The following
description also reconstructs the columns by reading the full CSV.

Each CSV row gives the generator ID, filtration $s$, internal
degree $t$, index at fixed filtration and a differential in
Milnor coordinates. Write $n=t-s$. In each bidegree number
the rows from zero in CSV order, giving index $i$. Each term in
the differential is an exponent tuple followed by the index
of the target at filtration $s-1$. Resolve that index to a stem
$m$ and index $j$ in its bidegree. Retain all terms with
$d=n+1-m\le21$. For each such term use
`Algebra(22).code(parse(exponents))` in
[the Milnor implementation](data/resolutions/secondary/milnor.py).
Combine masks by binary addition on each pair $(d,j)$.

The gzip file contains one JSON array in increasing generator ID
order. Each row gives that ID, index at fixed filtration,
$n,s,i$, then the ordered triples of $d,j$ and mask.
The 90 calibration IDs are listed in the same file. The grade-17
columns keep terms to grade 16 for checking the primary square.
These terms disappear when restricting to the signed window.

The driver checks all 90 calibration columns against the earlier
resolution. It also matches 320 overlapping rows in
[the high strip](math/75-h/lin-high.json.gz), including the filtration indices.
On that strip grade 27 has empty columns and later columns have
only terms landing in stems at least 193. It checks continuity of
the fixed-filtration indices and the primary square through degree
22 on added generators of grades 18 through 36, including the join
of the two extracts at 28. As in the other stable tests, identifying
the resolution with the sphere resolution is an input assumption.

<a id="h-estables-the-common-third-coefficient"></a>

### The common third coefficient

Let $q_W$ denote the coefficient of $Sq^1$ from $S(194,27)[1]$
to $S(194,30)[4]$. The [joint check](math/75-h/ninth_four.hpp) verifies that the second column from
$S(188,27)[4]$ is zero and its third column is $q_W$
on $S(187,30)[1]$, with all other entries zero.
The [multiplication test](#h-sigma3) proves that
$S(188,27)[4]$ supports a nonzero third differential.
Consequently $q_W=1$. This specializes the coefficient in
this window by a page-three invariant.

<a id="h-estables-replay"></a>

### Replay

For the input checks alone run

    python3 -B math/75-h/estables.py

The signed check also uses the following two runs.

    python3 -B math/75-h/sigma3.py
    python3 -B math/75-h/ninth_four.py

[Back to the proof index](#proof-index)

---

<a id="h-ninth_four"></a>

## Two span-four entries for the stable ninth source

Use the [signed comparison hypotheses](math/41-incoming37/stable.md)
and the window of [the extended stable calculation](math/75-h/estables.py).
Write $R,B,T,X$ for stable layers in stems $193,194,195,196$,
and $L[i,j]$ for the stable interval with both endpoints retained.
For instance $B_{24}[1]=S(194,24)[1]$. Use the same three basis
changes in stem 195 as [the stable lift from 24](#h-moore).
All coefficients are binary. Put $z=T_{34}[3]$.

In this one signed calculation use two direct entries into
$B_{30}[4]$.

* Let $q_U$ be the $Sq^1$ coefficient from $B_{24}[1]$.
* Let $q_C$ be the scalar from $T_{25}[2]$.

There is a lift of $X_{25}[2]$ through 33 with obstruction
$$
                        \boxed{(q_U+q_C)z.}                    \tag{1}
$$
The [page-nine test](#h-v) implies that this obstruction cannot be
altered by later corrections. Unequal entries give a nonzero ninth
differential. Equal entries give a lift through 34, whether or not
the source itself is an earlier incoming image.

The two entries in (1) have spans six and five. Further down we
give a second formula using just two entries of span four. Write
$P,Q,N$ for the layers in stems $202,201,200$. Let $\lambda$ be the
direct $Sq^1$ coefficient from $N_{25}[4]$ to $N_{29}[2]$.
Let $\mu$ be the coefficient at index zero in the degree-seven Milnor list
for the unshifted pair operation from $B_{24}[1]$ to $N_{28}[1]$.
This second interval has height two. In the same diagram we have
$$
                     \boxed{q_U+q_C=1+\lambda+\mu.}               \tag{2}
$$
Here the letters $\mu,\lambda$ serve only to name these two local
entries. Neither is assumed to describe an invariant of a separate
tower.

<a id="h-ninth_four-a-moore-map-and-its-bottom"></a>

### A Moore map and its bottom

Let $M=S^{194}\cup_2 e^{195}$ and take a coextension
$f:S^{196}\to M$ of $\eta$. We will construct a Moore map
$m:M\to L[24,29]$ whose bottom has a specified lift $F$ through 32.
Write
$$
 U=B_{24}[1],\quad V=B_{26}[2],\quad W=B_{27}[1],\quad C=T_{25}[2].
$$
Use $U,V,W$ on the bottom and $C$ on the top. The table lists all
nonzero outputs through 29 on $R$, through 28 on $B$, through 25 on
$X$, then one output at 30. The entries $a,q_W$ are common across
their occurrences.

| Output | $U$ | $V$ | $W$ | $C$ |
|---|---:|---:|---:|---:|
| $R_{29}[1]$ | 1 | 0 | 1 | 0 |
| $R_{29}[32]$ | $a$ | 1 | 0 | 0 |
| $B_{27}[4]$ | 1 | 0 | 0 | 1 |
| $B_{28}[2]$ | $a$ | 1 | 0 | 0 |
| $B_{28}[8]$ | $a$ | 1 | 0 | 0 |
| $X_{25}[2]$ | 1 | 0 | 0 | 0 |
| $B_{30}[4]$ | $q_U$ | 0 | $q_W$ | $q_C$ |

The [checker](math/75-h/ninth_four.hpp) verifies that the inputs and reached
outputs are separate antichains, that no output precedes an input,
and that all intervals across are direct or empty. The $B$ outputs
use $Sq^1$ on the bottom and the scalar on the top. The $X$ outputs
use the second Milnor coefficient of degree three on the bottom and
$Sq^2$ on the top by the [Moore cone rule](#h-wlift).

Prescribe coefficients $1,a,1,1$. The [upward closure construction](math/60-incoming32/)
gives the Moore map through 28 with bottom lifting through 29.
Its product with $f$ is zero at 24 with the zero initial auxiliary
null and has symbol $X_{25}[2]$ at 25. Indeed first use the cone
of $f$ through 24 and read the auxiliary obstruction at 25, then
keep the Moore cells through 28 and the bottom through 29. The
auxiliary cell imposes no condition on the two original cells.

Extend the bottom through 32. Each successive connecting class on
$R$ lifts on the whole remaining tail. The second columns in order
of increasing unit are as follows.

| Source | Second columns |
|---|---|
| $R_{30}$ | $2,48,0,0$ |
| $R_{31}$ | $0,1,0,0,48,0$ |
| $R_{32}$ | $0,0,0,48,0$ |
| $R_{33}$ | $4,0,4,48$ |

Use the [joint projection rule](math/42-two-obstructions/) on these
connecting classes. Write $S$ for the layer in stem 192 here.

* At 30 the test on $S_{33}[8]$ reads only bit 4.
* At 31 the test on $S_{34}[2]$ reads bit 1. The test on $S_{35}[8]$
  reads the sum of bits 1 and 8 plus a multiple of bit 2, already
  zero by the second columns.
* At 32 use the tests on $S_{35}[4]$ and $S_{36}[8]$ together.
  The first reads the sum of bits 1 and 4 at 33. The second reads
  the sum of bits 2 and 4 at 32 plus a common multiple of the same
  sum at 33. Thus bits 2 and 4 at 32 agree.

The intervals used are direct or empty even for all possible later
corrections. The following second images now remove all remaining
possibilities through 32 and bit 2 at 33.

| Output grade | Corrections on $B$ | Images on $R$ |
|---|---|---|
| 30 | $28[2]$ | 8 |
| 31 | $29[1],29[2]$ | $4,32$ |
| 32 | $30[2],30[16],30[128]$ | $1,6,16$ |
| 33 | $31[1]$ | 2 |

This gives $F$ with obstruction $r\cdot5$ at 33 for some bit $r$.
All bottom changes start at 28. A change there is terminal for
the original Moore map and can be made on its bottom while keeping
the earlier map.

<a id="h-ninth_four-one-compatible-top-null"></a>

### One compatible top null

Take the Moore map through 28 with that bottom and specify $F$ as
bottom lift through 32. Its obstruction from 29 through 32 has a
representative supported on the top cell. Indeed null the restriction
of the connecting class to the bottom using $F$ and take the induced
map from the quotient cell. Thus the initial top obstruction at
$B_{29}$ lies in the kernel of the second columns $4,32,0$. Remove
its only possible bit 4 by adding the top input $T_{27}[4]$ with
second column 4. The null on the top consequently extends through
29 giving $m$ with the chosen bottom lift $F$.

Let $b$ be bit 4 of the resulting top obstruction at $B_{30}$ using
$F$ to lift the bottom there. No bottom cell from 28 through 29
and no top cell from 26 through 29 precedes this output. Hence
neither the top correction nor the intervening nulls change the
direct test in the table. We have
$$
                       b=q_U+q_W+q_C.                        \tag{3}
$$

<a id="h-ninth_four-determining-the-bottom-obstruction"></a>

### Determining the bottom obstruction

Use the cone of $\eta$ on $F$, with auxiliary inputs $D=X_{23}[1]$
and $H=X_{24}[8]$. Regard $F$ as a class on $[23,32]$ by inclusion.
The table lists all nonzero outputs on $T$ through 27, then all at
28 except for the output on unit 2. The bottom column uses $Sq^2$.

| Output | $U$ | $V$ | $W$ | $D$ | $H$ |
|---|---:|---:|---:|---:|---:|
| $T_{26}[4]$ | 1 | 0 | 0 | $d$ | 1 |
| $T_{27}[1]$ | 1 | 0 | 0 | 1 | 0 |
| $T_{28}[4]$ | 0 | 0 | 0 | $\rho$ | 0 |

Again the inputs and reached outputs are antichains and all intervals
across are direct or empty. In the original upward closure the only
possible additional bottom cell through 27 is $B_{27}[4]$, which
does not precede an output through 28. Thus this test uses exactly
the chosen bottom. Prescribe auxiliary coefficients $1,1+d$ to
clear the product through 27. Remove any unit 2 at 28 by the
connecting lift from $X_{26}[8]$. Thus $\eta F$ starts on
$\rho\cdot4$ at 28.

On $[33,35]$ the connecting class of $F$ starts on $r\cdot5$ at
$R_{33}$. Its $\eta$ product is exactly the terminal class
$r\cdot3$ at $B_{35}$. In fact both initial units have zero
primary $Sq^2$ to $B_{34}$ and the direct $Sq^2$ columns to
$B_{35}$ are 2 and 1. Take zero auxiliary at 33. The bottom
already extends through 35 and every correction on $R_{34}$ has
zero $Sq^2$ to $B_{35}$. These are direct or empty intervals.

By naturality of the connecting homomorphism, $\eta F$ lifts
through 34 with that obstruction at 35. The same null through
27 gives the specified initial symbol at 28. By the
[seventh differential and its target](math/60-stable29/),
the resulting obstruction must be $\rho\cdot3$, since all later
incoming differentials through page six miss the target line.
This proves $r=\rho$.

The signed equations in this window give
$$
  q_W = F_3(S(188,27)[4],S(187,30)[1]),\qquad
  q_W(1+\rho)=0.
$$
The second equality uses Boolean multiplication followed by pivot
reduction. The displayed third entry is the only possible bit of
the third differential from that unit. Its second column vanishes,
and its third differential is nonzero by the
[chart product identification](#h-sigma3). Therefore
$$
                            q_W=r=\rho=1.                       \tag{4}
$$
This determines the actual obstruction of the constructed bottom
lift. No comparison of free signed coefficients across windows is
needed.

<a id="h-ninth_four-composing-the-obstruction"></a>

### Composing the obstruction

Let $D'$ be the connecting map of $m$ on $[30,34]$, with source
$\Sigma^{-1}M$. Its bottom has a representative supported on
$[33,34]$ using $F$, starting with $r\cdot5$ at $R_{33}$.
On that short interval either bottom unit 1 or 4 admits a Moore
extension because its primary $Sq^1$ to grade 34 vanishes.
An arbitrary terminal bottom change also extends. Choose such a
Moore extension $D_0$ with this bottom. Its composite with the
desuspended $f$ is exactly $rz$ on $[33,34]$. The two degree-three
columns are 1 and 2, and every $Sq^2$ column from $B_{33}$ is zero.

Subtract $D_0$ from $D'$, keeping the bottom identification from
$F$. The difference factors through the top as a class $y$ in
stem 194 on $[30,34]$. Its initial bit 4 is $b$, since the subtracted
extension starts at 33. The [normalization of the obstruction](#h-moore-normalizing-the-obstruction-in-degree-194)
applies to $y$. Its proof needs only a lift on $[30,34]$. It gives
$\eta y=bz$ after adjoining grades 27 through 29.

Thus the connecting class of $mf$ becomes $(b+r)z$ on $[27,34]$.
The difference on $[30,34]$ is a connecting image from $[27,29]$.
Change the product by the corresponding class there and lift
through 33 with obstruction $(b+r)z$ at 34. The prescribed null
through 24 is unchanged. Keeping it gives the required class on
$[25,33]$. Equations (3) and (4) give (1).

<a id="h-ninth_four-four-projections-on-a-permanent-cycle"></a>

### Four projections on a permanent cycle

Let $Z=P_{26}[4]$. This is the unique nonzero $h_3$ product
from $T_{25}$, by the four primary columns $4,0,0,0$.
The [stable chart](math/41-incoming37/stable.md#relation-with-the-staircase)
records that product on labels 13313 and 14785. The latter has
level 9000. Thus $Z$ lifts through 33. This use of permanence
would work also for a boundary, since a connecting lift would
then serve.

Fix such a lift. First test on $Q_{29}[4]$ and $Q_{29}[16]$.
These read precisely the bits 2 and 4 at $P_{27}$. Both are
zero. After deleting those bits, test on $Q_{30}[4]$ and
$Q_{30}[8]$. They read bit 8 and the sum of bits 8 and 32 at
$P_{28}$. Thus delete bits 8 and 32 at 28 as well.

Now use four outputs together,
$$
        Q_{31}[8],\qquad Q_{32}[1],\qquad Q_{32}[4],
                  \qquad Q_{33}[2].
$$
For a remaining input $x$ write $\ell(x)$ for the sum of its
scalar entries on these four outputs. The inputs in the test
are $Z$ and all remaining cells of stem 202 through grade 32
that precede any of the outputs. The signed calculation gives
$$
                   \ell(x)=0\qquad(x\ne Z).
$$
For the Boolean check, multiply each row by the scalar $\alpha$
from $T_{33}[2]$ to $B_{36}[1]$ and reduce by the signed pivots.
This scalar is one by the
[third differential calculation](#h-period-identifying-the-third-scalar).
The checker verifies in the present window that this is the only
possible bit of the third column and that the second column is zero.
Distribute the remaining products using the pivot equations on
each factor, with $\alpha=q_W=\rho=1$. This gives zero identically
for every indicated row.

For each of the three successive sets of tests the relevant
remaining inputs and outputs are separate antichains. No tested
output precedes an input, and each interval from an input to an
output is direct or empty. No previously deleted cell has a
remaining input predecessor. These checks include every possible
later correction in stem 202. Thus the
[successive projection rule](math/27-prime2-fifth/#testing-a-lift)
applies. In detail, when a bit is forced zero, extend the null
of the discarded part over that bit. This is possible since its
other stem-202 predecessors have already been discarded. Restrict
this choice to the downward closure of the next outputs. All
further cells discarded outside the upward closure of the active
inputs have zero $\pi_{202}$, or are initial cells with prescribed
zero bit. The actual lift now gives the simultaneous equations
on the retained inputs. In particular $\ell(Z)=0$.

The remaining signed identity is
$$
      \ell(Z)+\ell(P_{28}[2])+q_U+q_C+1+\lambda+\mu=0.
$$
The checker sums these entries before distributing the products
and reducing the individual factors with the same three fixed bits.
The left side is identically zero. Both $\ell$ terms vanish by
the preceding argument, proving (2). Only the signed pair entry
is used for $\mu$. No spherical evaluation rule for an isolated
degree-seven entry is required.

<a id="h-ninth_four-replay"></a>

### Replay

Run from the repository root with assertions enabled.

    python3 -B math/60-stable29/verify.py
    python3 -B math/75-h/period.py
    python3 -B math/75-h/moore.py
    python3 -B math/75-h/sigma3.py
    python3 -B math/75-h/ninth_four.py

The last checker uses the [extended driver](math/75-h/estables.py) on stems
172 through 205, grades 17 through 36 and widths
$17,16,14,12,10,8,6,4,2$. No chart equations are inserted in the
signed solve. The remaining equality $q_U=q_C$ is open.

[Back to the proof index](#proof-index)

---

<a id="h-right_eta"></a>

## Right products and the temporary class in grade 29

Use the hypotheses and notation of [the two right products](#h-right)
and [the stable pinch comparison](#h-right_pinch). Write $P[i,j]$
for the ordinary three-sphere tower on the indicated inclusive
interval and $L[i,j]$ for its stable sphere counterpart. Use $X,Z,W$
for the ordinary layers in degrees $200,201,202$, $e$ for the
right product with $\eta$, and $\chi=\sigma H$ for the stabilized
Hopf comparison. Set $A=\pi_{180}P_{\le28}$, let $A'$ be the
image from stage 29 and put $\theta_L=U(180,28)[2]$.

There is an additional test for a half of $\theta_L$,
$$
        \boxed{\theta_L\in2F^{22}A\quad\Longrightarrow\quad i_{32}=1.}
$$
In particular this test needs no condition on the scalar
$\lambda$ of the half. In the relative group one has
$$
         \boxed{\theta_L\notin 2Q(18;22,28;29;S^{180}).}
$$
In particular the relative symbol is nonzero even on $P[18,28]$.
We also construct a relative lift $\theta$ of $\theta_L$ through
32 for the [stable product test](#h-gtheta).

<a id="h-right_eta-detecting-the-temporary-half"></a>

### Detecting the temporary half

For a degree-200 class $a$ on $P[29,31]$ with initial symbol
$X_{29}[4]$, the product $ea$ on $P[25,31]$ cannot be represented
by a terminal symbol missing bit 2.

Indeed use the cone of $\eta$ with bottom $a$ enlarged to start at
25, allowing every auxiliary input in degree 202 from grade 25.
The [signed check](math/75-h/right_eta.hpp) gives the following complete
projection. All non-listed columns are zero. The asterisk is unused.

| Input | $Z_{28}[2]$ | $Z_{30}[16]$ | $Z_{31}[2]$ |
|---|---|---|---|
| $X_{29}[4]$ | 0 | 1 | 0 |
| $W_{26}[1]$ | 0 | 1 | 1 |
| $W_{26}[2]$ | 1 | * | 0 |

Here we use $Sq^2$ from the bottom and scalars from the auxiliary
inputs. As in [the prescribed-bottom calculation](math/73-doubles/#the-test-for-every-lift-from-28),
project to the predecessors of the three outputs. After excluding the
zero initial coordinates the contributing inputs form an antichain,
as do the outputs, and all intervals across are direct or empty.
If the product is terminal, its null through 30 gives an auxiliary
lift through 30, with terminal obstruction equal to the prescribed
representative by the cofiber and cutoff exact sequences. The first
two tests force coefficient zero on the last input and one on the
middle input, giving the claim.

<a id="h-right_eta-a-half-from-22"></a>

### A half from 22

By [the adjustment](#h-right_pinch-adjustment-through-grade-29)
any half from $F^{22}A$ can be replaced by one in $F^{22}A'$.
Take $x\in F^{22}A'$ and choose its representative on $P[22,29]$
by exactness. We first show that $ex$ can be represented starting
at 27 on the interval from 22. On the bottom the following are
the only contributing inputs to the three tests shown, with all
bottom changes allowed from 22 onward.

| Input | $U(179,25)[2]$ | $U(179,27)[2]$ | $U(179,28)[2]$ |
|---|---|---|---|
| $U(180,22)[4]$ | 1 | 0 | 0 |
| $U(180,23)[4]$ | 0 | 1 | * |
| $U(180,23)[8]$ | 0 | 0 | 1 |

These direct tests force all three coordinates zero. Every
degree-181 output through 26 in the cone of $\eta$ is now outside
the upward closure of the allowed bottom inputs. Thus a top null
through 26 exists for the prescribed bottom, by taking auxiliary
coordinates zero in this closure. Retain it to represent $ex$
from 27.

Let $b=x\bar\kappa$ through 33, starting at 26. It can be changed
from grade 32 on to lift through 35. Indeed its connecting class
at 34 lies in $\langle1,4,8\rangle$ by the
[raw cycle and product bound](#h-right_pinch-moving-the-stable-test-to-the-ordinary-tower).
It can be cleared by changes at 32, and every raw obstruction at 35
can be cleared from 33. Before these changes, the interchange in
[the finite product proof](#h-right-lowering-the-sphere-cutoff-to-30)
gives
$$
             eb=(ex)\bar\kappa\quad\text{on }P[25,31].
$$
Use $Q(20;22,26;27)$ before both shifts. In particular this
calculation is unchanged by the corrections just made. The right
side has a representative at grade 31 missing bit 2, since the
$g$ columns out of $U(181,27)$ are $1,4,16$.

The primary $g$ columns at $U(180,22)$ are $1,0,0,0$. To remove
the initial grade of $b$ use the third differential of $Z_{23}[1]$
into $X_{26}$, equal to 1. This does not change $eb$ on
$P[25,31]$. In fact take a lift $z$ through 25 starting at that
unit of $Z_{23}$. Its product $ez$ starts at 25 since its
primary $h_1$ column is zero. The obstruction to extending $z$
over the tail is the connecting representative being subtracted.
Its $e$ product on $[26,31]$ is connecting from $[23,25]$, with
source $ez$, by naturality. Choosing a lift off 23 and 24
therefore makes the product connecting from grade 25, hence zero
on $[25,31]$.

Now the [removals from 24 onward](math/70-grade21/#the-same-coefficient-at-the-incoming-test-at-30)
at grades 27 and 28 use only sources from 24 or later. Their
products lift off the initial layer, so these removals likewise
preserve $eb$ on $[25,31]$. At 29 the second and third images
remove 8 and 16, leaving only the possible unit 4. Its occurrence
would contradict the preceding terminal test. Thus $b$ through 31
has a representative from 30 lifting through 35. This statement
holds on $P[23,31]$ since all connecting changes used grades
23 or later. The corrections at 32 do not affect the double
through 32 since the last layer is elementary. The
[change-of-lift calculation](math/52-middle/#removing-the-boundary-and-allowing-all-corrections)
gives a terminal representative of the double with test zero
for every such lift. The second kernel applies since this double
extends through 34, so it is removed from 29 and 30.
In particular $2b=0$ on $P[23,32]$.

The shifted product through 32 is additive on $A'$ by
[the one-layer rule](#h-right_pinch). If $2x=\theta_L$ absolutely,
the product through 32 of $\theta_L$ is therefore zero. It has
test $[5]=1$ by [the primary columns](#h-right), forcing $i_{32}=1$.

<a id="h-right_eta-the-relative-obstruction"></a>

### The relative obstruction

Suppose instead that $x$ on $P[22,29]$ satisfies
$2x=\theta_L$ on $P[18,28]$. The difference on $P[22,28]$
comes from a connecting class of a degree-181 element $r$ on
$P[18,21]$. Apply the shifted $g$ product to the equality with
this connecting class, in
$$
 Q(19;22,28;29)\longrightarrow Q(23;26,32;33).
$$
The product of the connecting class is connecting from a lift
$r'$ on $P[22,25]$ with initial symbol $g r_{18}$. Indeed at
each step pull back $r$ along the suspended factor and lift off
its initial layer. Extend over one more layer by the null of
the pulled back obstruction. Taking the connecting lift is
equivalent to lifting the old connecting class off its own
first layer using that same null, by the
[shifted obstruction rule](#h-right-filtration-shift-and-the-last-obstruction).
The lift off the initial layer of $r$ does not affect this
description by naturality of the connecting map. The choices
disappear in the indicated image groups.

The $g$ columns on $U(181,18)$ are $4,4,0$. The unit $Z_{22}[4]$
is a [connecting symbol](math/60-incoming32/#remaining-possibilities-at-grades-21-through-23)
from grades 19 and 20. Subtract such a connecting representative
through 25 from $r'$ if required. This preserves its connecting
class into the remaining tail and moves $r'$ to grade 23.
The product of the original difference is therefore zero on
$P[23,32]$. But $2b=0$ there, and $\theta_L\bar\kappa$ at
$X_{32}[4]$ is nonzero there by
[the incoming calculation](math/70-grade21/#the-incoming-test-at-32).
This contradiction proves relative nondivisibility.

<a id="h-right_eta-a-lift-with-zero-nu-product"></a>

### A lift with zero nu product

Take a lift $\theta$ on $P[28,32]$ of $\theta_L$. Such lifts
exist by [the sphere calculation](#h-right-the-sphere-input-and-a-further-extension).
In fact for every such lift
$$
                       \theta\nu=0\quad\text{on }P[28,31].
$$
The scalar tests into $U(179,31)[4]$ and $U(179,32)[32]$ have
only two nonzero input columns, with all changes of lift allowed.

| Input | $U(179,31)[4]$ | $U(179,32)[32]$ |
|---|---|---|
| $U(180,29)[4]$ | 1 | * |
| $U(180,29)[32]$ | 0 | 1 |

All intervals from allowed inputs are direct or empty. In
particular neither of the two inputs has a predecessor among
the allowed inputs at 28. The asterisk is unused. Both input
coefficients must vanish.

Use the cone of $\nu$ with this prescribed bottom, omitting the
two excluded inputs. All intervals from the remaining bottom
inputs to $U(183,t)$ for $t\le31$ are direct or empty, with zero
$Sq^4$ coefficient, except possibly for the two units 2 and 8
at 31. This is the coefficient against the primitive $\xi_1^4$.
As in the [joint projection argument](math/73-doubles/#the-test-for-every-lift-from-28)
we can set the contributing auxiliary inputs to zero and extend
the top null through 30. The terminal obstruction lies in
$\langle 2,8\rangle$. It vanishes on $[28,31]$ since the
[ordinary chart](math/70-grade21/ordinary.txt) gives the third
column 2 modulo 8 from $U(184,28)[2]$ and the second column 8
from $U(184,29)[2]$. This also gives the zero shifted image in
$Q(28;29,31;32)$.

<a id="h-right_eta-the-stable-comparison"></a>

### The stable comparison

Let $p=\theta\bar\kappa$ on $P[32,36]$, using the shifted
product and any of its indicated extensions via the four steps.
Write $z=S(195,34)[3]$. Then for some $\alpha\in\mathbb F_2$
$$
        \boxed{\chi p=z+\alpha S(195,34)[1]
                         \quad\text{on }L[26,34].}               \tag{1}
$$
In particular $\chi p$ is nonzero, since $z$ is
[nonzero](#h-v) there and has zero second differential, whereas
the other unit has nonzero second differential.

To see this, retain the relative interval $P[28,35]$ throughout
the following comparison. Write $a_4$ for the lift of $X_{29}[4]$
through 35, $v=X_{35}[21]$, and $u$ for the relative lift of
$X_{34}[6]$ through 37 used in [the early boundary calculation](#h-early_boundary).
The connecting map $\partial$ to degrees $Y_{36},Y_{37}$ together
satisfies
$$
                 \partial(2a_4)=\partial v=Y_{37}[128]
$$
by [the two-layer calculation](math/74-theory/cuts.md#two-kinds-of-temporary-doubles).
This is the same map on the relative interval by naturality.
The obstruction $\partial p$ lies at 37 and misses bit 128. Indeed
the [shifted obstruction calculation](#h-right-filtration-shift-and-the-last-obstruction)
applied to $\theta$ gives the $g$ product of its obstruction at
$U(179,33)$. The columns are $1,2,4,16,32$. The first scalar
differential vanishes, so changing just the last layer at 36 has
no effect.

Now $d=p-2a_4-v$ extends through 36. Its projection through
32 is supported at 32 with test $[5]=0$. For $p$ the symbol
is 4. For $2a_4$ the [double calculation](math/52-middle/#removing-the-boundary-and-allowing-all-corrections)
gives test one already on $[28,32]$, since the connecting class
used there is from $Z_{28}[8]$ and the remaining changes need
only grades from 29 on. Remove the symbol of $d$ by the
[second and third images](math/52-middle/#passing-to-the-grade-model)
from 29 and 30 spanning $13,8,64,256$. These and all subsequent
connecting changes extend over the tail, preserving $\partial d$.

At 33 the second kernel is spanned by $2,8,32,64,128$. The
extension through 36 excludes $2,128$ by their independent third
images modulo the second images. The units $32,64$ are second
images, and the remaining bit 8 is removed by the
[fourth image from 29](math/74-theory/a29.md#retaining-the-correction).
At 34 the second kernel is $\langle1,12,6\rangle$ with $1,12$
second images. Removing these and subtracting a multiple of $u$
gives the relative equality
$$
                    p=2a_4+v+cu+t,
$$
where $t$ is terminal at 35. Its second differential misses
bit 128. Modulo the second images $2,8,64$ from 33 the remaining
units $1,4,16,32$ have columns $20,4,144,0$ at 37, respectively.
Thus $t$ is represented by a combination of $1,4,32$.

All terms extend over 36 and are supported from 28, so the
equality passes to $Q(27;28,35;36)$ and the comparison applies.
The [finite sign calculation](#h-v-stable-image-and-the-relative-comparison)
kills $2a_4$. The [stable vanishing for the lift from 34](#h-early_boundary-a-criterion-using-only-the-incoming-rank-at-32)
kills $u$ on $L[26,34]$. The [terminal columns](#h-early_boundary-the-relevant-quotient)
on $1,4,32$ are $1,0,0$ respectively, and $\chi v=z$.
This proves (1).

Run **python3 -B math/75-h/right_eta.py** in addition to the checks
in the linked notes. The [signed projections](math/75-h/right_eta.hpp)
use two windows in the ordinary chart, one around each product.

[Back to the proof index](#proof-index)

---

<a id="h-right_lambda"></a>

## The exact obstruction for the sphere product through 31

Use the [adjustment and scalar](#h-right_pinch) and the symbols of
[the relative calculation](#h-right_eta). Write $I_{31}$ for the
image of $G$ through 31. For $x\in A'$ take the shifted product
$b=x\bar\kappa$ through 33, using a lift through 29. Then
$$
        \boxed{b\equiv \lambda(x)a_4\pmod {I_{31}}
                         \quad\text{through grade 31}.}
$$
Here $a_4$ is the temporary class starting at $X_{29}[4]$, which
does not lie in $I_{31}$ through that cutoff. Consequently the
scalar on $A$ factors through restriction to **stage 21**.

The product can be changed from grade 32 on to extend over 35 by
[the raw obstruction calculation](#h-right_pinch-moving-the-stable-test-to-the-ordinary-tower).
The [decomposition at 35](math/74-theory/cuts.md#two-kinds-of-temporary-doubles)
shows that its restriction to 31 lies in $I_{31}+\langle a_4\rangle$.
The second summand is independent since an actual lift through 31
of $a_4$ would leave the obstruction with bit 8 set at $Y_{36}$
on a class starting at 32, impossible by that decomposition.
The case $\lambda(x)=0$ was proved in the scalar calculation.
We show that the other value prevents any agreement with the
actual image through 31.

<a id="h-right_lambda-one-extra-relative-layer-for-interchange"></a>

### One extra relative layer for interchange

The [interchange of shifted products](#h-right-lowering-the-sphere-cutoff-to-30)
between a suspended $\eta$ and the four factors of $\bar\kappa$
also works with $c=a-1$ on the stable sphere tower. At one
interchange start in $Q(a-1;a,b;d)$ with $d=b+1$. Compare after
the two products in the image on $L[a+1,d+1]$. This relative
stage is the homotopy fibre of the pair of maps from $L[a,d]$
to the layer at $a$ and the classifying GEM of the next layer at
$d+1$. Indeed one first takes the fibre of the second map to
extend at the top and then the fibre over the initial layer.

For a representative through $[a,d]$ the data for its shifted
product by the first factor consist of the pullback and two nulls,
for these two maps. Through $[a+1,d+1]$ the second product is
ordinary pullback of those data. In the argument of the linked
note, take the external-product square of nulls separately for
each coordinate of **both** GEMs. The squares have the same
underlying commuting pullbacks, since the two suspended factors
act on distinct smash coordinates. They give a homotopy of the
two lifts to the homotopy fibre. In either order one may use the
specified nulls since a change pulls back trivially after the
second factor. Thus both orders give the same image on this
interval. Iterating compares the two products with the required
lower cutoff.

<a id="h-right_lambda-the-stable-test"></a>

### The stable test

Take $y$ as in the scalar calculation, the connecting lift of $x$
starting at 30. Its stable pinch $t=\chi y$ has initial symbol
$S(174,29)[5]$ if $\lambda(x)=1$. We have
$$
        (t\eta)\bar\kappa\ne0
         \quad\text{in }Q(33;34,36;37),
         \qquad t\in Q(28;29,31;32).                         \tag{1}
$$
To see this, keep the prescribed bottom in the cone of $\eta$
and choose the auxiliary input zero. The [joint signed check](math/75-h/right_stable.hpp)
gives zero first columns to $S(175,30)$. The second columns on
units 1 and 4 at $S(174,29)$ both give 4 in $S(175,31)$.
There is no contribution there from grade 30. The test on bit 1
at $S(175,32)$ gives respectively zero and one, with no contributions
from bottom changes in grades 30 and 31. All the tested intervals
are direct or empty, so one can construct the top null through 31
with this terminal test by the
[prescribed-bottom argument](math/73-doubles/#the-test-for-every-lift-from-28).

Here are details of the identification of coefficients. The
second column on unit 4 can reach only 1 and 4. Its entries there
are equal, in the same signed system, to the second scalar entries
from $S(196,33)[1]$ on the corresponding units at $S(195,35)$.
These are zero and one by [the stable calculation](math/41-incoming37/stable.md#the-third-page-image).
The third test on unit 4 equals the scalar from $S(196,33)[1]$
to bit 1 at $S(195,36)$. The latter equals one since the third
differential on $S(196,33)[5]$ has bit 1 set. Indeed the test
from its unit 4 and all corrections at 34 is zero with direct or
empty intervals. Thus the cited differential fixes this value
without identifying any gauge coordinates between systems.

Consequently $t\eta$ on $[29,32]$ has a representative starting
at 32 with bit 1 set. It lifts through 33 by the one-step rule.
The $g$ columns from $S(175,32)$ are $1,2,4,8,0$. The resulting
terminal symbol at $S(195,36)$ has bit 1 set and bit 16 zero.
This is nonzero modulo the incoming second and third images
$\langle 4,17\rangle$, proving (1).

<a id="h-right_lambda-returning-to-the-ordinary-product"></a>

### Returning to the ordinary product

Suppose $b$ agrees with an actual class through 31. The
connecting class $y\bar\kappa$ of its lift through 33 then
vanishes on $P[32,36]$, by subtracting the restriction of the
actual class. This uses the shifted connecting construction of
[the sphere product](#h-right-filtration-shift-and-the-last-obstruction).
Apply the comparison to the image group from $[34,37]$ through
$[32,36]$. It follows that $t\bar\kappa$ vanishes on $L[31,35]$.

As a class on $L[33,35]$ it is therefore connecting from a
degree-195 element of $L[31,32]$. Applying shifted $\eta$ gives
a connecting representative from $L[32,33]$ by the
[same null construction](#h-right_eta-the-relative-obstruction).
Its source at grade 32 is zero since all $h_1$ columns on
$S(195,31)$ vanish. Thus the connecting representative is zero
on $L[33,36]$. But interchange gives
$(t\bar\kappa)\eta=(t\eta)\bar\kappa$ in that very image
group, contradicting (1).

Finally for $x\in F^{22}A'$ the
[ordinary eta test](#h-right_eta-a-half-from-22) removes the
temporary symbol at 29. The resulting representative from 30
through 35 agrees through 31 with an actual class, by the same
decomposition. Hence $\lambda(x)=0$. The adjustment from $A$
to $A'$ preserves filtration 22, giving the asserted factorization.

Use the commands of [the scalar calculation](#h-right_pinch-verification)
for the additional signed and primary column checks.

[Back to the proof index](#proof-index)

---

<a id="h-gk"></a>

## A hidden product by $\kappa\bar\kappa$ at the terminal test

Use the stable sphere and chart hypotheses of [the terminal test](#h-v).
Every decimal number denoting a class below is a **staircase label**,
except for bracketed masks in the Lin resolution. The intervals
$L[a,b]$ include both endpoints. Write $z$ for the terminal class
$S(195,34)[3]$ and $K=\kappa\bar\kappa$ for the stable class
detected by $d_0g$.

The following two products equal $z$ on $L[27,34]$.

| Initial symbol | Lift needed | Right factor |
|---|---|---|
| $10366$ in $S(175,29)$ | through 32 | $\bar\kappa$ |
| $7777$ in $S(161,25)$ | through 28 | $K$ |

Both conclusions hold for **every** lift through the indicated
cutoff. Each of these symbols has a connecting or permanent lift
through all later grades by the staircase. In particular the image of
$K$ times a lift of $7777$ at the absolute cutoff 34 is the absolute
image of $z$. The products are hidden because $g\cdot10366=14821$
is the second image of $14600$.

Neither $10366$ nor $7777$ can be hit through lengths eight and ten,
respectively. There are also restrictions on divisibility at the
corresponding finite stages, given below. These statements leave
open the absolute nonvanishing of $z$.

<a id="h-gk-the-finite-products"></a>

### The finite products

Use $Q(c;a,b;d)$ for the image from $[a,d]$ in $[c,b]$, with
$c<a\le b<d$, as in [§66](math/66-hidden19/#retaining-three-layers).
A stable factor written as $j$ maps trivial on mod-two cohomology
acts on $Q$ by adding $j$ to all four indices. Use the
[four-step construction](#h-right-filtration-shift-and-the-last-obstruction)
for $\kappa$ and $\bar\kappa$. This shifted operation commutes with
ordinary **unshifted** composition by a stable sphere class. In
fact at each step the choices of lifts of the composite off the
first grade and through one more grade are still valid choices
after precomposition by the sphere class smashed with the relevant
source. This follows by naturality of that precomposition for all the
maps between the intermediate spectra. Signs will not matter in the
terminal group of order two.

Take $y$ with initial symbol $9688$ in $S(174,26)$ and lift it
through 31. Its level is $9994$. Its product with $\bar\kappa$ has
symbol $14035+14036$ in $S(194,30)$ and lifts through 35. The
[$\eta$ test](#h-period) gives
$$
                    \eta(\bar\kappa y)=z\quad\text{on }[27,34].
$$
Here is the basis check. In the Lin resolution the $g$ columns from
$S(174,26)$ are $2,4,4,8,32,0$. The product does not lie in the
second image in $S(194,30)$, which in the chart is spanned by
$14033,14034$. In the Lin basis the second image is spanned by
$8,256$. By the [normalization](#h-moore-normalizing-the-obstruction-in-degree-194)
the coefficient on 2 must vanish and the coefficients on 4 and 32
must agree for a lift in this $g$ image. Indeed the third image 96
removes the bit 32 by toggling bit 64, and the direct test on
$S(193,34)[8]$ then imposes that equality. Therefore the coefficient
on 4 is one. No identification of individual staircase vectors with
Lin masks is required.

<a id="h-gk-computing-eta-y"></a>

### Computing $\eta y$

Composition with $\eta$ on $[26,31]$ lifts off grade 26 and through
32. The grade-27 product is zero, by $h_1\cdot9688=0$. Thus take a
representative from grade 28 through 32. We retain its unshifted
image on $[25,30]$. At every following step, incoming symbols
from grades at least 25 can be removed by connecting representatives
through 32 without changing that image.

* At $S(175,28)$ the second images are $10177,10178$, and the third
  image from $9840$ is $10178+10179$. The last two directions
  $10181,10180$ have nonzero second and third differentials,
  respectively. The third target $10569$ has no second incoming
  because all second columns from $S(175,29)$ vanish.
* At $S(175,29)$ remove the second images $10364,10365$. The third
  differential on $10368$ is $10743$, independent of the only
  second image $10742$. Thus the lift through 32 leaves only
  $10366,10367$.
* The $\nu$ column on $10366$ vanishes and on $10367$ it is $11085$.
  This last symbol is nonzero on $[25,30]$. Indeed, in stem 179
  the only second image from grade 28 is $11084$. The grade-27
  source $10724$ has nonzero second differential, and the other
  three have zero third differential. At 26 there is a permanent
  cycle and a class with nonzero second differential. At 25 the
  only class is permanent. These exhaust the possible incoming
  images. But $\nu(\eta y)=0$ on this interval since $\eta\nu=0$.
  Composing the grade-29 representative with $\nu$ and lifting off
  its initial layer reads precisely this primary column at 30.
  Hence $10367$ cannot occur.
* The only grade-30 symbol $10568$ has nonzero second differential
  to $10742$. Thus any difference starting at 30 and lifting through
  32 has zero image through 30.

For any representative $B$ of $10366$ through 32 we now have
$\eta y=\epsilon B$ on $[25,30]$, with $\epsilon\in\mathbb F_2$.
Apply the shifted $\bar\kappa$ operation
$$
                 Q(25;26,30;31)\longrightarrow Q(29;30,34;35).
$$
The commutation noted above and enlargement to $[27,34]$ give
$z=\epsilon\bar\kappa B$. Since $z$ is nonzero even on $[26,34]$,
$\epsilon=1$. Finally $d_0\cdot7777=10366$. The shifted $\kappa$
product of any lift of $7777$ through 28 supplies exactly such a
$B$, proving the second formula too.

<a id="h-gk-short-arrivals"></a>

### Short arrivals

We use the connecting version of the same filtration shift.
For a partial lift on $[p,s-1]$ and its connecting class on
$[s,d]$, a product of filtration $j$ gives a partial lift on
$[p+j,s-1+j]$ whose connecting class agrees with the shifted
product on $[s-1+j,d-1+j]$. For one step, pull the partial lift
back along the cohomologically trivial factor, lift off $p$ and
extend through $s$. Naturality gives the pulled back connecting
class with the chosen null at $s$. Any ambiguity in lifting off
$s$ disappears on adjoining $s$. Iterate this construction, or use
the shifted operation on $Q(s-1;s,d-1;d)$.

If $10366$ were incoming from grade 21 or later, choose a corresponding
connecting $B$ through 32. The initial $g$ column on any second cycle
in $S(176,21)$ is zero, since $9186,9187$ have independent second
images and $9184,9185$ have zero $g$ column. Thus the shifted partial
lift through 32 can start at 26, even if its original start was 21.
Its connecting class agrees with $\bar\kappa B$ after adjoining 32
and restricting through 34. That would make $z$ zero on $[26,34]$.

If $7777$ were incoming from grade 15 or later, choose a corresponding
connecting lift through 28. At $S(162,15)$ only second and third
images can lift through 24, as the remaining direction $6679$
has nonzero second differential. Remove those images by connecting
representatives, which have no further obstruction. On all three
directions in $S(162,16)$ the $d_0$ product vanishes. The shifted
partial lift through 28 can therefore start at 21, yet its
obstruction at 29 is $10366$. This contradicts the first test.

<a id="h-gk-annihilators-at-finite-cutoffs"></a>

### Annihilators at finite cutoffs

For a fixed lift $\xi$ of $7777$ through 28, the following classes
are nonzero, even modulo the sum of the indicated ordinary product
images. For each factor the source stem is reduced by its degree
and the four $Q$ indices are unchanged.

| Class in stem 161 | Factors excluded in sum |
|---|---|
| $\xi\in Q(18;19,26;27)$ | $\eta^2,\sigma$ |
| $\xi\in Q(19;20,27;28)$ | $2,\eta^2,\nu,\sigma$ |

To see this, use a universal stable Adams resolution $F^i S$ of
the sphere. The eight-step representative of $K$ lifts to a map
$k:S^{34}\to F^8 S$. The shifted operation is given by pulling
back along the eight resolution maps, then along $k$ without a
shift. For example, factor the chosen eight-step composite through
this tower inductively. Each square lifts because the next map
kills cohomology and the obstruction is a map into a generalized
Eilenberg–Mac Lane spectrum. Naturality of the one-step operation
along these squares gives the asserted formula on $Q$.

The map $k$ kills $\eta^2,\sigma$ already in $F^8 S$, and its
projection to $F^7 S$ also kills $2,\nu$.
Here are details of the tail checks.

* Absolutely $\eta^2\kappa=2\kappa=0$ by the
  [low-stem calculation](#h-right).
  Also $\sigma\kappa=0$, since $h_3d_0=0$ and there is no higher
  group in stem 21. For the $\eta^2,\sigma$ products the absolute
  maps on stems 36 and 41 are injective from the tail starting at
  eight. Indeed in stems 37 and 42 through seven every class is
  permanent or already incoming. Likewise in stem 35 through six,
  which proves the required injection for doubling from the tail
  starting at seven in stem 34.
* The $\nu$ composite lifts off grade eight by triviality of
  $\nu$ in cohomology. In stem 37 at grades nine and higher, all
  entries die even in the tail starting at seven. Labels
  $227,234$ are second images from $215,226$, labels $246,253$
  have nonzero second differentials, and $262$ is the fourth image
  from $233$.

Apply eight shifts to the first row of the table or seven to the
second. On the latter use $k$ projected to step seven. For both rows use the same
representative starting at 25 through 28. Its seven-step pullback
starts at 32 through 35. At the eighth step one can use the
unshifted pullback of this representative before lifting off its
initial layer and extending one grade. Forgetting this last shift
recovers the original pullback through 34. Thus the two operations
give the same class on $[26,34]$, namely the image there of the
product computed on $[27,34]$. It equals $z$ and is nonzero.
Precomposing by any of the listed factors
commutes with the shifted resolution maps, then vanishes on the
final unshifted map by the tail checks. This proves the exclusions.

Run **python3 -B math/75-h/gk.py** for the
[chart and product checks](math/75-h/gk.py).

[Back to the proof index](#proof-index)

---

<a id="h-gtheta"></a>

## The hidden stable Hopf image in degree 180

Use the lift $\theta$ of $U(180,28)[2]$ through 32 from
[the finite sphere calculation](#h-right_eta). Let
$\chi=\sigma H$ and let $\alpha$ be the coefficient in
[its stable comparison](#h-right_eta-the-stable-comparison),
so that on the stable interval $[26,34]$
$$
                 \chi(\theta\bar\kappa)=z+\alpha S(195,34)[1].
$$
Use [the two product formulas](#h-gk), with the same staircase
labels, and take any lift $\xi$ of $7777$ through 28. For every
such $\theta$ the [$\nu$ product vanishes](#h-right_eta-a-lift-with-zero-nu-product), and
we have on $[25,30]$
$$
          \boxed{\chi\theta=\kappa\xi+\alpha S(175,30)[1].}
$$
In particular the restriction through 29 is the class of $10366$,
and is nonzero even after [adjoining grades down to 20](#h-garrival). It can also
be written as $\eta y$, for any lift $y$ of $9688$ through 31.
The formula computes only the indicated relative image.

<a id="h-gtheta-recovering-grade-29"></a>

### Recovering grade 29

From $\theta\in Q(27;28,31;32)$ the comparison gives
$\chi\theta\in Q(26;27,30;31)$, using
[the image convention](math/66-hidden19/#retaining-three-layers).
Its initial symbol is zero by the [primary pinch check](math/75-h/gtheta.py).
Take a representative on $[28,31]$. As in
[the computation of $\eta y$](#h-gk), remove the grade-28 symbols
by connecting representatives from grades at least 25, then remove
the two second images at grade 29. The test from grade 28 needs
a lift only through 31. The remaining symbol at 29 is a combination
of $10366,10367,10368$.

The unshifted $\nu$ product of $\chi\theta$ is zero on $[25,30]$.
Indeed on the three-sphere the product vanishes on $[28,31]$,
and its lift off the first layer through 32 gives the zero image
in $Q(28;29,31;32)$. The shifted right product commutes with the
comparison, so the result on $[27,30]$ and hence on $[25,30]$ is
zero. The connecting changes just made vanish on the latter
interval. As $10368$ has zero $h_2$ product, the same
$\nu$ test as in [the two product formulas](#h-gk) excludes
$10367$.

We have not yet used a lift through 32 of the stable class, so the
third differential on $10368$ does not by itself exclude that
coefficient. Instead apply $\bar\kappa$ to
$Q(25;27,30;31)$, obtaining a class on $[29,34]$.
Naturality of the shifted product and enlargement to $[26,34]$
give exactly $z+\alpha S(195,34)[1]$. The product of the
grade-29 symbol is the corresponding combination of $14821$ and
$14825$ at grade 33. Its image on $[26,33]$ vanishes. It must
therefore be an incoming symbol from grade 26 or later and hence
lift over every further layer. But $14821$ is a second image and
$14825$ has nonzero third differential to $15234$ by
[the stable test](#h-period-identifying-the-third-scalar).
Thus the coefficient on $10368$ is zero.

<a id="h-gtheta-recovering-grade-30"></a>

### Recovering grade 30

The result so far is $\chi\theta=b\kappa\xi+cS(175,30)[1]$
on $[25,30]$, since there is only one unit at 30. Apply the
same shifted product once more to this expression. Its value
on $[26,34]$ is $bz+cS(195,34)[1]$. Indeed the first term uses
[the hidden product](#h-gk), and on a terminal input the product
is the primary column, equal to 1 in the Lin basis. These two
directions are independent there. The unit 1 has nonzero second
differential and $z$ has zero second differential but is
[nonzero on that interval](#h-v). Comparison gives $b=1$ and
$c=\alpha$, as claimed.

Run **python3 -B math/75-h/gtheta.py** in addition to the checks
in the linked notes.

[Back to the proof index](#proof-index)

---

<a id="h-garrival"></a>

## Excluding a ninth incoming arrow to 10366

In the notation and under the hypotheses of
[the hidden product](#h-gk), the class of $10366$ in $S(175,29)$
is nonzero on $L[20,29]$. Thus
[the stable Hopf image of the degree-180 class](#h-gtheta)
is nonzero even on this enlarged interval. This concerns a different
ninth differential from [the one into $z$](#h-ninth_four).

Suppose there is a source $t$ of degree 176 on $[20,28]$ whose
connecting symbol is $10366$. It suffices to allow that exact
symbol, since a change by a shorter image can be made by adding
the corresponding source on the shorter interval.

<a id="h-garrival-transferring-a-third-differential"></a>

### Transferring a third differential

Use one signed window for all the entries in this paragraph.
Let $q$ be the direct scalar from $S(185,25)[2]$ to
$S(184,28)[16]$. The second kernel at $S(185,25)$ is spanned by
1 and 2, and the third columns on these two units are zero and
$q\cdot16$ modulo the second image. Indeed the only extra bit is
32, the second image from $S(185,26)[2]$. The intervals from these
two units to the third outputs are direct or empty. The chart has the nonzero third differential
$11410\mapsto11785$, so $q=1$. No identification of the chart
basis with the Lin basis is used.

Now the second columns at $S(176,20)$ are $0,0,0,3,2$. Test the
projection of a lift to the single bit $S(175,25)[2]$.
From grade 20 its entries are
$$
                           0,\ 0,\ q,\ q,\ q,
$$
and from **every** later grade through 24 they vanish. All source
cells reaching this test form an antichain and the intervals are
direct. Thus the [joint projection](math/42-two-obstructions/#why-the-tests-apply-to-a-lift)
applies. In particular the last two input bits vanish by the
second test, and then bit 4 vanishes by this fifth test.

The $\eta$ columns at $S(176,20)$ are $0,0,4,0,0$. Thus our initial
symbol belongs to the second kernel and is killed by $h_1$.
In the staircase these two conditions give the span of
$9057,9058$. Indeed $9060,9061$ have independent second images,
and only $9059$ of the other three has nonzero $h_1$ product.
Remove $9057$ by a connecting lift from $8881$ with no further
obstruction.

<a id="h-garrival-the-product-source"></a>

### The product source

The remaining possible initial symbol is $9058=h_2\cdot8482$.
Take $x$ in stem 173 starting with $8482$ at grade 19 through 22,
possible since its level is 9995. If the initial symbol is zero
take $x=0$. A shifted product $\nu x$ on $[20,23]$ has exactly
the required initial symbol. Thus $t-\nu x$ through 23 comes
from $[21,23]$. Its leading symbol is a second cycle.
Every such cycle in $S(176,21)$ has zero $g$ product, by the
[short arrival calculation](#h-gk-short-arrivals).

Apply the shifted $\bar\kappa$ operation
$$
              Q(18;19,21;22)\longrightarrow Q(22;23,25;26).
$$
Under enlargement and restriction to these cutoffs, the difference
just described has zero product through 25. On the same source
interval the shifted $\nu x$ agrees with ordinary composition
by $\nu$ on $x$. The shifted $\bar\kappa$ operation commutes with
that ordinary composition. Hence the shifted product of $t$ on
$[22,25]$ equals $\nu(\bar\kappa x)$.

The $g$ columns from $S(173,19)$ are $1,0,0,0,0$.
Every lift starting on the unit 1 of $S(193,23)$ has zero
$\nu$ product through 25. To see this, extend over the cone of
$\nu$ with zero auxiliary input. At that unit all the scalar
columns to stem 192 and the $Sq^4$ columns to stem 196 through 25
are zero on direct or empty intervals. This constructs one such
lift by the [upward closure argument](#h-period-simultaneous-cone-lifts).
Any difference starts at 24, where every primary $\nu$ column
vanishes. The same argument covers zero initial symbol.

Consequently $\bar\kappa t$ through 32, viewed on $[22,32]$,
has zero restriction through 25. Lift it off those grades to
$[26,32]$. Its connecting class through 34 agrees after adjoining
32 with the shifted $\bar\kappa$ product of a connecting lift
of $10366$, by [the connecting product rule](#h-gk-short-arrivals).
The latter product equals $z$ upon adjoining down to 27. Now
adjoin down to 26. The connecting class becomes zero whereas
$z$ is [nonzero there](#h-v), a contradiction.

Run **python3 -B math/75-h/garrival.py** for the
[chart and product tests](math/75-h/garrival.py) and the
[two signed windows](math/75-h/garrival.hpp).

[Back to the proof index](#proof-index)

---

<a id="h-mixed_scalar"></a>

## The scalar one step after the primary comparison

Use the assumptions and conventions of the
[stabilized Hopf comparison](math/74-theory/j34.md) and the
[finite stable replacement](math/23-prime2-compression/compression.md#stable-layers).
Write $U_s$ for a three-sphere stage and $L_s$ for the stable
sphere stage suspended by five, so the cell in degree $n$ in
the latter is $S(n-5,s)$. In the accelerated towers the map
$F=\sigma H$ has shift $-1$. Define
$$
        K_j=\operatorname{fib}(U_j\longrightarrow U_{j-2}
                                   \xrightarrow{F}L_{j-3}).
$$
Use a fixed sufficiently large number of suspensions for the
stable target and the corresponding loop shifts. The two extra
cutoffs separate the comparison from the first arrows.

<a id="h-mixed_scalar-the-diagonal-primary-matrix"></a>

### The diagonal primary matrix

The layer at $s$ splits as $U(s)\oplus\Omega L(s-3)$, and the
two-layer interval splits the same way, because the map to
the stable tower factors through the stage two steps earlier.
For any interval $[a,b]$ the fibre in the definition is that
of $U[a,b]\to L[a-3,b-3]$, by commuting homotopy fibres.
Thus the minimal primary matrix is the direct sum of the two
matrices, in which $S(k,t)$ occupies degree $k+4$ and layer $t+3$.
The second scalar matrix on page two has diagonal entries the
ordinary second differentials and off-diagonal entries
$$
  U(n,s)\longrightarrow S(n-5,s-1),\qquad x\longmapsto F_0 x .
$$
Indeed on three layers the only map across the two blocks is
from the initial layer to the terminal stable layer before
looping. Reading its obstruction gives the induced primary map,
with the same first boundaries on the two pure blocks. There is
no entry in the reverse direction.

One may keep the stable summands as a filtered subobject
throughout the signed calculation. Here are details for that
point. Work on the finite strip enlarged on both sides of the
tested degrees and grades as in the finite stable replacement.
Use the same graded cutoffs on the three filtered objects
$\Omega L,K,U$, with the indicated shifts for the first. The
attaching-map factorization into the decreasing truncations is
natural, and the layers are split on this diagram. Consequently
the fibre comparison survives the replacement, as can also be
checked by induction on the number of layers. For the primary
basis changes use the pure matrices on the two blocks. The
[scalar pair cancellations](math/23-prime2-compression/compression.md#stable-layers)
between consecutive layers are pure as well. Projecting away
the starting summand within the stable block makes the same
projection there and on $K$, leaving the quotient fixed.
For a pair in the quotient use the split layer in $K$ and in
the quotient with the same projection, leaving the stable
block fixed. Taking the successive fibres recovers the same
split remaining layers by the scalar isomorphisms. Equivalently,
all interval comparisons can be made in the category of filtered
objects with a marked subobject, with the split pairs in either
pure block. The resulting maps induce the page-two identifications.

Use the [signed sparse calculation](math/42-two-obstructions/)
in this triangular order. Reorderings by interchanging adjacent
incomparable cells need only be used on the underlying diagram.
No reverse stable-to-ordinary entry is required. In the original
order those comparisons factor through the zero map from the
subobject to the quotient. The homotopies splitting any omitted
reverse entries can be taken to be the given zero comparisons
throughout. For gauge changes allow only diagonal and
ordinary-to-stable components. The coboundary of a change in
the mixed block remains mixed, since the primary matrix is
diagonal. Diagonal changes preserve the indicated subobject too.
Thus the signed equations and the gauge normalizations apply
with the reverse entries and their changes omitted.

<a id="h-mixed_scalar-the-scalar-test"></a>

### The scalar test

Suppose $x$ in degree $n$ starts in layer $s$ and lifts through
$s+3$, with initial symbol $x_0$ satisfying $F_0x_0=0$. Then
$(x_0,0)$ has zero second differential in $K$. Project its
third obstruction to the stable summand and take the value in
$$
 \frac{S(n-5,s)}
 {F_0 U(n,s+1)+d_2 S(n-4,s-2)}.                                \tag{1}
$$
This is the next symbol of $Fx$ after removal of its initial
first boundary, in the same quotient.

In fact work first with an accelerated representative on
$[s,s+3]$. Its image through $s-1$ is a first boundary. Null it
after adjoining $s-2$, using the class on that layer which
realizes the boundary. This gives a lift on $K[s,s+2]$ with
symbol $(x_0,0)$, since the null did not use $s-3$. Its
obstruction in the next layer is exactly the obstruction to
continuing that null of $Fx$, as the ordinary representative
already extends. On passing to page two this gives the asserted
symbol. The ambiguity in the third obstruction is a second image
from $s+1$, whose stable projection lies in the denominator of
(1). This also accounts for any change of the null or ordinary
correction. The same argument with the
[positive-gap images](math/66-hidden19/#retaining-three-layers)
retains the input through $s+2$ and the output through $s+1$.
Connecting changes from $s-2$ are invisible on adjoining that
layer. In particular a bound on (1) gives an absolute bound after
the indicated ordinary and stable changes. It gives no vanishing
of an earlier stable coordinate without those changes.

To evaluate the scalar using a sum of initial units, use the
[third differential rule](math/23-prime2-compression/compression.md#spherical-evaluation),
including any carries on the last $Sq^1$. When every individual
mixed second column vanishes, no mixed carry is possible, as the
last primary matrix is diagonal. In this case only the unshifted
gap-three scalar entries into the stable summand need be added.

[Back to the proof index](#proof-index)

---

<a id="h-mixed_low"></a>

## The stable Hopf comparison in layers 13 through 16

Use [the mixed scalar comparison](#h-mixed_scalar) with $X_s=U(200,s)$
and $T_s=S(195,s)$. Suppose $x$ starts at $s$ and lifts through
$s+3$. For the indicated initial symbols of $x$, its stable Hopf
image $F x$ has a representative starting at $s+1$ after adjoining
stable layers down to $s-2$.

| $s$ | Allowed initial symbols | Mixed third column in $T_s$ |
|---:|---|---|
| 13 | All | In the line on 80 |
| 14 | Span of 8 and 32 | Zero |
| 15 | Bit 128 zero | Zero |
| 16 | All | Zero |

Here the representative can be obtained by adding connecting
classes to a lift of the image off its initial layer. These
changes extend over the tail, so longer lifts are preserved.

The [signed tests](math/75-h/mixed_low.hpp) give zero primary comparison
from every unit of $X_{13},\ldots,X_{17}$. They give the table of
mixed third columns, with all the relevant intervals empty or
direct. On a sum of units any second-column carries have zero
mixed projection by the diagonal primary matrix. The ambiguity
from the next ordinary layer is zero by the same primary
comparison. At 13, the stable unit $S(196,11)[1]$ has second
column 80. Thus the stable image is zero at the tested layer
modulo the second images from $s-2$ in all four cases. Subtract
these by connecting lifts. In particular for $s=16$ the image
has an absolute representative from 17, so the
[source bound](#h-a29low) excludes a partial lift from 16 with
connecting symbol $Y_{29}[4]$.

<a id="h-mixed_low-replay"></a>

### Replay

    python3 -B math/75-h/mixed_low.py

The [driver](math/75-h/mixed_low.py) uses the original ordinary primary
strip and second columns of [§45](math/45-no15/), with the sphere
matrix in the Lin basis. It uses stems 185 through 202 and grades
9 through 22 in the fibre indexing, primary limit 21 and widths
13, 12, 10, 8. The sphere stem and grade have been increased by
four and three respectively. The primary comparison uses the
[strip extension](math/75-h/v23.py) to degree 16 in the indicated range.
The two primary matrices are diagonal blocks. In each bidegree
all ordinary units precede all sphere units, preserving both
orders. All ordinary-to-sphere second scalars are imposed by
the primary comparison with shared free parameters. No stable
second or ordinary third columns are supplied. The triangular
restriction on pairs is applied to the gauge changes and the
signed equations together.

[Back to the proof index](#proof-index)

---

<a id="h-a29boundary"></a>

## A Moore boundary removes the stable unit 64 at 16

Use the signed stable hypotheses and the notation of
[the source bound at 29](#h-a29low). Put
$T_s=S(195,s)$, $U_s=S(196,s)$ and $D_s=M(196,s)$, where
$M$ is the stable mod-two Moore target. Then
$$
                  T_{16}[64]\quad\text{is incoming}.
$$
Here incoming means that a connecting class on the whole tail
has precisely this initial symbol.

<a id="h-a29boundary-a-lift-on-the-moore-target"></a>

### A lift on the Moore target

In the unmodified basis and window of
[the parity calculation](math/74-global/parity.md), take
$a=M(197,12)[4]$. The [signed check](math/75-h/a29boundary.hpp) tests
every output in stem 196 through grade 16. The reached outputs
are incomparable and all intervals to them are direct or empty.
All entries through 15 are zero. The entries at 16 on masks
$8,16,32,64,128,256$ in that order are
$$
                         0,1,0,0,1,0.
$$
Thus by [lifting in the upward closure](math/60-incoming32/#direct-columns-and-partial-lifts)
there is a lift through 15 with connecting symbol
$D_{16}[144+u]$, where $u$ lies in the lower copy on $1,2,4$.
No choice of the three lower coefficients is needed.

<a id="h-a29boundary-pinching-the-connecting-class"></a>

### Pinching the connecting class

Use the [two-cell convention](math/74-global/alpha.md).
The retained upper coordinates of $D_{16}$ have sphere labels
$2,4,8,16,64,128$ respectively by the [tag check](math/75-h/a29boundary.py).
The pinch lands in the kernel of $h_0$ on $T_{16}$.
The [primary columns](math/75-h/a29low.hpp) are
$2,0,0,0,16,16,0,0$. Hence the omitted bit 1 is zero and
bit 32 equals bit 16. In particular the pinch of this
connecting symbol is exactly $T_{16}[4+64]$.

For precision first take the connecting class into a tail
starting at 16, retaining at least one layer beyond each cut
used. The pinch commutes with connecting maps on the smashed
tower and with its [image comparison](math/66-hidden19/#retaining-three-layers).
Its absolute image vanishes, and its initial symbol is the
specified primary pinch because the denominator at that cut
comes just from layer 15. There is no first differential on the
minimal sphere tower. Equivalently, on the absolute tower lift
the pinched representative through 15 and take its obstruction
at 16. A change in the last lift has zero first differential.

The second columns of $U_{14}[4]$ and $U_{14}[8]$ in the
[source bound](#h-a29low-the-relative-condition-at-16) are
244 and 240. Their sum is 4. Adding both connecting classes to
the pinched one proves the assertion. We do not have to decide
on which page the direction first becomes incoming.

<a id="h-a29boundary-replay"></a>

### Replay

    python3 -B math/75-h/a29boundary.py
    python3 -B math/75-h/a29low.py

[Back to the proof index](#proof-index)

---

<a id="h-a29source"></a>

## The extra rank at 29 requires a source at 13 or 14

Under the hypotheses of [the relative obstruction](#h-adjhopf-the-relative-obstruction-at-29)
and [the mixed scalar test](#h-mixed_scalar), a degree-200 class
$x$ through 28 with obstruction $Y_{29}[4]$ **cannot start at 15
or later**. Thus if $A_{29}=1$, after the
[early removals](math/74-outgoing/) and the subtraction of the
[actual involution at 12](math/57-moore/first.md#counting-the-loss)
one must use layer 13 or 14. The known direction $8$ at the target
can be removed by $X_{27}[16]$, which does not change the early
layers.

Write $B$ for the [Moore comparison](math/74-theory/b14.md) and
$p$ for the pinch. Use $F=pB=\sigma H_2$, with
$D_s=M(196,s)$, $T_s=S(195,s)$ and $U_s=S(196,s)$.
The pinch uses the [coherent lift](math/74-theory/a29.md#a-coherent-moore-lift).
Signs do not matter on the initial symbols.

<a id="h-a29source-sufficient-condition-on-the-moore-image"></a>

### Sufficient condition on the Moore image

Suppose that $Bx$ through 25 has an absolute representative
from 15 with a lift through 26, and that the pinch of the
initial $D_{15}$ symbol is zero. We claim this is impossible.

In the notation of [the image comparison](math/66-hidden19/#retaining-three-layers)
take the representative in $Q(14;15,25;26)$ and pinch.
The sphere result has a representative $t$ from 16 lifting
through 26. Its double is zero on $[15,25]$. Indeed on the
smashed tower $2p=0$ on that very interval. To retain the
lower endpoint under the comparison, double from
$Q(14;15,24;25)$ into $Q(15;16,25;26)$ by the
[one-step shift](#h-v). Thus the image of the double through
$[15,25]$ vanishes also in the minimal model. Changes coming
from the single layer 14 double to zero.

Now the [relative two-torsion test](#h-a29low-the-relative-condition-at-16)
leaves just $T_{16}[64]$ modulo incoming changes. The
[Moore boundary](#h-a29boundary) removes this unit. These
changes are made after using the relative doubling condition.
The [removals at 17 through 19](#h-a29low-stable-lifts-starting-at-17)
give an absolute representative through 25 from 20.
But the connecting class of $\eta t$ through 25 on $[26,34]$
is $S(195,34)[3]$, zero through 33 and nonzero at 34, by the
[relative obstruction](#h-adjhopf-the-relative-obstruction-at-29)
and its [source argument](#h-a29low-applying-the-comparison).
Indeed take $y=\partial x$ on $[29,37]$ in
$Q(28;29,36;37)$. Applying $F$ gives the connecting class of
$Fx$ through 27 in $Q(27;28,35;36)$. On including down to 26
and restricting to 34 this is the connecting class of the
absolute restriction through 25, hence of $t$ through 25.
Precomposing by $\eta$ gives $F(ey)$ there by naturality,
as in equation (2) of the relative obstruction.

Now take the composite of the representative of $t$ on
$[20,25]$ with the pinch $S^{194}\cup_2 e^{195}\to S^{195}$.
Its bottom is zero, and composing with the coextension of
$\eta$ gives $\eta t$. Since its absolute restriction extends
through 33, the [stable product test from 20](#h-eta20)
extends it through 34, a contradiction.

<a id="h-a29source-applying-the-condition-at-15"></a>

### Applying the condition at 15

Take $x$ starting at 15 and use $Q(14;15,27;28)$.
Its initial symbol belongs to the [third kernel](math/58-grade15/)
$\langle65,2,4,8,16,32,256\rangle$. In particular bit 128 is
zero. The [primary Moore comparison](math/74-theory/b14.py)
is zero on this entire space. Thus $Bx$ in $Q(13;14,26;27)$
can be represented from 15. In the minimal tower, removing
a first boundary at 14 preserves a lift through 27.

It is essential to control the initial pinch of this representative
before making any other absolute changes. The
[mixed comparison at 15](#h-mixed_low) makes $Fx$ zero through
$[13,15]$. Hence the pinch symbol at 15 lies in the incoming
image from layers 13 and 14. The first differential is zero and
the [second columns](math/75-h/a29source.hpp) on $U_{13}$ are
$467,466,0,0$. The pinch symbol is also killed by $h_0$, since
it is the primary image of a Moore symbol. The $h_0$ columns
on $T_{15}$ are $4,64,0,0,16,8,32,0,128$, so on the two
incoming generators the images are 244 and 240. These are
independent. The pinch symbol is therefore zero, giving the
sufficient condition above.

<a id="h-a29source-replay"></a>

### Replay

    python3 -B math/75-h/mixed_low.py
    python3 -B math/75-h/a29boundary.py
    python3 -B math/75-h/a29source.py

[Back to the proof index](#proof-index)

---

<a id="h-a29sigma"></a>

## Two filtration-14 directions that contribute nothing at 29

Use the hypotheses and notation of the
[source test at 29](#h-a29source), with $U(n,s)$ for an
ordinary group in the original basis and $M(n,s)$ for the
stable Moore target. In this calculation $\sigma$ is the stable
Hopf element acting on the right. There are lifts of
$X_{14}[8]$ and $X_{14}[32]$ through **18** whose images under
$B$ vanish absolutely through **15**.

<a id="h-a29sigma-a-criterion-for-subtracting-short-lifts"></a>

### A criterion for subtracting short lifts

For any initial segment of a degree-200 class through 18, take
its Moore image through 15 using an ordinary representative through
16 with a lift through 17. Work modulo absolute agreement through
15 with a Moore class starting at 15 whose initial symbol has
zero pinch. Those images form a subgroup. A sum of representatives
with these properties still has the properties, and all changes
by earlier connecting classes are allowed.

If an input through 28 with obstruction $Y_{29}[4]$ had zero
image in this quotient, we could apply the
[sufficient condition](#h-a29source-sufficient-condition-on-the-moore-image).
In detail, compare its Moore representative through 26 to the
indicated class on the single layer 15. The restriction through 14
is zero absolutely, so choose a lift of the representative to
the tail from 15. The difference of its initial symbol and the
indicated one is incoming from layers before 15. Subtract the
corresponding connecting class on the whole tail, preserving the
lift through 26. The new initial symbol has zero pinch, as required.

All ordinary classes from 15 defined through 18 have zero image
in this quotient by [the intersection at 15](#h-a29source-applying-the-condition-at-15).
That calculation through 15 only uses the third kernel, the primary
comparison and the mixed third obstruction, so it only needs the
ordinary lift through 18. Consequently one may subtract the two
short lifts below to clear their leading bits. There is no
assumption that either short lift extends through 28.

<a id="h-a29sigma-producing-the-two-inputs"></a>

### Producing the two inputs

Use the [mixed fibre calculation](#h-mixed_scalar) for the
[Moore comparison](math/74-theory/b14.md). Its degree shift is four
in place of five. Thus in the fibre indexing the stable cells
$M(n,s)$ occur in degree $n+3$ at layer $s+3$. All the diagonal
and triangular comparison arguments apply with the Moore
resolution in the stable block.

For either initial unit 1 or 2 at $U(186,12)$ use zero stable
input. Consider also the ordinary correction $U(186,13)[4]$.
The [joint test](math/75-h/a29sigma.hpp) on both blocks through 15 gives
incomparable inputs and incomparable reached obstruction cells,
with direct or empty intervals across. Only $U(185,15)[16]$
can have a nonzero entry, and the correction has entry one
there. This gives a lift through 15 for either input in the
fibre. In particular the ordinary projection $u$ lifts through
15, and $Bu$ vanishes absolutely through 12. Equivalently the
mixed third obstruction vanishes, since the ordinary correction
has zero primary Moore image.

<a id="h-a29sigma-the-ordinary-and-moore-products"></a>

### The ordinary and Moore products

Start with $u$ in $Q(11;12,14;15)$ in the
[positive-gap convention](math/66-hidden19/#retaining-three-layers).
Two right products by $\sigma$ give a representative through 16
lifting through 17, starting at 14. The
[primary columns](math/75-h/a29sigma.py) from 186 at 12 to 193 at 13
are $1,2,0,0$, and the next columns to 200 at 14 are $8,32$.
Thus the two symbols are as claimed.

The obstruction of $u$ at 16 has a connecting lift on the tail.
Apply the two right products to it. At 17 the first product is
in $U(192,17)$ and the primary $\sigma$ column on that whole
group is zero. Thus the product lifts through 18. For the upper
endpoint, at each step the obstruction of the product is the
product of the connecting class by naturality. The leading term
one layer later reads the primary $Sq^8$ column. The choice in
the preceding layer can only add a first differential, zero on
the minimal sphere-source tower. In particular this extension
keeps the product through 16.

On applying $B$ first, the input is retained through 13 with
a lift through 14. Its absolute vanishing through 12 allows
a representative from $M(182,13)$. The primary $\sigma$ columns
are $16,0,0,0$ into $M(189,14)$ and all zero from there to
$M(196,15)$. Therefore the composite is zero through 15.
The comparison commutes with the two products on the retained
images by naturality in the suspended source. This proves
the two asserted vanishings at the same cutoffs.

<a id="h-a29sigma-replay"></a>

### Replay

    python3 -B math/75-h/a29sigma.py

The [driver](math/75-h/mixed_low.py) uses the ordinary primary strip and
second columns of [§69](math/69-incoming/), the Moore resolution
and the [primary comparison](data/resolutions/cmp44w14.txt).
The signed fibre window is 174 through 193 and layers 9 through
20, with widths 13, 12, 10, 8, 6. The primary product check uses
the same files in the larger stem interval 174 through 201.

[Back to the proof index](#proof-index)

---

<a id="h-a29cone"></a>

## Five short lifts and their simultaneous Moore comparisons

Let $U(n,s)$ and $M(n,s)$ be the ordinary and stable Moore
coordinates of the [short lift criterion](#h-a29sigma).
Use the [Moore coextension](math/60-products15/)
$\alpha:S^{200}\to P=S^{185}\cup_2e^{186}$ of $\sigma^2$.
The following five ordinary products $x=v\alpha$ through 15
have extensions through 18.

| Bottom symbol of $v$ | Initial symbol of $x$ |
|---|---|
| $U(185,12)[2]$ | $X_{13}[38]$ |
| $U(185,12)[4]$ | $X_{13}[20]$ |
| $U(185,12)[8]$ | $X_{13}[4]$ |
| $U(185,13)[1]$ | $X_{14}[115]$ |
| $U(185,13)[2]$ | $X_{14}[124]$ |

If the initial layer of $v$ is $a$, take $c=a-1$.
Write $b$ for the bottom restriction of $v$, with the extension
specified below. There is a single stable Moore-target class $m$
on the Moore source through 15, after the degree shift by four,
with these properties on adjoining layers down to $c-1$.

* It agrees with $Bv$ through 13.
* It restricts on the bottom to $Bb$ through 15.
* Its product with $\alpha$ agrees with $Bx$ through 15.

Here $B$ is the [Moore comparison](math/74-theory/b14.md).
The three requirements matter because changing the extension on
a single cell can change a higher product.

<a id="h-a29cone-the-ordinary-lifts"></a>

### The ordinary lifts

Take the given bottom unit with zero top coordinate. The
[signed calculation](math/75-h/a29cone.hpp) gives no reachable ordinary
scalar outputs in degree 184 through 17 and no reachable outputs
in degree 185 through 15. These tests concern the scalar on the
bottom and the $Sq^1$ from bottom to top. Thus $v$ exists through
15 with $b$ extending through 17. The top obstruction at 16
has zero bit 1 by a direct or empty interval. The initial
product on $\alpha$ is the $Sq^{16}$ column on the bottom
by the [cone calculation](math/74-global/products.md). This gives
the table.

Take the connecting class of $v$ on layers 16 through 18.
Through 17 its bottom is zero, so on this restriction it comes
from the top pinch, with input in degree 185. Composing with
$\alpha$ on the pinch gives $\sigma^2$. To check the obstruction
on the whole interval, represent the top input through 17.
This input extends through 18. Indeed the obstruction to extending
it maps to zero on the Moore source, where the connecting class
already exists. The top pinch induces an injection on the single
obstruction layer because it is injective on mod-two cohomology.
The remaining difference on the Moore source is supported at 18,
so precomposition with $\alpha$ kills it.

The first $\sigma$ product of the extended input starts at 17
in degree 192. The next primary $\sigma$ column from $U(192,17)$
to $U(199,18)$ is identically zero. Thus the whole connecting
class composes to zero through 18. By naturality this proves
the claimed extension of $x$.

<a id="h-a29cone-matching-both-cells"></a>

### Matching both cells

Apply the [relative cone argument](math/74-global/cone.md) with
$l=15$, $D=S^{185}$, $A=S^{200}$ and $f=\alpha$.
The same exact triangle has
$C\simeq S^{185}\cup_{\sigma^2} e^{200}$. The map from $C$
to $A$ is the top pinch. The map to $D$ has degree two on the
bottom and is zero on mod-two cohomology. These are exactly
the properties used in the argument. In the
[image groups](math/66-hidden19/#retaining-three-layers) use
$$
 v\in Q(c;a,14;15;P),\qquad b\in Q(c;a,15;16;D),\qquad
 x\in Q(c;a,16;17;A).
$$
The chosen representatives already match through 15.

Use the null given by $v$ through 15. On the bottom of $C$ the
relative obstruction at 16 is the obstruction to extending the
Moore null of $2b$, hence precisely the top obstruction of $v$
computed above. It lies in $U(185,16)\langle 2,4,8,16\rangle$.
Allow an arbitrary $X_{16}$ on the top. There is no primary
operation between the two cells of $C$ since the attaching map
is the composite of two cohomologically zero maps. The
[primary comparison](math/75-h/a29cone.py) is zero on both of the indicated
spaces. Thus this representative of the obstruction maps to
zero on the second page.

The relative cone argument shifts all cutoffs down by one under
$B$. It now gives $m$ through 15 agreeing with $Bv$ through 13,
with the prescribed bottom through 14 and product through 15.
Use $b$ through 17 to specify $Bb$ also at 15. Any change needed
at this last layer lifts to the Moore source, and has zero
product with $\alpha$ on that layer. This gives all three
agreements simultaneously.

<a id="h-a29cone-replay"></a>

### Replay

    python3 -B math/75-h/a29cone.py

The ordinary check uses stems 182 through 205, layers 11 through
22 and widths 18, 17, 15, 13, 11 with the refinements of the
[ordinary product calculation](math/74-global/product.py).
It also checks the right $\eta$ input $Y_{12}[2]$ for $X_{14}[68]$.

[Back to the proof index](#proof-index)

---

<a id="h-a29x14"></a>

## The three remaining directions at 14

Use the [criterion for subtracting short lifts](#h-a29sigma-a-criterion-for-subtracting-short-lifts)
and its notation. The symbols lifting from 14 through 18 lie in
$\langle 67,56,68,8,32\rangle$ by the
[second and third tests at 14](math/55-joint21/#classes-for-the-normalization)
at 16 and 17, which pair with $69$ and $70$.
The five independent masks $8,32,68,115,124$ span this same space,
since $115=67+56+8$ and $124=68+56$ in binary coordinates.
The [two products with $\sigma^2$](#h-a29sigma) handle $8,32$.
Here we construct short lifts of the other three symbols through 18.

* On $115,124$ the Moore images through 15 have representatives
  starting at 15 with symbol in $\langle 2\rangle$. This has zero
  pinch.
* On $68$ the Moore image through 15 has a representative with
  symbols in $\langle 8\rangle$ at 14 and $\langle 2,17\rangle$
  at 15.

The latter representative is the adjusted right $\eta$ product
described below. In particular, after subtracting these five
ordinary lifts, the remainder starts at 15 with a lift through 18.
The criterion applies to the remainder.

<a id="h-a29x14-the-moore-inputs"></a>

### The Moore inputs

Use the [cone comparison](#h-a29cone) for the two inputs $v$ on
$M^{186}=S^{185}\cup_2 e^{186}$ with bottom $b$ starting at
$U(185,13)[1]$ or $U(185,13)[2]$. Their products by the Moore
lift $\alpha$ of $\sigma^2$ give the stated ordinary symbols
$115,124$. Write $m$ for the resulting stable Moore-target map
on the same source through 15. On the interval starting at 11
it agrees with $Bv$ through 13 and restricts on the bottom to
$Bb$ through 15. Its product by $\alpha$ agrees absolutely
through 15 with the Moore image of the corresponding ordinary
short lift.

We claim that $m$ has a representative starting at 13 whose
bottom starts at 14 in
$$
                       M(181,14)\langle 1,2,16\rangle.
$$
Use the [mixed fibre calculation](#h-mixed_scalar) for $B$, with
$M(n,s)$ in degree $n+3$ and layer $s+3$. First, the mixed second
column on the Moore source is zero, including the $Sq^1$ term
from the bottom to the top. Indeed there are no incidences
from $U(185,13)$ into $M(181,12)$ or $M(182,12)$, nor from
$U(186,13)$ into $M(182,12)$. The first columns are diagonal,
so a first correction does not change this mixed second class.
This computes the primary image on the Moore source by the same
three-layer fibre argument as for a sphere. Thus $Bv$ through
12 is zero after adjoining 11. Lift $m$ off those layers,
retaining its representative through 15.

<a id="h-a29x14-two-more-bottom-layers"></a>

### Two more bottom layers

For the bottom use $b$ through 17, with initial symbol $u$.
In the mixed tower start with $(u,0)$ at 13. There is a lift
through 15 by the preceding vanishing. For $j=13,14$ take the
following projections on the stable side of layer $j+3$.
$$
\begin{array}{c|c}
 j&\text{cells tested in } M(181,j)\\ \hline
 13&\text{all}\\
 14&4,8
\end{array}
$$
The [signed test](math/75-h/a29x14.hpp) finds no incidences to the listed
cells from any of
$$
 U(185,r),\quad 13\le r<j+3,
 \qquad M(182,r-3),\quad 14\le r<j+3.
$$
These include every possible sphere-source correction on both
blocks. The first projection therefore makes $Bb$ zero through
13 on adjoining 11, by the mixed third obstruction.

For clarity, continue the null through this extra layer.
The ordinary lift through 17 together with the null through 13
gives a mixed representative through 16, still starting at
$(u,0)$ since the null did not use stable layer 10. The obstruction
at 17 on the stable summand measures precisely the next value
of $Bb$ in $M(181,14)$. This follows by taking the fibre on the
interval through 17 and using the chosen ordinary extension.
The second projection makes both tested bits zero. Equivalently,
one can compute the fourth obstruction in the mixed tower.
After passing to page two, changing a partial lift adds an
incoming symbol from layers 14 through 16 of that tower.
The displayed test includes all its inputs, so these changes
have zero projection as well. This justifies using the signed
test even when the prescribed ordinary lift is transported
across a page-two comparison.

These conclusions hold for the actual bottom of the chosen
$m$. At 13 the possible difference is incoming from 11 or 12,
and at 14 from 11 through 13. The stable inputs in the same
test kill all these ambiguities on the indicated projections.
The first scalar differential is zero. This proves the claim.

<a id="h-a29x14-taking-the-product"></a>

### Taking the product

On $M(181,14)$ the $h_0$ columns are $0,0,16,0,0$. Thus the
bottom, taken from 14 through 15, extends over the Moore source
on this interval. Indeed its double is zero through 15 by the
one-step product with 2. Subtract this extension from $m$.
By the cofiber sequence the difference factors through the top
pinch, with input starting at $M(182,13)$ and lifted through 15.
Its $\alpha$ product is a $\sigma^2$ product. The first $\sigma$
columns are $16,0,0,0$ and all the next columns out of $M(189,14)$
vanish. So this term vanishes through 15.

For the extension starting at 14 only the primary $Sq^{16}$
column on the bottom matters. Its columns are $2,0,6,18,0$,
hence its value is in $\langle 2\rangle$ by the claim. All these
products retain the input through 14 with a lift through 15,
as in the [two-layer argument](math/prime2-dec20/sigma17.md#retaining-two-layers-of-an-obstruction).
Since $D_{15}[2]$ is a bottom inclusion, this proves the first
assertion.

<a id="h-a29x14-the-eta-input"></a>

### The eta input

Use the ordinary [signed test](math/75-h/a29cone.hpp) on $y=Y_{12}[2]$.
The scalar columns through 16 vanish. At 17 only
$U(198,17)[4]$ can occur, and the primary right $\eta$ column
on that unit vanishes. The $Sq^2$ entries of $y$ through 14
give zero at 13 and mask $68$ at 14. These are direct or empty
intervals, so use the upward closure lift with zero corrections
and the cone of $\eta$. Thus $ey$ starts with $X_{14}[68]$ and
extends through 18 by the vanishing product on its obstruction
at 17. Indeed precompose the connecting representative on
$[17,18]$ by $\eta$. It is zero at 17 and its symbol at 18 is
the primary product on the obstruction, with only a first
boundary as ambiguity. Thus the extension retains the product
through 16, including the chosen symbol at 14.

In [positive-gap notation](math/66-hidden19/#retaining-three-layers)
take $y$ in $Q(11;12,15;16)$ and $By$ in $Q(10;11,14;15)$.
The product $ey$ is retained in $Q(12;13,16;17)$, so
$B(ey)=e(By)$ in $Q(11;12,15;16)$ by naturality. Also the
extension of $ey$ gives a representative in $Q(12;13,17;18)$.
Applying $B$ to it provides a lift through 17 of the same
class through 15 on adjoining 11. The primary comparison
puts $By$ at 11 in $M(195,11)\langle4\rangle$. The
[eta calculation](math/74-theory/b14.md#removing-the-first-two-grades)
therefore applies directly. Subtract the bottom unit at 11 with
zero product through 15. On the resulting input the only possible
terms at $D_{14}$ are $8,16,64$. Bit 64 is excluded by the
test at $M(195,17)[2]$, since $B(ey)$ lifts through 17 and
the changes through 15 are connecting changes. The joint
adjustment in the [right product calculation](math/74-theory/b14.md#the-right-product)
removes 16 and leaves the stated possibilities at 15.
Here the short lift itself is the product, so there is no
additional correction at 15.

<a id="h-a29x14-replay"></a>

### Replay

    python3 -B math/75-h/a29cone.py
    python3 -B math/75-h/a29x14.py

The second check uses the same signed fibre window as the
[two $\sigma^2$ products](#h-a29sigma-replay).

[Back to the proof index](#proof-index)

---

<a id="h-eta68"></a>

## The eta source on 68 does not supply the last pinch bit

Write $Y_s=U(199,s)$ and $D_s=M(196,s)$. Suppose $y$ on $Y_{12}[2]$
lifts through 16. Use the coherent lift $B$ of $F=\sigma H_2$ and
the right product $e$ with $\eta$. In the
[image groups](math/66-hidden19/#retaining-three-layers), use $y$ in
$Q(11;12,15;16)$ and $m=By$ in $Q(10;11,14;15)$.
Then in $em=B(ey)$ through grade 15 the joint Moore symbols at
14 and 15 can be taken as
$$
          (D_{14}[8t+64r],\ D_{15}[2v+8r]), \qquad t,r,v\in\mathbb F_2,
$$
after adjoining 11. In particular if $r=0$ this source contributes
no top label at 15. As in [the eta restriction](math/74-theory/b14.md),
these are symbols of the specified component, prior to any separate
correction of the ordinary source.

<a id="h-eta68-a-mixed-test-in-degree-199"></a>

### A mixed test in degree 199

The primary comparison of $Y_{12}[2]$ lies on $M(195,11)[4]$.
This is a bottom inclusion. Subtract the bottom of a lift of
$S(195,11)[4]$ through 15 as in
[the first two grades](math/74-theory/b14.md#removing-the-first-two-grades).
Its product vanishes through 15 and its pinch vanishes identically.
The changed $m$ starts at 12.

The [mixed scalar test](#h-mixed_scalar) on $Y_{12}[2]$ shows that
$Fy$ has no bit 2 at $S(194,12)$. In detail the primary sphere
comparison of this input is zero. The third scalar at bit 2 is
zero on a direct or empty interval. Every primary comparison of
$Y_{13}$ is zero and the three second columns from $S(195,10)$
each have zero at the tested bit. Both ambiguities therefore vanish
at this bit. This applies on adjoining layer 10, the same lower
cutoff as for $m$. A representative beginning at 12 has this bit
unchanged by any connecting change from 10 or 11, since only that
second image and a first boundary can enter.

The retained top labels at $M(195,12)$ are $1,2,4$ in the sphere
on units $8,16,32$ respectively. The pinch of $m$ is $Fy$, so
**unit 16 of $M(195,12)$ is zero**.

<a id="h-eta68-using-the-product"></a>

### Using the product

Apply the [joint product rows](math/74-theory/b14.md#the-right-product)
with the same lift through 15. The earlier scalar tests exclude
$M(195,12)[1,8]$ and $M(195,13)[64]$. Remove the coefficient on
$M(195,13)[4]$ by the indicated bottom lift. This gives a change
from $M(197,12)[1]$ and at most bit 2 at 15. Unit 16 of
$M(195,12)$ was the only possible remaining input to units 1 and
16 of $D_{15}$. Unit 4 there is zero and unit 8 reads the same
$r$ as unit 64 at 14. Here $r$ and $t$ are respectively the
coefficients of units 8 and 16 of $M(195,13)$.
This proves the formula. When this is the only contribution at
14 apart from units 8 and 16, the test at $M(195,17)[2]$ on a
lift through 17 forces $r=0$, including all corrections at 15 and 16.

Run the [checker](math/75-h/eta68.py) with the sphere window and conventions
of [the mixed comparison](#h-mixed_low).

    python3 -B math/75-h/eta68.py

[Back to the proof index](#proof-index)

---

<a id="h-betay"></a>

## Removing the filtration-14 symbol of the eta source on 68

Use $Y_s=U(199,s)$, $T_s=U(198,s)$, $D_s=M(196,s)$ and
$N_s=M(195,s)$. Let $y$ be the [lift of $Y_{12}[2]$](#h-a29x14)
through 16 with obstruction supported on $T_{17}[4]$.
Then **the class $B(ey)$ through 15 is represented absolutely
by a class from $D_{15}[2]$ or by zero**. In particular its
filtration-14 symbol can be removed.

The point is that $m=By$ can be taken through **16**. Indeed use
$Q(11;12,15;16)$ for $y$, so that $m$ is in $Q(10;11,14;15)$.
The obstruction of the chosen lift at 17, read using its connecting
representative in $Q(16;17,17;18)$, maps to zero since
$B(T_{17}[4])=0$ by the [primary check](math/75-h/betay.py).
By naturality, as in [the finite comparison](math/74-theory/b14.md#the-finite-comparison),
one can choose the last layer of the lift of $m$ so that it
extends through 16. This preserves $em=B(ey)$ through 15.

Subtract the bottom inclusion of the lift of $S(195,11)[4]$
if the initial symbol of $m$ is nonzero. Here the [signed
columns](math/75-h/betay.hpp) give zero scalar obstructions through 16
and zero $Sq^2$ columns through 15, all direct or empty.
Thus the subtraction preserves the longer lift and does not
change the product through 15. For the adjusted $m$ starting
at 12, the [mixed pinch test](#h-eta68-a-mixed-test-in-degree-199)
excludes $N_{12}[16]$. Indeed the primary double columns on
$S(194,12)$ are $0,0,0,16,32$, so the retained top labels
$1,2,4$ give the literal pinch of $N_{12}[8,16,32]$.
Incoming columns from $S(195,10)$ are $8,16,0$ and do not
change bit 2. The [earlier scalar tests](math/74-theory/b14.md#removing-the-first-two-grades)
also exclude $N_{12}[1,8]$ and $N_{13}[64]$.

Before changing anything at 13 let $r,t$ be the bits of
$N_{13}[8,16]$ respectively. On these remaining inputs, including
all corrections at 14 and 15, the simultaneous scalar tests in
$M(194,16)$ at units 2 and 1024 are
$$
                         r,\qquad t+p r
$$
for some $p$. Every measured interval is direct or empty,
and the contributing inputs are pairwise incomparable. Thus
the two tests on the lift through 16 force $r=t=0$.
Applying [the joint product calculation](#h-eta68-using-the-product)
now gives the claim. The subsequent bottom subtraction at 13
requires only a lift through 15 and is made after using these tests.

The [checker](math/75-h/betay.py) uses the sphere window of
[the original eta calculation](math/74-theory/b14.md#replay)
and the Moore window of [the parity test](math/74-global/parity.py)
through span five. It checks all the earlier signed rows again in
these windows, so the grade-13 coordinates refer to the same choices
in the obstruction and product calculations.

    python3 -B math/75-h/eta68.py
    python3 -B math/75-h/betay.py

[Back to the proof index](#proof-index)

---

<a id="h-alpha15"></a>

## A second Moore extension excludes both pinch bits of the alpha input

Use the [simultaneous comparison](#h-a29cone) for one of the three
inputs in $U(185,12)$, with ordinary bottom $b$ through 17.
Write $m$ for the **bottom restriction** of its Moore-target class
on the Moore source. Suppose that class has been lifted off 11
through 15 and that the initial symbol of $m$ at 12 lies in
$M(181,12)\langle1,4\rangle$. These are the two initial conditions
used here. Write $c=pm$ for the sphere pinch and put
$$
 C_j=S(180,j),\qquad D_j=S(181,j),\qquad E_j=S(182,j).
$$

Then the initial symbol of $m$ has zero bit 4. Moreover if $c$
is represented from 14 after adjoining 11, then the initial symbol
there has zero **bits 1 and 2**. These are the retained labels for
the two contributions from $M(181,14)[4,8]$ to the pinch at 15
after applying $\alpha$.

<a id="h-alpha15-the-two-doubles"></a>

### The two doubles

Use $m$ in $Q(11;12,14;15)$ with the
[positive-gap convention](math/66-hidden19/#retaining-three-layers).
On $[12,15]$ in the minimal Moore tower its double vanishes
because it is the bottom restriction of a Moore-source map.
In particular $2m=0$ in $Q(12;13,15;16)$ by the
[one-step shift](#h-v-stable-image-and-the-relative-comparison).

Transfer this equality to the sphere tower smashed with the
Moore spectrum. The [Moore identity](math/prime2-dec20/identities/structure.md)
$2_M=i\eta p$ gives $i\eta c=0$ on $[12,15]$ itself, since the
shifted group is an image in that interval. By exactness for
the smashed Moore sequence there is a sphere class $s$ in
degree 181 on $[12,15]$ with
$$
                       \eta c=2s.
$$
Take $s$ in $Q(11;12,14;15)$ and transfer this equality back to
the minimal sphere model in $Q(12;13,15;16)$. Thus it holds on
$[12,15]$ there, with $s$ lifting through 15. The lower endpoint
matters in this step.

Next choose a longer lift of $m$ itself. Take $b$ in
$Q(11;12,16;17)$, so $Bb$ is in $Q(10;11,15;16)$.
By the matching of the bottom, its representative through 16
agrees with $m$ through 14 on adjoining 10. The difference
through 14 on the interval beginning at 11 is therefore
connecting from 10. Correct this by a connecting lift over the
whole tail. Now lift off 11, choosing the agreement with $m$
through 14. The last choice can be adjusted by a connecting
class from 11, again lifting over the whole tail. This gives
$m$ in $Q(11;12,15;16)$ without changing its image in
$Q(11;12,14;15)$. In particular the preceding equality
$\eta c=2s$ is preserved on $[12,15]$.

Pinching this longer lift gives $2c=0$ on $[12,16]$ by $2p=0$
on the smashed tower and the one-step comparison from
$Q(11;12,15;16)$ to $Q(12;13,16;17)$. The connecting map at 17
to $Q(16;17,17;18)$ reads the primary comparison of the
obstruction of $b$ at 18 by naturality. All changes above are
connecting lifts and preserve this obstruction.
The [primary columns](math/75-h/alpha15.py) of $B$ on $U(184,18)$ are
$96,0,0,0,0,0$. The first pinch is 38 by the retained top labels
$1,2,4,8$ on units $16,32,64,128$ and the $h_0$ columns
$0,0,16,24,8,16$. In particular the obstruction is zero at
$S(179,17)[1]$.

<a id="h-alpha15-joint-tests-in-the-sphere"></a>

### Joint tests in the sphere

The $h_0$ columns at $C_{12}$ are $0,2,0$, with retained top
labels $1,4$ on $M(181,12)[4,8]$. Thus $c$ starts at $C_{12}$
with at most bit 1. Denote its signed coordinates by $c_{j,k}$
on the unit $k$ at $C_j$, and similarly use $s_{j,k}$ for $s$.
The scalar tests at $S(179,16)[2]$ and $S(179,17)[1]$ give
$$
                   c_{13,1}=c_{14,2}=0.
$$

Use a null of the double of $c$, with auxiliary $D$ coordinates
$d_{j,k}$ starting at 12. At
$C_{16}[8,16]$ the tests, after the preceding vanishings, give
$d_{12,1}+d_{13,1}=d_{13,1}=0$. The test at $C_{16}[32]$
therefore gives $c_{12,1}=c_{14,1}$.

Finally use a null of $\eta c-2s$ on $[12,15]$, with auxiliary
$E$ inputs starting at 12. Its tests at $D_{15}[8,32]$ read
$$
                s_{12,1}+e_{13,1}=c_{14,1}+e_{13,1}=0 .
$$
The lift of $s$ through 15 gives $s_{12,1}=0$ at $C_{15}[2]$.
This proves $c_{14,1}=c_{12,1}=0$.

The [signed checks](math/75-h/alpha15.hpp) include all corrections on these
tests. The contributing inputs are incomparable and so are the
reached outputs, with direct or empty intervals across. Hence
the [joint projection](math/42-two-obstructions/#why-the-tests-apply-to-a-lift)
applies to the scalar and cone tests with the same $c$ coordinates.
For the last cone, use the attaching map to the wedge of the two
input spheres with components $\eta$ and $-2$. Its entries on the
top are the $Sq^2$ and $Sq^1$ entries respectively. In particular
the auxiliary $D$ coordinates for the first cone and the $D$
coordinates of $s$ are independent.

The argument applies again to a representative from 14 whenever
one is available in $Q(11;12,14;15)$. All equations remain valid
because the shifted products agree on $[12,15]$ and the longer
lift can again be matched as above. In addition no cell in
$D_{10},\ldots,D_{13}$ precedes either $C_{14}[1]$ or $C_{14}[2]$.
Thus these two tests are insensitive to any incoming changes
from those layers. The $h_0$ columns from $C_{14}$ are
$0,0,2,0,4$ with retained labels $1,2,8$ on
$M(181,14)[4,8,16]$. The second columns of $D_{13}$ are $5,0,4$.

<a id="h-alpha15-replay"></a>

### Replay

    python3 -B math/75-h/alpha15.py

The sphere window uses stems 169 through 198 and grades 7 through
20, with widths $16,15,13,11,9$. The signed computation uses
no chart constraints.

[Back to the proof index](#proof-index)

---

<a id="h-a29ordinary"></a>

## The ordinary sources at 13

Use the [short lift criterion](#h-a29sigma-a-criterion-for-subtracting-short-lifts)
with $B$ the stable Moore comparison and $p$ the stable pinch.
Put $D_j=M(196,j)$ and $T_j=S(195,j)$. We prove that the
three [short lifts](#h-a29cone) with initial symbols
$$
                        X_{13}[38,20,4]
$$
each have a Moore image through 15 represented by a class starting
at 15 whose symbol has zero pinch. Here the three masks denote
separate inputs.

Consequently we can clear all initial symbols at 13. Indeed the
[symbols lifting through 27](math/74-outgoing/finite20.md#length-and-the-low-symbols) form
the kernel of bit 8. First subtract the
[actual involution](math/prime2-dec20/no16.md#a-first-restriction)
with symbol 1, preserving the given obstruction at 29. In the
remaining space a basis is $32,38,20,4$. On 32 use the particular
[lift through 20](math/74-global/lift.md) whose Moore image
[starts at 16](math/74-global/rank-one.md#proof). These four
short lifts suffice on restricting the ordinary class through 18.
After their subtraction the difference starts at 14 with a lift
through 18. The removed terms contribute zero in the quotient
of the short lift criterion.

<a id="h-a29ordinary-the-first-two-stable-layers"></a>

### The first two stable layers

For any of the three products, use the simultaneous comparison of
[the cone](#h-a29cone) with $a=12$. Write $b$ for the ordinary
bottom in stem 185, extending through 17. Write $m$ for the stable
Moore-target map on the two-cell source, through 15. Its bottom
$w$ is in stem 181. Its product with $\alpha$ agrees with the
Moore image of the chosen ordinary lift through 15, after adjoining
layers down to 10.

One may take $m$ to start at 12. On the initial two-cell input
at ordinary 12 the top is zero, and both the scalar and $Sq^1$
parts of the [primary comparison](math/75-h/a29ordinary.py) vanish on
the bottom units $2,4,8$. This computes the Moore-source value
through 11 modulo first boundaries. Since $m$ agrees with that
comparison through 13 on adjoining 10, its value through 11
vanishes there. Lift it off those layers. Any discrepancy on
adjoining them again is a connecting class extending over the
tail.

The initial symbol of $w$ lies in $M(181,12)\langle1,4\rangle$.
Indeed the [mixed third test](math/75-h/a29ordinary.hpp) for the
[Moore fibre](#h-a29sigma-producing-the-two-inputs) has zero
projection to bits 2 and 8 on each input. The primary comparison
from $U(185,13)$ is zero. There is no earlier stable second
change since $M(182,10)=0$, and the sphere-source first
differential is zero. This also explains why a choice of earlier
null does not change the stated bound.

<a id="h-a29ordinary-the-right-eta-test"></a>

### The right eta test

We first remove bit 1 of $w$ at 12. Take $b$ in the upward
closure used in the [cone calculation](#h-a29cone). For each
of the three initial units the [same check](math/75-h/a29cone.hpp)
finds no successors in $U(186,13)$, $U(186,14)$ or the factor
$U(186,15)[8]$. On the cone of $\eta$ the lift on the bottom
therefore extends with zero auxiliary inputs through 14.
The obstruction on the top at 15 has bit 8 zero, since
the tested factor is still outside that closure. Thus $b\eta$
is represented from $U(186,15)$ with bit 8 zero.
Use $b$ through 17 with $Q(11;12,16;17)$, so its product is
retained through 17 with a lift through 18. On lifting off
the zero layers through 14 we may therefore use the mixed
third test on this representative from 15.
The primary comparison on the indicated subspace of $U(186,15)$
is zero. At $M(182,15)[1]$ both the
[mixed third columns](math/75-h/a29ordinary.hpp) on that subspace and
the primary columns on $U(186,16)$ vanish.

On the other hand the [Moore test](math/75-h/a29ordinary_q.hpp) reads
the first bit of $w$ at 12 on this same factor of $w\eta$.
Indeed the $Sq^2$ entry from unit 1 is one, the entry from
unit 4 is zero and every correction at 13 or 14 gives zero.
There are no predecessors from $M(183,10)$ through $M(183,13)$
to this factor. Thus the test survives all changes of null.
One can project onto its downward closure in the cone of
$\eta$. There is no possible intervening input on the auxiliary
cell leading to the tested factor, and the contributing interval
is direct.

For the comparison take $b$ in $Q(11;12,15;16)$ in the
[image notation](math/66-hidden19/#retaining-three-layers).
Right multiplication by $\eta$ and applying $B$ commute into
$Q(11;12,15;16)$ in the stable tower. The bottom $w$ agrees with
$Bb$ through 14 on adjoining 10, with a lift through 15, so its
product computes the same test. The two evaluations force bit 1
to vanish.

<a id="h-a29ordinary-the-other-bottom-bit"></a>

### The other bottom bit

The remaining unit 4 at $M(181,12)$ pinches to $S(180,12)[1]$.
The retained top labels are $1,4$ and the primary double on
$S(180,12)$ has columns $0,2,0$. Apply the
[simultaneous sphere tests](#h-alpha15) to $w$ and $c=pw$.
Here $w$ extends on the Moore source through 15 starting at 12.
The bottom $Bb$ has a lift through 16 and its next obstruction
is the comparison of the ordinary obstruction at 18.
This follows by applying $B$ to the connecting lift as in
[the finite comparison](math/74-theory/b14.md#the-finite-comparison).
The equality with $w$ through 15 on adjoining 10 permits the
same extension and obstruction on the relative representative.
Indeed the difference is a connecting class from layers 10 and
11, which lifts over the tail. Thus all hypotheses of the
sphere tests hold. They give
$$
              c_{12}[1]=0,\qquad c_{14}[1]=c_{14}[2]=0.
$$
The latter two equations hold on moving the bottom to 14.
In particular $w$ is zero on layer 12.

<a id="h-a29ordinary-the-top-at-12-and-the-bottom-at-13"></a>

### The top at 12 and the bottom at 13

For the two-cell source through 15 use the
[stable Moore obstruction tests](math/75-h/a29ordinary_q.hpp).
On the bottom, bit 1 at $M(180,15)$ reads bit 1 of $M(181,13)$.
On the top, bit 4 at $M(181,15)$ reads bit 4 of $M(181,13)$,
and bit 32 reads bit 2 of $M(182,12)$ once the bottom at 12
has vanished. These tests include all corrections at 13 and 14.
Each is direct with just the indicated nonzero predecessor.
Therefore the top at 12 lies in $M(182,12)\langle1,4\rangle$
and the bottom at 13 lies in $M(181,13)\langle2\rangle$.

The top on 12 extends separately through 15. Its second
columns are zero and its third columns lie in the line on 24
in $M(181,15)$, the second column of $M(182,13)[1]$.
The direct entries for this adjustment are included in the
same test. On composing the top pinch with $\alpha$ we get
a $\sigma^2$ product. Its first $\sigma$ column on units
1 and 4 at 12 is zero, and the primary $\sigma$ on all of
$M(189,14)$ is zero. Hence the product vanishes through 15.
Subtract the pinched lift. The resulting $m'$ starts at 13
with bottom still equal to $w$ on adjoining 12. This operation
uses no earlier bottom correction. In particular the bottom
symbol at 13 is unchanged since first boundaries on the sphere
source vanish.

The primary $Sq^{16}$ columns from $M(181,13)$ are $8,0,68$.
Only the bottom matters for this one-step product, since
$\alpha$ pinches to $\sigma^2$. Thus $m'\alpha$ can be taken
from 15.

<a id="h-a29ordinary-pinching-the-product"></a>

### Pinching the product

Retain $m'$ in $Q(12;13,14;15)$ on the Moore source. Its pinch
into the sphere target has bottom zero at 13 since
$M(181,13)[2]$ is a bottom inclusion. The bottom therefore
starts at 14, with bits 1 and 2 zero by the sphere tests above.
To see independence after changing lower representatives,
the [same signed check](math/75-h/alpha15.hpp) finds no predecessor of
either of these two factors from $S(181,10)$ through $S(181,13)$.

In the resulting map on the two-cell source, the top at 13
belongs to $S(181,13)$. Its second columns at $S(180,15)$
are $5,0,4$, and $h_0$ from $S(180,14)$ has columns
$0,0,2,0,4$. Bit 1 of the top must therefore vanish. Clear bit 4 on the top
by the connecting class from the bottom of the suspended source
at $S(181,12)[2]$. Its primary double is 4. This change preserves
the class in $Q(12;13,14;15)$, and the two tested coordinates
of the new bottom at 14 are still zero.

The remaining top unit 2 at 13 extends through 15 since its
second column is zero. After subtraction of this top pinch
the map starts at 14. The pinched part contributes zero on
$\alpha$, since the first $\sigma$ column on $S(181,13)[2]$
is zero. On the remainder only the primary $Sq^{16}$ column
on the bottom at 14 matters. Its columns are $4,128,0,0,0$,
and both relevant coordinates vanish.

This computes $p(m'\alpha)$ in $Q(13;14,15;16)$, hence it
is zero on adjoining 13. The product $m'\alpha$ already has
a representative from 15. The pinch of its symbol must lie
in the incoming space from 13 and 14 as well as in the kernel
of $h_0$. Their [intersection is zero](#h-a29source-applying-the-condition-at-15).
This proves the claimed property at the required cutoffs.

<a id="h-a29ordinary-replay"></a>

### Replay

    python3 -B math/75-h/a29cone.py
    python3 -B math/75-h/alpha15.py
    python3 -B math/75-h/a29ordinary.py

The mixed window is the [ordinary and Moore fibre](#h-a29sigma-replay)
on stems 174 through 193 and layers 9 through 20.
The stable Moore tests use stems 164 through 190 and layers
8 through 20 with widths $16,15,13,11,9$. The $Sq^1$
comparison is computed with the primary solver and output
ordering of the [simultaneous lift](math/74-global/lift.py).

[Back to the proof index](#proof-index)

---

<a id="h-a29"></a>

## No extra rank at 29

Under the [standing hypotheses](math/74-global/) on the towers,
signed diagrams and comparisons, the incoming image in $Y_{29}$
is exactly $\langle8\rangle$. Equivalently,
$$
                    \boxed{A_{29}=0.}
$$
It follows that $a+b\ge26$. This removes exactly
$(22,3),(23,2),(24,1),(25,0)$ from the 40-pair projection.

<a id="h-a29-reduction-to-a-short-calculation"></a>

### Reduction to a short calculation

Write $X_s=U(200,s)$ and $Y_s=U(199,s)$ in the ordinary tower,
$B$ for the comparison to the stable Moore target and $p$ for
its pinch. The [two cycle tests](math/52-middle/#passing-to-the-grade-model)
put every incoming symbol at 29 in $\langle4,8\rangle$. The
containment uses just the tests on 1 and 2 and the lift of 4
through those tests, independently of the rank at 32.
The [second column](math/60-targets15/#reading-the-signed-rows)
on $X_{27}[16]$ gives 8. If the image were larger, we could
therefore choose a degree-200 class $x$ through 28 with
connecting symbol exactly $Y_{29}[4]$.

The [early counts](math/74-outgoing/#counting-the-dimensions)
and [test at 12](math/57-moore/first.md#counting-the-loss) allow
$x$ to start at 13 on subtracting an actual involution.
Also subtract the [actual involution at 13](math/prime2-dec20/no16.md#a-first-restriction)
to clear bit 1. These subtractions preserve the connecting symbol.

Now restrict $x$ through **18**. Consider $Bx$ through **15**
modulo absolute agreement with classes supported at 15 whose
initial symbol is killed by $p$. This condition is additive by
the [short lift criterion](#h-a29sigma-a-criterion-for-subtracting-short-lifts).
That criterion and [the obstruction at 29](#h-a29source)
say the image of $x$ in this quotient must be nonzero.
Only the original normalized $x$ has to be defined through 28.
All the following subtractions are made on the restriction.

<a id="h-a29-exhaustion-of-the-symbols"></a>

### Exhaustion of the symbols

1. At 13, the [symbols lifting through 27](math/74-outgoing/finite20.md#length-and-the-low-symbols)
   are the kernel of bit 8. With bit 1 cleared, a basis is
   $32,38,20,4$. On 32 choose the [specific lift through 20](math/74-global/lift.md)
   whose [Moore image starts at 16](math/74-global/rank-one.md#proof).
   The [three coextensions](#h-a29ordinary) give the other
   three short lifts with zero image in the quotient. Subtract
   a sum of these four lifts. Exactness now gives a representative
   from 14 through 18.
2. At 14, the second and third tests at 16 and 17 require
   $[69]=[70]=0$. The [basis](#h-a29x14) is $8,32,115,124,68$.
   For $8,32$ use the [two square products](#h-a29sigma).
   For $115,124$ use the [Moore coextensions](#h-a29x14-taking-the-product).
   For $68$ use the product of $Y_{12}[2]$ with $\eta$.
   The [mixed pinch test](#h-eta68) and the [two tests on
   the same Moore lift](#h-betay) leave at most the bottom
   unit $M(196,15)[2]$. All five images vanish in the quotient.
   Subtracting the lifts leaves a representative from 15 through 18.
3. The [third kernel and pinch intersection](#h-a29source-applying-the-condition-at-15)
   give zero image for this remainder as well.

Thus $Bx$ has zero image in the quotient, a contradiction.
In this last inference one lifts the original $Bx$ off 14
and changes its symbol at 15 by a connecting class on the full
tail. This preserves the longer lift needed for the stable test.
No conclusion about survival of the short lifts is used.

<a id="h-a29-integer-projection"></a>

### Integer projection

Use $U$ for the total extra loss in the
[rank-one count](math/74-global/count40.md#necessary-bounds),
and $S$ for the number of unused positions at $18,21,30,32,34$.
By $r=1$ and the result above,
$$
   U=A_{28}+A_{30}+A_{32}\le2+i_{34}\le3,
   \qquad a+b=29+S-U\ge26+S.
$$
In the grade ledger $\sum_{s=13}^{35}z_s=17+U$.
Thus the new certificate row is
$\sum_{s=13}^{35}z_s-i_{34}\le19$.
It replaces the need to use the capacity at 32 when certifying
the lower bound on $a+b$.

Every old pair of sum 25 required all four extra ranks.
For sufficiency in the integer projection, the
[signature check](math/74-global/inverse.py) retains exactly 837
of the 981 rows, checks each full witness against the strengthened
grade ledger, and gives 621 distinct pair and state choices.
The [independent enumeration](math/75-h/a29.py) constructs the signatures
directly with $A_{29}=0$ and checks both the source bases and
the pair list. There are **36** pairs satisfying
$$
 0\le b\le5,\qquad
 \max(26-b,22)\le a\le\min(33-b,34-2b,38-3b).
$$
These are witnesses to the necessary integer constraints only.

| $b$ | Inclusive values of $a$ | Count |
|---:|---:|---:|
| 0 | 26–33 | 8 |
| 1 | 25–32 | 8 |
| 2 | 24–30 | 7 |
| 3 | 23–28 | 6 |
| 4 | 22–26 | 5 |
| 5 | 22–23 | 2 |

<a id="h-a29-replay"></a>

### Replay

Run the signed checks successively to limit memory use.
The [source checker](math/75-h/a29source.hpp) includes the earlier
stable tests at 16 through 19.

    for name in mixed_low a29boundary a29source eta20 a29sigma a29cone a29x14 eta68 betay alpha15 a29ordinary
    do
        python3 -B "math/75-h/$name.py" || exit 1
    done
    python3 -B data/bounds_current.py
    python3 -B math/74-global/inverse.py
    python3 -B math/75-h/a29.py
    python3 -B math/75-h/count.py
    python3 -B math/75-h/w.py

[Back to the proof index](#proof-index)

---

<a id="h-a28z15"></a>

## Long lifts in degree 201 and two symbols at 15

Use the ordinary signed tower, Moore and finite image hypotheses of
[the common incoming tests](math/60-grade18/#the-incoming-ranks),
[the test at 21](math/67-chi/) and
[the comparison on images](math/66-hidden19/#retaining-three-layers).
Write $Z_s,X_s,Y_s$ for the layers in degrees 201, 200 and 199.
Cutoffs include the indicated last layer.

The symbols in $Z_{15}$ lifting through 29 are exactly
$\langle2,4,8,16\rangle$. Consequently the space of symbols in
$X_{15}$ lifting through 29 contains
$$
                          \langle40,256\rangle.
$$
The same argument gives lifts through 29 of the full third kernel
at $Z_{16}$, namely
$$
                 2,\qquad 4+\delta\,16,\qquad 8+\epsilon\,16
$$
as a basis, with coefficients specified below. All assertions concern
raw symbols, including any incoming directions.

<a id="h-a28z15-from-15-through-20"></a>

### From 15 through 20

The second column on $Z_{15}[1]$ is 10, with the other columns zero.
The third column on 2 is zero by the
[Moore transfer](math/57-moore/), and on 4, 8 and 16 it is zero by
the [ordinary chart](math/45-no15/ordinary.txt).
Hence all four units lift through 18. Their obstruction at 19 belongs to
$\langle2,4,8\rangle$ by the
[absolute restriction](math/44-doubling/sigma12.md), since this is
an incoming representative of zero. In the
[common projection](math/60-grade18/incoming.hpp) there are no
nonzero columns to bit 8 from these four units or from any
correction in grades 16 through 18. The only possible contributor
from grades 15 onward is the excluded unit 1.
Cancel bits 2 and 4 by the
[third columns](math/31-prime2-degree73/) of $Z_{16}[1,16]$.

At $Z_{16}$ the second columns vanish and there are no second
boundaries at $X_{19}$. In the ordinary chart the third columns
on $1,2,4,8,16$ are
$$
              2,\quad 0,\quad \delta\,4+p_{2419}\,8,\quad
              \epsilon\,4,\quad 4 .
$$
Here $\delta=p_{2418}$ and $\epsilon=p_{854}+p_{857}$.
The [fixed third columns](math/44-doubling/#a-nonzero-first-symbol-at-16)
give 2 and 4 on 1 and 16. The same projection at 19 makes $p_{2419}=0$ on the actual third
column. This gives the asserted basis through 19.

In both cases the only possible obstruction at 20 is a multiple of
8, canceled by the [third column](math/20-prime2-degree177/)
of $Z_{17}[2]$, as in [the two cancellations](math/60-grade18/#choosing-a-null-of-the-double).

<a id="h-a28z15-the-obstruction-at-21"></a>

### The obstruction at 21

More generally, take any degree-201 lift $z$ on $[15,20]$.
Adjoin the preceding layer by zero and pull back by the pinch
$S^{200}\cup_2e^{201}\to S^{201}$. The resulting Moore map has
zero bottom, which extends through 21, and zero bottom and top
symbols at 14. Its top obstruction $q$ at 21 equals the ordinary
obstruction of $z$ there, by naturality of the connecting map.
The [three tests](math/67-chi/) therefore give $[48]q=0$ in
the original basis. In particular the term on $X_{19}[8]$ is zero
because $z$ extends through 20, and the term on $Y_{21}[16]$
is zero because the bottom is zero.

Independently $q$ is the initial symbol of the connecting class
on the full tail, so it lifts through 27. The
[ordinary and Moore tests](math/55-joint21/power.md) give
$q\in\langle18,8\rangle$. The functional $[48]$ reads one on
18 and zero on 8. Thus $q$ is 0 or 8. The
[failure of 8](math/42-two-obstructions/) through 27 gives $q=0$.
This conclusion applies to the literal symbol before dividing
by any earlier images.

<a id="h-a28z15-extending-through-29"></a>

### Extending through 29

Any degree-201 class through 21 can be matched through 18 by a
lift through 29. Indeed every obstruction is in the full incoming
space of its target. At each successive target this space is
already realized by sources starting at 19 or later.

* At 22 the third kernel is $\langle4,8\rangle$ and only 4
  survives the [sixth test](math/44-doubling/through28.md). It is
  a third image from 19. At 23 the full incoming space is the
  [two third images](math/54-grade23/) from 20.
* At 24 and 25 the groups are exhausted by pages five and six.
  At 26 all four directions are incoming, three by page three
  and the fourth from 19 by the
  [seventh differential](math/44-doubling/#identifying-the-page).
* At 27, 28 and 29 the incoming ranks are four, three and two,
  already supplied by second and third images by the
  [calculation at 30](math/70-grade21/#the-same-coefficient-at-the-incoming-test-at-30).

Add each correcting lift on its relative interval before continuing.
This preserves the restriction through 18, also for a representative
on any interval starting at or before 18. Adjoining earlier layers
when checking that an obstruction is incoming does not change its
literal symbol in the next single layer.

<a id="h-a28z15-consequence-for-the-test-at-28"></a>

### Consequence for the test at 28

Apply $R$ on $Q(14;15,28;29)$ to the two lifts with initial
symbols $Z_{15}[2,4]$. The [primary columns](math/44-doubling/#other-primary-images-and-incoming-ranks)
give the initial symbols $X_{15}[40,256]$. No first boundary
changes these symbols in the ordinary minimal tower.
Thus both have lifts even through 29. The [same comparison](math/44-doubling/#a-nonzero-first-symbol-at-16) from
16 gives $X_{16}[2]$ on $4+\delta\,16$, and $X_{16}[4]$ on
$8+\epsilon\,16$.

It follows that, modulo starts at 16 and later, the connecting
test $[6]$ on $Y_{28}$ from the
[seven-dimensional third kernel](math/58-grade15/) is determined
by the five symbols $65,2,4,8,16$. Indeed subtract the chosen
lifts of 40 and 256 on the source through 27. This changes no
obstruction at 28. For the two symbols from 16 the
[third kernel](math/57-moore/survival.md) in $X_{16}$ is
$\langle 2,4,8\rangle$, leaving only 8 to test modulo later starts.
These statements concern the indicated cutoffs only.

[Back to the proof index](#proof-index)

---

<a id="h-a28x16"></a>

## The inputs at 16 and 17

Keep the tower, signed and finite-image hypotheses of
[§60](math/60-targets15/), [§67](math/67-chi/) and
[the earlier projection](math/74-rank/prefix.md#earlier-projection).
Write $T,Y,X,Z$ for the layers in stems 198 through 201. All cutoffs
include their final layer. We work with the two separate tests $[2]$
and $[4]$ on the obstruction in $Y_{28}$. Their sum is the test $[6]$.

<a id="h-a28x16-using-a-shorter-lift"></a>

### Using a shorter lift

For a degree-200 class through 27, its tested obstruction depends only
on its $R$ image through 18, modulo the tested obstructions of classes
starting at 19. Indeed, suppose this image vanishes through 18.
Apply the [one-step endpoint comparison](math/74-theory/power.md#an-incoming-space-in-degree-198)
as in §74. A lift of the image through 27 starts at least at 19.
The two original tests are now $[4]$ and $[8]$ on its obstruction
in $T_{28}$. The raw symbols at $Y_{19}$ through 27 are spanned by
the incoming 8 and the primary image $23+\epsilon 8$ of $X_{19}[16]$.
The latter lifts through 27 by [§57](math/57-moore/survival.md).
After subtracting its image and the incoming representative as needed,
both tests vanish by [the tests from 20](math/60-targets15/#why-grade-18-lifts-one-step-farther).

If $x$ starts at 17 and lifts through 27, it therefore suffices to
match its symbol by a class $x'$ through **22** with $R x'$ zero
absolutely through 18. In fact the restriction of $x$ minus $x'$
through 22 starts at least at 18 and has symbol in the third kernel
there. Its $R$ image through 18 is zero by the
[primary columns](math/60-targets15/upper.py). These comparisons use
one-step images only, with spare layers beyond 18. Similarly a symbol
at 16 matched this way can be removed modulo starts at 17. First
subtract the shorter lift on restriction through 22. Match the
remaining symbol at 17 by a lift through 27, which exists by
[saturation](math/60-targets15/#saturation-through-grade-27) after the
fifth obstruction. Subtract this longer lift on the original class.
The difference from the shorter lift now starts at 18 through 22 as
before. No extension of the chosen shorter lift to 27 is required.

<a id="h-a28x16-two-comparisons-from-degree-201"></a>

### Two comparisons from degree 201

At $X_{16}$ the third kernel is $\langle2,4,8\rangle$. The direction
4 is incoming, from $Z_{14}[16]$. Use the [long lifts](#h-a28z15)
on $Z_{16}[4+\delta 16]$ and $Z_{16}[8+\epsilon 16]$. Their $R$
images lift through 28 with initial symbols 2 and 4 respectively.
For the latter subtract the connecting lift from $Z_{14}[16]$.
In [the two-layer calculation of §44](math/44-doubling/#a-nonzero-first-symbol-at-16),
the resulting $X_{17}$ symbol $v$ satisfies
$$
                [1]v=0,\qquad [10]v=[48]v=1.
$$
These are readings on the two-layer group of the comparison. We use
only a lift through 28 here. The third column on bit 16 forces
$[16]v=0$. Modulo the incoming subspace $\langle10,68\rangle$
this gives 34 or 38. The [lift through 22](math/75-h/at21.hpp) on 98 gives
38 modulo that subspace. The other choice differs by 4, congruent
to 64, which fails through 22 by [§27](math/27-prime2-fifth/).
This accounts for 98 at 17 by a lift with zero obstruction at 28.

<a id="h-a28x16-a-raw-restriction-on-y18"></a>

### A raw restriction on $Y_{18}$

Any lift starting in $Y_{18}$ and extending through 23 has initial
symbol $u$ satisfying
$$
                             [12]u=[56]u=0.
$$
In the [signed check](math/75-h/a28y18.hpp), project to the downward closure
of $T_{21}[2]$ and the three units $T_{21}[4],T_{22}[4],T_{23}[4]$.
The outputs form an antichain, as do the retained inputs of stem 199
from 18 onward. All intervals between the two sets are direct or empty.
The first scalar reads $[12]u$ and the sum of the other three reads
$[56]u$, including every correction. Thus if the bits $1,2,4$ vanish
then $u$ belongs to $\langle48,64\rangle$, which is entirely incoming
by [§60](math/60-targets15/#saturation-through-grade-27).

<a id="h-a28x16-four-incoming-corrections-in-one-diagram"></a>

### Four incoming corrections in one diagram

Use the original [§45](math/45-no15/) primary matrix and ordinary
chart. Specialize the second columns as in
[§69](math/69-incoming/replay.py) and use the same stage equations,
including $p_{1158}=0$ from [§71](math/71-unit2/). Replace the units
$1,16,4$ at $X_{14}$ by $67,56,68$ and unit 1 at $X_{15}$ by 65.
These changes leave every input in the following tables unchanged.
There are no changes on the $Y$ layers.

In this diagram let $a=X_{14}[2]$, $b=X_{14}[64]$, $d=X_{15}[64]$
and $u=X_{12}[2]$. The following are the connecting entries through
18, computed jointly. A list inside angle brackets specifies support.

| Input | $Y_{16}$ | $Y_{17}$ | $Y_{18}$ |
|---|---:|---:|---:|
| $a$ | 0 | 6 | 8 |
| $b$ | 256 | 6 | 8 |
| $d$ | 0 | 8 | 32 |
| $u$ | $256t$ | $v$ | $\langle8,16,32,64\rangle$ |

All earlier rows vanish, $v\in\langle2,4,8\rangle$ and $[6]v=1$.
Indeed $u+t(a+b)$ lifts through 16 and $a+b$ has zero entry
at 17. The fifth test of [§57](math/57-moore/first.md) gives
the displayed value on $v$. This uses the rank test alone, so
the individual entries on $u$ need not be identified.

In particular a calculation of a class through 18 using these same
coordinates can clear $Y_{16}[256]$ and all of
$Y_{17}[2,4,8]$ without introducing a bit $1,2,4$ at $Y_{18}$.
Use $a+b$ at 16 and $a,d,u+t(a+b)$ at 17. The inputs are
incomparable, the reached outputs through 18 form an antichain
and all intervals across are direct or empty by
[the common check](math/75-h/a28x16.hpp). Thus these assertions apply
on the joint projection, also when an individual input fails
an earlier obstruction. Equivalently they give the initial
coordinates of the connecting representatives, with the
specified changes of null. Every such correction vanishes
absolutely and extends over the tail. When the corrected class
extends through 23, the preceding raw restriction removes
the remaining layer at 18 as well.

<a id="h-a28x16-the-two-eta-inputs"></a>

### The two eta inputs

In that diagram use the following antichain of input units in
stem 199, with the two indicated combinations.
$$
 A=Y_{15}[192],\qquad B=Y_{15}[193]+Y_{16}[96].
$$
Both have zero scalar rows on all $T$ outputs through 20.
For each take a lift in the upward closure of the input units
by [the direct projection argument](math/54-grade23/lifts.md#the-three-inputs-through-20).
The reached $T$ cells form an antichain and the intervals are
direct or empty. By the [extension through 24](math/54-grade23/lifts.md#extending-each-input-through-24)
both lifts extend through 24 after changing only layers 18 and later.
Such a change has zero double through 18 and zero eta product through
17, since a single layer is elementary.

The joint readings in the cone of 2 and the cone of $\eta$ are
as follows. The last row is the connecting correction on the
auxiliary cell of the cone of $\eta$.

| Input | Double through 18 | $X_{16}$ | $X_{17}$ |
|---|---|---:|---:|
| $A$ | $Y_{16}[256]$ | 8 | 0 |
| $B$ | $Y_{17}[12]$ | 4 | 42 |
| $Z_{14}[16]$ | | 4 | 102 |

For the double read the $Sq^1$ entries and allow auxiliary
inputs $u,a,b,d$. For the right product read the $Sq^2$
entries and allow $Z_{14}[16]$. In each case the listed input
cells, including the auxiliaries, are incomparable, and all
reached cells in the output stem through the indicated cutoff are
incomparable with direct or empty intervals from these inputs.
Thus we can use the fixed lifts in their upward closures. No
other cell above a chosen input can intervene on the projection.
This also checks agreement of the splittings when two equal
symbols are cancelled, as in [§44](math/44-doubling/#reading-the-two-layers).
For the doubles, the four corrections just proved make both
classes zero absolutely through 18, using the extension of each
double through 23.

Write $e$ for right multiplication by $\eta$. On the one-step
images $Re$ gives the shifted double by
[the finite identity](math/74-rank/joint.md#finite-doubles-through-27).
Hence both products have $R$ zero absolutely through 18. They
lift at least through 22, and $eA$ starts on $X_{16}[8]$.
For $eB$ subtract the indicated connecting lift to start at
$X_{17}[76]$, since $42+102=76$ in binary addition without
carry. Modulo the incoming directions $68,10$, this is 2.

<a id="h-a28x16-result-of-the-reduction"></a>

### Result of the reduction

The symbols $2,4,8$ at 16 have now all been accounted for.
At 17, the symbols $10,68,98,2$ are independent and have
zero bit 1. There is room for exactly one more symbol through
22. Indeed the two independent losses on 16 and 64 reduce the
dimension to at most five, and all ranks through 27
are saturated by [§60](math/60-targets15/#saturation-through-grade-27).
Consequently there is a lift through 27 with initial symbol
$1+64t$ for one bit $t$. Applying the shorter-lift
argument leaves only the test from $X_{17}[1+64t]$ modulo
starts at 18 or later. Its primary $R$ image is $11+8t$ in
$Y_{17}$, congruent to 1 modulo the three incoming directions.
This congruence alone places no restriction on the next symbol.

<a id="h-a28x16-replay"></a>

### Replay

Run `python3 -B math/75-h/a28x16.py` at the repository root.
The [first window](math/75-h/a28x16.hpp) uses grades 9 through 22 and
stems 182 through 212 with widths $22,20,18,16,14,12$.
It checks the two eta inputs, the four corrections including
the bit sum in §57, and [the adjacent nu test](math/75-h/nu_support.hpp)
in the same coordinates. The [second window](math/75-h/a28y18.hpp)
combines the inputs of [§54](math/54-grade23/replay.py) on grades
11 through 24 and stems 183 through 209 with widths
$17,16,14,12,10$. It checks the two raw restrictions at 18.
Only leading symbols are transferred between these windows.

[Back to the proof index](#proof-index)

---

<a id="h-a28nu15"></a>

## The right product giving mask 272 in degree 200

Use the hypotheses on signed ordinary intervals and comparisons of
[§57](math/57-moore/survival.md), [§60](math/60-targets15/) and
[§66](math/66-hidden19/). Write $B,A,T,Y,X$ for stems 196 through 200,
and use inclusive cutoffs. The test
$[6]$ on $Y_{28}$ from $X_{15}[16]$ is accounted for by starts
at 16 and later.

<a id="h-a28nu15-a-partial-preimage"></a>

### A partial preimage

The following direct scalar assertions use separate incomparable input and
output sets. Use the [upward closure construction](math/60-incoming32/)
to prescribe the indicated inputs and zero on all other available inputs.

* Take $A_{14}[3]$ with correction $A_{15}[9+r16]$, where
  $r$ is the direct coefficient from $A_{14}[2]$ to $B_{17}[4]$.
  Before the correction $r16$, every row through 19 except
  $B_{19}[2]$ is $r$ times the matching entry on $A_{15}[16]$.
  Each such entry on 16 is constant. Omit the terminal cell
  $B_{19}[2]$ when applying the upward closure construction.
  Cancel the remaining obstruction with $A_{16}[2]$.
* The three columns of $A_{17}[2],A_{18}[2],A_{18}[4]$ are zero
  through 19 and give respectively $3+q4,2,4$ at 20 for some bit $q$.
* The column on $A_{17}[1]$ is zero through 19. At 20 it has
  symbol $u4$ for a bit $u$. On adding $A_{18}[u4]$ the value
  at 21 is 1, using the common direct projection. The column on
  $A_{17}[64]$ is zero through 20 with value 2 at 21.

Thus some $a$ with symbol 3 lifts through 21. Its right product
$a\nu$ lifts through 22 starting with $X_{15}[272]$ by the primary
columns 16 and 256. The suspension and filtration shift are as for
[right composition by $\eta$](math/66-hidden19/#retaining-three-layers),
now using $Sq^4$ on the cone of $\nu$.

All obstructions at 23 through 27 can be canceled with corrections
starting at 20 or later. Indeed the [saturation count](math/57-moore/survival.md)
gives fourteen ranks from 20 through 24.
The five ranks from 16 through 18 are already accounted for by 22
using the [nonzero fifth differential](math/60-targets15/). They exhaust
the ranks through 22. Hence every arrival at 23 through 27 is already
attained from 20 and later. We can therefore choose $x$ through 27
matching the product through 19.

<a id="h-a28nu15-reading-r-through-18"></a>

### Reading $R$ through 18

Let $b$ represent $Ra$ through 20 on the ordinary interval starting
at 14. Its initial symbol is $B_{14}[1]$ by the primary columns $1,0$.
Naturality on $Q(14;15,18;19)$ identifies $Rx$ with $b\nu$ there,
using $Q(13;14,17;18)$ as input. Thus changes from an $X_{14}$
connecting representative are allowed. Here we compare only the
images through 18. We still take a representative of $Rx$ through 27
for the [test at 28](math/60-targets15/).

In the [common signed calculation](#h-a28x16) the scalar on $U(195,17)[4]$
forces $[4]B_{15}=0$. No other input contributes, and $B_{14}[1]$
has no successor $B_{15}[4]$. To read a symbol of $b\nu$ after
the preceding grades have been removed, use a partial extension of
$b$ to the cone with cells 196 and 200. This makes the next symbol
the obstruction on its top cell, exactly as for the
[Moore null](math/74-rank/relative.md). We may start the top at 12
to allow the incoming corrections. The only allowed top unit at 12
is 2. All later top corrections in stem 200 are included.

On the following tests the contributing inputs are incomparable
and all intervals are direct or empty. From degree 196 use the
coefficient of $Sq^4$ and from degree 200 the scalar. Each vanishes
after the exclusions above. A test at a given grade is applied
after removing everything preceding that grade.
$$
  Y_{15},\qquad Y_{16}\text{ except }256,\qquad
  Y_{17}[1],\qquad Y_{18}[1,2,4]\text{ separately}.
$$
Remove 256 by the second column on $X_{14}$. Remove the three
available units at 17 by the second and third images $8,6$ and
the [fifth column on $X_{12}[2]$](math/57-moore/first.md).
At 18 the [two raw restrictions](#h-a28x16) $[12]=[56]=0$ then leave
$\langle48,64\rangle$. Both are [incoming](math/60-targets15/).
The raw restrictions apply because the representative through 27
has been changed only by connecting classes. Thus its test reduces
to starts at 19 and later in degree 199.

By the comparison at 19 this leaves at most the test from
$X_{19}[16]$. Finally 256 in $X_{15}$ already has a lift through
28 by the long degree-201 lift. Subtracting this lift gives the
assertion for mask 16.

<a id="h-a28nu15-replay"></a>

### Replay

The [initial check](math/75-h/nu_initial.hpp) is run by
`python3 -B math/75-h/nu_initial.py` from the repository root.
It uses the chart and primary data of §45 with the stage equations
of §67, on stems 182 through 206 and layers 10 through 21. It replaces
unit 1 in $U(192,15)$ and $U(193,14)$ by 11 and 3 respectively.
These changes do not affect any input or output used here.
For the comparison on the cone, [the second check](math/75-h/nu_support.hpp)
uses the same signed window as [the calculation at 16](#h-a28x16).
Run it with `python3 -B math/75-h/a28x16.py`. The initial check also
verifies the primary $R$ columns using [§60](math/60-targets15/upper.py).

[Back to the proof index](#proof-index)

---

<a id="h-a28sigma14"></a>

## The five initial symbols at 14

Use the ordinary signed tower and finite-source comparison hypotheses of §§60, 66, 74 and 75. All layer endpoints are inclusive. Write
$$
 B_s=U(185,s),\quad N_s=U(184,s),\quad Q_s=U(192,s),\quad
 A_s=U(191,s),\quad D_s=U(190,s).
$$
The letters $X,Y,T$ denote the layers in stems 200, 199, 198, respectively.
A mask on a source denotes a vector and one on a test denotes a binary dot product.

The [two signed calculations](math/75-h/a28sigma14.hpp) prove that the following symbols have relative representatives in degree 199 through layer 27 for which **both** obstruction tests 4 and 8 at $T_{28}$ vanish.
$$
           Y_{14}[8,16,64],\qquad Y_{15}[2,8],\qquad Y_{16}[140].
$$
In particular if a degree-200 class through 27 starts at 14, its $R$-image through 26 has a lift through 27 whose initial symbol at 14 can be removed without changing those obstruction tests. Indeed the five allowed masks $8,32,68,115,124$ of [the five short lifts](#h-a29x14) have primary $R$-image $80,64,0,80,0$, in that order. To read the obstruction use [the one-step endpoint comparison](math/74-theory/power.md#an-incoming-space-in-degree-198). By [§60](math/60-targets15/#why-grade-18-lifts-one-step-farther), test 6 at $Y_{28}$ pulls back from the sum of tests 4 and 8 on the image obstruction. The assertion here handles the initial grading and leaves the problem of later starts to the other comparisons.

<a id="h-a28sigma14-lifting-the-first-product"></a>

### Lifting the first product

Begin with the five starting vectors $B_{12}[2,4,8]$ and $B_{13}[1,2]$. Also include $B_{14}[25]$. The two successive primary $\sigma$ products are as follows.

| Input | First product | Second product |
|---|---|---|
| $B_{12}[2]$ | $Q_{13}[2]$ | $Y_{14}[8]$ |
| $B_{12}[4]$ | $Q_{13}[4]$ | $Y_{14}[16]$ |
| $B_{12}[8]$ | $Q_{13}[8]$ | $Y_{14}[64]$ |
| $B_{13}[1]$ | $Q_{14}[1]$ | $Y_{15}[10]$ |
| $B_{13}[2]$ | $Q_{14}[2]$ | $Y_{15}[2]$ |
| $B_{14}[25]$ | $Q_{15}[11]$ | $Y_{16}[140]$ |

The first signed calculation takes each of the first five starting vectors separately. On its upward closure project to all scalar outputs in $N$ through 18 except $N_{18}[32]$. The relevant outputs form an antichain and the intervals across are direct or empty, with all tested entries zero. The direct lift argument of [§60](math/60-incoming32/) supplies a lift through 17 with only bit 32 possible at 18. This is corrected by the second column of $B_{16}[1]$.

For the sixth input use the lift of $B_{14}[25]$ through 20 in [§63](math/63-lift185/) and restrict it to 18. In fact the following argument works for any degree-185 lift through 18 starting at 14 or earlier. All changes to the lift occur in layers 16 or later.

The next obstruction in $N_{19}$ is a raw cycle. Its bit 1 is zero by the second test 16 in $U(183,21)$. Remove bit 2 by the second column $B_{17}[4]\mapsto N_{19}[18]$. This change may alter bit 16. Thus one can take a lift $b$ through 18 whose obstruction at 19 lies in the span of 4, 8 and 16.

Take the connecting representative of $b$ on layers 19 through 21. Precompose with $\sigma$. The primary product is zero into $A_{20}$ and the next test $A_{21}[1]$ also vanishes. For the latter check the cone of $\sigma$ using the direct or empty intervals from those three possible inputs at $N_{19}$ and **all** inputs at $N_{20}$. In this projection the entry is the coefficient of $Sq^8$. As in [the cone calculation](#h-a29cone) the product is zero on the last single layer, so the extension into that layer has no effect on the value. Consequently $b\sigma$ extends through 20 with test 1 zero at 21. Use the constant null on the extra cell at 19. Lifting off 19 in another way could only add a second image from $Q_{19}$, contained in the line 6 by [the ordinary chart](math/44-doubling/ordinary28.txt). The remaining ambiguity at 20 is a first boundary, hence zero. The other coordinates of $A_{21}$ can be removed by
$$
               Q_{18}[2]\ \longmapsto\ A_{21}[4],
          \qquad Q_{19}[1]\ \longmapsto\ A_{21}[6].
$$
In the first case the second obstruction is zero. This gives a lift through 21 with the prescribed initial $Q$ symbol.

<a id="h-a28sigma14-obstructions-in-layers-22-through-26"></a>

### Obstructions in layers 22 through 26

The following argument applies to any degree-192 lift through 21 if changes from layer 19 onwards are allowed. A connecting class is available through every finite layer used below.

The third test $D_{25}[1]$ on $A_{22}$ is $(p,1,0,0)$, where $p=p_{373}$. It has no second ambiguity. The third column of $Q_{19}[2]$, also with no second ambiguity, is $1+2p$ at $A_{22}$. These are rows of [the ordinary chart](math/44-doubling/ordinary28.txt). Thus after this correction only bits 4 and 8 remain at $A_{22}$.

Use one joint projection and retain every later input in stem 191 through layer 29. The signed test verifies antichains of contributing inputs and outputs and direct or empty intervals across. Write the possibly relevant input coordinates in this order.
$$
 a=A_{22}[4],\quad b=A_{22}[8],\quad
 i=A_{23}[1],\quad j=A_{23}[2],\quad k=A_{23}[4],\quad
 u=A_{25}[2],\quad v=A_{26}[1],\quad w=A_{27}[1].
$$
Here the letters stand for coefficients. The table is triangular, with terms on previously vanishing coefficients omitted as indicated.

| Output | Row | Other allowed terms |
|---|---|---|
| $D_{26}[1]$ | $i$ | |
| $D_{26}[2]$ | $b+i+j$ | |
| $D_{27}[16]$ | $k$ | |
| $D_{27}[32]$ | $u$ | |
| $D_{28}[4]$ | $pb+(1+p)j$ | $i$ |
| $D_{29}[16]$ | $v$ | $b,j$ |
| $D_{29}[8]$ | $a+v+w$ | $j,k$ |
| $D_{30}[2]$ | $w$ | $b,i,j,k,u$ |

In the fifth row $p$ is a new arbitrary bit. All rows must vanish on a lift through 30. Thus $i=k=u=0$, then $b=j=0$, then $v=w=a=0$. In particular there is no remaining obstruction at 22. Use the table afresh at each later start, with earlier coordinates zero. At 23 only bit 8 is possible, removed by $Q_{21}[2]$. Layer $A_{24}$ is empty. At 25 the allowed bits 1, 4, 8 are removed by the following columns.
$$
 Q_{23}[1]\longmapsto 9,\qquad
 Q_{22}[1]\longmapsto 4,\qquad
 Q_{21}[8]\longmapsto 8 .
$$
The signed test checks vanishing of the earlier obstructions of these columns. At 26 only bit 2 remains.

<a id="h-a28sigma14-taking-the-second-product"></a>

### Taking the second product

Take the resulting $q$ through 25 and its connecting class on layers 26 through 28. Precompose with $\sigma$. The last projection allows $A_{26}[2]$ and every input at $A_{27}$. It has zero $Sq^8$ entries on $T_{27}$ and both $T_{28}[4]$ and $T_{28}[8]$. As at the first product, the resulting relative representative extends through 27 and the two asserted tests vanish at 28. Here a possible second image from $Y_{26}$ is contained in the line 32, so changing the null at 26 cannot affect either test. The first boundary from 27 is zero. All changes to $q$ occur strictly above its initial layer. The initial products are therefore precisely those in the table, and $10+2=8$ in binary coordinates.

<a id="h-a28sigma14-replay"></a>

### Replay

From the repository root run

    python3 -B math/75-h/a28sigma14.py

The script also accepts `--window primary`, `--window early` and `--window late` separately.
The [driver](math/75-h/a28sigma14.py) uses the primary comparison of [§60](math/60-targets15/upper.py). The early calculation uses the [§71](math/71-unit2/) chart on stems 175 through 205 and grades 9 through 21 with widths 19, 18, 16, 14, 12, 10. It incorporates the second parameters 2, 5, 6 of [§69](math/69-incoming/) and the third parameter 1158 of [§71](math/71-unit2/). The late calculation uses the [§70](math/70-grade21/) chart on stems 177 through 207 and grades 20 through 32 with two additional widths 8 and 6. Both calculations use the primary cutoff 21 and the relations of [§67](math/67-chi/).

[Back to the proof index](#proof-index)

---

<a id="h-a28x17"></a>

## Determining the last initial symbol at 17

Use the assumptions and notation of [the preceding reduction](#h-a28x16).
Let $x$ be any degree-200 class initially $X_{17}[1+64t]$ through 27.
Such a lift for one bit $t$ was obtained there. Then
$$
           t=0,\qquad 2x|_{21}=0,\qquad
           ex|_{19}=Z_{19}[6].
$$
In the last equality the right side denotes the image of the terminal
symbol. The same doubling vanishing holds for every lift starting at
grade 18 or later.

<a id="h-a28x17-a-projection-through-21"></a>

### A projection through 21

In the first diagram of [the preceding reduction](#h-a28x16-replay)
retain the inputs $X_{17}[1],X_{17}[64]$. Their scalar rows to
$Y$ through 21 are zero. Take the two lifts through 21 in the
upward closure. Read both doubles through 21 with no auxiliary
input and read the right product by $\eta$ of the first lift through 19.
The [signed check](math/75-h/a28x17.hpp) gives
$$
 \begin{array}{c|cc}
 \text{input}& \text{double}&\text{right product} \\ \hline
 X_{17}[1]&0& Z_{19}[6]\\
 X_{17}[64]&X_{21}[8]&
 \end{array}
$$
by the $Sq^1$ and $Sq^2$ entries respectively. In each calculation
the contributing inputs and reached outputs form separate antichains,
and the intervening intervals are direct or empty.

Subtract the sum of these short lifts with coefficients $1,t$ from
the restriction of $x$ through 21. The difference lifts from 18
through 21, so its symbol at 18 is in the
[third kernel](math/60-targets15/#why-grade-18-lifts-one-step-farther)
$\langle1,8,16\rangle$. No output in stem 200 through 21 or
stem 201 through 19 lies above these three units or any later input
in stem 200. Thus the difference has zero double through 21 and zero
right product through 19. Equivalently take the downward closure of
all outputs in the relevant stem. Any possible input there has
zero coefficient at 18, and one can take the top null
with no auxiliary input.

It follows that $2x$ through 21 is the image of $tX_{21}[8]$.
Since $2x$ extends through 27, the same terminal symbol admits
a raw lift through 27. Indeed its obstruction into the fibre on
grades 22 through 27 agrees by naturality with the obstruction
of its image through 21. The latter obstruction is zero.
[The failure through 27](math/42-two-obstructions/) forces $t=0$.
This also proves the product statement.

<a id="h-a28x17-two-consequences-at-the-high-cutoff"></a>

### Two consequences at the high cutoff

First the tested obstruction of $x$ at $Y_{28}$ can be studied,
modulo the one from $X_{19}[16]$, on a class whose eta product
starts at 22 or later. Subtract the lift on $X_{17}[98]$ through
28 from [the comparison at 16](#h-a28x16-two-comparisons-from-degree-201).
Its absolute right product by $\eta$ through 19 is also $Z_{19}[6]$ by
[the common cone calculation](#h-at21-two-comparisons-on-the-same-partial-class)
after the connecting correction from $W_{16}[2]$. This applies to
the longer lift since a difference through 21 starting at 18 has
zero product through 19. The resulting product lifts through 28
and starts at 20. Its only possible initial symbol is 32, removable
by the product on $X_{19}[16]$ through 27. At grade 21 there are
only connecting symbols to remove. This is
[the reduction from 20](#h-at21-reduction-to-one-moore-product).
All changes to the product by connecting representatives preserve
its absolute class.

Second, if $[6]$ at $Y_{28}$ is nonzero on any source starting at
grade 16 or later, then $t_{27}=0$ in the
[joint notation](math/74-rank/joint.md). Indeed by the reduction
it suffices to consider this $x$ or a lift starting at grade 18
or later. The double vanishes through 21 in either case. It
vanishes through 23 by the [finite exclusions at 22 and 23](math/74-rank/joint.md#finite-doubles-through-27).
Together with the two compulsory crossings from grades 22 and 24
we obtain three independent doubles through 27, all zero through
23. Independence follows from the three bits $[6],[16],[8]$
by the [relative doubling test](math/74-rank/relative.md#reading-the-two-ranks).
The kernel in question has dimension $3-t_{27}$, proving the claim.
In particular, if $t_{27}=1$ then any additional arrival at
$Y_{28}$ must come from grade 15 or earlier.

<a id="h-a28x17-replay"></a>

### Replay

Run `python3 -B math/75-h/a28x17.py` at the repository root.
This uses the identical first signed window and stage equations
as [the previous checker](math/75-h/a28x16.py).

[Back to the proof index](#proof-index)

---

<a id="h-a28mixed14"></a>

## The first hidden coefficient at 14

Let $x$ be an ordinary degree-200 class starting at 13 with initial symbol in $\langle 4,16\rangle$, admitting a lift through 16. Its $R$ image through 14 has a representative starting at 14 with bit 32 zero. This holds on $Q(12;13,14;15)$, so connecting ambiguity from layer 12 is allowed.

For the computation use the marked fibre construction of [§75-h](#h-mixed_scalar), now with the degree-lowering map $R$ in place of the stable comparison. Use the accelerated fibre
$$
 K_j=\operatorname{fib}\left(\Omega^{d+1} U_j\longrightarrow
       \Omega^{d+1} U_{j-2}\xrightarrow R \Omega^d U_{j-2}\right)
$$
with the loop shifts of [§74-theory](math/74-theory/power.md) and degree $n$ read on $\pi_{n-d-1} K_j$. The resulting fibre has two ordinary blocks. A unit $U(n,s)$ of the second block occurs at degree $n$ and layer $s+2$. Its primary matrix is the pure matrix and the off-diagonal second columns are the primary $R$ comparison. Only arrows from the first block to the second are allowed across the blocks.

The second obstruction on either input in the first block is zero in both blocks by §45-no15 and §60-targets15. Read the third obstruction in the second block at layer 16, projected to $Y_{14}[32]$. In the signed calculation the tested cell has **no incidence** from either initial input. It has none from either block of degree 200 at layer 14, or from either block of degree 199 at layer 15. This last check also rules out a carry on the last $Sq^1$. Thus the value is zero including all changes by $R X_{14}$ and $d_2 X_{12}$. The scalar test of [§75-h](#h-mixed_scalar-the-scalar-test) gives the assertion for any sum of the two inputs. Connecting changes from 12 lift over the whole tail.

<a id="h-a28mixed14-replay"></a>

### Replay

    python3 -B math/75-h/a28mixed14.py

This uses §60-targets15 for the comparison on stems through 204, §45-no15 for the two primary blocks and their second columns, and the three known second parameters of §69-incoming. The marked calculation has stems 188 through 204 and grades 11 through 18 with widths 13, 12 and 10.

[Back to the proof index](#proof-index)

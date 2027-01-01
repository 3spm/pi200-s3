# The obstruction in degree 198 only needs the prefix through grade 19

**Result under the repository's hypotheses.** Let $f$ be bit 4 of the obstruction to lifting an ordinary degree-199 class from grade 32 to grade 33. Then
$$
  \boxed{\tau_6=\tau_{24}=\tau_{30}=0,\qquad
         f(F^{20}A_{32}(199))=0.}                                      \tag{1}
$$
The restriction to grade 19 therefore determines $f$. The [previous calculation](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/q31.md) obtained $\tau_{24}=0$ and left $\tau_6$ open. The new ingredient is the extension of $\eta$ applied to a connecting class, with a relative double as the detector.

For the three remaining pairs $(26,2),(27,1),(28,0)$, a necessary five-sphere source must start **in grade 18 or earlier**. The proof below allows a nonzero bit 8 of the obstruction at grade 33. Earlier sources remain possible. The [comparison at 30](../75-h/b30.md) independently excludes $(25,3)$ and $(25,4)$, leaving 20 pairs.

## Setting

Throughout, use the placements, finite-source comparisons, signed computations and standing hypotheses in [the pinned repository](https://github.com/3spm/pi200-s3/tree/b2c61dcc28d97ffba56cc5770a38c1502d3af753). All endpoints are inclusive. Write $B[i,j]$ for the ordinary minimal interval, $A_j(n)$ for the absolute degree-$n$ group through $j$, and $F^i$ for the kernel of restriction through $i-1$. Use $Q,T,Y,X,Z,W$ for the layers of degrees 197 through 202. In $X_{34}[6]$ the integer 6 is a mask, the sum of units 2 and 4. The expression $[4]y$ reads the bit of $y$ on unit 4. The changed unit 4 at $Y_{28}$ in the upper window is the original 6.

Let $u$ denote the image of $X_{34}[6]$ on $B[23,34]$ or on an indicated shorter interval ending at 34. It is **nonzero** on $B[23,34]$ by [the grade-23 test](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/chi_zero.md) and [§65](https://github.com/3spm/pi200-s3/tree/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/65-incoming34). Write $P_n=S^n\cup_2e^{n+1}$ and $p:P_n\to S^{n+1}$ for its pinch. Let $e$ be right composition by $\eta$ and $E$ composition by a compatible extension $\bar\eta:P_{n+1}\to S^n$. The Moore identity $2\,\mathrm{id}_{P_{n+1}}=i\eta p$ gives $2\bar\eta=\eta^2p$. In the two primary columns of $E$ use $Sq^2$ on the bottom and the sum of the degree-three Milnor coefficients on the top, as in [the right Moore calculation](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/j27.md#the-right-moore-extension).

## 1. A relative class whose double detects bit 4

There exists $t\in\pi_{198}B[28,33]$ with symbol $T_{28}[12]$ and the following properties.

* Its double vanishes through 32 and can be represented at 33 by a symbol with bit 4 equal to one.
* The product $et$ extends through 35. Its right product by $\eta$ through 34 is $u$ after inclusion into $B[26,34]$.

Here are the signed projections in **core.hpp**. They use the identical window and basis of [adj201r.py](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/adj201r.py). Each input list and each list of reached outputs is checked as required for the [direct projection rule](https://github.com/3spm/pi200-s3/tree/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/42-two-obstructions). In particular the test uses joint rows, so a coordinate chosen to clear one output is retained in the other outputs.

Prescribe the four inputs $T_{28}[4],T_{28}[8],T_{30}[1],T_{30}[2]$. Their scalar sum vanishes through 32. At 33 only $Q_{33}[2,8,16]$ can remain. A further input on $T_{31}[4]$ hits exactly 8 there and nothing earlier. Adjoin grade 27 with zero input. The joint row
$$
    [4]Q_{32}+[2]Q_{33}=[8]T_{27}+[1]T_{28}
$$
of [the upper product calculation](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/eta27.md#proof-at-the-top) now clears bit 2. This row applies to the obstruction before imposing a lift through 33. The comparisons use the actual layer obstruction, without identifying free parameters between computations.

The residual obstruction is $bQ_{33}[16]$. It is the initial symbol of a connecting class on the tail. Its right product has zero symbol through 34 and bit 8 at $T_{35}$ equal to $b$, allowing all $Q_{34}$ corrections. The only other possible bit is 32, from $Q_{34}[1]$. With this null through 34 the product lifts off those layers and continues over the tail, so [the raw bound at 35](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/eta36.md#two-small-spaces-of-obstructions) forces $b=0$. This constructs $t$.

For the Moore source $P_{198}$ take additional top coordinates $Y_{30}[4],Y_{30}[8]$. All top rows through 32 sum to zero, and the top row $T_{33}[4]$ sums to one. The optional $T_{31}[4]$ misses these rows. By the prescribed-bottom construction the Moore map through 32 supplies the null of $2t$ there. Its terminal top obstruction represents $2t$ at 33, since the bottom is already lifted and a change on the terminal layer doubles to zero.

For the cone of $\eta$ take zero auxiliary inputs. The same bottom gives zero through grade 31 and $Y_{32}[11]$ at 32. Remove masks 1 and 12 there by connecting classes from $X_{29}[2]$ and $X_{30}[8]$. The remaining mask is 6. The product $et$ extends through 34 since $\eta$ kills each single layer. By the [one-step product rule](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/right.md#filtration-shift-and-the-last-obstruction), its obstruction at 35 is supported on $T_{35}[32]$, the only primary right-product output from $Q_{34}$. No $Y$ input from 31 onward precedes that test. Hence $et$ extends through 35.

On $Y_{32}[6]$ the first right column vanishes, and [§52](https://github.com/3spm/pi200-s3/tree/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/52-high) gives the next right product $X_{34}[6]$ modulo $1,12$. These are the internal second images of $Z_{32}[1,16]$. The primary right column from $Y_{33}$ is zero, so the choice of lift there does not change the conclusion. This proves the second property.

## 2. Applying the extension to a connecting class

For any $y\in A_{32}(199)$ let $c$ be the connecting class of $y|_{25}$ on $B[26,35]$. We claim
$$
                      E c = f(y)\,p^*u
             \quad\text{on }B[26,34].                               \tag{2}
$$

First, $2t$ has a lift $d$ through 35. The obstruction of $t$ on $B[34,35]$ doubles to zero, since all $Sq^1$ columns from $Q_{34}$ to $Q_{35}$ vanish. Represent $c-f(y)d$ starting at 33 with bit 4 absent there. This is possible using the null through 32 for $2t$ just constructed and the given lift of $y$ through 32. The chosen terminal representative continues to 35 by exactness for the two cuts.

Subtract the connecting class of $Y_{31}[4]$ with second image 112 if needed to clear bit 64 at 33. This preserves the image on the larger interval. Call the resulting representative $r$. The row at $Q_{35}[8]$ of [q31.hpp](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/q31.hpp) reads the sum of bits 4, 16 and 32 of $r_{33}$, so bits 16 and 32 agree.

The map $Er$ is zero on the first layer. On the next layer its primary entries are as follows. Later changes on the input layer 34 have zero product on that layer.

| Unit at $T_{33}$ | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Bottom at $Y_{34}$ | 0 | 0 | 32 | 0 | 0 | 0 | 64 |
| Top at $X_{34}$ | 1 | 0 | 0 | 0 | 4 | 8 | 0 |

The bottom is zero and the top lies in the span of 1 and 12. The two internal second images from $Z_{32}$ kill this top on adjoining 32, so $Er=0$ on $B[26,34]$.

To compute $Ed$ at the endpoint 34, project the classifying map of the last principal stage onto the delooped factors whose fibres have dimension at least 199 and take its homotopy fibre. Passing to this stage is injective on maps from $P_{199}$, since the omitted fibre is a product of Eilenberg–Mac Lane spaces in dimensions at most 198. In the projected stage $t$ lifts through 34, and $d$ there is twice that lift. Both assertions follow from vanishing of the relevant fibre groups in degrees 197 and 198. By the Moore identity its $E$ product is the pinch of the second right product. The first right product of a chosen lift of $t$ and the projection of the extended $et$ can differ at 34 only by a last-layer element, killed by the next right product. Injectivity now gives $Ed=p^*u$ in the original interval, proving (2).

## 3. A relative doubling test

Suppose $x\in\pi_{200}B[26,34]$ and the image of $2x$ on $B[23,34]$ is $\lambda u$. Then $\lambda=0$.

Use the removals in [the proof at grade 34](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/q31.md#passing-grade-34-by-excluding-the-temporary-half). At 26 remove units 1, 4 and 8 by third images from 23, and unit 2 by the connecting class from $Z_{19}[2]$ through 25. For this last change the double still vanishes after inclusion into $B[23,34]$. Indeed its source doubles to zero absolutely through 22 by [the calculation at 19](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/sat.md#restricting-farther-to-grade-19), so its double has zero connecting image at that cut. Other changes start at 23 or later.

At 27 remove $1,4,40,32$. The tests on $Y_{29}[8],Y_{30}[16],Y_{31}[32,64]$ clear what remains and bit 4 at 28. At 28 remove $3,2,10$. At 29 the tests on $Y_{31}[8],Y_{32}[1]$ exclude bits 1 and 2, and the incoming masks 8 and 16 can be removed. A remaining $X_{29}[4]$ gives the [temporary double](https://github.com/3spm/pi200-s3/tree/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/52-middle) with test $[5]=1$ at grade 32 after adjoining 28. By [the exclusion from 20](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/from20.md) that test cannot vanish upon adjoining 23. But $\lambda u$ vanishes through 32.

The remaining class starts at 30. The [relative exponent calculation](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/h30xi.md#a-relative-group-of-exponent-two) kills its double upon adjoining 27. Although its statement assumes an extra layer, [the actual rows](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/h30xi.hpp) use only $Y_{32}[4],Y_{33}[8],Y_{34}[32],Y_{34}[4]$ and the Moore top through 34. Thus the argument applies at this endpoint. Since $u\ne0$ on $B[23,34]$, the claim follows.

## 4. The low null and $\tau_6$

Take a lift $y$ on $B[21,32]$ of mask 6 at $Y_{21}$. Such a lift exists by [the joint calculation](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/q31.md#the-joint-computation-in-degree-199). The [prescribed null of $ey$](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/74-theory/r21.md#the-early-columns-and-the-right-product) through 25 after adjoining 20 has auxiliary coordinate at grade 20 in the span of 7, 8 and 16 on $Z_{20}$. With this null write $Ey=p^*z$ through 25, where $z$ has degree 201.

Then $z$ is zero absolutely through 22. In fact, first use the zero-auxiliary null on $B[21,22]$. On the five $Y_{21}$ units the primary bottom and top columns of $E$ are respectively $(0,0,0,0,0)$ and $(8,0,0,0,16)$. For mask 6 this null extends over the entire Moore source, giving zero on the top. After adjoining 20 the chosen null through 25 differs from this one through 22 by a class $v$ of degree 201 with the stated auxiliary coordinate at 20. Changing the bottom null changes the top by $2v$ because of the Moore attaching map.

For clarity, the [doubling table through 22](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/sat.md#quotienting-by-all-doubles-at-the-low-cutoff) gives masks $2v_{20,16}$ at 21 and $24(v_{20,1}+v_{20,4})$ at 22. The latter is zero. A contribution at 21 can be cleared by $W_{17}[1]$ at the cost of a multiple of 10 at 22, removable by $W_{20}[1]$. Thus $2v$ vanishes absolutely through 22, as required.

Apply the connecting map across the cut at 25 to $Ey=p^*z$. By (2) and exactness of the Moore cofiber sequence there exists $x\in\pi_{200}B[26,34]$ satisfying
$$
                        2x=\partial z-f(y)u.                       \tag{3}
$$
On adjoining 23 through 25 the first term is the connecting image of $z|_{22}$, hence zero. Section 3 forces $f(y)=0$.

The [previous calculation](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/q31.md) gives $\tau_{24}=0$, hence also $\tau_{30}=0$ by addition. For the general assertion in (1), the [two incoming directions at 20](https://github.com/3spm/pi200-s3/tree/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/60-targets15) exhaust every possible leading symbol of a lift through 22 there. At 21, the [scalar tests](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/74-theory/r21.md) put the initial symbol in $\langle 6,24,20\rangle$. The mask 20 is incoming from $X_{18}[2]$. Finally $f$ is independent of everything after grade 21 by [the prefix argument](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/t33.md). This proves (1).

## 5. The exact rank can be tested through 19

Let $V,V_\infty$ be the grade-21 spaces of [the two ranks](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/t33.md) and $V_{19},V_{\infty,19}$ their respective restrictions through 19. Use $e_{22}$ for the right product through 22. On either space both $f$ and $e_{22}$ descend to the new prefix. For $e_{22}$ use the same removal at 20 and the null through 25 from grade 21 above, which holds on any lift through 31 from 21. In particular
$$
 \ker(f|_{V_{19}})=V_{\infty,19},\qquad
 A_{32}=\operatorname{rank}(f|_{V_{19}}),\qquad
 \epsilon=\operatorname{rank}(f|_{V_{19}\cap\ker e_{22}}).
$$
Indeed the restriction maps are surjective onto the indicated images and their kernels have zero value under both tests. This also gives $\dim V_{19}/V_{\infty,19}=A_{32}$.

## 6. The surviving ordinary direction at 19

Suppose a lift $y$ through 32 starts at $Y_{19}[23]$ or $Y_{19}[31]$. Let $a$ be a lift of $X_{19}[16]$ through 29. We obtain
$$
                  \boxed{f(y)=\xi(a).}                            \tag{4}
$$
Here $\xi$ is [the second test on a lift through 29](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/xi.md). It is independent of choices on this symbol. No lift of $a$ through grade 30 is assumed.

First remove the incoming $Y_{19}[8]$ if present. By [the relative Moore calculation](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/xi27.md#the-extra-equation) one can choose $a$ on $B[19,29]$ killed by two there. Take $Ra$ on the image $Q(18;19,27;28)$ of [§66](https://github.com/3spm/pi200-s3/tree/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/66-hidden19). It has a representative $b$ starting at 19 through 28, with initial symbol 23 by [the primary comparison](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/jx19.md). On $B[18,27]$ the relative identity gives $eb=2a=0$. Subtract $b$ from $y$ through 27. Remove the resulting degree-199 symbol at 20 by a connecting change, applied to $y$ itself. Such changes exist by [the two incoming directions](https://github.com/3spm/pi200-s3/tree/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/60-targets15) and do not affect its absolute class. Now $y-b$ starts at 21 through 27. The first seven scalar tests in [r21.md](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/74-theory/r21.md) suffice for the displayed null through 25 there, before the later restriction on $d$. It follows that $ey=0$ through 25 after adjoining grade 18.

Write $Ey=p^*z$ using this null. The signed test in **top19.hpp** shows $z|_{22}=(ea)|_{22}$ absolutely. Here are details to specify both the test and its independence from the choice of null.

Use the cone of $\bar\eta$ with its first two cells carrying the prescribed map and null of $ey$. Adjoin a sphere carrying $a$ with component $-\eta$ in the final attaching map. The top obstruction is $z-ea$, up to orientation. The coefficients out of the cells in dimensions 199, 201 and 200 are the sum of the two degree-three Milnor coefficients, $Sq^1$ and $Sq^2$, respectively. Auxiliary inputs in degree 202 use scalars. Change $Z_{22}[2]$ to the old mask 10, so new bit 8 reads the sum of old bits 2 and 8. Write $r$ for the degree-201 cells of the prescribed null. The simultaneous direct tests are
$$
\begin{array}{c|l}
 X_{23}[2]\text{ on the bottom}&
       k r_{18,1}+y_{21,1}+r_{20,1}+r_{20,4}\\
 Z_{22}[8]\text{ on the top}&
       k r_{18,1}+y_{21,1}+r_{20,1}+r_{20,4}+a_{20,2}.
\end{array}
$$
The common coefficient $k$ need not be known. The first row vanishes by the chosen null, and the sum of the scalar tests at $Y_{23}[1],Y_{24}[4],Y_{25}[8]$ gives $a_{20,2}=0$. All permitted $r$ inputs from grade 18 are included. Thus the second row vanishes too.

The only earlier top row through 20 is $Z_{20}[32]$, reading $y_{19,1}+a_{19,16}=0$. At 21 only unit 2 can occur. If necessary add $2v$ by including another sphere in the last attaching map, for $v$ starting at $Z_{20}[16]$ and lifting through 22. This clears that bit and leaves the absolute class unchanged by [the doubling table](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/sat.md#quotienting-by-all-doubles-at-the-low-cutoff). There is no path from the added inputs to the tested bit at 22. At 22 unit 1 is unreached, and units 2, 4 and 16 in the new coordinates are incoming from $W_{20}[1],W_{19}[2],W_{19}[16]$. This proves the equality of prefixes.

Apply (3) again. In $B[23,34]$, $\partial z$ is the connecting image of $(ea)|_{22}$, hence is the image of $e\partial a$ using the extension of $a$ through 29. The [identity for arbitrary first test](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/xi.md#the-two-tests) makes this $\xi(a)u$. Section 3 therefore forces (4). The raw bound at 19 is $\langle 8,23\rangle$ and 8 is incoming. In particular if $\xi(a)=0$ the rank tests of Section 5 descend one more grade to 18.

## 7. The marked five-sphere source

Let $C$ denote the accelerated five-sphere tower, $\phi$ its fibre boundary to the three-sphere tower, and $\sigma$ stabilization. Use $S(n,s)$ for a stable layer in Lin coordinates. Suppose $c$ in degree 201 on $C$ through 29 has obstruction $k$ at 30 satisfying
$$
                 \phi k=0,\qquad [8]\sigma k=1
$$
on page two. Then $y=\phi c$ admits an ordinary representative through 32 after late corrections, and
$$
                             f(y)=1.                               \tag{5}
$$
In particular $c$ cannot start at grade 19 or later. A start at 18 requires the symbol $Y_{19}[23]$ modulo 8 and $\xi(X_{19}[16])=1$.

### The two connecting maps

By [the connecting symbol rule](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/v23.md#the-connecting-symbol), the fibre boundary of the connecting class of $c$ on $[30,31]$ vanishes. It is zero on the initial layer, then $\phi k$ modulo first boundaries, which can be removed from 30. Commuting the two connecting maps continues $y$ through 31. It lifts off the initial layer of $c$ by the layerwise vanishing of the boundary. At the ordinary endpoint take the image through 30 from 31, using the positive-gap comparisons when retaining the lower endpoint.

As in [the removals at 32](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/q31.md#the-joint-computation-in-degree-199), any remaining obstruction at $T_{32}$ is a raw cycle. Bit 2 is excluded by $Q_{34}[16]$ and bit 16 by the right-product test on $Y_{34}[16]$. The masks 5, 4 and 8 from $Y_{29}[1],Y_{30}[4],Y_{30}[8]$ remove the remaining units. Thus we obtain an ordinary $y'$ through 32 preserving $y$ through 28.

Choose an ordinary stable lift $b$ through 29 of the stabilization of $c$ through 28. By the [one-step obstruction rule](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/w.md#applying-the-operation-to-an-obstruction), its obstruction at 30 in $S(195,30)$ has bit 8 equal to one. Its connecting class on $[30,33]$, included into $[29,33]$, has nonzero double. Indeed a null would give a Moore extension, while the [two top tests](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/pdouble.md#reading-the-double) at $S(195,33)[2,4]$ are $v,v+1$ for arbitrary auxiliary corrections from 29 on. It follows that the double of $b|_{28}$ cannot extend through 33. By [the finite power identity](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/74-theory/power.md#a-double-suspension-on-the-fibre),
$$
                      2b|_{28}=\pm(\sigma U y')|_{28},
            \qquad U=H_1\widetilde\eta .
$$
Here $U$ preserves the cutoff and acts by the identity on layers.

### Stabilizing the terminal obstruction

The comparison gives the following **allowed supports**. For example a mask 20 in this row allows any combination of the two units 4 and 16.

| Unit of $T_{33}$ | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Support in $S(195,33)$ | 8 | 0 | 20 | 0 | 16 | 16 | 0 |

Moreover the stable second columns of $S(196,31)[1]$ and $S(196,31)[2]$ are 8 and 16 at $S(195,33)$. Apply $\sigma U$ on the image through 31 from 32 and choose a stable lift through 32. Its next obstruction is the primary image of $\partial_{33}y'$ by the one-step rule. The minimal sphere model has zero first boundaries. If $f(y')=0$, the table therefore places this obstruction in $\langle8,16\rangle$. Subtract the two corresponding second-image sources on $[31,32]$. The result extends through 33 while preserving the prefix through 30, contradicting the nonextension of $2b|_{28}$. This proves (5). **No assumption on ordinary bit 8 at grade 33 is needed.**

One can also work with any $y'$ agreeing through 21 and lifting through 32. The difference through 31 can then be moved to grade 28 by [prefix saturation](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/74-rank/prefix.md#vanishing). Its $\sigma U$ image through 28 is supported on $S(196,28)[8]$, a second image from $S(197,26)[2]$, so the same proof applies.

If $c$ starts at 19 or later, $y'$ starts at 20 or later, contradicting (1). If $c$ starts at 18, its boundary starts at 19 and (4) applies after removing the incoming unit 8. Thus the latter case requires $\xi(X_{19}[16])=1$. In particular it requires both stable coefficients $B=d=1$ of [the Moore equation](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/mo31.md). Both coefficients remain open.

## 8. What this does to the pair count

In [the current 105 integer witnesses](../75-h/w.py), let $s=S_{30}$ and $\epsilon=A_{32}-w$. The [double criterion](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/t33.md) with $s=0,\epsilon=1$ forces $X_{31}[5]$ to be a double through 31. Its [finite Hopf image](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/74-outgoing/finite-hopf.md) then vanishes through 30 by the sign identity. The symbol lifts one step by minimality, so the [terminal exactness argument](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/v.md#stable-image-and-the-relative-comparison) gives a five-sphere source through 29 with this Hopf obstruction. Algebraic EHP gives $\phi H=0$, and the comparison gives $[8]\sigma H X_{31}[5]=1$. Thus Section 7 applies.

Each witness of a pair with $a+b=28$ has $s=0,\epsilon=1$. Excluding all such earlier five-sphere sources would remove the nine witnesses requiring a source. Exactly three pairs would disappear, $(26,2),(27,1),(28,0)$. This would leave 96 witnesses over 17 pairs. The count in **check.py** treats this stronger condition as hypothetical.

## Reproduction

Run **check.py** from the current checkout with Python assertions enabled. It verifies the new ordinary primary columns, runs the signed projections on a compact saved table and checks the exact integer projections. Run **regenerate.py** to recompute the ordinary diagram, the stable comparison and the stable signed tests directly from the checkout. Run **top19.py** for Section 6. Each script can be invoked by absolute path. The signed solver and compiler prerequisites are those of the repository.

The programs check finite tables and enumeration. The topological comparisons, connecting arguments and interpretation of the signed diagrams use the hypotheses and proofs cited above.

From the repository root, run the following commands with assertions enabled.

    python3 -B math/78-degree198/check.py
    python3 -B math/78-degree198/regenerate.py
    python3 -B math/78-degree198/top19.py

The first command uses a compressed table of reduced coefficients. The second command can be run one part at a time by appending `ordinary`, `comparison` or `stable`. It runs the native solver on the original input for each part. The third checks the separate low comparison.

See also [two forced fifth differentials](step6.md) in ordinary degrees 178 and 179, checked with `python3 -B math/78-degree198/step6.py`, and [the earlier research packets](../../output/research/78/).

# A stable obstruction that exists without a five-sphere hypothesis

Use the hypotheses of [the ordinary test at 19](z19lift.md),
[the marked comparison](fz21.md), [the partial product](nuend.md)
and [the stable ninth test](v.md). Write $L$ for the stable
tower, $R,D,T,U$ for the stable layers in stems $193,192,195,196$
respectively. Use $Z,X$ for the ordinary layers in degrees 201
and 200, and $F=\sigma H$.

Let $q$ be the normalized lift on $R_{19}[1]$ through 28 in
[the upper product calculation](nuend.md#normalization-on-the-bottom).
Define $a=(q\nu)|_{25}$. Then **$a$ extends through 33**.
Its obstruction at 34, allowing all changes after 25, is exactly
$$
             \boxed{\varepsilon T_{34}[3],\qquad
                           \varepsilon=G+p\lambda.}             \tag{1}
$$
Here $G,p,\lambda$ are from that single calculation. In particular,
if $\varepsilon=1$ then the chosen product prefix itself forces
a stable source of the terminal class. No five-sphere source
or ordinary nonzero incoming test is assumed.

Let $\delta$ be the ninth bit from $U_{25}[2]$. For the two
ordinary tests of [the lift theorem](z19lift.md), there are bits
$x_i$ given by the stable restrictions below such that
$$
               \boxed{\theta_i=\varepsilon+x_i\delta,
                               \qquad i=8,16.}                  \tag{2}
$$
In particular if $\delta=0$ then $\theta_8=\theta_{16}$.
In that case $\varepsilon=1$ forces $S_{32}=0$ and the
[pinch relation at 20](v20.md), whereas $\varepsilon=0$ forces
any additional incoming direction at $X_{32}$ to start at 18 or
earlier. The last assertion concerns incoming classes only.

## The obstruction homomorphism

For a stable stem-196 class through 25 let $d$ denote the
connecting class on $L[26,34]$. The terminal symbol $t=T_{34}[3]$
has order two there by [page-nine survival](v.md).
For any lift $z$ through 31 from $Z_{19}[i]$, put $b=(Fz)|_{25}$,
adjoining all earlier layers. We claim
$$
                         d(b)=\theta_i t.                       \tag{3}
$$
Naturality is exactly the [connecting calculation from 20](from20.md#the-stable-obstruction-of-a-connecting-class).
In fact the lower endpoint of $z$ does not enter that step. Use
its absolute prefix through 26 and connect to $[27,35]$. The
result has a lift starting at 32, extending over the tail. When
$\theta_i=1$ the subtraction of $2a_4+v$ in that proof gives
the result. When $\theta_i=0$ omit the subtraction. The same
second and third images at 32, the removals at 33 and 34 and
the terminal calculation at 35 give zero. A change by $u$ has
zero $F$ image on the required interval in either case.

## Removing the difference through 25

Take either unit. By [the joint comparison through 23](fz21.md)
the difference $Fz-q\nu$ vanishes through 23 after adjoining 17.
One may take it through 29 on that interval. Indeed the
accelerated $F$ on the given lift through 31 has stable endpoint
30 and the positive-gap comparison retains 29. A change from
the lower endpoint extends as a connecting change over the tail,
as in the last step of that comparison. The normalized choice of
$q$ is allowed since the comparison tests its leading symbol
and admits the later corrections. Lift the difference off 23,
retaining the extension through 29 by exactness.

Choose one such representative on $L[24,29]$. Let $x_i$ be
its bit 2 at $U_{25}$ in the diagram of [the two eta tests](eta25.md).
This coordinate may be used even before removing the second
images at 24, by the lack of paths in
[the removal argument](eta25.md#removing-the-two-layers).
Subtract $x_i$ times a lift of $U_{25}[2]$ through 33. The
remaining bit is zero and the class still lifts through 29.
That same removal argument shows that its restriction through 25
extends through 34 after adjoining 21. The subtracted class
has connecting image $\delta t$. Thus (3) gives
$$
                 d(a)=(\theta_i+x_i\delta)t .
$$
No identification of the individual auxiliary coordinates of
the two comparisons is needed.

This gives a terminal representative of $d(a)$ and therefore
a lift of $a$ through 33 by exactness, also on its original
lower interval since the obstruction group only starts at 26.
Naturality gives $d(a)=(\partial q)\nu$ after adjoining 26, by
first connecting $q$ to $[29,34]$. Both hypotheses for the
[intrinsic top calculation](nuend.md#the-top-of-the-cone)
are now proved. It gives (1), hence (2) since $t\ne0$.

## A further test on every lift

For any extension $s$ of $a$ through 33 the
[common doubling test](c20double.md) now gives
$$
              2s|_{31}=0,\qquad [5](2s)_{32}=\varepsilon
$$
on adjoining down to 16. Indeed the low product through 22 has
the required restriction by [the lower comparison](hnu21.md#the-low-product).
When $\varepsilon=1$ this double is nonzero even after adjoining
all earlier layers. Conversely, if a lift has zero double through
32 after adjoining all earlier layers, then $\varepsilon=0$.

This deduction uses the replays in the linked results. It does
not assert that any of $\delta,\varepsilon,\theta_8,\theta_{16}$
is nonzero.

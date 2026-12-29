# The hidden stable Hopf image in degree 180

Use the lift $\theta$ of $U(180,28)[2]$ through 32 from
[the finite sphere calculation](right_eta.md). Let
$\chi=\sigma H$ and let $\alpha$ be the coefficient in
[its stable comparison](right_eta.md#the-stable-comparison),
so that on the stable interval $[26,34]$
$$
                 \chi(\theta\bar\kappa)=z+\alpha S(195,34)[1].
$$
Use [the two product formulas](gk.md), with the same staircase
labels, and take any lift $\xi$ of $7777$ through 28. For every
such $\theta$ the [$\nu$ product vanishes](right_eta.md#a-lift-with-zero-nu-product), and
we have on $[25,30]$
$$
          \boxed{\chi\theta=\kappa\xi+\alpha S(175,30)[1].}
$$
In particular the restriction through 29 is the class of $10366$,
and is nonzero even after [adjoining grades down to 20](garrival.md). It can also
be written as $\eta y$, for any lift $y$ of $9688$ through 31.
The formula computes only the indicated relative image.

## Recovering grade 29

From $\theta\in Q(27;28,31;32)$ the comparison gives
$\chi\theta\in Q(26;27,30;31)$, using
[the image convention](../66-hidden19/#retaining-three-layers).
Its initial symbol is zero by the [primary pinch check](gtheta.py).
Take a representative on $[28,31]$. As in
[the computation of $\eta y$](gk.md), remove the grade-28 symbols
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
$\nu$ test as in [the two product formulas](gk.md) excludes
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
[the stable test](period.md#identifying-the-third-scalar).
Thus the coefficient on $10368$ is zero.

## Recovering grade 30

The result so far is $\chi\theta=b\kappa\xi+cS(175,30)[1]$
on $[25,30]$, since there is only one unit at 30. Apply the
same shifted product once more to this expression. Its value
on $[26,34]$ is $bz+cS(195,34)[1]$. Indeed the first term uses
[the hidden product](gk.md), and on a terminal input the product
is the primary column, equal to 1 in the Lin basis. These two
directions are independent there. The unit 1 has nonzero second
differential and $z$ has zero second differential but is
[nonzero on that interval](v.md). Comparison gives $b=1$ and
$c=\alpha$, as claimed.

Run **python3 -B math/75-h/gtheta.py** in addition to the checks
in the linked notes.

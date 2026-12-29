# The stabilized Hopf obstruction in stem 194

Use the assumptions and conventions of [the relative obstruction at 29](adjhopf.md#the-relative-obstruction-at-29).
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

## The relative statement

First take $\sigma H_2 y$ in $Q(27;28,34;35)$ by retaining the
input through 35 with a lift through 36. Its primary symbol in
$B_{28}$ is zero by the [primary check](b30ob.py), so we can
represent it from 29. At $B_{29}$ the second columns $4,32,0$
leave only unit 4. Remove it by the second image of $T_{27}[4]$.
At $B_{30}$ use the [normalization in degree 194](moore.md#normalizing-the-obstruction-in-degree-194)
to obtain $a\cdot1+b\cdot68$. The second images come from 28 and
the third image from 27. Each change therefore preserves the
class on $[27,34]$.

By [the terminal product](period.md) the $\eta$ product is $bz$ on
$[27,34]$. On including 26 the same product equals $z$ by the
[relative calculation](adjhopf.md#the-relative-obstruction-at-29),
which gives $\sigma H_2(e y)=z$ and commutes the right product with
$\sigma H_2$. Since $z$ is nonzero on $[26,34]$ by [the stable
incoming test](v.md), this forces $b=1$.

## When the class is incoming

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
The [stable removal from 17](a29low.md#stable-lifts-starting-at-17)
and [product test from 20](eta20.md) exclude any representation
of $t$ through 25 starting at 17 or later.

## Replay

The only new input is the primary check.

    python3 -B math/75-h/b30ob.py

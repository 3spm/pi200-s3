# No incoming test at 32 from filtration 20 onward

Use the hypotheses of [the marked endpoint](hbeta.md) and
[the rank calculation](sat.md). In degree 201, with inclusive
cutoffs, we have
$$
                 \boxed{ B_{19}(31)/B_{19}(33)\cong
                         (\mathbb Z/2)^{i_{32}}. }
$$
Equivalently any class on $B[20,31]$ has obstruction at 32 with
test $[5]=0$. Thus the extra incoming line at $X_{32}$, if
present, requires an ordinary source at 19 or earlier.

## The stable obstruction of a connecting class

Suppose $b$ is such a relative degree-201 class with test one.
Use $F=\sigma H$. Its connecting class $a$ in degree 200 on
$B[32,37]$ extends over the whole tail. On $L[26,34]$ we claim
$$
             \partial\big((F b)|_{25}\big)=Fa=Fv\ne0.       \tag{1}
$$
Here the left side uses the **absolute** restriction through 25,
and $Fa$ uses the image of the lift through 36 on $B[27,35]$.
The first equality is [naturality of the connecting map](early_boundary.md#removing-the-incoming-rank-at-30)
as in equation (5) there. Indeed take the prefix through 26 of
the absolute image of $b$. Its obstruction on $B[27,35]$ is the
inclusion of $a$ since $b$ lifts through 31. It is represented
from 28 and lifts through 36. Thus the shift by $-1$ applies with
exactly the relative image group $Q(27;28,35;36)$, and the
absolute restriction through 25 has a lift through 30. We use
the convention for connecting maps of that calculation. A sign
will have no effect on $Fv$.

For the second equality take the [relative subtraction at 32](right_eta.md)
with $a$ in place of the product in that proof. In detail, on
$B[28,35]$ take $a-2a_4-v$ with $a_4$ starting at $X_{29}[4]$.
This difference lifts through 37 by
$\partial(2a_4)=\partial v=Y_{37}[128]$ in the
[two-layer test](../74-theory/cuts.md#two-kinds-of-temporary-doubles).
The double is supported from 32 after adjoining grade 28, with
test $[5]=1$, by [the double calculation](../52-middle/#removing-the-boundary-and-allowing-all-corrections).
Thus the difference at 32 is removed by the second and third
images $13,8,64,256$ from 29 and 30. At 33 use the second and
fourth images $32,64,8$, since $2,128$ are excluded by their
third columns. At 34 remove the second images $1,12$ and a
multiple of $u$. All removed classes lift through 37. At 35
the remaining terminal symbol has zero second column and hence
belongs to $\langle 2,8,64,32\rangle$. These units have zero
stable Hopf column by [the terminal calculation](early_boundary.md#a-criterion-using-only-the-incoming-rank-at-32).
The same calculation gives $Fu=0$ on $L[26,34]$, and the
[relative sign argument](v.md#stable-image-and-the-relative-comparison)
kills $2a_4$. Finally $Fv$ is $S(195,34)[3]$, nonzero on
$L[26,34]$ by [the page-nine calculation](v.md). This proves (1).

## The prefix through 25

The argument [from a five-sphere source to the terminal test](hbeta.md#from-a-five-sphere-source-to-the-terminal-test)
applies now from its ordinary input onward. To specify why, use
$b$ through 28 itself for the ordinary class from 20. The
[reduction at 20](at21.md#reduction-to-one-moore-product)
allows only $Z_{20}[32]$, removed if present by the right
$\eta$ product of a lift $t$ of $X_{19}[16]$ through 27.
The remaining class reduces by connecting changes to $b'$ from
22 with zero or mask 2 there. Hence absolutely
$$
                      (Fb)|_{25}=Fb'+\eta Ft
$$
with $t=0$ allowed. The [marked endpoint](hbeta.md#the-marked-endpoint)
puts $Fb'$ on grade 25 with bit 2 zero. By (1) the sum lifts
through 33. The stable argument of that proof uses only this
lifting hypothesis on the sum and the displayed description of
its restriction through 25. It removes the sum through 25 by
connecting changes and subtraction of classes extending through
34. Thus (1) would be represented by a source on $L[26,33]$,
contradicting page-nine survival.

In the [relative count](sat.md#the-relative-count) all other
incoming directions at 32, and all at 33, are supplied from 29
or later. Thus restriction induces an isomorphism from
$B_{22}(31)/B_{22}(33)$ to $B_{19}(31)/B_{19}(33)$, proving
the formula. No additional signed computation is used.

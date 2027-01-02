# Vanishing of the eta product on the whole tail

Use the [same lift and normalization](sigcross.md#normalizing-the-connecting-class), writing $a$ for
the class through 25 in degree 194, and $D$ for the layer in degree
196. Then
$$
   a\eta=0\ \text{on }[17,25],\qquad
   c\eta=0\ \text{on }[26,\infty),\quad c=\partial a .
$$
Here the null on the full tail has unspecified top input at 26.
The null with zero top input at 26 through 33 is constructed
separately.

First leave the coefficient of the $A_{22}[1]$ change free and
postpone the $A_{25}$ changes. Evaluate the eta cone on $a$, with
bottom dimension 194 and top dimension 196. The initial bottom
inputs $A_{17}[2], A_{19}[5]$ together with top $D_{17}[7]$
have zero top obstruction through 24 except possibly on
$$
            V_{22}[2],\quad V_{24}[1,2,16].
$$
The two readings on $V_{24}[1,2]$ are equal. The inputs at
$A_{23}[1], A_{24}[4]$ used to form $a$ do not affect any of
these tests except possibly the omitted $V_{24}[16]$.
The auxiliary $D_{19}[1]$ toggles $V_{22}[2]$ and both equal
readings. The change $A_{22}[1]$ toggles both equal readings
only. Thus one may clear the three tested bits in that order.
These calculations use one common projection of the ten inputs
to all the top outputs through 24 except $V_{24}[16]$. The
inputs and reached outputs form separate antichains with direct
or empty intervals across. The bottom lift is taken in the same
upward closure, since the new bottom input at 22 has no
obstruction through 25. The extra top inputs can be assigned
their chosen coefficients because they are incomparable with
the bottom inputs. This supplies a null through the tested
coordinates. The omitted bit is cleared by $D_{22}[8]$, with
zero output in every preceding layer.

The product therefore has a representative supported on the
two units of $V_{25}$. This representative extends through 28.
Indeed $c\eta$ is zero on $[26,28]$ with zero auxiliary inputs,
since none of $B_{26}[2],B_{27}[2],B_{27}[4]$ reaches the top
tests through 28. Naturality and exactness now give an extension
of $a\eta$, which can be lifted off its chosen null through 24.
Allowing all inputs in $V_{25}, V_{26}, V_{27}$, only $V_{25}[2]$
reaches $A_{28}[4]$, and the entry is one. Thus that bit is zero.
The other bit of $V_{25}$ is removed by $D_{21}[1]$, with zero
earlier output. This proves the first assertion. Naturality of
the connecting map proves the second.

To identify the choice at 22, project **any** null of $c\eta$
through 30 to $A_{29}[8]$ and $A_{30}[16]$, allowing all
auxiliary inputs from 26 onwards. The simultaneous readings are
$$
  p+v_{27,4}+v_{27,16},\qquad
  b_{28,4}+\lambda(v_{27,4}+v_{27,16}).
$$
Here $p,\lambda$ are as in the [normalization](sigcross.md#normalizing-the-connecting-class).
They force $b_{28,4}=\lambda p$. This uniquely selects the
same change by $A_{22}[1]$ as before. Finally adding the changes
on the single layer $A_{25}$ leaves $a\eta$ zero by the zero
eta product on that layer. These additions therefore also
preserve the global vanishing. The [checker](eta-global.hpp)
uses the signed diagram of the normalization.

Run `python3 -B math/75-h/sigcross.py` at the repository root.

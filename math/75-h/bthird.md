# A span-three test for the second input

Let $B$ be the second coefficient of the
[ordinary input](input19.md), with the representatives of
[the two eta projections](a32eta20.md). In the **single**
stable window specified below, let $C(x,y)$ denote the operation
on a direct interval of the signed diagram. Use the Lin units
$S(n,s)[i]$. The [check](bthird.hpp) gives the entire operations
$$
\begin{aligned}
 C(S(188,16)[1],S(192,19)[4]) &=(1+B)Sq^5,\\
 C(S(193,17)[2],S(195,21)[1]) &=B\,Sq(0,1).
\end{aligned}
$$
Here $Sq(0,1)$ is the Milnor element dual to $\xi_2$.
In particular the nonzero case of the
[Moore test at 19](mo31.md) requires the first operation to
be zero. The first operation has filtration span three.
Its value has not been determined.

## A window with two right endpoints

Use [the common placement](../../A_28.md#a28translation) on
stems 168 through 198 from grade 13, adjoining stems through
205 from grade 16 using [the lower extension](eta25.py).
Stop at 28. Use the same grade-dependent basis as for the eta
projections. Take primary width 21, secondary width 19 with
18 stored, and stored widths 17 down to 12 on spans 3 to 8.
The primary table is used only where both grades are present in
one of the rectangles. In particular no primary operation going
into the extra cells in grade 16 is taken to be known.

Here is the endpoint precaution in the [driver](bthird.py).
For an initial grade $s$ write $R(s)=198$ for $s<16$ and
$205$ otherwise. In addition to the usual margins retain an
endpoint pair of span $g$ with terminal stem $m$ only if
$$
              m+\lfloor (g-1)/2\rfloor\le R(s).
$$
Use this for operations, choices of coordinates and equations.
Indeed each step of a chain can decrease stem by at most one, and
such a decrease uses at least two grades. Thus every intermediate
stem is at most the left side. For a subinterval of length $k$
ending $j$ grades before the final endpoint use
$\lfloor j/2\rfloor+\lfloor(k-1)/2\rfloor\le\lfloor(g-1)/2\rfloor$
and monotonicity of $R$. All needed subintervals pass the test.
This also applies to the two shorter intervals in the coboundary
for each change of coordinates. Coordinate changes used in the
normalization may be extended by zero elsewhere. A set of
independent rows on these changes is still independent with the
additional coordinates allowed. Hence the retained choices are
simultaneous in the original tower. No operation in a missing
interval is inferred to vanish.

## Reading the rows

Use [the fourth scalar](gauge19.md#comparing-the-fourth-scalars).
The checker repeats the endpoint and coordinate-change tests there
for this new window. Specifically the only possible first obstruction
at 21 of $S(201,18)[1]$ is on $S(200,21)[1]$. The fourth projection
to $S(200,22)[2]$ receives no correction from stem 201 at 19 or 20.
The $Sq^1$ from $S(200,20)[1]$ detects any change from the possible
third symbol into that fourth projection and the span-two interval
to the projection is empty. All these tests are inside the
grade-16 rectangle. Thus the fourth row reads the same $B$, even
with a nonzero third obstruction. Comparing reduced rows in this
window proves both identities, including the vanishing of the other
Milnor coefficient in each degree. The proof compares no free label
of span three across different windows.

Run from the repository root.

    python3 -B math/75-h/bthird.py

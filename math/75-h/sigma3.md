# A third differential detecting the possible ninth source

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

## The resulting sigma product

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

# The lift on 12 extends through 34

In the ordinary three-sphere tower, with the hypotheses of the
[product from 17](h30sigma.md) and the [signed comparison](h2.md),
there is a relative lift
$$
                 \boxed{Z_{18}[12]\text{ through }34.}
$$
Here and below the endpoints are inclusive. The conclusion removes a
possible contribution at both 32 and 34 in the
[rank calculation from 19](rankcs.md). We do not assert survival
to the limit or nonvanishing after adjoining earlier layers.

The first step is an identity between five obstruction rows on the
cone of $\sigma$. It yields the lift through 33. The final step uses
a null on the cone of $\eta$ with the **same bottom** and pulls the
two nulls back together to the cone of $\nu$. Two projections there
force the remaining coefficient to equal zero.

Use the ordinary window of [the earlier product](h30sigma.md), with
the additional basis change taking unit 4 in stem 196 at grade 28
to the former mask 12. All other units at that place are unchanged.
We use the same placement for the entire proof.

## The lift and its lower corrections

Use $A,B,C,Y,X,Z$ for the ordinary three-sphere layers in degrees
$194,193,192,199,200,201$. All intervals include the endpoints.
The [lower checks](lowcs.hpp) repeat the construction of
[the product from 17](h30sigma.md) in the diagram used for the
secondary calculation below. In particular the new unit 4 at
$(196,28)$ is the old mask 12. Every scalar test in this section
is on a direct or empty interval. In each projection the contributing
inputs and the reached outputs form separate antichains, and the
inputs contributing to a test have no predecessors among the allowed
inputs.

In the upward closure take
$$
      A_{17}[2],\qquad A_{19}[5],\qquad a A_{23}[1],\qquad b A_{24}[4].
$$
Through 26 the first three units together have scalar output supported
on $B_{25}[8]$ and $B_{26}[2,8]$. The columns for the last two units
are $B_{25}[8]+B_{26}[2]$ and $B_{26}[8]$. Choose $a,b$ to clear
$B_{25}[8]$ and $B_{26}[8]$. This gives a lift $u$ through 25
whose connecting class $c$ from 26 has initial symbol zero or
$B_{26}[2]$. None of the five units reaches $B_{27}[8]$, so use the
connecting representative in the same upward closure, with that bit
zero. The tests at $C_{30}[2], C_{30}[16], C_{30}[4]$ now read
$B_{27}[1], B_{27}[16], B_{28}[1]$, respectively. They vanish since
$c$ lifts over the tail. Thus the allowed bottom inputs are
$$
       B_{26}[2],\qquad B_{27}[2,4],\qquad B_{28}[2,4,8],
       \qquad \text{and all inputs from 29 on.}
$$
Here a comma separates independent units.

For any such choice of lift, precompose $u$ with $\sigma$, using the zero product on the initial
layer. The primary $Sq^8$ column gives $Z_{18}[12]$ after lifting off
17. Its obstruction over the interval from 26 is $c\sigma$ by
naturality of the connecting map. A null through any cutoff is an
extension of $c$ over the cone of the suspended $\sigma$ with
auxiliary inputs in $Z$ from 26 through that cutoff. Retain the
given bottom and allow all such auxiliary inputs. The product
vanishes on the single layer 26. Start with zero auxiliary input
there, and also take the auxiliary input at 27 zero when extending
through 27. Through 29, except for
$X_{28}[2]$ and $X_{29}[2,8,16]$, all the top rows are zero by
direct projection. The same is true of $X_{30}[1]$, and none of
the earlier omitted outputs precedes it.

The pair calculation reads $X_{28}[2]$ and $X_{29}[8]$ as the
chosen zero bits on $Z_{26}[1]$ and $Z_{27}[1]$, respectively.
With those choices it gives zero at $X_{30}[4]$ as well.
At each stage where a null has been chosen through $s-1$, the next
symbol represents a class in degree 200 on $[s,\infty)$, obtained
by lifting $c\sigma$ off the chosen null. The following scalar tests
allow every later correction to this class.

| $s$ | Output tests | Respective readings on $X_s$ |
|---|---|---|
| 29 | $Y_{32}[1]$ | $[2]$ |
| 30 | $Y_{32}[4],Y_{33}[2]$ | $[8], [1]+[2]$ |
| 31 | $Y_{33}[8],Y_{34}[32]$ | $[1]+[2]+[4], [1]$ |

Thus through 28 the product vanishes. At 29 only 16 remains,
cleared by $Z_{26}[2]$. At 30 only $16,32,64$ can remain, cleared
by $Z_{27}[8], Z_{27}[4], Z_{28}[8]$ respectively. At 31 only
the line 6 can remain, cleared by $Z_{29}[1]$. Each of these five
inputs gives the stated obstruction and zero at every earlier
layer inside its upward closure. Adding the resulting map on the
pinch changes the extension of the cone without changing its
bottom. This proves that $c\sigma$ vanishes on $[26,31]$ and
keeps all auxiliary changes inside the interval used for the
joint test at 32.

## The corrected test on the product

For the cone on the desuspension of $\sigma$ use bottom dimension
193 and top dimension 201. Write $b_{s,j}$ for the coordinate
of $c$ on $B_s[j]$, $z_{s,j}$ for an auxiliary input on $Z_s[j]$,
and $o_{s,j}$ for the top obstruction at $X_s[j]$. These are
coordinates in the same diagram throughout this calculation.
The projections needed are
$$
  X_{28}[2],\quad X_{29}[8],\quad X_{30}[4,16,64],\quad
  X_{31}[1,2],\quad X_{32}[1,4].
$$
Lists in a bracket indicate separate coordinates. Include every
top input from 26 through 31, and on the bottom use $B_{26}[2]$,
$B_{27}[2,4]$, $B_{28}[2,4,8]$ and all later inputs.
For the tests through 30 one can truncate this list at 29.

Here are the joint equations, in order. The first two are
$$
                    o_{28,2}=z_{26,1},\qquad o_{29,8}=z_{27,1}.
$$
Thus for a cone lift through 29 both displayed inputs vanish.
After setting these two inputs to zero one has
$$
             o_{30,4}=0,\qquad o_{30,16}=z_{27,8}.
$$
Finally after setting $z_{27,8}=0$ one obtains
$$
           o_{32,1}+o_{32,4}
            =o_{31,1}+o_{31,2}+o_{30,64}.              \tag{*}
$$
The last check adds **five rows in each column** before
testing for zero. Thus no choice of the unknown signed
coefficients or of the common auxiliary inputs is made in
that check.

### Why these are equations for one lift

Project to the downward closure of the tests. Retain the
given bottom lift, using its earlier zeros. In the complement
of the upward closure of the allowed inputs, the null extends
cell by cell as in the [common projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
Indeed the source has reduced cohomology only in degrees 193
and 201. The reached outputs are incomparable. The intervals
from inputs to tests have height at most two, so the minimal
relevant inputs, strict intermediates and outputs give three
antichains. Use the [common placement](../../A_28.md#a28translation)
as in the [spherical calculation](h2.md), compressing them to
levels 26, 27 and 28. In particular, the entry from a minimal
input to a test is taken from the unshifted signed comparison.

The top inputs have only direct scalar readings. From a bottom
input the operation on a direct path is evaluated on the
bottom generator of the cone, so one reads its $Sq^8$ coefficient.
For a pair interval one adds the [six-term correction](hopf_pair.md)
to the $Sq^8$ coefficient of the signed pair entry. On every
path with positive operation degrees, any degree-eight arrow
has zero $Sq^8$ coefficient. Thus every minimal bottom input
lifts separately over the middle and there is no carry from
summing first obstructions.

No strict intermediate has degree 193 or 201. In particular,
the contributing top inputs themselves are minimal, so the
scalar columns already include all changes to the cone lift.
The only intermediate of degree 200 is $X_{29}[4]$, which
receives only decomposable degree-eight operations from the
given bottom inputs. One may lift each minimal input separately
in the three-antichain subquotient and add the results. By
the cohomology of the cone there is no further middle choice.
This proves necessity of the joint test without assuming
every auxiliary assignment comes from an actual lift.

### The endpoint

First use only the rows through 30 on a lift through 29.
They exclude the output $X_{30}[4]$, so a source before 26
is unnecessary to remove that bit. Once the cone lift has
been continued through 31, apply the whole projection anew.
All rows through 31 vanish for this lift. Thus $z_{27,8}=0$
and (*) gives
$[5]o_{32}=0$. No compatibility between the initial and the
final choices of the auxiliary inputs is required.

The obstruction in question represents $c\sigma$ supported
from 32. It extends over the entire tail. Its symbol therefore
lies in the second kernel on $1,4,8,64,256$.
The vanishing of $[5]$ puts it in the span of $13,8,64,256$,
cleared from 29 and 30 by the
[second and third images](../52-middle/#passing-to-the-grade-model).
At 33 the [late removals](from20.md#the-stable-obstruction-of-a-connecting-class)
use the second and fourth images $32,64,8$ from 31 and 29,
with the remaining $2,128$ excluded by their third columns.
All these corrections are connecting representatives and extend
over the entire tail. Hence $c\sigma$ vanishes on $[26,33]$.
By exactness the chosen $u\sigma$ through 25 extends through 33,
retaining the null at 17 and the initial symbol $Z_{18}[12]$.

## A null of the eta product with no top input at 26

Write $A,B,V$ for degrees $194,193,195$ respectively. Start with
the lift through 25 above and its connecting class $c$ on
$[26,\infty)$. We may change the lift while preserving its symbol
at 17 and all the hypotheses used to clear $c\sigma$. We obtain
$$
 b_{28,2}=0,\qquad c\eta=0\ \text{on }[26,33]
$$
where the null uses **zero input on the entire $V_{26}$ layer**.
Here $b_{s,j}$ denotes the bit of $c$ on $B_s[j]$.

### Normalizing the connecting class

Take the cone of $\eta$ with cell dimensions 193 and 195. Write
$M$ for a direct scalar entry and set
$$
 p=b_{27,2}+b_{27,4},\qquad
 \lambda=M(V_{27}[4],A_{30}[16]).
$$
Use three independent changes to the lift on $[17,25]$. Their
connecting classes vanish through 27, and their symbols at 28 are
$$
\begin{array}{c|ccc}
 &A_{22}[1]& A_{25}[1]&A_{25}[2]\\\hline
 B_{28}&4&8&10 .
\end{array}
$$
Construct these changes separately in their common upward closure,
then add them to the given lift. This avoids imposing any
incomparability with the original inputs at 17 and 19.
None of $B_{26}[2], B_{27}[2], B_{27}[4]$ reaches $B_{28}$.
Consequently, keeping the map through 27 fixed and translating its
lift at 28 by these three symbols, we can arrange
$$
          b_{28,2}=0,\qquad b_{28,4}=\lambda p,\qquad b_{28,8}=p.
$$
These changes do not alter the prescribed $B_{26},B_{27}$ inputs
or the zero on $B_{28}[1]$. Apply the sigma construction to this
new lift.

### The cone through 30

Keep that same bottom. Choose just the two auxiliary inputs
$pV_{27}[4]$ and $b_{26,2}V_{28}[1]$. Write $v_{s,j}$ for their
bits. The [direct checks](eta-in.hpp) allow every bottom correction
at 29 and find only the following possible top obstructions through
30, with the cross entries reading $Sq^2$.
$$
\begin{array}{c|l}
 A_{29}[8]&p+v_{27,4}\\
 A_{30}[4]&b_{26,2}+v_{28,1}\\
 A_{30}[8]&b_{28,8}+v_{27,4}\\
 A_{30}[16]&b_{28,4}+\lambda v_{27,4}
\end{array}
$$
They all vanish. In particular no determination of $\lambda$ is
required.

### Extending the chosen null

At each next stage $s$ lift $c\eta$ off the chosen null. This gives
a class on $[s,\infty)$ in degree 194. Its initial symbol must pass
the following scalar tests, which allow all later corrections.
The entries on the right are masks of linear forms on $A_s$.

| $s$ | Tests | Masks | Remaining units |
|---|---|---|---|
|31| $B_{33}[8],B_{35}[4]$ | $6,4$ | $1,8$ |
|32| $B_{34}[1],B_{34}[64],B_{35}[1]$ | $5,16,1$ | $2,8,32,64$ |
|33| $B_{35}[32],B_{36}[32]$ | $2,18$ | $1,4,8$ |

The following auxiliary changes have zero output through $s-1$
and give the displayed masks on $A_s$.

| $s$ | Changes | Masks |
|---|---|---|
|31| $V_{27}[1],V_{29}[8]$ | $1,8$ |
|32| $V_{29}[1],V_{30}[1],V_{29}[4],V_{28}[8]$ | $2,8,32,72$ |
|33| $V_{31}[1],V_{31}[16],V_{31}[2]$ | $1,4,8$ |

They span the remaining symbols. Each change is added on the
pinch of the eta cone and starts at or above 27. Thus the
specified bottom and the zero top at 26 are preserved. All the
tests above have direct or empty intervals between the relevant
antichains, checked in one signed diagram. The eta and sigma
extensions use the same bottom and can be joined along it.

## Keeping the two nulls together

Use the adjusted degree-194 lift and its connecting class from the
preceding section. In the $\sigma$ extension the equation at
$X_{28}[2]$ already gives $z_{26,1}=0$. The
[extra test](nuseed.hpp) at $X_{29}[16]$ gives
$$
                        z_{26,2}+b_{28,2}=0.
$$
Indeed on the permitted inputs the only nonempty interval of
height two for this test comes from $B_{26}[2]$. Its direct
pair entry reads one. The paths through $U(195,27)[2]$ and
$U(198,27)[2]$ have total correction one by
[the bar calculation](hopf_pair.md), so the corrected entry is zero.
The other contributing columns have direct intervals and the
minimal inputs have no predecessors among the allowed inputs.
Thus **both** auxiliary inputs on $Z_{26}$ vanish.

Use the $\sigma$ null through 33. The residual class from 34
lifts over the tail, so the second test $Y_{36}[64]$ reads zero
on bits $2+4+8$ of its initial symbol. Change the null by the
second columns from $Z_{32}[1,16]$ with images $1,12$ as in
[the terminal calculation](from20.md#the-stable-obstruction-of-a-connecting-class).
We have arranged the symbol at 34 to be $tX_{34}[6]$ for a bit $t$.
These changes leave layer 26 alone.

Join the $\sigma$ and $\eta$ extensions along the specified
bottom map $c$ by the homotopy extension property. The result is a
map on the union of the two cones with common bottom, the skeleton
$K_0$ used below. In layer 26 its only possible input is $B_{26}[2]$.
Changing the identification of the bottoms cannot affect either
top coordinate there, since precomposition with the suspended
attaching maps is zero on a single layer.

## Pulling a two-layer obstruction back to the cone of $\nu$

Work in the stable comparison range. Let
$K=S^{193}\wedge C_\eta\wedge C_\sigma$, where the unshifted cones
start in degree zero. Its skeleton $K_0$ through degree 201 has
cells $193,195,201$. Write $f:S^{202}\to K_0$ for the attaching
map of the cell in degree 203. Modulo the bottom, its components
in $S^{195}\vee S^{201}$ are $\pm\sigma,\pm\eta$ by the smash
product filtration. Both kill $\nu$. Consequently $f\nu$ factors
through $S^{193}$ and vanishes since $\pi_{12}^S=0$. These are
the [same three low stable relations](../prime2-dec20/degrees/hopf/hopf.md#a-representative-through-level-11)
as in the [mixed cone calculation](../14-prime2-mixed-tests/).
Thus there is an extension
$$
 F:C=S^{202}\cup_\nu e^{206}\longrightarrow K_0 .
$$
All the maps between the displayed finite complexes are in the
Freudenthal range. Fix any such extension.

Suppose a map from $K_0$ has been lifted through 33 and its
restriction to $S^{193}$ lifts through 34 with the given lower
restriction. Let $t$ be the bit $X_{34}[2]$ of its obstruction
at 34, equivalently the corresponding bit on restricting to the
$\sigma$ cone. After precomposition with $F$ the map lifts through
34. Its obstruction at 35, for **every** such lift, satisfies
$$
          Z_{35}[256]=t,\qquad U(205,35)[2]=0.                 \tag{1}
$$
Here the first test is on the bottom of $C$ and the second on its
top. The statement also applies in a relative tower with a fixed
lower cutoff.

Indeed, write $E_s$ for the ordinary layer and $a:K_0\to\Sigma E_{34}$
for the obstruction at 34. Its composite with $F$ is null by degree.
A choice of null extends $a$ to $\bar a:C_F\to\Sigma E_{34}$.
The next obstruction on $C$, suspended once, pulls back along
$C_F\to\Sigma C$ to
$$
 C_F\xrightarrow{\bar a}\Sigma E_{34}
       \xrightarrow{\Sigma\delta}\Sigma^2 E_{35},
$$
where $\delta$ is the primary connecting map. In fact the given
obstruction to both layers is a lift of $a$ to the fiber of
$\Sigma\delta$, hence supplies the null on $K_0$. Gluing this null
to the chosen one on $C$ after composing with $\Sigma\delta$ gives
exactly the suspended obstruction. In degrees 203 and 207 the
quotient $C_F\to\Sigma C$ induces isomorphisms on reduced mod-two
cohomology since $K_0$ ends in degree 201.

The cells of $C_F$ occur in degrees $193,195,201,203,207$.
Write $x_j$ for their mod-two cohomology generators. Through 203
this is $K$, so $Sq^2 x_{201}=x_{203}$. On the other hand
$$
 Sq^6 x_{201}=(Sq^2 Sq^4+Sq^5 Sq^1)x_{201}=0
$$
since degrees 205 and 202 are absent. The component in degree 193
of $\bar a$ is zero by the bottom lift hypothesis. Among layer-34
inputs in stems $194,200,202,206$ the only primary arrows into
the two tests are
$$
 X_{34}[2]\xrightarrow{Sq^2}Z_{35}[256],\qquad
 X_{34}[2]\xrightarrow{Sq^6} U(205,35)[2].
$$
In particular neither possible change of null in stems 202 and 206
contributes. This proves (1). The bottom lift hypothesis matters
because $U(192,34)[1,16]$ have primary arrows into the second test.

For our chosen map the same primary column check gives zero at
$Z_{35}[1]$ as well. Indeed no input in stem 194 and neither
of $X_{34}[2,4]$ has a nonzero entry there, and first scalar
boundaries vanish. The checks are in [the pullback test](nuseed.hpp).

The pullback is zero through 27. It is zero at 26 by degree.
For 27 apply the same two-layer calculation to 26 and 27. Neither
a stem-202 nor a stem-206 cell in layer 27 is reached from
$B_{26}[2]$. First scalar boundaries again vanish. We may therefore
lift the pullback off these first two layers, giving a map on
$[28,34]$. Its obstruction at 35 is unchanged by naturality,
since the inclusion of intervals is the identity on that layer.

## Two tests on the cone of $\nu$

Write $W,G,Z,L$ for the ordinary layers in degrees
$202,206,201,205$, respectively. Let
$$
           m:S^{202}\cup_\nu e^{206}\longrightarrow B[28,34]
$$
be a lift. Suppose the obstruction at 35 has zero $Z_{35}[1]$
coordinate. Then its bottom coordinate $Z_{35}[256]$ equals its
top coordinate $L_{35}[2]$. In particular, vanishing of the top
coordinate forces vanishing of the bottom one.

Use all $W,G$ inputs from 28 through 34. There are two successive
projections of the same lift. In each, the reached tests are
incomparable and every contributing input has no predecessor among
the allowed inputs. All intervals across are direct or empty
except one of height two in each projection. The direct entries
are scalar on the diagonal and read $Sq^4$ from bottom to top.
The two exceptions are as follows. The middle pair in each row
lists the two separate intermediate cells.

| Input | Test | Middle pair | Signed $Sq^4$ | Corrected |
|---|---|---|---:|---:|
| $W_{28}[2]$ | $L_{31}[128]$ | $U(204,29)[32],U(203,30)[8]$ | 1 | 0 |
| $W_{32}[4]$ | $L_{35}[2]$ | $U(204,33)[4],U(203,34)[32]$ | 0 | 1 |

In both cases the full pair of paths in left-first order is
$(2,0)\mid(3,1)+(3,1)\mid(2,0)$ in the Milnor notation of
[the cone calculation](hopf_pair.md). The second summand contributes
one and the first contributes zero. Neither intermediate cell
admits an input from the cone or a nonzero first obstruction.
Thus the columns can be added without a middle choice or a carry.

In the first projection the left column of the next table lists
zero rows. Each reads exactly the input on the right after
setting to zero the inputs on the preceding lines. The row at 35
uses the hypothesis, and all earlier ones use the lift itself.

| Test | Remaining input |
|---|---|
| $Z_{31}[1]$ | $W_{28}[1]$ |
| $L_{30}[16]$ | $W_{29}[1]$ |
| $Z_{31}[16]$ | $W_{29}[16]$ |
| $Z_{32}[2]$ | $W_{29}[2]$ |
| $Z_{32}[8]$ | $W_{30}[2]$ |
| $Z_{32}[32]$ | $W_{30}[4]$ |
| $Z_{32}[64]$ | $W_{28}[4]$ |
| $L_{31}[128]$ | $W_{29}[4]$ |
| $Z_{32}[128]$ | $W_{28}[2]$ |
| $Z_{33}[32]$ | $W_{31}[4]$ |
| $Z_{34}[16]$ | $W_{31}[32]$ |
| $Z_{35}[1]$ | $W_{32}[1]$ |
| $L_{31}[16]$ | $W_{30}[1]$ |

Each of these removed input cells has no predecessor among
**all** $W,G$ inputs. To use their zeros simultaneously, first
take the null outside the upward closure of all the inputs, inside
the downward closure of the union of the two lists of tests.
It extends cell by cell by the cohomology of the cone. Its
restriction gives the first projection by the
[common diagram](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
The resulting lift on the minimal cells has the indicated zeros.
Extend this same null over those zero cells and then over the rest
of the complement of the upward closure of the remaining inputs.
No other input is in this complement. This gives the second
projection without requiring a joint antichain of both test lists.

In the second projection $L_{30}[8],L_{32}[16],L_{31}[256]$
successively give $G_{28}[1]=G_{29}[1]=G_{28}[4]=0$.
Let $g$ be the sum of the coordinates on $G_{30}[1,2]$
and $w$ the coordinate on $W_{32}[4]$. After these zeros
the last three rows are
$$
       L_{33}[4]=g,\qquad Z_{35}[256]=w,\qquad L_{35}[2]=w+g.
$$
The first is zero, proving the required equality.

## Conclusion and replay

Applying the last equality to the pullback gives $t=0$.
Thus the $\sigma$ null extends through 34. The connecting class
of $u\sigma$ over $[26,34]$ is zero, so the original product
through 25 extends through 34. Retaining its null at 17 gives
the asserted relative lift.

Run the following at the repository root with assertions enabled.

~~~sh
python3 -B math/75-h/hopf_pair.py
python3 -B math/75-h/sigcross.py
~~~

The second command uses the first eleven retained gaps of the
ordinary window, including all ten needed to check the missing
path from 17 to 27. It checks the input lift, the joint identity
through 32, both cone extensions with their choices at 26, the
primary pullback and [the two successive projections](nurows.hpp)
on the cone of $\nu$. It uses no fitted values of the free signed
coordinates.

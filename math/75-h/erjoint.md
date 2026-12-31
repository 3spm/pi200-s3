# The double at 21 vanishes

Use the [standing hypotheses](../74-global/), inclusive endpoints and
the [finite double criterion](c21test.md). Write $A_j$ for the
ordinary degree-200 group through $j$. Then
$$
 \boxed{\theta=0,\qquad c_{21}=0,\qquad
 \dim\operatorname{im}(2A_{27}\longrightarrow A_{23})=1-i_{18}.}
$$
In particular no actual double first appears at 21. We use a
comparison on a product by $\eta$ and a separate calculation of
the possible connecting classes. All the coefficient identities
used together below are in the [common Moore placement](compat.md).

## The class that would detect a nonzero double

Suppose $\theta=1$. The [degree-192 comparison](m38.md) gives
$A_3=i_{18}=1$ and $g=0$ in the notation of the
[cone projection](thetak.md#the-cone-projection). The latter gives
$h_{\rm cone}=D(U(184,12)[1],U(185,16)[2])=1$, a local
$Sq^2$ coefficient. By the [next comparison](thetab.md),
$$
 \beta=D(U(186,12)[1],U(185,16)[2])=h_{\rm cone}+g=1.
$$
These conclusions use just the assumption on $\theta$ and
finite lifts. No survival of a half to the actual group is required.

The [finite splitting](../74-outgoing/finite20.md#length-and-the-low-symbols)
supplies a lift $x$ of $X_{13}[38]$ through 27. Its double vanishes
through 20. By the [test on 38](c21test.md) its absolute double
has symbol $X_{21}[18]$ at 21, detected by the dot product with
48. This symbol is unique by [the incoming theorem](in21.md).
By the [right product calculation](erinput.md) there is a lift of
$x\eta$ on $[17,27]$ supported at 17 on the units 1 and 4 of $Z_{17}$.

Use the [marked fibre comparison](erbridge.md) for $R$, with the
second block denoted by a star. Its ordinary grade $s$ is physical
grade $s+2$. There is a lift on $K[14,22]$ with obstruction
$(0,X_{21}[18]^*)$ at 23. Its quotient starts at 17 with the
prescribed support. Add the image of the
[actual lift on $Z_{12}[1]$](../prime2-dec20/low/) in the starred
subobject if necessary to clear this unit. This leaves the quotient
unchanged and the correction extends through physical grade 23.

## Nine simultaneous tests

Allow all 28 quotient inputs $Z_{17},\ldots,Z_{22}$ apart from
$Z_{17}[2]$ and all 46 starred inputs $Z_{12}^*,\ldots,Z_{20}^*$
apart from $Z_{12}[1]^*$. The counts here and below are after
the omissions. Denote the coefficients on the quotient units by
$z_{s,i}$. For the fourth and fifth rows of the following table
use
$$
 Q=X_{20}[4]^*,\qquad T=X_{21}[48]^* .
$$
The mask 48 means a dot product in the original basis, or coordinate
32 in the signed basis. Write $Q_0,T_0$ for the contributions from
the starred inputs. The first three starred readings on those
inputs alone are called $a,b,d$ in this table.

| Test | Starred input contribution | Quotient input contribution |
|---|---|---|
| $X_{16}[4]^*$ | $a$ | $0$ |
| $X_{17}[2]^*$ | $b$ | $0$ |
| $X_{17}[4]^*$ | $d$ | $0$ |
| $Q$ | $Q_0$ | $q$ |
| $T$ | $T_0$ | $t$ |
| $X_{18}[1]^*$ | $0$ | $z_{18,1}$ |
| $X_{18}[16]^*$ | $0$ | $z_{18,1}+z_{18,4}+z_{18,8}$ |
| $X_{22}[4]$ | $0$ | $z_{19,1}$ |
| $X_{23}[2]$ | $0$ | $z_{20,1}+z_{20,4}$ |

Here $q,t$ denote linear readings on the same quotient inputs.
The [signed check](erjoint.hpp) gives, for some coefficients
$\alpha,\gamma,\delta$ in this placement,
$$
 q+t=\alpha z_{18,1}+z_{18,4}+z_{18,8}
      +\gamma z_{19,1}+\delta(z_{20,1}+z_{20,4}).
$$
In particular no values for the three coefficients have to be selected.

All reached outputs form an antichain. The contributing inputs
form an antichain, and each interval from an allowed input to a
test is direct or empty. For the
[common projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift),
first restrict to the downward closure of the tests. Outside the
upward closure of the allowed inputs use the prescribed vanishing
in the quotient through 16 and on unit 2 at 17. The discarded
quotient factors form an initial ideal there, since there is no
arrow from a starred factor to a quotient factor. The only possible
discarded degree-201 starred factor is the unit cleared at 12.
Its physical grade is 14, so its null is independent of the quotient
null on the split first layer. The null extends over the rest
of the discarded factors. This leaves only the two antichains for
the connecting calculation. The physical grade-23 tests read the
prescribed obstruction and all earlier tests vanish.

In particular $a=b=d=0$. The [pure connecting lemma](pureconnect.md)
under $A_3=\beta=1$ now gives $Q_0=T_0$ on the starred inputs.
This application allows a nonzero pure reading at $X_{18}[8]^*$.
The last four rows vanish, including the quotient output at 23.
Thus $q=t$. The test $Q$ is zero since its physical grade is 22.
Consequently
$$
                 T=T_0+t=Q_0+q=0.
$$
This contradicts $[48]X_{21}[18]=1$. It proves $\theta=0$.
Both remaining conclusions follow from the finite double criterion.

## Keeping the ordinary comparisons on both blocks

Use the identification of the two minimal diagrams in
[the two-layer comparison](thetak.md#the-two-copies-of-the-ordinary-matrix)
on an enlarged finite strip. Transport the marked extension along
that identification. Fix the ordinary diagram of ideals, including
the choices of null for omitted direct entries. Use it on the
quotient and its translate by two on the subobject. The
[translation argument](../../A_28.md#a28translation) transports
both the arrows and the comparison tracks, hence the unshifted
pair entries as well.

Here is why these choices remain available through all nine gaps.
In the triangular order an interval with endpoints in the same
block lies entirely in that block. In the
[construction on ideals](../42-two-obstructions/#longer-signed-equations),
an attaching map from a starred factor stays in the subobject.
For an unstarred factor first prescribe the ordinary null in
the quotient. Its unstarred part is an initial ideal since no
arrow goes from the subobject to the quotient. Extend this null
over the omitted starred factors by increasing grade. The new
obstructions are precisely the mixed direct entries. At each
step the factors of one grade can be treated together. Thus
the choices on the pure intervals are the original ones,
including the nulls used in compressing height-two intervals.

At gap $g$ the new comparison loops have gap $g-1$ and change
the new matrix by $\delta L+L\delta$. Since $\delta$ is
diagonal, its mixed component uses only mixed loops. Such changes
do not alter shorter gaps or either pure diagram at any gap.
The same separation holds for the new unknown in the signed
equations, retaining the lower terms including the section
corrections. Hence one can normalize just the mixed coordinates
after fixing both pure blocks. This also explains why the pure
part of a separate secondary solve can be discarded. The pure
entries used in every mixed equation come from the one ordinary
calculation. Identical reduced labels retain the same names in
both blocks and across gaps. Allowing otherwise free values for
these names only relaxes the equations.

Keep every direct comparison in the ordinary order, even if its
entry reduces to zero at a later step. In particular no nonempty
intermediate interval becomes empty by this reduction. The
[usual margins](../42-two-obstructions/#longer-signed-equations)
apply also to the copied rows. Indeed in a signed equation of
span $g+1$ and degree $d$ the endpoints have stems $n,n+d-2$.
Every intermediate stem lies between $n-\lfloor g/2\rfloor$
and $n+d-2+\lfloor g/2\rfloor$, since a descent by one requires
two grades. A direct step of gap $i$ has degree at most
$d-1+\lfloor(g+1-i)/2\rfloor$. For $i<g$ the retained widths
cover this bound. A pure step of gap $g$ cannot occur in a
mixed equation with complementary gap one. In particular only
the scalar is needed in the last copied matrix. On the terminal
tests from stem 201 to 200 of span at most nine the same bounds
give intermediate stems in $[197,204]$. If a gauge calculation
also selects coordinates near a window boundary, restrict its
independent rows to those relevant here. Independence is
preserved. Every loop entering such a row is on a subinterval
of a possible path with the same margins, by adjoining the
complementary primary step. No assertion about a compressed
interval crossing the edge of the window is required.

## Exact count and replay

The [integer projection](../74-rank/joint.md#integer-projection)
has $c_{18}+c_{21}+u=1-i_{18}$, where $u$ denotes the early
excess. Since $i_{21}=c_{21}=0$, we get $S_{21}=1$ and
$u=S_{18}$. Imposing these equations **before** projecting the 192
witnesses gives 120 witnesses, 42 quadruples $(a,b,h,S_{30})$,
32 triples $(a,b,h)$ and 22 pairs. Exactly
$$
                      (24,3),\ (24,4),\ (25,2),\ (26,1)
$$
disappear. In particular $a\ge25+2h$ and $a+b\ge28+h$.
The possible pairs for $h=0,1,2,3$ have respective counts
$9,11,8,4$. The integer projection alone does not decide $h$.

Run from the repository root with assertions enabled.

    python3 -B math/75-h/c21test.py
    python3 -B math/75-h/erjoint.py
    python3 -B math/75-h/c21count.py
    python3 -B math/75-h/w.py
    python3 -B math/75-h/count.py

The [combined driver](erjoint.py) computes the common ordinary
diagram once. It checks the Moore projection, the cone, the
right product and the pure connecting columns in that diagram.
The two short marked comparisons use physical grades 11 through
20 on stems 182 through 204. For the final marked calculation the
[export](erexport.hpp) supplies both copies of the pure matrices
and the retained direct edges. This uses stems 192 through 204,
physical grades 14 through 24, and widths $11,10,8,6,5,4,3,2,1$.
The driver checks the primary entries against the ordinary diagram
on both blocks. The earlier scalar criterion is intrinsic, so
no assignment of its signed variables is carried between diagrams.

# Removing the top symbol at 14 by a Moore comparison

Use the assumptions and notation of the [three tests at 20](nu20.md)
and the [comparison with the Moore lift of $\sigma^2$](../prime2-dec20/sigma17.md).
We prove that $D_{14}[32]$ lifts through grade 20. This removes the
last cost for the leading symbol of the half in the joint bound,
giving
$$
 \boxed{c_{18}+i_{18}+c_{19}+i_{19}\ \le\ 5+I_{12}+I_{13}.}
$$

## A partial lift in stem 189

Write $U(n,s)$ for the ordinary chart, and $[j,k]$ for the relative
tower as in the [three tests](nu20.md). There exists
$x\in\pi_{189}[13,18]$ with the following properties.

* Its symbol in $U(189,13)$ is 2.
* Its restriction through 16 has double zero.
* Its obstruction in $U(188,19)$ belongs to $\langle4,64\rangle$.

For the construction take the two inputs
$$
             u=U(189,13)[2],\qquad v=U(189,16)[32].
$$
They are incomparable. In their upward closure through 19 the only
possible cells in stem 188 are
$$
             U(188,18)[8],\quad U(188,19)[4],\quad U(188,19)[64].
$$
The [signed checks](sigma20.hpp) show that these cells are incomparable
and that each interval from an input to one of them is direct or empty.
The scalar column from $v$ to the grade-18 output equals one.
Take the input $u+\lambda v$ where $\lambda$ is the entry from $u$
to this same output, allowing either value.

As in the [lift through grade 27](through28.md#a-lift-through-27),
restrict to the downward closure of the outputs within the upward
closure of the inputs. On this two-layer diagram the connecting matrix
consists of the direct entries. The chosen sum cancels the obstruction
at 18. It therefore lifts through 18 there and over all remaining cells
of the upward closure, since none has a nonzero $\pi_{188}$. The
obstruction at 19 has only the two indicated coordinates by naturality.

To check the double, truncate this upward closure after 16. The cell
$v$ is isolated there and its group has exponent two. Apart from $v$
and the input $u$, the only possible stem-189 cell through 16 is
$U(189,16)[8]$. Consequently the double of the lift is supported on
that cell, since it vanishes on the initial layer and all intervening
factors have zero $\pi_{189}$. On passage to $[13,16]$ this class
vanishes as well, by the verified column
$$
                    d_2 U(190,14)[2]=U(189,16)[8].
$$
This proves all three properties with the same choice of $x$.

## A pinch term killed by two σ products

Every $q\in\pi_{189}[17,20]$ satisfies $q\sigma^2=0$ in this
relative tower. Indeed the primary $\sigma$ columns from $U(189,17)$
are zero. In the $\sigma$ cofiber with top degree 197 the second
columns on the three pure bottom units at 17 are all zero. Thus by the
[two-layer rule for a vanishing primary product](../21-prime2-line20.md#the-comparison-spanning-v_19)
$q\sigma$ starts at 19 with a symbol in
$$
       \sigma U(189,18)+d_2 U(197,17)
                 =\langle 2\rangle\subset U(196,19).
$$
The $\sigma$ columns at $U(196,19)$ are 24 and zero, so another
$\sigma$ gives zero through 20. Any correction at grade 20 is killed
as well because the operation raises filtration.

## Comparing the connecting classes

Let $P_j=S^{j-1}\cup_2 e^j$ with pinch $p_j:P_j\to S^j$. Use the
stable Moore lift $\alpha_j:S^{j+14}\to P_j$ with
$p_j\alpha_j=\sigma^2$, choosing $\alpha_{190}$ to be the suspension
of $\alpha_{189}$. Recall from the
[Moore comparison](../prime2-dec20/protect.md) that $\alpha_j$
raises filtration by one with leading action $H_{16}$ on the bottom,
read by the $Sq^{16}$ coefficient.

Since the double of $x$ through 16 vanishes, choose a Moore extension
$m:P_{190}\to[13,16]$ of this restriction. Consider its obstruction
$$
              \delta m:P_{189}\longrightarrow[17,20].
$$
By naturality its bottom is the image of the obstruction
$b\in\pi_{188}[19,20]$ of $x$ through 20. The initial symbol of $b$
lies in $\langle4,64\rangle$ at 19. On those units both $h_0$
and $H_{16}$ are zero. In particular $2b=0$ in $[19,20]$, as
multiplication by two raises filtration and the leading action is
$h_0$. Choose a Moore extension $b':P_{189}\to[19,20]$ of $b$.
Its composite with $\alpha_{189}$ vanishes through 20 by the $H_{16}$
calculation.

View $b'$ in $[17,20]$. The exact sequence of $P_{189}$ gives
$$
              \delta m=b'+q p_{189},\qquad q\in\pi_{189}[17,20].
$$
Here we take compatible boundary signs on restriction to the bottom.
Precomposition by $\alpha_{189}$ kills the first term and takes the
second to $q\sigma^2=0$. The connecting map for $m\alpha_{190}$ is
the same composite up to the suspension sign, hence zero. All
connecting classes have been taken through the full upper endpoint 20.

Thus $m\alpha_{190}$ lifts to $\pi_{204}[13,20]$. Its restriction to
grade 13 is zero, and the symbol at 14 is
$H_{16}U(189,13)[2]=D_{14}[32]$. Taking the lift off the first layer
preserves this symbol by minimality of the ordinary chart. This gives
the claimed lift in $[14,20]$.

## Joint bound and checks

In the [joint count](nu20.md#charging-all-three-tests) the top
symbol of the extension at grade 14 is either zero or 32. In the
second case subtract the pinch of the lift just constructed. This
preserves the bottom and makes the extension start at 15. The subset
sums of the differences in $K$ alone must now be distinct, since
every combined extension starts at 15. The sum of the intersection
dimensions is therefore at most $I_{12}+I_{13}$, giving the claimed
inequality.

The [signed and primary checks](sigma20.hpp) use the
[grade-13 replay](../45-no15/replay.py). For the three hidden $\sigma$
entries and their ambiguities run the [chart verification](verify.py)
with the extracted archive.

    python3 -B math/44-doubling/verify.py ARCHIVE

The new grade row is in **add_sigma20**.

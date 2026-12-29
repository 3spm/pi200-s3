# The 40 pairs when $r=1$

By [the rank calculation](rank-one.md) we can take $r=1$.
Use the [integer projection](README.md) at the five targets
$18,21,30,32,34$. Each position is $I$ for an extra incoming
boundary, $C$ for a double, or $S$ for an unused dimension. Write
$B,b,S$ for the respective counts and $d,k,j,p,q$ for the five
indicators of $I$. Write $S_t,c_t$ for the indicators of $S,C$ at
target $t$. Thus
$$
 B+b+S=5,\qquad g=a+b=29+S-U,\qquad a+2b=34-B-U.
$$

## Necessary bounds

At $r=1$ the extra loss is
$$
 U=A_{28}+A_{29}+A_{30}+A_{32},\qquad
 \max(S_{18},j+c_{30})\le U\le 2+p+q.
$$
Indeed, each $A_t$ is a bit, $A_{29}\le p$, $A_{32}\le q$ and
$A_{30}\ge j+c_{30}$. The other lower bound is the
[grade 15 test](../58-grade15/). Substituting gives
$$
 \begin{aligned}
 g-25 &= S+(4-U),\\
 a-22 &= 2S+d+k+j+(2+p+q-U).
 \end{aligned}
$$
Every term on the right is nonnegative. In particular $g=25$
requires no unused positions and all four extra ranks, so the last
two positions are $II$. Equality $a=22$ requires the first three
positions to be $CCC$, no unused positions and $U=2+p+q$.

For the upper bounds, $g\le33$ since $S=5$ forces $U\ge1$.
Also $a+2b\le34$, and
$$
 38-a-3b=(U-j-c_{30})+2B+(S-S_{30})\ge0.
$$
Combining the inequalities gives
$$
 0\le b\le5,\qquad
 \max(25-b,22)\le a\le\min(33-b,34-2b,38-3b).
$$

| $b$ | Inclusive range of $a$ | Count | Pair removed from the 46 |
|---:|---:|---:|---:|
| 0 | 25–33 | 9 | $(24,0)$ |
| 1 | 24–32 | 9 | $(23,1)$ |
| 2 | 23–30 | 8 | $(22,2)$ |
| 3 | 22–28 | 7 | $(21,3)$ |
| 4 | 22–26 | 5 | $(21,4)$ |
| 5 | 22–23 | 2 | $(21,5)$ |

## Witnesses for every integer in each range

Fix $b$. Put $C$ at the first $b$ targets in increasing order and
$I$ at all other targets. Then $S=0$ and $p+q=\min(2,5-b)$.
Start with $(A_{28},A_{29},A_{30},A_{32})=(1,p,1,q)$. This gives
$$
 a=27-b-\min(2,5-b)=\max(25-b,22).
$$
Turn off the nonzero ranks other than $A_{30}$ one at a time.
Next change each $I$ to $S$ one at a time, keeping $A_{30}=1$.
Each step increases $a$ by one. The last value is $33-2b$.

For $b=0$ and $b=5$ this reaches the upper bound. For
$1\le b\le4$ one more value is needed. Put $C$ at the first
$b$ targets in the list $18,21,32,34$, put $S$ elsewhere, and
set all four ranks to zero. The slot at 18 is occupied and the
slot at 30 is unused, so both lower bounds on $U$ vanish. This
gives $a=34-2b$.

All these witnesses satisfy the additional [late incoming bound](../74-theory/a29.md)
$A_{29}\le q$. Indeed, in the first construction $p=1$ initially
implies $q=1$, and $A_{29}$ vanishes before any $I$ is removed.
In the last construction $A_{29}=0$ throughout.
Also $r+c_{21}\le3+d$ holds automatically. These choices
therefore have integral lifts by the [witness construction](inverse.py).
The total is $9+9+8+7+5+2=40$. This counts possibilities in the
integer model. Realization by homotopy groups is a separate question.

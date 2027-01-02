# Two finite tests for the unique witness of (28,3)

Work with the [standing hypotheses](../74-global/) and inclusive ordinary stages.
Let $A_j=\pi_{200}B_j$ and use $r_j$ for restriction through $j$.
The witness CSSCC requires $i_{18}=0$ and $c_{32}=1$. Neither bit is
evaluated here.

## The shorter test

Take one relative lift of $X_{15}[65]$ through 18, then take its
absolute image $x\in A_{18}$. The [full third kernel calculation](../58-grade15/)
gives existence and identifies $2x$ with the absolute image of the
terminal symbol $X_{18}[8]$ for **every** such lift. The kernel of
the map from this layer to the absolute group is exactly the incoming
image by the long exact sequence. Thus
$$
 i_{18}=1\iff 2x=0\iff x\text{ extends over } S^{200}\cup_2 e^{201}
                        \text{ in }B_{18}.
$$
The last step uses the cofiber sequence. The Moore extension is absolute,
even though the specified lift of its bottom is relative. No choice of
a lift to the infinite tower is required.

For a scalar implementation use the [eight input columns](../73-doubles/#two-fourth-columns).
Column seven is redundant. In particular test column three first, since a zero
fourth coefficient in degree 164 gives a nonzero column. If column three vanishes,
check columns 1, 2, 4, 5, 6 and 8 in the same presentation. A single
nonzero entry settles the extension affirmatively. A negative answer
requires the whole row to vanish. The symbolic relations currently
available do not give those values.

## Correcting the temporary half at 32

Take $a_4$ and the obstruction $\partial_{36}$ from the
[cut calculation](../74-theory/cuts.md#two-kinds-of-temporary-doubles).
On $A_{35}$ write $\alpha(x)=[8]\partial_{36}x$ and put
$$
 D=\{x\in A_{35}:r_{31}(2x)=0\},\qquad
 f(x)=r_{32}(2x)+\alpha(x)r_{32}(2a_4).
$$
Then $\dim_{\mathbb F_2} f(D)=c_{32}$. This is a test on a single
finite group with one obstruction bit. In particular, it does not
require an independent calculation of $i_{32}$.

Indeed, modulo the actual image and the terminal subgroup $K$,
the four representatives $a_1,\ldots,a_4$ span by the cut calculation.
Only $a_4$ has $\alpha=1$, and $\alpha$ vanishes on $K$ and on the
actual image. The doubles of the other three vanish through 32.
Also $r_{31}(2a_4)=0$. Thus $f$ on $D$ gives exactly the restrictions
through 32 of actual doubles vanishing through 31. Conversely any such
actual double is obtained by using its actual half on the cut. This proves
the formula by the definition of the leading doubling rank. It also
proves independence of the choice of $a_4$ among the indicated lifts
starting at 29, since $2F^{24}G=0$ and the other temporary corrections
have zero double through 32.

Equivalently set $V_j=\{r_{19}x:x\in A_{36},\ r_j(2x)=0\}$.
Then $c_{32}=\dim(V_{31}/V_{32})$. Indeed the image through 34 from
36 is actual by the [finite projection theorem](../51-tail/#consequences).
Any two actual halves agreeing through 19 have doubles agreeing
through 32 by [the product calculation at 21](e21edge.md).
Consequently $r_{19}x\mapsto r_{32}(2x)$ on $V_{31}$ is well-defined
with kernel $V_{32}$ and image $f(D)$.

## Conditional counts

Run `python3 -B math/75-h/paircut.py` at the root. The [checker](paircut.py)
counts distinct pairs after filtering witnesses. On the 99 witnesses of
[xicount.py](xicount.py) the counts are

| | $c_{32}=0$ | $c_{32}=1$ | Either |
|---|---:|---:|---:|
| $i_{18}=0$ | 14 | 11 | 18 |
| $i_{18}=1$ | 13 | 10 | 16 |
| Either | 16 | 13 | 20 |

The cells overlap after projecting to pairs. The older 105 witnesses
give 19 instead of 18 for $i_{18}=0$, since they retain an extra
witness for $(29,0)$. Neither calculation removes a pair unconditionally.

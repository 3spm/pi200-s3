# Two mixed third differential tests at the 200-stem

Work at 2, with the finite-source, primary, secondary and pairing hypotheses of [grade 26](../prime2-dec20/grade26.md). The chart labels here are the unreduced ones from the December 20 [chart library](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/chartcalc.py). Write $p_i$ for third differential variables and $q_i$ for second differential variables. The two tests give

$$
 p_{2226}+p_{2229}=p_{1316}+p_{1322},\qquad p_{2332}=q_{420}=0.
$$

These relations alone give no unconditional new rank on the 200-stem.

In a cell tuple the numbers are raw ordinary masks in ascending order of the absolute dimensions. The source filtration throughout the main tests is 16. A zero denotes the zero cochain on the indicated cell.

## A three-cell secondary calculation

Let $T=C_\eta\cup_f e^6$, with $f:S^5\to C_\eta$ projecting to $\nu$. Here $C_\eta$ has cells 0 and 2. Such a lift exists by $\eta\nu=0$, and is unique since $\pi_5^S=0$. Use bottom degree 187. For $D=d_2$, the signed equations of width 22 give the following three values in the group of bottom degree 186 and filtration 18

$$
\begin{aligned}
D_T(36,0,0)&=(0,0,218+262t),\\
D_T(0,8,0)&=(0,0,348),\\
D_T(32,48,0)&=(0,0,286).
\end{aligned}
$$

Here and below sums of masks mean binary XOR. These follow from 32 scalar identities using 5,024 distinct emitted relations. No value for the bit $t$ was used in computing them.

## A degree-two comparison on overlapping cells

Take

$$
 V_6=(S^0\vee S^2)\cup_{(\nu,\eta)}e^4\cup_{(0,\nu)}e^6 .
$$

Choose a coextension $a:S^2\to C_\eta$ of 2. By the classical Toda calculation $\langle\eta,2,\eta\rangle=2\nu\bmod4\nu$, write $a\eta=i(2u\nu)$ with $u$ odd, where $i$ includes the bottom sphere. Take the map to $T$ on the two bottom spheres to be $-2ui$ and $a$. It extends over the 4-cell by construction. Since $a\nu=2f$ by projection and $\pi_5^S=0$, extend it over the 6-cell with degree 2 there. Call the result $\psi_6$.

Take a lift $\beta:S^7\to S^2\cup_\nu e^6\subset V_6$ of $\eta$, possible by $\nu\eta=0$. The composite $\psi_6\beta$ projects to $2\eta=0$ on the top cell. It therefore lifts to $\pi_7 C_\eta$ and then to $\pi_7^S=\langle\sigma\rangle$, since $\pi_5^S=0$. Write the composite as $i k\sigma$. The coefficient $k$ is even. Both factors induce zero on mod-two cohomology, so the composite has Adams filtration at least two. If $k$ were odd, the map from the cone of $k\sigma$ to the cone of the composite would detect a nonzero $Sq^8$ on the bottom by pullback. Adjust $\beta$ by a multiple of the inclusion of $\sigma$ on the 0-cell of $V_6$ to kill this composite, possible since the bottom degree is $-2u$. Denote the adjusted map by $\beta'$. This gives a map

$$
 \psi:V=V_6\cup_{\beta'}e^8\longrightarrow T .
$$


The possible $Sq^8$ in $V$ is zero. Indeed, the cone of $\psi$ has cells $0,1,2,3,5,6,7,9$. Apply

$$
 Sq^4 Sq^5=Sq^9+Sq^8 Sq^1+Sq^7 Sq^2
$$

on degree 0. The left side vanishes because $Sq^5=Sq^1 Sq^4$ and degree 4 is absent. Both $Sq^9=Sq^1 Sq^8$ and $Sq^7 Sq^2=Sq^1 Sq^6 Sq^2$ vanish by the missing degree 8. Since the degree on the bottom is twice a unit, $Sq^1$ sends 0 to 1. Hence $Sq^8$ vanishes on degree 1, giving the claim.

The complete list of nonzero power-of-two squares in the cone of $\psi$ is

$$
\begin{array}{c|l}
 Sq^1&0\to1,\ 2\to3,\ 6\to7\\
 Sq^2&0\to2,\ 3\to5,\ 7\to9\\
 Sq^4&1\to5,\ 2\to6,\ 3\to7 .
\end{array}
$$

Precomposition by $\psi$ raises filtration by one. Its primary map sends the symbol $(36,0,0)$ to $(0,4,3,24,8)$ on $V$ with bottom degree 187. At bottom degree 186 and filtration 18 the two pure top symbols 218 and 262 on $T$ have the same nonzero image. Each gives the class represented by pure top 1 on $V$ at filtration 19.

Let $C=V/S^0$, with cells 2, 4, 6, 8, and use bottom degree 189. The width-18 signed equations, using 110 distinct rows in three scalar identities, give

$$
 D_C(4,2,24,8)=0 .
$$

The quotient of $C$ by its 2-cell has the 4-cell as a sphere summand. Indeed the last attaching map comes from the 2- and 6-cell subcomplex after the bottom adjustment has been collapsed. Consequently $D_C(0,1,0,0)=0$ by the ordinary $D$ on $U(191,17)[1]$. Adding gives $D_C(4,3,24,8)=0$, which pulls back to zero on $V$. Naturality forces $1+t=0$. Thus

$$
                         D_T(36,8,0)=(0,0,128).
$$


## The third differential

Write $A$ for the wedge of $C_\eta$ in dimensions 187, 189 with either a sphere in dimension 199 or a Moore pair in dimensions 198, 199. Take a map $\chi:C_\sigma(200)\to A$ with the domain cells in 192 and 200. The first component is the extension of the lift of $\nu$ to $C_\eta$. The obstruction after composition with $\sigma$ projects to $\nu\sigma=0$, then lies in the image of $\pi_{12}^S=0$. For the second component use the pinch onto 200 followed by $\eta$, or its coextension into the Moore pair, respectively. The cofiber $W$ contains $T$ on its first three cells, 187, 189, 193. Its extra power-of-two squares are $Sq^8:193\to201$, $Sq^2:199\to201$, and, for the Moore case, $Sq^1:198\to199$.

Use the following symbols, with zero on all unspecified cells of $W$.

| second summand | 187 | 189 | 198 | 199 | raw $C_\eta$ | $D_T$ on 192 |
|---|---:|---:|---:|---:|---:|---:|
| sphere | 36 | 8 | absent | 97 | 36872 | 128 |
| Moore | 32 | 48 | 0 | 96 | 32816 | 286 |

Each cochain is a first cycle on $W$, and its restriction $x$ to $A$ is a second cycle. Use the three-page relative interval argument of grade 26, §1, with connecting map $\delta=\chi^*$ on the primary page. In this form the first-page complex on $A$ can have a nonzero differential. Fix the displayed raw cycle representing $x$. A representative through filtration 18 with this leading symbol exists because $Dx=0$. The lift on $W$ through 17 already agrees on the leading layer by construction. A difference at layer 17 can be corrected by lifting that single layer across the cell splitting. This is the only point where agreement on first representatives is needed in the relative interval proof. Thus, if $w$ is the chosen lift and $v$ maps to $D_Ww$ from $C_\sigma(200,18)$, then

$$
            D_\sigma v=\delta(d_3x)\pmod{\delta D A(17)} .
$$

The displayed modulus vanishes for both wedges.

By restriction to $T$, the bottom of $v$ equals the last column of the table modulo the image of the primary connecting map out of $C_\eta$ at filtration 17. That image lifts to $\delta A(17)$, so subtracting such a lift permits the bottom to be chosen exactly as in the table. The top does not affect the calculation below.

On $C_\sigma(199,20)$ use the parity of the two top coordinates 2 and 4. This is well-defined because the primary top image is spanned by 6. It vanishes on $D_\sigma$ of every pure top symbol at $(200,18)$. The chart gives

$$
\begin{array}{c|cc}
 &\text{parity on }\delta d_3 x&\text{parity on }D_\sigma v\\
\text{sphere}&p_{1316}+p_{1322}+p_{2225}+p_{2226}+p_{2229}&0\\
\text{Moore}&p_{2332}&q_{420}.
\end{array}
$$

Finally the third differential from $U(198,19)$ has only the column $2\mapsto2$, and its target has no second boundaries. The coefficient of mask 2 in $d_3 U(199,16)[97]$ is $p_{2225}$, with no second-boundary ambiguity. Hence $d_3^2=0$ gives $p_{2225}=0$.

For a direct determination of $q_{420}$ in the same unreduced chart take the dual mixed map from $C_\eta(198)$ into $C_\sigma(193)$. Its bottom component lifts $\nu$, possible because $\sigma\nu=0$. The extension over $\eta$ follows from $\nu\eta=0$ and $\pi_{12}^S=0$. Its cofiber has cells 0, 8, 12, 14 with the successive squares $Sq^8,Sq^4,Sq^2$. It sends $C_\sigma(193,19)[32]$ to zero on the second page. The second differential of this input is $q_{420}[1]$ at $C_\sigma(192,21)$, and the same primary map sends that unit to the nonzero mask 2 at $C_\eta(197,22)$. Commutation with the second differential therefore gives $q_{420}=0$.

## Files

For a compact check of the new signed identities against the saved subsets, use `python3 -B rows.py`. The scripts use the supplied December 20 tree as a library. The signed calculations use its band data, Cartan minimization, and signed equation engine. The functions in [third.py](third.py) convert Steenrod actions to Milnor masks and compute just the indicated new chart relations. In [secondary.py](secondary.py), cell labels are shifted by 4 on entry to the existing minimizer and shifted back on output. The signed calculations use bottom stem windows 171 through 198 and 175 through 195, respectively.

~~~sh
python3 -B secondary.py PATH_TO_bounds_20261220/proofs OUTPUT_DIRECTORY
python3 -B third.py PATH_TO_bounds_20261220
~~~

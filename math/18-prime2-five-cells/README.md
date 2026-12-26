# A five-cell comparison for the degree-187 differential

Use the finite-source and filtered comparison hypotheses of [grade 26](../prime2-dec20/grade26.md) and the unreduced chart of the [mixed tests](../14-prime2-mixed-tests/). The new identities are

$$
p_{1322}=p_{11222}=p_{727},\qquad
p_{2226}+p_{2229}=p_{1316}+p_{727}.
$$

The second equality follows from the first and the mixed tests. Neither value of the common bit is assumed here.

Write $D=d_2$. The cell in degree $d$ of a complex at base $n$ contributes $U(n+d,s)$. As usual, two-cell groups are indexed by top degree. All masks are decimal and the sums of masks are binary XOR. Write $Q_j[m]$ for the degree-$j$ operation paired with Milnor dual mask $m$, omitting $[1]$ for a single power-of-two square.

## The five cells

Write Y=Cν with bottom inclusion i. Let b:Σ⁵M→Y lift the extension
barη:Σ⁵M→S⁴ of η, as in [grade 26, §2](../prime2-dec20/grade26.md#2-construction-of-the-finite-spectrum).
Put α=b i_M:S⁵→Y. Take t:S⁷→Σ⁵M a coextension of η and set g=bt.
Thus g has filtration at least two and projects to ±2ν on S⁴ by
the bracket ⟨η,2,η⟩, with sign arbitrary.

We need β=g+e iσ with αν+βη=0.
The same low brackets as grade26 give αν=i(ε+ησ) and
gη in i(ε+⟨ησ⟩). For the latter, map C(ν²)→Y by the identity
on the bottom and ν on the upper quotient. Lift degree two to a
map S⁷→C(ν²). Composing this lift with η gives the inclusion
of a member of ⟨ν²,2,η⟩ by definition. Its image in Y differs
from gη by i times a multiple of ση since their precompositions
before η agree on projection to S⁴, up to sign. Thus for some
e in {0,1} the choice β=g+e iσ works.

Let A=Y∪α e⁶∪β e⁸ with the two cells attached separately.
Lift the pair (ν,η) on the upper quotient to λ:S⁹→A
and form its mapping cone. The power-of-two squares are

* Sq⁴ from 0 to 4 and 6 to 10,
* Sq² from 4 to 6 and 8 to 10,
* Sq⁸ from 0 to 8 with coefficient e.

There is no Sq⁴ from 4 to 8 since 2ν is even, and no Sq² from 6
to 8 by construction. On the 0-cell the Adem relations give $Sq^4 Sq^2 Sq^4=Sq^{10}=Sq^2 Sq^8$. The left side is nonzero, so $e=1$.

## Comparing two ordinary cone obstructions

Take $x=4$ in $U(178,15)$. In both $Y=C_\nu$ and $C_\sigma$ this class on the bottom, with zero on the top, is a second cycle. Write $p=p_{727}$. The unreduced third columns are

| Source | Input | Third differential | Second boundaries |
|---|---:|---|---|
| $C_\nu(182,15)$ | 64 | $258p$ | $\langle4\rangle$ |
| $C_\sigma(186,15)$ | 128 | $2048p+p_{11222}+16p_{11223}+32p_{11224}$ | $\langle4\rangle$ |

Use the dual map $C_\eta\to C_\sigma$ from [the mixed tests](../14-prime2-mixed-tests/#the-third-differential). Its cone has consecutive squares of degrees $8,4,2$. On the second page the image of input 128 in $C_\eta(191,16)$ is zero. On the target it takes $1,4,16,32,2048$ respectively to $1,0,0,0,1$ in $C_\eta(190,19)$. This latter group has no second boundaries. Naturality therefore gives $p_{11222}=p$.

The top widths in the two output groups are 3 and 6. Thus both columns specify the same bottom $32p$ at $U(177,18)$, and the second one specifies the bit of weight 1 on the 8-cell as $p$. These readings survive all first-boundary changes. In particular the columns of $\sigma$ on $U(178,17)$ are $(0,14,8,0)$.

The partial representatives can be taken with a common bottom through
filtration 17. Indeed their restrictions differ through filtration 16
by z in U(178,16). By the equality of the two prescribed bottom
obstructions Dz=0. The columns of D here are (38,0,0), while
the σ columns are (16,0,0). Hence σz=0. The difference, including
any correction at 17, extends over Cσ through 17 with zero symbol at 15.
Adding this extension matches the Y restriction and leaves the readings
of the second row unchanged, since any change to the third column lies in the second boundary space.

## Replacing the 8-cell attachment

Pull the partial representative on Y along b. Its primary value in
the Moore pair, on cells 5 and 6, is

$$
(Q_6[5]x,Q_7[15]x)=(0,0),
$$

from the module with edges 0→4→6→7 of degrees 4,2,1.
Consequently this composite starts in filtration at least 17.
Precomposition with t raises filtration once more. From the Moore
pair at 17 to U(185,18) the columns for t are

* Q₃[2] on U(183,17) gives (2,32,40,0,4,8,0,0,0),
* Q₂ on U(184,17) gives (16,0,0,32).

They miss bit 1. This shows that replacing iσ by β in the attachment
of the 8-cell permits the same lift through 17 and changes no bit 1 at
18. Equivalently, first attach two separate 8-cells along iσ and g,
then pull back to their sum. The g-cell null through 17 is given by
the filtration estimate. Its obstruction at 18 has the preceding
primary columns. The common Y component is unchanged.

## The last obstruction

On A take the first symbol x on the bottom and zero on all other
cells. Its first differential is zero. The connecting primary along
λ sends it to Q₁₀[5]x=4 in U(187,16). On the subcomplex
E=Y∪β e⁸ we have the partial lift through 17 just constructed.
Extend it over the remaining 6-cell through 16, possible by the
vanishing first differential. Its obstruction at 17 is pure 6-cell,
say u in U(183,17). Since D U(187,16)[4]=0, naturality gives νu=0.

For clarity, take the two-layer connecting obstruction at 17 and 18.
Subtract the pullback of a two-layer representative of $u$ along the pinch to the 6-cell. Such a representative exists because the ordinary first differential vanishes.
The remainder starts at 18. Its symbol r restricts on E to the
obstruction computed above, up to first boundaries. In particular
the bit of weight 1 in $r_8$ equals $p$. For the original pure 6-cell part the only possible
trailing contribution along λ is the hidden ν on u. The ν columns
on U(183,17) are (0,16,2,0,0,0,0,0,0). For kernel units
1,8,16,32,64,128,256 the Cν(187,17) bottom inputs are respectively
256,2048,4096,8192,16384,32768,65536. Their second differentials
are 16,16,0,3072,0,0,0. No top block meets bit 32, and
ν U(183,18)=⟨8,64⟩ does not either. This use of the cone applies
also to a u with nonzero lower D.

On the trailing symbol r the connecting primary to U(186,19) is

$$
Q_{10}[5]r_0+Q_6[4]r_4+Q_4 r_6+Q_2 r_8 .
$$

Here $r_0=32p$, and $Q_{10}[5](32)=1$. The next three lists of columns are
(0,1,0), (8,64,0,0,0), (32,64,64,0,0,0).
Thus the test [32] sees exactly the prescribed bit 1 of r₈.
The third differential in question is independent of the lift of its
leading symbol because the second boundaries at U(186,19) are ⟨64⟩.

The third column of $U(187,16)[4]$ is $8p_{1316}+32p_{1322}$. We have thus proved $p_{1322}=p$.

## Numerical check

The [column calculation](columns.py) takes the archived directory [bounds_20261220](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify/bounds_20261220) as its only argument. It computes the Milnor masks, columns, and boundary spaces used above with all free chart bits retained.

# Two independent third differentials from filtration 21

**Result.** Under the inherited tower and finite-source comparison hypotheses,

$$
d_3 U(200,21)[1]=8,\qquad d_3 U(200,21)[32]=16\pmod{\langle4\rangle}.
$$

This fixes $p_{2152}=1$ in the joint chart and removes **25 of 812** candidate pairs. The new region contains 787 pairs. In particular

$$
a+b\le57,\qquad a+2b\le59,\qquad a+3b\le78,\qquad 3b-a\le57.
$$

The bound $b\le22$ stays in place. The new range at 22 is $9\le a\le12$.

We use the [ordinary and signed chart assumptions](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/batch_20261215/transfer/PROOF.md), the [finite-source comparison](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/bockstein_20261214/right_agent/right_source.md) for the suspended sources below and the diagonal tensor and secondary comparison as in [the filtration 26 calculation](grade26.md). As there, the computer checks verify the finite algebra under these geometric premises. All groups here are at 2. Masks start at 1, with addition by XOR. Use $D=d_2$. The indices of the sphere and two-cell charts give respectively the sphere degree and the top degree. The four-cell chart uses the **bottom** degree.

## 1. A small source and its restriction

Let $M=S/2$ have cells in degrees 0 and 1. Attach a 3-cell along a lift of the stable Hopf map $\eta:S^2\to S^1$ through the top pinch of M. It exists since $2\eta=0$. Attach a 7-cell to the resulting complex along a lift of $\nu:S^6\to S^3$ through the 3-cell pinch. The obstruction lies in $\pi_5 M=0$ by $\pi_4^S=\pi_5^S=0$. See the [low stable stems](https://strickland1.org/research/stableintro.pdf#page=3). Denote this finite spectrum by F. The suspensions here lie well within the stable range of these attachments. The only nonzero squares of power-of-two degree are

$$
0\xrightarrow{Sq^1}1\xrightarrow{Sq^2}3\xrightarrow{Sq^4}7
$$

by restriction, passage to subquotients and the Hopf invariants. There are no other gaps of power-of-two degree. Write $F(n,s)$ for its second page at bottom degree n and filtration s, so restriction to M lands in $M(n+1,s)$.

In a tuple below the coordinates refer to cells in order $0,1,3,7$, each expressed in the ordinary chart for the corresponding degree. The [four-cell computation](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/twentyone/four.py) gives inputs

$$
w=(4,3,0,0)\in F(197,20),\qquad u=(12,0,0,0)\in F(172,23).
$$

For a single bit $t\in\mathbb F_2$, it proves

$$
Dw=t(0,0,0,2),\qquad
 [4]_{\rm mask}Du=t .
$$

Here the second expression is the coefficient of the **third** vector in the following ordered basis for $F(171,25)$

$$
(0,0,1,0),\ (8,4,0,0),\ (8,8,0,0),\ (1,0,0,0).
$$

For clarity the input masks of w and u in the minimized bases are 2 and 64, and these two output masks are 2 and 4, respectively. The solver proves equality of the two entries and vanishing of the other six entries of Dw. This uses 838 distinct rows of the 20,781 secondary relations. The proof does not require choosing values for the other free secondary entries.

Restrict u to $M(173,23)$. Its raw mask is $12\cdot2^5=384$, with the top bits first. Its second differential vanishes by the [joint chart check](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/twentyone/check.py). In $M(172,25)$ top bit 8 is independent of the primary boundaries. Of the four displayed vectors only the third has this bit. Naturality forces $t=0$, so $Dw=0$.

## 2. Why the third image must vanish after restriction

For any map of source spectra inducing restriction $\rho$, a second cycle w has

$$
d_3(\rho w)\in \mathrm{im}(\rho:E_2\to E_2)+\mathrm{im}D
$$

in the target bidegree. Indeed, choose a second cycle representing the third image of w and use naturality on the third page. This also applies when w is a second boundary.

Here $\rho w$ has mask $3+4\cdot2^2=19$ in $M(198,20)$. The chart gives

$$
d_3M(198,20)[19]=(1+p_{2152})\,8\ \in M(197,23).
$$

There are no incoming second boundaries there. A full basis at $F(196,23)$ consists of

$$
(0,0,0,2),\ (0,0,0,4),\ (2,0,0,0),\ (4,0,0,0).
$$

All four restrict with top bit 8 zero, and the primary indeterminacy misses this bit. This proves $p_{2152}=1$.

There is also a direct obstruction check. The connecting image of top 8 for the inclusion of M in F is in the $\nu$ cofiber with top degree 202 at filtration 24. Its bottom is zero and its top is 96, computed by mask 4 of the degree-six Milnor block. The entire primary ambiguity from $U(199,23)$ by $Sq^4$ vanishes. Thus this top 8 cannot lift.

## 3. Rank and bookkeeping

With the same parameter still symbolic, the [chart](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/chartcalc.py) gives

$$
D[1]=D[32]=0,\quad d_3[1]=8,\quad d_3[32]=16p_{2152}
$$

from $U(200,21)$, with second boundary space $\langle4\rangle$ in $U(199,24)$. Hence the rank is at least two. Only one of these directions was charged in the [previous ledger](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/batch_20261215/transfer/jumps.md). This gives $z_{21}\ge1$.

The extra direction 16 at $Y_{24}$ cannot consume a counted comparison test. The full primary R image there is $\langle8,17\rangle$, whose sum with the paid space $\langle4,8\rangle$ misses 16. No retained hidden test ends at 24. The test starting at 24 ends at 25. For each target cutoff $u\ge23$ the ledger includes $z_{21}$ among possible losses. For $u=23$ this third image has not arrived. For $u\ge24$ one may process it before any other extra rank, losing no comparison test. In either case subtract one from that allowance. The separate reserved rank from filtration 24 has a different target and remains available for the same argument starting at cutoff 26. This reserves one outgoing rank only once in the length ledger. The second use is to prevent counting it as an additional loss in the comparison tests.

The [integer verifier](../../data/baseline_787/bounds.py) checks the updated inequalities and rows of [the pair list](../../data/baseline_787/allowed.csv). The [25 exclusions](../../data/baseline_787/newly-excluded.csv) are relative to [the immediately preceding 812](../../data/baseline_787/previous812.csv).

## 4. Independent finite checks

In the unpacked directory run

    python3 -B proofs/twentyone/check.py
    python3 -B proofs/twentyone/four.py
    python3 -B bounds.py

The second command compiles the included secondary engine with a C++17 compiler. Starting from the compressed admissible-word data at levels 9 to 32, it checks the Steenrod action and constructs the tensor differential by the Cartan formula, contracts the scalar pairs, checks the truncated square, and computes the raw cochain representatives. The band has 3,468 minimal generators, suspension indices 170 through 197, filtrations 11 through 31 and operation width 17. Operations before tensoring can have degree up to 24. The calculation retains only relations supported inside the band. As in [the three-cell calculation](joint24.md), omitted ordinary generators above degree 204 have suspension index at least 198, and the only omission at 198 is a top-cell cochain which cannot contribute a primary boundary at 197. The seven secondary claims are checked by summing explicit subsets of the generated relations. To compare the input against the original primary data, an optional command is

    python3 -B proofs/twentyone/regenerate.py PATH_TO_PRIMARY_DIRECTORY

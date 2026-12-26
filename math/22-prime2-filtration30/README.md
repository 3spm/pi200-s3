# The remaining third column at filtration 30

Use the assumptions and conventions of [grade 26](../prime2-dec20/grade26.md) and [the five-cell calculation](../18-prime2-five-cells/). In the unreduced December 20 parameters the new conclusion is
$$
                p_{2378}=p_{7036}=0.
$$
In particular the ordinary third differential out of $U(200,30)$ has rank exactly one. No extra rank is charged for this conclusion.

## From six cells to the Moore column

Let $L$ have cells $0,8,12$ with the 8-cell attached by $\sigma$ and the 12-cell attached by a lift of $\nu$ on the quotient. This exists since $\sigma\nu=0$. Take $W=M\wedge L$, where $M=S/2$, and $V=W/M=\Sigma^8 M\wedge C_\nu$. Use bottom degree 189. Write coordinates in ascending order of the cells, and for two-cell charts use top-degree indexing with lower bits belonging to the top cell. The squares of power-of-two degree follow from Cartan. The first-page connecting map from the Moore pair has the following nonzero Milnor masks by source and destination cell in $W$:
$$
 (0,8):1,\quad (0,9):1,\quad (0,12):17,\quad(0,13):17,
 \quad(1,9):1,\quad (1,13):17 .
$$

Take $x=(1,1)$, mask 17 in $M(190,28)$. This second cycle extends by zero on the other cells to a first cycle $w$ on $W$. Its third differential in the Moore chart is
$$
   p_{7036}[9]+p_{7037}[2]+p_{1085}[128]
                    \pmod{\langle16,32\rangle}
$$
in $M(189,31)$. The primary connecting map on 9 gives just mask 4 on cell 13, in $U(200,32)$. It vanishes on the other four vectors 2, 128, 16, 32. The two coordinates of weights 1 and 4 on this cell are well-defined on the second page of $V$. All incoming primary columns to that cell vanish, from cells 8, 9 and 12 respectively.

By the three-page test of grade 26, in its two-cell form from the mixed tests, take $v$ on $V$ in bottom degree 188, filtration 30 lifting $d_2w$. Then $d_2v$ is the connecting image of the displayed third differential. The formula has no ambiguity because the connecting map kills the second boundaries.

The component of $v$ on cell 8 vanishes. Restrict $w$ to the subcomplex on cells 0 and 8. This is the bottom-only cochain 1 on $C_\sigma$, with zero second differential, and the primary $\sigma$-map on $U(189,29)$ vanishes. Hence cell 8 must be literally zero. Every such $v$ is a sum of pullbacks from the pair on cells 9,13 and the pair on cells 12,13. Indeed both pinches exist by the smash construction, and all the $\nu$ columns at $U(197,30)$ and doubling columns at $U(200,30)$ are zero. Thus one may take arbitrary cochains on the indicated pairs.

On the 9,13 pair with just a bottom symbol, the five top outputs of the second differential are $8,8,64,0,64$. On the 12,13 pair, $M(201,30)$, every second column has equal coordinates of weights 1 and 4 on the top cell, including all possible coefficient changes. Thus $d_2v$ has equal coordinates there. Its prescribed value gives $p_{7036}=0$.

## Passage to the ordinary row

Use the five cells in degrees 0,4,6,8,10 of the five-cell calculation, shifted to start at 191. Write $A$ for the first four cells and $Y=C_\nu$ for the first two. The bottom cochain 16 at filtration 29 extends by zero to a first cycle on $A$. Its primary image under the last attachment $\lambda:S^{200}\to A$ is $Q_{10}[5](16)=1$. On $Y$ the input has mask 256, is a second cycle and has third column
$$
          p_{7036}[5]+p_{7037}[2]
                         \pmod{\langle8,292,64,32\rangle}.
$$

Take its lift on $Y$ through 31 and a lift on $A$ through 30 agreeing on $Y$ through 30. The lift through 30 can be matched by adding a single layer on the extra cells or lifting a single layer from $Y$ on the cell splitting. The two-layer obstruction on $A$ at 31 and 32 starts with a symbol supported on cells 6 and 8, say $u_6,u_8$. The quotient by $Y$ is a wedge. Subtract from this obstruction the two pinched two-layer representatives of those symbols. The remainder starts at 32, and its restriction to $Y$ gives the displayed third column modulo first and second boundaries.

Pulling back along $\lambda$ raises filtration once. The pinched contributions have zero primary, and their trailing contributions are the hidden $\nu$ and $\eta$ columns respectively, since the projections of the attaching map to cells 6 and 8 are those two classes. The columns are
$$
  (36,8,0,8,0,32),\qquad(0,8,48,0,32,32).
$$
These miss both weights 1 and 2 even for symbols with nonzero second differential. Also the corresponding primary columns at filtration 32 are zero. These computations use the two-layer obstruction comparison of the five-cell calculation. The remainder at 32 thus contributes to these two coordinates through $Q_{10}[5]$ on the bottom and $Q_6[4]$ on the 4-cell. On masks $5,2,8,292,64,32$ the sums give respectively $5,2,8,36,0,32$.

Consequently the ordinary third differential of mask 1 at $U(200,30)$ has coordinate of weight 1 equal to $p_{7036}$, proving the assertion since its only second-boundary ambiguity is 8. The coordinate of weight 2 is $p_{7037}$.

Explicitly, on the six second-cycle masks $1,2,4,16,32,64$ the unreduced ordinary chart gives
$$
  7p_{2378}+2p_{2282},\quad 2,\quad 0,\quad 0,\quad 0,\quad 0
$$
modulo 8. Thus $p_{2282}=p_{7037}$ and $1+p_{7037}\cdot 2$ is a third cycle. The numerical check in [p2378.py](p2378.py) takes the bounds_20261220 directory as its argument, using the coaction library from the mixed tests.

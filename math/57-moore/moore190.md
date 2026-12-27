# The second coefficient in degree 190

Use the [Moore comparison](README.md) $L$ and add $t$ times the comparison given by the pinch. Denote the resulting morphism by $G$. With the same convention of writing the top first, the primary calculation gives
$$
  G U(190,13)[4]=(12,12),\qquad G U(190,13)[8]=0.
$$
The bottom component of $G$ vanishes on all of $U(189,17)$. The incoming primary doubling operation on the top at $M(190,13)$ is zero, so both displayed symbols can be used as written.

Let $1+q_2$ be the coefficient of $U(189,15)[64]$ in the second column of $U(190,13)[4]$, as in the [ordinary chart](../45-no15/ordinary.txt). The [signed calculation](q2.hpp) gives an ordinary class lifting through 16 with symbol
$$
               x=U(190,13)[4+(1+q_2)8].
$$
Indeed the two units have the same pair of possible outputs, mask 64 in grade 15 and mask 8 in grade 16. Each of these outputs has coefficient $1+q_2$ on unit 4 and coefficient one on unit 8. All these intervals are direct.

It follows that $(12,12)$ lifts through 16 in the Moore tower. Moreover we can choose the lift so that its obstruction at 17 has bottom zero. Indeed $d_4 Gx=G d_4x$ has a representative with bottom zero. As in the [transfer at 21](../55-joint21/power.md), any difference between the obstruction and this chosen representative is an earlier boundary. An incoming differential of length $j<4$ to grade 17 is realized by changing the lift from grade $17-j$ onwards. These changes preserve the symbol at 13, also when this symbol has already become a boundary.

Denote by $c$ the coefficient of unit 2 on the bottom $U(189,14)$ of such a lift. This is a common correction for the two readings below. On restricting to the bottom, the grade-14 unit has no primary predecessor among the specified grade-13 units. For both projections, each interval from a specified input to the tested outputs is direct or empty. Thus in the [common diagram](../42-two-obstructions/#why-the-tests-apply-to-a-lift) the same grade-14 choice is used before restriction and afterwards.

Read the top obstruction at grade 15 on mask 64. The top units $4,8$ contribute $(1+q_2)+1=q_2$. The bottom units $4,8$ have zero primary and secondary doubling entries here. The only further contribution is $c$ from the primary doubling operation. Thus
$$
                         q_2+c=0 .
$$
Now restrict the same lift to the bottom sphere. Test its obstruction in $U(188,17)$ by the dot product with mask $4+16$. Every scalar entry to earlier grades from the chosen inputs and later corrections is zero. On this test the only contributions come from $U(189,13)[4]$ and $U(189,14)[2]$, each with coefficient $p_{1011}+p_{1012}$. The two rows are direct or empty for each input. In particular no grade-15 change can alter their sum. Thus
$$
               0=(1+c)(p_{1011}+p_{1012})=1+c
$$
by the [degree-73 comparison](../31-prime2-degree73/). This proves $q_2=1$.

## A third column in degree 199

Write $T_s=U(198,s)$ and $Y_s=U(199,s)$. The same primary test gives
$$
          GY_{13}[2]=(2+16u,1),\qquad GT_{16}[32]=0
$$
for some $u$. The possible primary ambiguity on the top at grade 13 is contained in mask 16.

The ordinary third column of $Y_{13}[2]$ is supported on $T_{16}[32]$, say with coefficient $r$. Unit 16 has zero third column. Both pass their second obstruction. Apply $G$ and read the top obstruction at grade 16 on mask 32. The bottom $T_{13}[1]$ has no earlier obstructions and its direct doubling contribution to this bit vanishes. Each later correction to this bit is zero except from $Y_{14}[1]$ by the ordinary second entry or $T_{14}[1]$ by the secondary doubling entry. Both coefficients equal the already vanishing $q_5$. All intervals used in this test are empty or direct. The top bit thus reads $r$, whereas $G$ annihilates the ordinary output. This proves $r=0$.

## The third coefficient in degree 202

Let $e$ be the coefficient of $Sq^2$ on the direct interval from $U(201,13)[4]$ to $U(202,16)[2]$. The final three signed tests give
$$
   p_{2409}+p_{2499}+(1+q_2)+e+r=0,
$$
together with direct scalar entries $1+e$ and $1+q_2$ from $U(205,13)[4]$ and $U(205,14)[1]$ respectively to $U(204,16)[16]$. In the first equality the two $p$ terms are read on their respective ordinary third columns at $U(201,15)[2]$ and $U(202,14)[2]$. It follows that $e=p_{2499}$. This identifies an entry in the common signed gauge. Further corrections would have to be controlled to read it on a homotopy class.

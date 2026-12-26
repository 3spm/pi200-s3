# Comparing the two bits by interchanging Moore factors

Under the stable hypotheses of [the detector](detector.md) and the project's ordinary and mixed chart hypotheses, we have
$$
 p_{5518}=p_{2099}.
$$
Use the filtered comparison $q:U(n,s)\to M(n-4,s-1)$ also on Moore sources, with its aligned primary matrix as in the archive's `batch_20261215/fiber/v17.md`. Here $M$ denotes the stable Moore target. Put $P_n=\Sigma^n M$. For the stable tower on $P_n$ at filtration $s$ use cochains
$$
 (a,b)\in M(n,s)\oplus M(n+1,s)
$$
in bottom, top order. The first cycle condition is $h_0a=0$ and the top is taken modulo incoming $h_0$. Write $H_{d,t}$ for the primary coefficient of operation degree $d$ tested by mask $t$ in the ordered Milnor basis. Thus $h_0=H_{1,1}$ and $\eta=H_{2,1}$ on these pages.

## The symmetric input

On $P_{193}$ at 12 take $\chi=(1,4)$. It is a first cycle. In the calculation on $Y$ in [the detector](detector.md), restrict to the bottom Moore pair. It gives $D_2(1,0)=(0,1024)$. The calculation on the lower sphere of $Q^+$ gives $D_2 M(194,12)[4]=1024$. Hence $D_2\chi=0$.

By duality $F(P_n,M)\simeq\Sigma^{-n-1}M\wedge M$. Interchanging the two factors preserves the stable Adams filtration and commutes with $d_3$. Indeed, when the target tower is formed by smashing with powers of the unit fiber, dualizing the finite source leaves both Moore factors outside these powers.

In the sphere resolution tensored with the two Moore factors the middle positions at the input have sphere stem 193. A label on the bottom of the source and the lower cell of the target is interchanged with the same label on the top of the source and the upper cell of the target. At $(193,12)$ the Lin sphere label 376 is retained in both positions, giving masks 1 and 4. The class $\chi$ is their sum and is invariant. At the third target, on $P_{192}$ at 15, the sphere label 378 in $(192,15)$ is retained in both positions with masks 2 and 32.

Here is the coordinate justification. In the diagonal tensor model a single middle cochain on one of these labels is a first cycle since sphere $h_0$ kills the label. The only step from a middle position to the remaining outer position has degree one. Both coefficient tests annihilate first boundaries since the corresponding row of the preceding sphere $h_0$ is zero. When minimizing the target resolution, one quotients by free pairs $(b,db)$ with $b$ a discarded lower generator, as in the archive's `work/baer/moore.cc`. Each of the two input cochains vanishes on all discarded lower generators, and on their differentials by the cycle condition. Thus it factors through the quotient. Conversely, pulling a cochain on the minimized resolution back to the tensor resolution gives its literal values on retained generators. This justifies reading the two target coefficients by the interchange as well.

Let $(a,b)$ represent $d_3\chi$. The two target tests descend past second boundaries, as checked below. Symmetry gives
$$
 [32]b=[2]a .                                                    \tag{1}
$$
By bottom restriction $a=d_3 M(193,12)[1]$, whose chart has no second boundaries and permits support only on $2,8,64,128,512$. Their $h_0$ images are $0,16,0,0,0$. Thus the first cycle condition removes 8.

## Two uses of the Hopf map

The coextension $S^{n+2}\to P_n$ of $\eta$ acts by
$$
 (u,v)\longmapsto H_{3,2}u+\eta v .
$$
The extension $P_{n+1}\to S^n$ of $\eta$ acts by
$$
 u\longmapsto (\eta u,H_{3,3}u).
$$
Both exist because $2\eta=0$. Their first actions follow by applying the primary matrices to the cofibers. The consecutive squares are $Sq^1$ then $Sq^2$ for the coextension and $Sq^2$ then $Sq^1$ for the extension. In degree three these give respectively the test dual to $\xi_2$ and the sum of the tests dual to $\xi_1^3$ and $\xi_2$. These are filtration-one maps in the stable Adams pairing, so their actions commute with $d_3$.

The coextension takes $\chi$ to $M(195,13)[16]$. On $(a,b)$ the test 1024 kills $H_{3,2}a$ and reads bit 32 of $b$ through $\eta$. Thus $p_{5518}=[32]b$. The extension takes $M(193,12)[1]$ to $(8,0)$ on $P_{194}$ at 13. On its third target, test the top by 1024. On the allowed support of $a$ this reads $[2]a$ through $H_{3,3}$. By (1) this is again $p_{5518}$.

## Boundary checks

Bottom bit 2 of $(a,b)$ kills second boundaries by bottom restriction. The two top tests used above have the following possible incoming second sources, with all allowed bottom masks spanned by the list.

| Tested top | Bottom of incoming source | Top of incoming source | Basis of bottom $h_0$-kernel |
|---|---|---|---|
| $[32]$ at $M(193,15)$ | $M(193,13)$ | $M(194,13)$ | $1,2,4,8,16,32$ |
| $[1024]$ at $M(194,16)$ | $M(194,14)$ | $M(195,14)$ | $1,2,4,8,48,80$ |

Each top test kills incoming $h_0$ and the full sphere-source second boundaries in the Moore chart. On each listed bottom input with zero top the tested degree-one signed entry is zero and has no primary two-arrow path. The [two-null formula](corrections.md) therefore gives zero even on the two sums. This proves both tests are defined on third pages.

## Passage to the ordinary chart

Take the ordinary Moore-source class with top degree 199 at filtration 14 and raw mask 4353 (top 1 and bottom 17). It is a second cycle. Its third differential has no second boundary ambiguity and equals
$$
 34p_{7292}+4p_{7293}+8(p_{1966}+p_{7167})+
 7344p_{2093}+256p_{2094}+8192p_{2099}.
$$
For an ordinary input with bottom $u$ and top $v$, the primary comparison on the pair is $(q_0 u,q_0 v+q_1u)$ with $q_1$ the $Sq^1$ coefficient. Use the already established vanishing of primary parameter 1983 from the filtration-17 proof. On 4353 the top contributions are 16 and 16 and the bottom is 8. Thus the image is precisely $(8,0)$ above. On the displayed third target masks every pair is zero except on 8192, which gives $(0,1024)$. The top test now gives $p_{2099}=p_{5518}$ by naturality.

Run `python3 -B swap.py PATH` with the unpacked `archive/pre-simplify` checkout as PATH. The script reads the two Lin label pairs and their $h_0$ matrices, checks the 12 signed entries using 6,110 triangular equations, and makes the indicated chart and comparison queries. The two second differentials giving $D_2\chi=0$ were checked in `detector.py`.

# Vanishing of the third differential from filtration 13

Use the signed, split ordinary tower and compatible finite-source hypotheses of the filtration-17 cone proof and the comparison at filtration 16. Write $K(N)$ for the mod-two Moore source with top dimension $N$. A mask on $K(N)$ has top bits first, followed by bottom bits. The conclusion is

$$
d_3 U(201,13)=0,\qquad \delta=p_{2389}=0.
$$

This conclusion concerns the third page only.

Let $E$ be precomposition with an extension of $\eta$ over the Moore source. Its primary shift is $(+2,+1)$. The cone of this extension has cells in relative degrees $0,2,3$. The coefficients from the lowest cell to the two higher ones are dual to $\xi_1^2$ and $\xi_1^3+\xi_2$. Indeed the degree-three functional evaluates to one on $Sq^1Sq^2$ and zero on $Sq^2Sq^1$, by the two attachments and the gap in degree one.

Take $u=1$ at $U(201,13)$. Choose a representative through layer 15, which exists since $d_2u=0$. Its obstruction $z$ in layer 16 is $2\delta$ modulo the line 4, in ordinary masks. The other units have zero third differential by the filtration-16 calculation.

The primary $E$ of $u$ vanishes on both cells, even before the top quotient. Hence $Eu$ through layer 16 can be represented starting in layer 15. Its initial symbol $w$ on $K(203)$ has both **top bit 1 and bottom bit 1 zero**. The following details explain the choice of null in this step.

* Use the three-layer cone calculation on the extension itself. The first arrow evaluated on the lowest cell has zero first obstruction on the cone, by the literal primary vanishing just checked. Extend to the middle layer. The next obstruction on the two upper cells gives the next symbol of the product, since the bottom lift exists. This is the relative connecting-map calculation for the cofibration of the Moore space into the sphere and its cone. A prescribed middle-layer adjustment on the lowest cell extends over the cone because the middle layer is a GEM. This adjustment changes the product by the primary $E$ from $U(201,14)$, whose raw columns are $0,0,0,4096,8192,0,0$. Top and middle cell changes contribute first boundaries. In particular the incoming $h_0$ from $U(203,14)$ has no bit 1.
* For each tested output $(202,15,0)$ and $(203,15,0)$, no intermediate factor supports both primary arrows from $(201,13,0)$. Factor the first arrow through its supported factors and choose its null there on the cone. The second arrow to each tested output is zero on these factors. Thus the comparison with the zero-composite null uses only the secondary correction, as in the filtration-17 cone calculation. The two tests read the $\xi_1^2$ coefficient and the sum of the $\xi_1^3,\xi_2$ coefficients, respectively. They vanish by 108 and 616 ordinary compatibility equations. This use of a single input unit entails no carry from adding source columns.

By naturality of the relative connecting map, the obstruction of the product in layer 17 is $Ez$. It is also $d_2w$ since the product starts on 15. This equality is on the second page before quotienting by incoming second boundaries. Equivalently take the obstruction of the given product through 16, then lift its restriction off the lower layers. Mapping this lift back into the original interval leaves the connecting image unchanged. On $K(202)$ in layer 17 bit 16 descends through the first quotient. The only columns of $d_2$ from $K(203)$ in 15 containing bit 16 are raw inputs 1 and 128, exactly the two tested bits of $w$. Therefore $d_2 w$ has bit 16 zero. On the other hand $E$ on $U(200,16)$ has raw columns $256,16,32,0$. Bit 16 of $Ez$ is precisely $\delta$. This proves the claim.

Run `python3 -B delta_check.py` with the input tree available. The replay rebuilds each displayed sum of compatibility equations from the archived ordinary resolution, verifies absence of the intervening paths, and checks the primary and differential matrices. The archived Milnor arithmetic is included as `delta_milnor.py`. The topological interpretation is conditional on the hypotheses above.

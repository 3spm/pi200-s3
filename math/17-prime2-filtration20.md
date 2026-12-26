# A second missing direction in grade 20

Use the hypotheses and notation of [the filtration-17 calculation](13-prime2-filtration17.md), [the joint comparison](prime2-dec20/eta20.md) and [the new incoming rank](15-prime2-comparison/). The groups $X,Y,Z,W,V$ have degrees $200,199,201,202,203$. Write $e$ for right multiplication by $\eta$, $C$ for its Moore coextension and $\alpha$ for the Moore lift pinching to $\sigma^2$. We prove
$$
 c_{20}\le 2+y_{20}+i_{18}+(i_{19}-1).
$$

Here $i_{19}-1$ counts losses beyond the now known $d_3 Z_{16}[16]=4$. The primary $R$ columns $(0,0,4,4)$ on $X_{20}$ give $c_{20}+i_{20}\le 3+y_{20}$. Indeed every incoming vector belongs to the tested raw subspace because it represents zero, and there is no previously charged image at 20. Thus a violation requires
$$
 c_{20}=3+y_{20},\qquad i_{18}=0,\qquad i_{19}=1,\qquad i_{20}=0.
$$
There are no extra incoming images through 17. At 19 the one extra rank is the known third differential. By equality, every symbol satisfying the surviving primary tests at 20 is a double. In particular we can take the literal symbol 2, with no incoming ambiguity.

## Extending through 19

Normalize a half of this double at 13 by removing the earlier involutions as in [jump15](prime2-dec20/jump15.md). On the tail starting at 13 its double vanishes through 19. Indeed any discrepancy with the absolute tower would have to come from an omitted source through 12. The paid images through 19 have sources on this tail, as does the new line at 19. An omitted source with that same leading image can be corrected by the filtration-16 source, leaving no symbol through 19. Any remaining first discrepancy would require a further rank.

Take the Moore extension $m$ through 19 with continuing obstruction the pinch of the chosen double. A discrepancy on top at 13 can be removed by a pinched lift through 19. In fact the outgoing maps of a filtration-13 top symbol vanish through 20 in the successive page quotients. A nonzero one would give an additional incoming rank, since the line at 19 has already been divided out on page four. Thus the correction may be chosen without changing the obstruction at 20.

The [filtration-17 calculation](13-prime2-filtration17.md) gives the same coextension start $B=\langle2,4,8,16,32\rangle$ in $W_{15}$ on this entire lift. To be precise, make the top agree at 13 with the sum of the extra representative 2048 if needed and $Av$ from [transport17](prime2-dec20/transport17.md). Restrict only for the purpose of finding the coextension symbol through 15. On this restriction we can subtract the lift of 2048 through 16. Its coextension through 15 vanishes, and the remaining lift through 16 has the specified $Av$ start. The calculation for $Av$ and the second cycles at 14 gives $B$. No extension of the auxiliary 2048 lift beyond 16 is used. We now use $w=Cm$ itself, including all its higher layers.

As in [lock20](prime2-dec20/lock20.md#excluding-the-literal-symbol-2), $w$ extends through 21 since the primary $e$ on 2 at 20 is zero. Its obstruction at $Z_{22}$ reads 1 on test 10. In particular $ew$ extends through 23 and its obstruction in $W_{24}$ has bit 8 set.

## Removing 16 without a grade-12 lift

Use the comparison lift of 16 in $W_{15}$ from the [five-column calculation](13-prime2-filtration17.md). In detail, take the pure bottom 4 of $M(188,14)$, raw mask 128. Choose a lift $v$ through 16 with third obstruction pure top using $h_0 U(187,15)=0$. Then $\alpha v$ has symbol 16 and extends through 18. We need its $e$-product only through 18.

Commute $e\alpha$ with $\alpha\eta_M$ using the upper-end comparison of [transport17](prime2-dec20/transport17.md#two-technical-conventions). Its pure-top hypothesis holds for $v$ at 17, and the two extra stages end at 18. We can retain the original lower cutoff 14 for this comparison. If choices of initial nulls give a difference after lifting to a later cutoff, that difference is the image of a connecting class from the omitted interval. Such a class extends along the whole tail and can be subtracted when lifting off initial layers. We use only the comparison before lifting off these initial layers.

The primary $\eta_M v$ is zero. The bottom of its next symbol at $M(189,16)$ is also zero. Indeed $e U(187,14)[4]=0$, and the pure bottom on the $\eta$-cone with top 189 has zero second image. The next primary $e U(187,15)$ and the incoming second image of $U(189,14)$ vanish. Thus the next Moore symbol is pure top. On layers 16 and 17 split off the pinch of a two-layer ordinary representative of that top. Under $\alpha$ it contributes only through $\sigma^2 U(189,16)\subseteq\langle8\rangle$ at $V_{18}$. This is a calculation on two layers and needs no higher lift of that top. The remaining layer 17 contributes via the bottom columns
$$
 H_{16} U(188,17)=(0,0,8,4,8,0,4,0,0).
$$
Consequently the $e$-product of this comparison starts in 18 in $\langle4,8\rangle$, up to the connecting classes just discussed. Both symbols admit lifts through 23 with bit 8 zero at 24 by [late24](prime2-dec20/late24.md).

Use this comparison for the 16 component of $w$ when necessary. For 2 use the $\sigma$ comparison in [eta20](prime2-dec20/eta20.md#the-symbol-2). Its $e$-product through 18 likewise contributes at most 8 in $V_{18}$. The remaining symbols $4,8,32$ are covered by [the same two-layer cone comparison](prime2-dec20/eta20.md#the-symbols-4-8-and-32). For clarity, it needs the residual bottom through 18. Both comparison lifts just subtracted from that bottom exist through 18. The cone over the residual bottom through 16 has obstruction on layers 17 and 18 equal to the pinch of its $e$-product there. Its comparison with $\bar\nu$ on $Y_{14}$ first permits a correction by the chosen lift of $V_{17}[4]$, then leaves only $\langle4,8\rangle$ at $V_{18}$ after the $R$ test. This includes both branches of the second differential of $Y_{14}[1]$. If the first symbol is zero, the hidden $e$ test on the second cycles at $W_{16}$ suffices. A possible obstruction of the residual bottom at 19 does not enter this calculation. None of the comparisons made on this short restriction changes the higher obstruction of the original $w$.

## Removing the symbol at 19

We still have a comparison spanning $V_{19}$ even when $I_{17}>0$. The symbol $Z_{17}[2]$ is a second cycle. Its third obstruction must be zero because $i_{20}=0$ and there is no paid image at $X_{20}$. Use a lift through 20. The first $e$ gives $W_{18}[32]$ through 21 with obstruction at $Z_{22}$ in $e X_{21}=\langle16\rangle$. The second gives $V_{19}[1]$ through 23 since $e Z_{22}=0$. Its obstruction at $W_{24}$ misses bit 8 by the same hidden $e$ calculation as before, now on 16. In particular any next change from $e Z_{23}$ misses bit 8, and so do the second and third images there. No later cycle assumption on the original $Z_{17}$ lift is needed.

## A partial comparison for the third cycle 3

The singular direction 3 at $V_{20}$ can be removed without assuming any equality at $X_{18}$. Take a partial lift with symbol 16 in $X_{18}$ through 21. Its second and third obstructions both vanish. Multiplication by $\nu$ starts in $V_{20}$ with symbol 3 up to $\langle4,24\rangle$. Indeed the primary is zero, the pure bottom of mask 32 in the $\nu$-cone with top degree 204 has second image 3, and the next primary columns are $(4,0,0,0,24)$. In particular the product has bit 1 set.

The connecting class of the original lift starts at $Y_{22}$. Its symbol there must be a third cycle since the connecting class extends on its tail. The five ordinary third columns, with no second ambiguity, are
$$
 (p_{2245}+2+4p_{2247}+16p_{2249},\quad 5,\quad
 5p_{2254}+16,\quad 0,\quad 0).
$$
The successive tests 2, 16 and 1 force each of the first three input bits to vanish. Thus the only possible symbol lies in $\langle8,16\rangle$. On these two inputs the primary $\nu$ is zero, and the two pure bottom second columns on the $\nu$-cone with top degree 203 are zero as well. Also $\nu Y_{23}=0$. Hence the $\nu$-product of the connecting class vanishes through 23 and its next obstruction has bit 8 zero at $W_{24}$, including the incoming second changes there. This gives the required product lift through 23. Lifting it off layer 19 can be done with the same terminal obstruction by exactness.

## Contradiction

Subtract the comparisons through grade 19 from $ew$ using their lifts through 23. The obstruction at $W_{24}$ retains bit 8. The residue begins at 20 with a third cycle in $\langle3,4,8,16\rangle$. The partial $\nu$-product just constructed removes the 3 component and preserves bit 8 of the obstruction. The remaining three symbols belong to $e W_{19}$, and every element of $W_{19}$ is a second cycle. Use such a correction through 21 on the original $w$. Its obstruction at $Z_{22}$ changes by a third image up to second images, all killed by test 10. The bit 8 obstruction of the product therefore persists. The corrected residue starts at 21, from which only second and third images can contribute at 24. They miss bit 8, giving the contradiction.

The additional ordinary, Moore and cone entries used here are in [the matrix calculations](filtration17/columns.py).

## Effect on the pairs

Use the [grade model](../data/bounds_current.py) with the new row $c_{20}-y_{20}-i_{18}-i_{19}\le1$. In the [integer certificate](../data/duals_filtration20.json) for $(a-1)+3b$ this replaces the old grade-20 generator row and consumes one of the two copies of $i_{19}\ge1$. The result is $(a-1)+3b\le71$. Thus $a+3b\le72$, removing $(22,17),(19,18),(16,19),(13,20)$. Of the original 754 pairs, 670 remain.

[Using the incoming line at 20](21-prime2-line20.md) strengthens this argument once the new third image has been computed.

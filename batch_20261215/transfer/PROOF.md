# Three more ranks in degree 200

15 December 2026. Put \(X=\pi_{200}(S^3)_{(2)}=C_2^a\oplus C_4^b\),
\(G=a+b,\ L=a+2b,\ H=a+3b\). Under the hypotheses below the new bounds are
\[
 \boxed{3\le a\le61,\quad 0\le b\le26,\quad G\le61,\quad L\le64,\quad H\le87.}
\]
There are 960 integer pairs in this outer region, down from 1,052.
[Replay](verify.py) · [Matrices and counts](result.json) ·
[New exclusions](../../outputs/Pi200-transfer-excluded.csv).

We retain the [previous hypotheses and estimates](../PROOF.md), in particular
the actual principal mod-two tower, convergence, exponent, chart, filtered
James–Hopf comparison \(R\), signed secondary and joint Moore-source comparisons.
We use the finite-source primary and secondary identifications of
[right_source.md](../../bockstein_20261214/right_agent/right_source.md)
for the Moore and \(\sigma\) cofibers. The primary identification with unstable
modules must be natural for the short exact sequences of suspended source modules
below, as in the [earlier composition argument](../../lower_20261215/bockstein/detection.md).
The code checks the finite computations. The tower identifications are mathematical premises.

## Transferring a differential with a partial right lift

Write \(U(n,s)\) for the ordinary second page in absolute stem \(n\) and
filtration \(s\), and \(F(A,s)\) for the page with source \(A\).
Use a right class \(y\) on the stable Adams second page of \(A\), in absolute
degree \(m\) and filtration \(j\), that lifts through the \(d_3\) obstruction.
For a second cycle \(x\) over \(A\) the following equality holds on page three
in the suspended range used here.
\[
                   d_3(xy)=(d_3x)y .
\]
Both products on representatives are primary Yoneda products. It suffices for
the stable targets of \(d_2\) and \(d_3\) to vanish. The argument needs no
permanent-cycle assertion about either input.

**One filtration shift.** Write \(Y_i\) for partial totalizations and
\(G_i\) for the fiber at stage \(i\). Use a pointed path model classified
by \(Y_{i-1}\to BG_i\), with \(G_i\) a mod-two GEM. If \(g:D\to V\)
is zero in reduced mod-two cohomology, pullback between mapping towers has
a refinement of shift one. Indeed pullback
\(\operatorname{Map}_*(V,BG_i)\to\operatorname{Map}_*(D,BG_i)\)
is pointed nullhomotopic. This follows by linearizing the source over the
field and splitting complexes into homology and contractible summands.
Choose these nullhomotopies one per stage. They give lifts from maps to
\(Y_{i-1}\) over \(V\) to maps to \(Y_i\) over \(D\) by supplying the missing
path. The consecutive squares commute up to homotopy. At stage \(i\) the
homotopy between the pulled-back supplied path and the chosen path is
obtained by applying the same nullhomotopy along the supplied path.
These adjacent squares suffice for a map of sequential towers, or one can
use their composites to define the maps between relative stages.

On fibers this map is the connecting operation for
\[
 0\longrightarrow \widetilde H^*(\Sigma D)\longrightarrow
 \widetilde H^*(Cg)\longrightarrow\widetilde H^*(V)\longrightarrow0 .
\]
In the path model the two paths on a layer class are obtained by extending
the class over \(Cg\) and by nulling its next obstruction after pullback.
Their difference on \(\Sigma D\) gives the primary differential of that
extension for a primary cycle. The map from \(\widetilde H^*(\Sigma D)\)
is injective, and changing the extension adds a primary boundary. This
identifies the induced second-page operation. Naturality for the relative
towers gives commutation with subsequent differentials. In particular three
successive such maps act trivially across a window of three layers, since
the shift factors the map through layers above that window.

**Taking a partial right factor.** Use a stable Adams resolution
\(T_{i+1}\to T_i\to K_i\), \(T_0=\Sigma^\infty A\), with mod-two
cohomologically zero transitions. Applying the first \(j\) shifts gives
a three-layer representative \(x_j\) over \(T_j\), starting at \(s+j\),
whose obstruction represents the same shifts on \(d_3x\).
Here a three-layer representative means a map to the fiber of stage
\(s+j+2\) over stage \(s+j-1\), and its obstruction takes values in
\(BG_{s+j+3}\). Extending a representative through the second and third
layers is the exact-couple description of a \(d_2\)-cycle.

By the three-layer observation \(x_j\) extends over
\(B=T_j/T_{j+3}\). In the right tower choose a lift of \(y\) to
\(T_j/T_{j+4}\) and project to \(\bar y:S^m\to B\).
Indeed its primary cycle condition supplies the second layer. The
next two extensions can be chosen because the \(d_2,d_3\) targets
vanish, with representative changes allowed in the exact couple.
The composite of \(\bar y\) with \(B\to\Sigma T_{j+3}\) factors
through \(\Sigma T_{j+4}\), so it induces zero on reduced cohomology.
Consequently \(\bar y^*\) factors through the surjection
\(\widetilde H^* B\to\widetilde H^* T_j\). This applies both to the
leading class and to its obstruction in the next GEM. Thus each pullback
is independent of the extension over \(B\) at the tested layer.
The resulting map on \(H^*T_j\) is determined by the original right
symbol, since \(H^*K_j\to H^*T_j\) is onto. Splicing the first \(j\)
cofiber sequences and pushing out by this map gives precisely the
Yoneda class of \(y\) by dimension shifting. This proves the formula,
including the quotient by incoming second boundaries.

All the required finite diagrams can be taken in spaces. For instance
choose the connective resolution by the fiber of the unit to mod-two
homology, and finite-type CW models starting in degree at least 169.
Take skeleta with cutoffs \(220-i\) at \(T_i\) for \(0\le i\le j+4\),
using cellular maps. Each transition still vanishes on cohomology since
its target cutoff strictly exceeds its source cutoff. The right lifts and
cofiber sequences in degrees through 201 are unchanged, including the
commuting projection to the suspended transitions. The spaces, maps
and the needed homotopies can be realized by cellular induction and
Freudenthal, since the entire range through 222 is below \(2(169)-2\).
The stable free lifts for the products also stay below the instability
cut. The largest output internal degree is 225 and the smallest shifted
input degree is \(169+18=187\).

## Two small products

Masks label vectors over \(\mathbb F_2\), and \([h]\) is the dot product
with mask \(h\). Take \(A=\Sigma^n C_k\) with cells \(n,n+k\) and
attaching map 2 or \(\sigma\) according as \(k=1,8\). Before primary
minimization a vector has top bits first and restriction to the bottom
above them. In the table \(w=m-n\). Pick the first right basis vector in
the minimal resolution computed by [multi.cpp](multi.cpp).

| \(k\) | \(n\) | \(s\) | raw \(x\) | restriction | \((w,j)\) | right dimension | \(xy\) |
|---|---|---|---|---|---|---|---|
| 1 | 169 | 18 | 17 | 8 | (31,5) | 2 | 24 in \(U(200,23)\) |
| 8 | 171 | 18 | 32 | 4 | (28,4) | 1 | 2 in \(U(199,22)\) |

Both right targets \((w-1,j+2),(w-1,j+3)\) are zero in each case.
The left cycles follow from [nine XOR checks](cycles.json) on
501 distinct rows of the original secondary systems. For the Moore input
the ordinary bottom differential vanishes and its correction \(T\)
equals the ordinary top differential in all four positions. For the
\(\sigma\) input all three output coordinates vanish. No parameter
specialization is used.

Here are the full product columns on the derivative targets over
\(\Sigma^{n-1}C_k\) in filtration 21, in the given raw bases.

| \(k\) | raw basis | product columns | tested coordinate |
|---|---|---|---|
| 1 | 1,2,4,8,16,32,64,128,512 | 0,0,0,0,0,0,0,0,32 | 32 |
| 8 | 1,2,8,16,64,128,256 | 0,4,0,0,2,0,1 | 1 |

The two functionals are exactly tests 8 and 16 on the respective bottom
restrictions, including zero on every top correction. Restriction commutes
with the differential. In the ordinary chart, the sum of
`compatibility_joint[0]` and `fiber_wide[30]` proves \(p_{456}=1\).
Adding `fiber_sigma[21]` gives \(p_{526}=1\). These are the two tested
bottom entries. Their target boundaries are respectively zero and
\(\langle8\rangle\). Consequently
\[
 [32]d_3 U(200,23)[24]=1,\qquad
 [1]d_3 U(199,22)[2]=1 .
\]
The first target boundary is \(\langle16\rangle\) and the second is zero.
These force \(p_{2257}=p_{2251}=1\). The two \(R\) squares in
`r_join[625]` and `r_join[609]` give respectively
\(p_{2470}=p_{2257}\) and \(p_{2354}=p_{2251}\).

## Rank and integer consequences

* At \(U(200,22)\) the second rank was one. The third image on
  mask 1 is \(1+2t\) for \(t\in\mathbb F_2\), contributing one more.
* At \(U(200,23)\) the image 32 modulo 16 is independent of
  the previously counted 4 on mask 1.
* At \(U(201,23)\) mask 16 gives a vector with bit 8 set, independent
  of the counted 1. This gives another incoming rank at \(U(200,26)\).

All three losses are in distinct source or target slots of the
[previous ledger](../../bockstein_20261214/joint_bound.md). For the
generator upper bound let \(N_s\) be the codimension of final cycles and
\(C_s\) the preimage in them of graded doubles, including boundaries.
We now have \(N_{22}+\dim C_{23}\ge2+2\), previously 3.
The extra outgoing at 23 increases \(N_{23}\).
Also \(N_{24}+\dim C_{26}\ge5\), previously 4. For \(N_{24}\ge3\)
use the two incoming lines. Otherwise the second and third ranks at
24 are both one and exhaust its outgoing rank. The third image is
nonzero on 1, so some \(4+t\cdot1\) is a final cycle. Its hidden double
has mask 4 by the [linked calculation](../../bockstein_20261214/nonlinear_agent/linked.md).
This is independent of the two incoming lines, even allowing any first
and third bits in the new incoming vector. Thus the 20–26 band
caps for \((L,G)\) change from \((19,18)\) to \((16,15)\).
The other three bands give \((39,37),(7,7),(2,2)\).

Use the same excess ranks \(I=\sum_{12}^{16}I_s\) and \(J\) at 17 as in
[the earlier proof](../PROOF.md), now setting \(O=64-L-I\).
The three new charges use none of those source ranks, so \(0\le J\le O\).
The [generator lower tests](../../bockstein_20261214/theory_agent/rank_bound.md)
lose at most two in total to the three new ranks. The extra outgoing
at 22 costs at most one source test. Its target \(1+2t\) at 25 is
independent of the primary line 2 and killed by the hidden test 4 from
24. There is no counted source test at 23. The new boundary 32 at 26
costs at most one primary test. The new incoming at 26 costs nothing
further since it is a raw cycle and its \(R\) image is already covered
by the same boundary. Neither the early prefix nor its double allowance changes.
Thus the two earlier prefix counts give
\[
 \begin{aligned}
 a &\ge\max(3,10-I-J),\\
 G &\ge39-I-2O+2J,\\
 G &\ge41-I-I_{13}-I_{14}-2O+2J .
 \end{aligned}
\]
Using \(L=64-I-O\), the first two imply \(3b=2L-G-a\le79-J\),
hence \(b\le26\). The last gives
\(H=2L-G\le87-(I-I_{13}-I_{14})-2J\le87\).
At \(L=64\) this forces \(a\ge18\). No individual lower bound changes.
The replay projects the inequalities with \(I_{13}+I_{14}\le I\)
and checks the resulting integer set exactly.

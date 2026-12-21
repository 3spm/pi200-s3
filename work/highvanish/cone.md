# Secondary losses on the fiber of Baer’s comparison

Here is a route to the filtration-37 bound which avoids a filtered comparison with higher Goodwillie layers, any identification of secondary choices on those layers, and the third differential from tmf. Its inputs are the actual resolution comparison of [Baer, Theorem 2.5 and proof](https://arxiv.org/pdf/2609.23984#page=4), the primary argument in hecke.md, and the secondary-operation argument in differentials/tracks.md. As in crosscheck/stable-target.md, the construction-level comparison of algebraic resolutions in Baer’s proof is used. A morphism of ordinary Adams spectral sequences specified only from page two would be insufficient.

The conclusion with the sphere inputs of first.md is
\[
 \ell F^{37}\pi_{200}S^3 \ \le\ I_{34,36}+1\ \le\ 5,
 \qquad
 g F^{37}\pi_{200}S^3 \ \le\ 5 .
 \tag{1}
\]
Thus a verified unstable prefix of \(93,88\) gives global ceilings \(98,93\). The one additional unit in (1) arises from a single row after secondary losses. The cone estimate can be combined with any stronger independent bound for \(I_{34,36}\).

## 1. A shifted fiber tower

Take \(U_i\) to be the tower covering the first double-suspension fiber \(W=\operatorname{fib}(S^1\to\Omega^2 S^3)\), starting at \(U_0=W\). Write \(N_i\) for the target tower covering \(\Omega^\infty\Sigma(S/2)\), starting at \(i=0\). Use the map \(p_i:U_i\to N_i\) from Step 2 of Baer’s proof. The shift is already included in passing from the spherical tower to this \(W\)-tower. The boundary \(\Omega^3 S^3\to W\) is an isomorphism on homotopy in degree 197, and Step 1 puts the image of unstable filtration \(s\) into the image from \(U_{s-1}\). Use the target-tower argument in crosscheck/stable-target.md for comparing positive-gap images with those of the sphere tower smashed with the Moore spectrum.

Write \(K_i,L_i\) for the successive generalized Eilenberg–Mac Lane spaces of the towers, with
\[
 U_{i+1}=\operatorname{fib}(U_i\to K_i),\qquad
 N_{i+1}=\operatorname{fib}(N_i\to L_i).
\]
Here and below equalities of homotopy fibers denote the indicated equivalences. For \(a\ge1\) form
\[
       G_a=\operatorname{fib}\big(U_a\xrightarrow{p_a}N_a\to N_{a-1}\big).
\]
There are projections \(G_a\to U_a\) and \(G_a\to\Omega L_{a-1}\) from the description \(G_a=U_a\times^h_{N_a}\Omega L_{a-1}\). They give a resolution, with the indices still absolute,
\[
 G_{a+1}=\operatorname{fib}\big(G_a\longrightarrow K_a\times\Omega L_{a-1}\big).
 \tag{2}
\]
Indeed, imposing zero on the second projection gives \(\operatorname{fib}(p_a)\). Further imposing zero on \(K_a\) gives \(\operatorname{fib}(U_{a+1}\to N_a)\). The projections to \(U\) and the transitions of (2) agree.

Project \(\pi_{197}U_{s-1}\) to \(\pi_{197}N_{s-3}\). Its image has length at most \(I_{s-3,s-1}\) by factorization through \(N_{s-1}\). Its kernel projects in \(\pi_{197}U_0\) into the image from \(G_{s-2}\). This uses \(U_{s-1}\to U_{s-2}\) and then the exact sequence defining \(G_{s-2}\). Thus
\[
 \ell F^s\pi_{200}S^3
 \le I_{s-3,s-1}+
       \sum_{a\ge s-2}\dim E_3(G)_{197,a}.
 \tag{3}
\]
The spectral sequence in (3) is the ordinary one on (2) starting at \(a=1\). In particular all incoming differentials into the indicated interval can be counted, including the two from just below it. For convergence one only needs the image in \(U_0\). Its filtration is contained in the \(U\)-filtration and is eventually zero by separatedness and finiteness in degree 197. Alternatively each fixed-level group of this tower in the relevant positive degrees is finite, and the inverse homotopy limits of the two resolving towers are contractible in these degrees, so the same holds for the fiber. The generator estimate follows by the same argument, bounding the remaining image by length.

## 2. The primary complex of the fiber

Use normalized internal degree \(p=m+a\) for a generator of the \(a\)-th quotient of (2) in homotopy degree \(m\). In the notation of hecke.md this is \(p=t-1\). The normalized primary complex is the algebraic mapping cone of the comparison, with cochain convention
\[
   \big(K_a\text{ terms}\big)\oplus
   \big(\Omega L_{a-1}\text{ terms}\big)
       \ \longrightarrow\
   \big(K_{a+1}\text{ terms}\big)\oplus
   \big(\Omega L_a\text{ terms}\big).
\]
Its diagonal primary arrows are those of \(U\) and \(N\). Its only off-diagonal primary arrow goes from \(K_a\) to the delooping \(L_a\) of the second target and is induced by \(p_a\) on the quotients.

To verify this description, use the based loop of the source quotient in (2) and the map of that loop to \(G_{a+1}\). Restricted to \(\Omega K_a\), the \(U_{a+1}\) coordinate is the ordinary connecting map. The nullhomotopy in \(N_a\) is the one supplied on its composite to \(U_a\) by the defining fiber of \(U_{a+1}\). Comparing this nullhomotopy with the lift through \(N_{a+1}\) is exactly the map of quotient loops \(\Omega K_a\to\Omega L_a\), by the defining square of \(p\). Restricted to \(\Omega^2 L_{a-1}\), the \(U_{a+1}\) coordinate is zero and the remaining arrow is the loop of the ordinary \(N\)-tower connecting arrow. These restrictions determine the primary operation matrix. Looping kills any decomposable terms, as in §1 of tracks.md.

Here is the algebraic identification used for these arrows. Use the cofree algebraic resolutions of Baer’s Steps 1–2, dualizing to free unstable modules. Step 1 removes the common summand by a mapping-cone equivalence and leaves \(\Lambda(3)/\Lambda(1)\) in word length \(a+1\) for \(K_a\). The two-cell Moore resolution leaves \(T\) in word length \(a\) for \(\Omega L_{a-1}\). The coefficient of a positive \(Sq^{i+1}\) in each algebraic differential is dual to right multiplication by \(\lambda_i\) as in (1) of omega2.md. The generator degrees here are \(t-1\), two below the degrees used for the doubly looped free complex in omega2.md. Applying two further algebraic loops preserves chain homotopies.

By Step 2, the map of the algebraic resolutions is chain homotopic to the map induced by the inclusions (2.4) there. On the dual free complexes this is the module extension of the dual of the displayed map of lambda complexes, with no extra positive-operation coefficients. Its colimit is the dual of \(W_1\hookrightarrow T\). In any bounded internal degree one can take the finite stage sufficiently large that the second complex has unrestricted tails in that degree and the next-stage inclusions on that block are the identity. Indeed both the discarded-tail bound and the degree of its exceptional correction increase without bound. This is the algebraic part of the target comparison in crosscheck/stable-target.md. Cones of homotopic maps are chain isomorphic by adding the homotopy as an off-diagonal change of coordinates. The comparison with the smaller quotient complex is a chain homotopy equivalence, which is enough after minimalization.

Consequently in the free unstable module convention the normalized model for (2) is the dual free cone on the scalar complex
\[
             W_1^{a+1,t}\oplus T^{a,t},\qquad
             (w,x)\longmapsto(d w,\theta w+d x),
 \tag{4}
\]
where \(\theta\) is the inclusion and \(d\) is the lambda differential on each term. The normalizing rule giving the primary arrow on GEMs loops the degree-\(p\) generators by \(a\) at level \(a\), as for the spherical calculation in tracks.md. For the homotopy groups in this note only the large positive degrees of those GEMs are relevant. Truncation of (4) below \(a=1\) cannot affect the rows used here. Its scalar cohomology gives
\[
                 E_2(G)_{m,a}=H^{a,m+a+1}Q,\qquad Q=T/W_1 .
 \tag{5}
\]

## 3. Extending the first Hecke map over primary operations

Write \(\alpha:T\to C_2\) for the second arrow of (1) in hecke.md. Its compatibility with positive squares in the free complexes follows from
\[
            \alpha(x\lambda_{m-1})=\alpha(x)\lambda_{m-1}
              \qquad (x\in T^{a,t},\ 1\le m\le t+1).
 \tag{6}
\]
Only the range \(m\le t-1\) is needed at the present normalization. Here is a proof using the integral coordinates of hecke.md.

In the primal coordinates dual to lambda words, right multiplication by \(\lambda_{m-1}\) transposes to extracting the coefficient of first entry \(m\) and removing it. This is because the word is written in reverse order, and (6) in hecke.md computes the normalized coefficients. The remaining block is still invariant. Projection to positive tuples will be addressed below.

With \(z=\widehat e(q)\) on a block of length \(l\), and \(b\) the first of the two entries after expanding the Steenrod block by \(e_2\), the relevant expansion is
\[
    \widehat e_{[1,l+1]}(z,b)
       =(1+T_l+T_{l-1}T_l+\dots+T_1\cdots T_l)(z,b).
 \tag{7}
\]
This follows by expanding \(R_1\cdots R_l\), since all terms with a gap kill \(z\) by invariance and distant commutation. For \(l>0\), extraction in the terms other than \(T_1\cdots T_l\) gives precisely the shorter version of (7) after extracting first from \(z\). The remaining term cannot contribute in (6). In fact every \((u,v)\) appearing in \(T(x,y)\) satisfies \(u-v\ge y\), directly by (4) in hecke.md, for all integral inputs. Iterating through the connected product shows that the output first entry is at least \(b\) plus the sum of the other entries in that lambda block. As \(b\) exceeds the retained Steenrod tail by at least two by (8) there, this would force \(m\ge t+2\). If \(l=0\) there is only this last obstruction, from \(b\) itself.

For precision about extraction from \(z\), one may first work on integral blocks, and then project. A nonpositive normalized tuple in the suffix after extraction has nonpositive **first** entry. Appending \(b\) and projecting by (7) of hecke.md cannot turn it into a positive normalized tuple, since straightening there never increases the first entry. This proves (6) after projection. For integral tuples termination in the use of that rule follows by the same translation used for integral straightening in hecke.md. The terminal-index condition is unaffected throughout. Thus no extraction of a spurious positive coordinate is involved.

By (6), dualizing \(\alpha\) and extending freely gives a chain map of free unstable complexes from the destabilized stable lambda resolution of \(D_2\) (generator degree \(t-1\) and homological shift two) to the dual free complex of (4). The \(W_1\)-component is zero. The composite to \(W_1\) is zero because \(\alpha\theta=0\), and the \(T\)-component commutes with positive squares by (6). On scalar cohomology it induces the map
\[
             H^{a,m+a+1}Q
               \longrightarrow
             \operatorname{Ext}^{a-2,m+a+1}_{\mathcal A}
                                   (D_2,\mathbb F_2).
 \tag{8}
\]

## 4. A common minimal primary matrix in a bounded range

Map (8) is an isomorphism whenever \(7a>m+19\) in the range here. In §7 of hecke.md the argument bounding higher terms also gives vanishing on both sides of the map. More explicitly, writing \(Z_3\) for the image in \(C_3\), it suffices to check \(H^{a-1,t}Z_3=H^{a,t}Z_3=0\), with \(t=m+a+1\). The two recursions use Ext filtrations \(a-2k+2\) and \(a-2k+3\) at \(k\ge3\). The first lower degree bound is \(8a-18\) for \(k=3\), and all others are at least this large when their filtrations are nonnegative. The required inequality \(m+a+1<8a-18\) is the one stated.

Here is why scalar isomorphism in this region suffices for the secondary calculation. Minimize both free complexes in §3 by splitting off elementary unit pairs, and transport the chain map to their minimal summands. These splittings can be made by triangular change of basis in increasing generator degree, or by first splitting the scalar differential and then cancelling the invertible block consisting of a unit and positive-degree corrections. In bounded internal degrees those corrections are nilpotent. The resulting minimal complexes and map are defined in the free unstable category. In the strip used below, all coefficient degrees are small compared with every generator degree, so one can equally work over the Steenrod algebra with those entries.

For each filtration the minimalized chain map has invertible degree-zero matrices at all generator degrees in this region by (8). For the integral interval of stems
\[
      175\le m\le204,\qquad 32\le a\le41
 \tag{9}
\]
the inequality holds throughout, since \(7\cdot32=224>204+19\). The map is triangular by degree, so it gives a change of basis on this strip, with entries between its ends retained. A product between two specified endpoints can involve only intermediate generator degrees between them. In the primary chain identities the map terms preserve filtration, and a nonzero minimal primary arrow in topological order changes stem \(m\) to \(m+d-1\) for a positive degree \(d\). Thus neither the change of basis nor such an arrow decreases stem. The restricted primary matrices agree after the change of basis. One can implement that change on all rows by taking the identity off the strip and setting its cross terms to zero. This gives an invertible graded triangular matrix on the whole minimal part.

On the stable side one can likewise pass to any chosen minimal stable resolution of \(H^*B=\Sigma^{-3}D_2\) and shift generator degrees by two. Ordinary comparison and the elementary unit splittings induce the same minimal matrices up to invertible triangular changes. Destabilization preserves the unit splittings and chain homotopies. Thus the matrix in (9) can be taken to be precisely the one of stabletails/hv30.res, in coordinates
\[
              n=m,\qquad f=a-2
\]
on the stable side. This is a statement about the primary matrices on a finite interval. It makes no identification of actual later differentials on two different towers.

## 5. Necessary secondary equations and the count

Apply §§2–3 of differentials/tracks.md directly to (2). The proof there after the primary identification uses the fiber sequences, coherent pair tracks, and the primary matrices, with no need for exactness of an augmentation. Unitary splittings and changes of coordinates as in §4 are homotopy equivalences on the GEMs. After alignment by loops, apply them also to the pair tracks. Restriction to the minimal summand preserves the triple identity because the full primary arrow is block diagonal. In the window (9), the stable operation and track conditions have ample room at Steenrod cap 20. In particular a three-step equation of track degree \(D\) uses intermediate stems in \([m-1,m+D-1]\). Only complete equations with endpoints and this required interval inside the window are retained, as in stabletails/strip.md. Contributions through low-dimensional factors are excluded by the same nondecreasing primary degrees and the single possible drop of one stem on a pair track.

Consequently the actual \(d_2\) on (2) satisfies all the scalar constraints computed from this strip. The check **python3 stabletails/highonly.py**, using only the high strip, obtains 230 independent equations on 234 unknowns. The following ranks are forced for every solution, in stable \(B\) coordinates.

| Source \((n,f)\) | Target \((n,f)\) | Rank |
|---|---|---:|
| \((198,32)\) | \((197,34)\) | 2 |
| \((198,35)\) | \((197,37)\) | 1 |
| \((197,35)\) | \((196,37)\) | 1 |

At \(s=37\) the interval \(a\ge35\) is \(f\ge33\). By (5) and (8), the row counts from 33 through 40 are \(0,2,2,0,1,0,0,0\). All larger rows vanish by the ordinary Mahowald comparison in comparison.md. The first displayed incoming source is below the interval, which is allowed by (3). Thus the total residual cost is at most
\[
                         5-2-1-1=1.
\]
The two incoming and one outgoing rank certificates concern disjoint rows here. Substituting into (3) and using the gap-two first-layer bound \(I_{34,36}\le4\) proves (1).


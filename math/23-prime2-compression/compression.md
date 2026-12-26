# Compressing sparse intervals of the Adams tower

Use the absolute stem of $U(n,s)$, and write $\delta$ for the primary operation matrix with arrows going from filtration $s$ to filtration $s+1$. A cell $x=(n,s,i)$ denotes the $i$th summand $\Sigma^n H$ of a layer, where $H=H\mathbb F_2$. A primary path requires each entry along the path to be nonzero in the Steenrod algebra. We test the entries before multiplication.

The signed pair algebra suffices to obtain some necessary equations for the **third** differential. This uses a change of the filtration on short intervals. All placements of a given interval will use compatible tracks. No tertiary algebra model is assumed.

## Stable layers

Here and below we use the project's BK tower identification, primary basis and stable track equivalence, as in the archive file [the stable track comparison](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/work/differentials/tracks.md). We detail a finite stable replacement so that reordering the layers is legitimate.

Use the cover $C$ killing homotopy below degree 120 and the fibers $P^s$ from the limit to the stage preceding filtration $s$, as in *pairing.md*. Set
$$
 F^s=\tau_{\le236}\Sigma^\infty C P^s,\qquad
 K_s=\operatorname{cofib}(F^{s+1}\longrightarrow F^s).
$$
Through degree 236 the comparison to the covered GEM layer is an isomorphism above 120 and an injection at 120. Indeed Freudenthal gives the comparison with spaces through 237, and the natural nullhomotopies of the composites into the relative stages give the maps on cofibers. Apply the long exact sequences. This applies also to relative intervals. Projecting at degree 120 onto the image identifies $\tau_{\le236} K_s$ with a product of shifted copies of $H$. In the interior the comparisons preserve the connecting maps of successive intervals.

For precision one can give the finite filtered spectrum actual GEM layers by varying the cutoff. Use $8\le s\le 30$ and put $D_s=235-(s-8)$. Starting at $T^{31}=0$, replace $F^s/F^{31}$ by $T^s$ with layers $E_s=\tau_{\le D_s}K_s$. Inductively compose the attaching map
$$
 K_s\longrightarrow\Sigma(F^{s+1}/F^{31})\longrightarrow\Sigma T^{s+1}.
$$
It factors canonically through $E_s$, as $\Sigma T^{s+1}$ is $D_s$-truncated. Take $T^s$ to be the fiber of this factored map. The resulting comparison of finite towers induces the preceding layer comparisons in the interior. In particular all the differentials on spheres in the ranges used here agree, by the long exact sequences of relative intervals. The primary matrices agree as stable operations by the same comparison on two consecutive layers and stable detection. Equivalently evaluate on covered GEM factors in the interior, where there are no unstable products and stabilization is fully faithful.

Make the primary coordinate changes of the archived track construction. They and their inverses are triangular in the layer degree, so restriction to an interior band gives the same changes there. Cancel each scalar identity pair between consecutive layers. In a tower of successive quotients this amounts to projecting the intermediate stage off the starting summand of the pair. The fiber of the map to the new intermediate stage is the old next layer extended by that starting summand, with a scalar isomorphism onto the paired factor after the connecting shift. Hence it is the old next layer with the paired factor removed. This is a comparison of towers inducing the minimal identification on the second page. One may do this with the whole block of paired factors at once. Any unpaired factors at the artificial ends can be kept. Before cancellation a primary arrow can lower layer degree by at most one, and a scalar pairing has exactly that drop. Layers of degree 150 through 207, filtrations 10 through 28, have room on both sides for these changes. In the interior the minimal primary arrows never decrease the stem. This supplies one stable tower for the signed secondary inputs and the compressions below.

## A common diagram of subquotients

Order the cells of the finite tower as follows. Put $x<y$ if their filtrations differ by at least two in the forward direction, or if they are adjacent with nonzero $\delta_{yx}$. This is a partial order. There is a quotient object $T(I)$ for every downward closed set $I$ of cells. These objects have maps from larger sets to smaller ones. They recover the original tower on initial grade segments and satisfy
$$
 T(I\cup J)\ \simeq\ T(I)\mathop{\times}_{T(I\cap J)}T(J)
$$
with homotopy pullback understood.

Here is a construction which also specifies the choices needed for zero entries. Induct from the last grade towards the first. Write $S$ for the new first grade, and $T_0$ for the diagram already built on later grades. The full attaching map is a family
$$
 f_x:E_x\longrightarrow\Sigma T_0(\text{all later cells}),\qquad x\in S .
$$
For each $x$ take the projection onto the next-grade cells with zero entry from $x$. Choose a nullhomotopy of this projection, using the same zero coordinates throughout. This gives a natural transformation on ideals
$$
 \bigoplus_{x\in I\cap S} E_x \longrightarrow \Sigma T_0(I\setminus S).
$$
In detail the constant diagram on $E_x$ maps to the target by $f_x$ and projection. On ideals omitting $x$ we need a coherent null. Such ideals have a largest member, the complement of $\{z:z\ge x\}$. Its later part is exactly the list of next-grade cells with zero column entries just treated. The chosen null projects to all smaller ideals. Taking the cofiber of the diagram supported on ideals omitting $x$ inside the constant diagram yields the indicated source summand. Thus the null supplies all required coherences. Take pointwise fibers to define $T(I)$. Both diagrams in the transformation satisfy the displayed pullback property, so their fibers do too. This proves the induction and agrees with the prescribed attaching map on the full set. Projections in successively smaller whole grade segments recover the old extensions by naturality.

For an order-convex subset take the fiber of the projection from an ideal to the ideal obtained by removing that subset, choosing the first ideal with this property. Its identification is independent of adding further cells to both ideals, by the pullback property. All restrictions in what follows are these fiber and projection diagrams. In particular an antichain gives a product of the corresponding layers. In a grouping into successive antichains the primary arrows and pair tracks restrict to their entries on further intervals. To see the statement on tracks, compute the connecting arrows in the looped fiber model and use the canonical null contracting the intervening connecting path. These constructions commute with maps of the relative diagrams. Restricting the input to a summand and projecting the output to a summand may delete intermediate cells outside the order interval of the two endpoints. Such cells have zero on at least one side of the path. One can first restrict to the downward closure of the output, then take the fiber removing the complement of the upward closure of the input. The pullback squares give the same null under these restrictions. The nullhomotopies fixed on zero entries are used throughout this procedure.

## Coordinates

Align a tower by looping, so successive arrows are maps between shifted GEM spectra. Use the stable matrix track coordinates of §§2–5 of *tracks.md*. In these coordinates a primary entry $a$ has binary Milnor lift $\sigma(a)$, and a pair null track with starting composite $B A$ is written
$$
 u(BA)+V .
$$
Here $u$ is the additive right-linear section of Nassau's pair algebra, and the loop $V$ is identified with the appropriately shifted Steenrod operation. Use the normalized inclusion and projection comparisons of §4 of that file. Thus restrictions and adjoining unused zero paths add no composition tracks. For any three successive arrows the two pastings of the pair null tracks agree. This follows by the contraction square for looped connecting paths as in §2 there. These facts apply to any of the towers on successive antichains just constructed.

Keep two placements of the original primary arrows. At original grade $s$ put $E_x$ at level $s$ in the first placement and at level $s-1$ in the second, using a common final alignment by looping. For example a cell at level $a$ is $\Omega^{R-a} E_x$ at alignment $R$. Use independent comparison tracks to the binary representatives in the two placements. Write $V,V'$ for the resulting pair entries across two original grades. Each separately satisfies the archived signed secondary equations. When there is **no two-arrow primary path** between the endpoints,
$$
                         V_{yx}=V'_{yx}.
$$
Indeed the two-endpoint interval has no intermediate cells. Inserting an empty level makes its connecting map the loop at zero defining the pair track, so the operation is the entry of that connecting map in either placement. This agrees with the ordinary minimal scalar $d_2$ when the stem drops by one. In particular no shift-equivariance of a choice of comparison tracks is needed. A two-grade arrow used directly from level $s$ to level $s+1$ is precisely this same operation, and we choose its comparison to its binary representative once for all its uses.

For $x,y$ separated by three grades with no three-arrow primary path, the intermediate cells in $[x,y]$ form an antichain. Compress the interval into three levels with $x$ at its original level and $y$ one level earlier. The intermediate cells from the first intervening grade are unshifted and those from the second are shifted one level earlier. The arrows are primary entries or direct two-grade entries as just described. Write
$$
                 u(BA)+W_{yx}
$$
for this pair track. The degree of $W_{yx}$, as for $V_{yx}$, is $n_y-n_x+1$. This defines only those $W$ needed below. In particular the definition uses the same placements and restricted diagram whenever the pair occurs in a larger interval.

## The four-grade relation

Let $x$ be in grade $s$ and $y$ in grade $s+4$, with **no four-arrow primary path** between them. The intermediate cells of $[x,y]$ consist of the grade $s+1$ cells $A$ receiving a primary arrow from $x$, all grade $s+2$ cells $C$, and the grade $s+3$ cells $B$ mapping by a primary arrow to $y$. Let $C_B$ consist of the cells of $C$ mapping by a primary arrow into $B$. Group the interval into four levels
$$
                 x,\quad A\cup C_B,\quad (C\setminus C_B)\cup B,\quad y.
$$
Each level is an antichain. In particular no arrow from $A$ reaches $C_B$ by hypothesis. All adjacent entries in this new tower are ordinary primaries or direct two-grade entries. The pair tracks, entrywise, are exactly those just defined. On $x$ to $C\setminus C_B$ they are unshifted secondary tracks, on $C_B$ to $y$ they are shifted secondary tracks, and on $x$ to $B$ or $A$ to $y$ they are the compressed tracks with $W$. For the last assertion restrict to the order interval between the indicated pair. The two groups of middle cells there are exactly those in the definition of $W$. This explains the simultaneous use of the same $W$ variables in all rows.

Write $\mathcal A(a,z)=a\,u(z)-u(az)$ for $\pi z=0$, where $\pi$ is reduction to the Steenrod algebra. The equality of the two track pastings in this four-level tower gives
$$
 (\delta W+W\delta+V' V)_{yx}
    =\sum_z\mathcal A\!\left(b_{yz},\ \sum_w b_{zw} b_{wx}\right).             \tag{1}
$$
On the right sum over all three-arrow paths spanning the four grades. Exactly one arrow jumps two grades and uses the binary lift of its direct $V$ entry. The other two use the binary lifts of $\delta$. Group by the last arrow **before** applying the section. All the products inside the section have zero reduction by the corresponding pair nulls. For the formula, write the successive lifted matrices as $b_1,b_2,b_3$. The two section terms are $b_3 u(b_2 b_1)$ and $u(b_3 b_2)b_1=u(b_3 b_2 b_1)$. Their difference is the right side of (1). The remaining kernel terms have exponent two. On a two-arrow path through $C$ the left-hand product is $V'V$, because the direct factor has no two-arrow primary path and agrees in both placements. No $W$ on an interval with a three-arrow primary path occurs.

## Spherical evaluation

For an ordinary second cycle $x$ in $U(n,s)$ put $V_0$ for the scalar part of $V$ and $h_0$ for the $Sq^1$ coefficient of $\delta$. Take the integer sums of binary entries in each component of $V_0 x$, and write $\operatorname{carry}(V_0 x)$ for the bits of weight two of those sums. Then in the target modulo second boundaries,
$$
                   d_3 x=W_0 x+h_0\operatorname{carry}(V_0 x).               \tag{2}
$$
The coefficients at $W_0$ are the entries into stem $n-1$. Primary paths never lower the stem, so they are defined.

To see this take the interval from the input cells of stem $n$ to the output cells of stem $n-1$ three grades later. There is no primary path between the first and last grades, hence the intermediate cells again form one antichain. A representative of $x$ lifting through the two intervening grades restricts to a representative in this compressed tower, with the same final obstruction on the selected targets. Concretely first project onto the downward closure of the selected outputs. In the fiber removing cells outside the upward closure of the input grade, choose the lift relative to the input support. At the first intervening grade the removed factors have zero primary entries from the input, and all choices of a null there differ by maps from $S^n$. We can choose the constant null in the fixed zero coordinates, since changes at this grade affect the answer only by second boundaries. An intermediate factor not mapping to the output has already been removed by projection. Thus this choice gives the indicated lift in the restricted interval. Equivalently one may keep all stem $n$ factors at the first intervening grade with zero first entries allowed. Their changes of lift give exactly the scalar second boundaries.

In the compressed pair only the first intervening factors of stem $n$ and the second of stem $n-1$ can contribute. In fact those in the first group receive a primary and map by a two-grade arrow to the output, and the other group reverses these roles. The two maps are
$$
    \begin{pmatrix} h_0 Sq^1\\ V_0\end{pmatrix},\qquad
    \begin{pmatrix} V'_0 & h_0 Sq^1\end{pmatrix},
$$
with indices determined by the factors. Use any output test $\lambda$ killing the scalar second boundaries. The two-null formula compares the null from the pair track with the null obtained by applying the second arrow to a first lift. Apply the signed comparison rules for a cochain in *corrections.md*, §§1–2, with the sphere as the finite source. The loop term is $\lambda W_0 x$. For clarity the section term can be evaluated directly. Insert the binary column $x$ before the pair, using right-linearity of $u$, and fold outputs by the binary row $\lambda$ using additivity. The left factor through the first group now has reduction $\lambda V'_0=0$, so this part contributes zero. Indeed a left factor $z$ of reduction zero contributes nothing, by pasting $u(z)$ along the first null and using $u(z)a=u(za)$. The right factor through the second group is the even integer column $V_0 x$ modulo four. For a right factor $z$ of reduction zero one may use $u(z)$ as its null, giving exactly the correction $\mathcal A(b,z)$ for the left factor $b$. Here $\mathcal A(\sigma(Sq^1),2)=1$ by the signed action on the lift of 2. The result is $\lambda h_0\operatorname{carry}(V_0 x)$, proving (2). These computations use the stable matrix model before evaluating on the sphere. No model of tracks out of the sphere is presupposed.

## Certificate for the larger degree range

Run **python3 -B compress.py ARCHIVE** with the extracted project archive. The only external program inputs are the project chart, including its primary basis, and the Milnor arithmetic in *work/secondary/milnor.py*. The checker uses no saved positive-degree secondary coordinates.

The file **sums.json** specifies sums of (1) and (2). A row $[n,s,d,i,j,k]$ in (1) uses the input $(n,s,i)$, output $(n+d-2,s+4,j)$ and Milnor component $k$ of operation degree $d$. A chart row uses $n,s$, the input mask and the zero-based output index of (2). The verification keeps independent earlier-boundary variables for each chart column and all participating $W$ entries. It checks the four-arrow condition and computes the binary carries and $Y$ terms of the section in (1). Adding all indicated rows cancels the $W$ entries and the earlier-boundary variables. After setting aside the claimed chart bit and constant the remainder is a Boolean polynomial of degree at most two in the secondary coordinates of the two placements.

The two lists in **secondary.json.gz** select ordinary secondary equations. The first applies to $V$, the second to the difference $L=V'+V$. Write $b=\sigma(\delta)$. The equations are
$$
 \delta V+V\delta=b\,u(bb)-u(bb)b,\qquad
 \delta L+L\delta=0.
$$
For either list a row $[n,s,d,i,j,k]$ uses output $(n+d-2,s+3,j)$ and the same conventions as above. A chart row in the first list inserts the indicated entry of the ordinary scalar $d_2$ column, with input and output given by zero-based indices. All its free chart parameters are retained. The second list uses $L_{yx}=0$ on pairs with no two-arrow primary path, by the two-endpoint comparison above. Ordinary binary elimination gives respectively 33,944 and 903 independent rows. Substitution gives the zero polynomial for every claimed remainder. This tests all choices of secondary values satisfying the indicated equations. No gauge choice or search for a realizing solution is needed.

| Parameter | Forced bit | Rows of (1) and (2) | Terms in the remainder before secondary elimination |
|---|---:|---:|---:|
| $p_{2337}$ | 1 | 587 | 12,208 |
| $p_{2249}$ | 1 | 355 | 6,319 |
| $p_{2182}$ | 0 | 8 | 95 |
| $p_{2184}$ | 0 | 36 | 454 |
| $p_{2346}$ | 1 | 352 | 5,892 |
| $p_{2347}$ | 1 | 226 | 3,764 |

The conclusions concern the common third-page columns of the project chart, modulo the indicated earlier boundaries. In particular $d_3 U(200,18)[2]$ has mask $16+4p_{2336}$ and $d_3 U(200,23)[4]$ has mask $32$, in these quotients.

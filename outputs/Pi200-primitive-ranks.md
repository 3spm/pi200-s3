# A rank calculation for successive connected covers of the three-sphere

[Download the replay files](Pi200-primitive-ranks.zip). Extract the archive in its own directory to run the pilot.

**Purpose.** Use the exponent-four bound to replace each homotopy-group classification by two ranks, and use a small Steenrod-module calculation whenever observations on earlier fibers determine a rank. This is a research prototype. The scripts evaluate the early rank calculations in degrees 200 and 201, including the two possible continuations at 13. They do not compute the 199-connected cover or establish a new value of a or b. The filtration-21 proof is independent of this approach.

## Running the pilot

Use Python 3.11 or later with no packages.

    python3 run.py
    python3 run.py --bench
    python3 run.py --min-b 2 --min-g 16
    python3 test.py

The last two rank thresholds in the sample query are hypothetical. The command counts their joint effect on the supplied pair list. It introduces no new mathematical assumption into the saved bounds.

## The terminal test

Write $B_j$ for the j-connected cover of $S^3_{(2)}$. At the first nonzero homotopy group $A=\pi_n B_{n-1}$, with $n>3$, put

$$
g=\dim H^n(B_{n-1};\mathbb F_2),\qquad
 q=\operatorname{rank}(Sq^1:H^n\longrightarrow H^{n+1}).
$$

By Hurewicz and universal coefficients, reduction of $\mathbb Z/4$-valued degree-n classes has image the homomorphisms $A\to\mathbb F_2$ lifting to $\mathbb Z/4$. The Bockstein is $Sq^1$. Under the [exponent-four theorem](https://people.math.rochester.edu/faculty/jnei/mooreexp.pdf#page=2), $a_n=q$ and $b_n=g-q$. At n = 200 this determines both unknowns. The split involution in the project's rank ledger is included in g. The known odd summands disappear upon localization.

To advance one degree take the homotopy fiber of the map to a product of $K(\mathbb F_2,n)$ representing a basis of $H^n$. The residual group is $2A$, an elementary abelian group. Repeat once on this group if nonzero. All higher homotopy groups are unchanged. Each first nonzero cohomology class is primitive by connectivity. Representing primitive classes by maps to Eilenberg–Mac Lane spaces gives H-maps and a multiplication on the homotopy fiber, with inclusion an H-map. When combining different layers in one step, one must check that the later class comes by pullback and the chosen representative is primitive.

## Data to keep

Use binary exponents $u_d$ in the formal Hilbert product $\prod_{d\ge1}(1+t^d)^{u_d}$ of mod-two cohomology. The exponents can be recovered successively by comparing coefficients. They count square-free generator labels, including successive nonzero Frobenius powers. They are not the cohomology dimensions in higher degrees. The first nonzero exponent equals the first nonzero cohomology dimension.

Denote by $f(n,d)$ the number of admissible squares on a degree-n generator having total output degree d and excess at most n. Include the empty word. By [Serre's calculation of Eilenberg–Mac Lane cohomology](https://ncatlab.org/nlab/files/Hatcher_SerreSpectralSequence.pdf#page=55), these labels include the iterated squares of the polynomial generators. The equivalent partition count uses n powers of two summing to d. Indeed for $I=(i_1,\ldots,i_k)$ take $i_j-2i_{j+1}$ copies of $2^j$, with $i_{k+1}=0$, and fill the balance with ones. The number of non-unit copies is the excess. The code implements both counts independently.

Suppose primitive classes $x_i$ of degrees $n_i$ are killed simultaneously. Let $r_d$ be the rank of the **joint** span of all $Sq^I x_i$ in degree d. Keep repeated inputs and simultaneous restrictions in the same matrix. The proposed update is

$$
u'_d=u_d+\sum_i f(n_i-1,d)-r_d-r_{d+1}
                +[d\text{ odd}]\,r_{(d+1)/2}.
$$

Only three ranks enter each queried degree. At degree 200 just the ranks in degrees 200 and 201 enter. No basis of all cup products is stored.

### Derivation and hypotheses for the update

Use connected finite-type cohomology, the multiplicative mod-two Serre spectral sequence of a principal homotopy fiber and the primitive transgressions from the path fibrations. A primitive t has height h a power of two or infinity. This follows by expanding its coproduct. Homogeneous lifts from the quotient by t form a basis over the truncated polynomial algebra on t. They span by induction. To check independence, apply the coproduct and project the right factor modulo t. Take the term of largest right degree occurring among quotient lifts in a proposed relation. Its coefficient is a sum of independent powers of t tensored with independent classes. The same argument shows that a primitive in the ideal of t is a linear combination of positive powers of t, necessarily Frobenius powers. Killing a primitive therefore removes one binary label in degrees $D,2D,\ldots<hD$, where D is its degree. Killing a Hopf ideal by successive primitives in the lowest remaining degree shows that a Hopf quotient decreases each binary exponent. In particular the dimension of primitives in degree d is at most $u_d$.

In the fiber spectral sequence each vertical label $v=Sq^I\iota_{n_i-1}$ of degree $D-1$ transgresses to $t=Sq^I x_i$, modulo earlier targets. The admissibility cutoff for the vertical label is $n_i-1$. Extra words with excess exactly $n_i$ in the base account for the squares of these targets. On each page, square-free monomials give the Koszul differential on the active labels over the remaining base quotient. A zero target is assigned height one. A finite-height target gives a surviving cycle with leading term $t^{h-1}v$ of degree $hD-1$. For tied degrees, process the Koszul columns one at a time by a mapping cone. If $t^h=\sum b_j t_j$ in the base before the page, with j indexing earlier tied columns, add $\sum b_jv_j$ to this cycle. The cokernel is the next quotient and multiplication by this corrected cycle represents the kernel, freely over that quotient. In square-free products an occurrence of a repeated vertical label moves to a later square label, so this basis change is triangular. The row of the corrected cycle is $D-1$, ruling out later outgoing differentials. Future labels have their indicated transgressions by naturality. Thus the computation continues page by page without counting a mixed cycle twice.

In degree d the number of base labels removed is $r_d$, by the primitive ideal observation. At degree $d+1$ the possible chain starts are the vertical labels counted by $\sum f(n_i-1,d)$, and the possible continuations are the $r_{(d+1)/2}$ squares when d is odd. Subtract the active rank $r_{d+1}$. The difference counts exactly the new finite-height cycles of degree d, including zero targets. This gives the update. The arithmetic verifier assumes these geometric inputs. It tests Adem identities and finite ranks, and cannot check a chosen k-invariant or transgression by itself.

## How to supply the ranks

Pull the primitive operations back to one or several earlier fibers where they are explicit words in free unstable modules. Take the joint rank after quotienting by any previous relations. This gives a lower bound. An upper bound comes from the number of available words and the remaining binary labels in the relevant source. Equality certifies a rank given the input restriction. A strict gap must be resolved by an additional restriction or a cochain calculation. The function meet stops on such a gap. In particular one cannot keep only a restriction that fails to detect the full primitive kernel.

For a finite fallback, model a layer by a twisted product with a finite simplicial $K(\mathbb F_2,n-1)$ and the actual normalized n-cocycle. Testing linear dependence of cocycles modulo coboundaries is a finite binary solve degree by degree. A cochain representative of $Sq^a$ on an m-cochain c uses $c\smile_{m-a}c+c\smile_{m-a+1}dc$ in the usual mod-two cup-i convention. This fallback is potentially enormous. The pilot does not implement the full twisted products. The practical question is how often small restrictions or short cochain certificates can replace them. See [Brown's constructive approach](https://doi.org/10.2307/1969664) and [work on effective homotopy](https://arxiv.org/abs/1211.3093) for the broader algorithmic problem.

## Pilot inputs and limits

For the first cover use $H^*B_3=\mathbb F_2[x_4]\otimes\Lambda(y_5)$ with $Sq^1 x=y$. From the fibration with fiber $K(\mathbb Z,2)$ over the three-sphere, the degree-two generator t transgresses to the fundamental class, leaving $t^2$ and the mixed class in degree 5. The integral differential on $t^2$ has coefficient two, giving the Bockstein.

The following are the low-dimensional restriction inputs of the pilot. They are stated explicitly to separate the geometry from the verified matrix computations. Use $v_j$ for the generator of $K(\mathbb F_2,j)$. The low group values can be compared with the [unstable three-sphere table](https://spheres.konradvoelkel.com/classical-unstable/s/3/).

* The degree-five root is seen as $Sq^2 v_3$. The first degree-six root is inherited from $B_4$ and seen as $Sq^2Sq^1v_3$ modulo the degree-five orbit. Its Bockstein vanishes. For the second degree-six root the restriction is $Sq^1v_5$. Its Bockstein is the nonzero inherited degree-seven class, seen earlier as $Sq^3v_4$. Words ending in 1 are counted using this latter observation. The new degree-seven root is observed as $Sq^2v_5$ modulo the preceding orbit.
* The low 2-primary groups at 8, 9, 10, 11 and 12 have types $C_2,0,0,C_2,C_2^2$. Using the [right Hopf composition at 8](https://projecteuclid.org/journals/journal-of-the-mathematical-society-of-japan/volume-51/issue-1/Self-homotopy-groups-of-Hopf-spaces-with-at-most-three/10.2969/jmsj/05110071.pdf), the degree-eight root on $B_7$ is tested on $K_6\times K_5$ as $Sq^2v_6$ together with $(Sq^3+\epsilon Sq^2Sq^1)v_5$. The relation $Sq^2Sq^2=Sq^3Sq^1$ explains the paired term. Both choices of the bit give the same high ranks. The degree-eleven root is taken by pullback from $B_7$. In the queried high degrees the degree-eight orbit alone saturates the upper bounds, so no high coordinate of the degree-eleven root is guessed.
* At 12 the two incoming columns from 8 and the Bockstein of the degree-eleven root exhaust the upper bound of three. The degree-thirteen rank is one from the dimension two at 12 on $B_{11}$. The restriction inputs for the two roots at 12 are $(Sq^5+Sq^4Sq^1)v_7$ and $Sq^2v_{10}$. At degrees 200 and 201 the edge observation detects primitives under the assumptions above. For the odd degree this uses injectivity on the orbit in degree 101, so the square labels also survive the observation. The two high ranks are 58 and 38.
* The extra file layer13.py compares two continuations. With the displayed restriction model for the lift of the first degree-12 relation, the visible ranks are 67 and 48. The possible inherited orbit adds 6 and 4. The resulting degree-200 counts after the first step at 13 are 249 and 239. The remaining low-dimensional test concerns $Sq^2Sq^1$ on the degree-eleven input. The software leaves both branches visible and treats them as conditional. No branch has been used as a bound on the three-sphere group.

| Layer killed | Before | Added labels | Rank at 200 | Rank at 201 | After |
|---|---:|---:|---:|---:|---:|
| 4 | 0 | 1 | 0 | 0 | 1 |
| 5 | 1 | 3 | 1 | 0 | 3 |
| First pass at 6 | 3 | 5 | 0 | 0 | 8 |
| Second pass at 6 | 8 | 5 | 6 | 3 | 4 |
| 7 | 4 | 10 | 2 | 1 | 11 |
| 8 and 11 | 11 | 77 | 11 | 7 | 70 |
| Both at 12 | 70 | 164 | 58 | 38 | 138 |

For a single $K(\mathbb F_2,8)$ through degree 201, the binary count has 2,765 labels. Its full additive cohomology basis through that degree has 72,215,889,533,874 elements, computed from the generating series. This compares two descriptions of a single fiber. It is not a benchmark of a complete homotopy algorithm. The optional benchmark times two families of right operations, with 822,632 input columns across the two target degrees.

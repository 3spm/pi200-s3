# Adams differential lengths and elementary divisors

**Research note • 21 December 2026**

The comparison below applies to the classical stable mod-$p$ Adams spectral sequence. Its proof gives a test for other towers. The test fails to yield an order-four count in the unstable application. See [the application](03-application.md) for the precise obstruction.

This note proposes a rank comparison and a diagonal identity. I have not established a claim of priority. The minimal resolution, vanishing lines, change of rings and the high-filtration comparison with homological Bocksteins are classical. The arguments below derive the asserted inequalities directly from the tower.

## 1. Notation and result

Fix a prime $p$. Work with spectra localized at $p$, put $R=\mathbb Z_{(p)}$, $H=H\mathbb F_p$, $D=HR$, and let $S$ be the local sphere. Write

$$
I=\operatorname{fib}(S\longrightarrow H),\qquad
 J=\operatorname{fib}(S\longrightarrow D)=\tau_{\ge1} S.
$$

Write $I^j$ for the $j$-fold smash power, $I^0=S$, and omit smash signs when unambiguous. The augmentation $I\to S$ gives the tower $I^j X$. Its cofiber layers are $HI^j X$. Use

$$
d_r:E_r^{s,t}\longrightarrow E_r^{s+r,t+r-1}.
$$

The target stem is $m$, so every differential counted below starts in stem $m+1$. Assume $X$ is $c$-connective, meaning $\pi_i X=0$ for $i<c$, of finite type with finitely generated homotopy groups over $R$. Fix $m\ge c$ and $d=m-c$. Put

$$
G=\pi_m X,\qquad A_j=\pi_m(I^j X),\qquad i_j:A_{j+1}\longrightarrow A_j.
$$

Thus $G=A_0$. Write $F^jG=\operatorname{im}(A_j\to A_0)$.

For a finitely generated $R$-module $M$, let $g_i(M)$ be its positive torsion exponents, sorted in decreasing order and padded by zeros. A summand $R/p^g$ contributes $g$. Free summands do not enter. For integers $u\ge0$ put

$$
\rho_u(M)=\dim_{\mathbb F_p}(p^uM)[p]=\#\{i:g_i(M)>u\}.
$$

Let $e=g_1(G)$, with $e=0$ in the torsion-free case. For each **fixed** $s\ge0$ and $u\ge1$, define

$$
D_s(u)=\sum_{r>u}\operatorname{rank}_{\mathbb F_p}
 (d_r:E_r^{s,s+m+1}\longrightarrow E_r^{s+r,s+r+m}).
$$

All ranks in this sum are on the indicated page, after earlier boundaries have been removed. A rank lower bound from a subset gives a lower bound on the sum. An upper bound requires control of the entire sum.

Choose $\ell\ge0$ so that the map $I^\ell P\to P$ factors **as a map of spectra** through a $D$-module, where $P=\tau_{\le m}X$. Section 4 supplies a uniform choice. For a $D$-module $X$ one can take $\ell=0$.

**Theorem 1.** For every $s\ge0,\ u\ge1$,

$$
\boxed{\ D_s(u+\ell)\ \le\ \rho_u(G).\ } \tag{1}
$$

In particular all differentials into stem $m$ vanish for $r>\ell+\max(1,e)$. A rank $h$ differential of length $r\ge\ell+2$ forces at least $h$ cyclic torsion factors of orders at least $p^{r-\ell}$. One cannot generally add these inferences across different source filtrations.

The sharper form uses the lift $\widetilde p:S\to I$ of $p$, unique in $\pi_0 I$. Put

$$
\eta_j:G\to A_j,\quad \eta_j=(\widetilde p^{\,j}\wedge X)_*,\qquad
 N_j=\ker\eta_j,\qquad g_{j,i}=g_i(G/N_j).
$$

Let $h:G\to H_m(X;R)$ be the integral Hurewicz map localized at $p$, and let $\kappa$ be the least integer with $p^\kappa \ker h=0$. Then $0\le\kappa\le\ell$, and

$$
g_{j,i}-1\le g_{j+1,i}\le g_{j,i},\qquad
 g_i(G)-\kappa\le g_{j,i}\le g_i(G).
$$

The following number counts exactly the entries above $u$ that retain their value in this step.

$$
C_s(u)=\#\{i:g_{s+1,i}=g_{s,i}>u\}.
$$

Then

$$
\boxed{\ D_s(u+\ell)\ \le\ C_s(u)\ \le\ D_s(u).\ } \tag{2}
$$

Two consequences relate different source filtrations. For $1\le k\le s+1$ and any $k$-element subset $T\subseteq \{0,\ldots,s\}$,

$$
D_s(u+\ell)\le \rho_{u+k}(G)+\sum_{j\in T}D_j(u).                 \tag{3}
$$

With $x_+=\max(x,0)$, one also has

$$
\sum_{s\ge0}\big(\rho_{u+\kappa}(G)-D_s(u)\big)_+
 \le \kappa\,\rho_{u+\kappa}(G).                                 \tag{4}
$$

Consequently, for any finite set of columns $T$ with $|T|>\kappa$,

$$
\rho_{u+\kappa}(G)
 \le \left\lfloor\frac{\sum_{s\in T}D_s(u)}{|T|-\kappa}\right\rfloor .
$$

A certified upper bound on $\kappa$ may replace it throughout (4). When $h$ is injective, (2) has middle term $\rho_u(G)$. For $D$-modules the two sides are equal. This last case agrees with the familiar cyclic Bockstein calculation in [May–Milgram, Lemma 3](https://www.math.uchicago.edu/~may/PAPERS/34.pdf#page=2).

**Reading (2) as a matching.** Sort the lengths $r\ge2$ leaving the given bidegree, counted with rank. Sort the exponents at least two retained by the step $s\to s+1$. Pad both lists by ones. Corresponding entries satisfy

$$
\text{retained exponent}\ \le\ \text{length}\ \le\ \text{retained exponent}+\ell .
$$

This follows by testing the two tail inequalities at every integer threshold. It compares ordered lists. It does not give a canonical generator or a bijection of individual homotopy classes.

## 2. The exact couple and the image estimate

For $s,u\ge0$ put

$$
K_{s,u}=\ker i_s\ \cap\
       \operatorname{im}(A_{s+1+u}\longrightarrow A_{s+1}).
$$

The kernel of $i_s$ is the image of the connecting map
$\partial:E_1^{s,s+m+1}\to A_{s+1}$, hence is elementary abelian. In the ordinary exact couple the $r$-cycles viewed in $E_1$ are

$$
Z_r=\partial^{-1}(K_{s,r-1}).
$$

Indeed the obstruction $\partial x$ must lift through $r-1$ transitions. All incoming boundaries are images from the tower and have zero connecting map. Hence $Z_r/Z_{r+1}$ has dimension equal to the rank of $d_r$, and $\partial$ identifies it with $K_{s,r-1}/K_{s,r}$. In particular $E_2^{s,s+m+1}\twoheadrightarrow K_{s,1}$. Once $K_{s,u}$ is eventually zero,

$$
D_s(u)=\dim K_{s,u}.                       \tag{5}
$$

The proof below supplies this eventual vanishing, so (5) does not depend on a completion convention. The quotient formula and the surjection from $E_2$ work without eventual vanishing.

**Image estimate.** For $j\ge0,\ u\ge1$,

$$
\eta_j(p^{u+\ell}G)
 \ \subseteq\ \operatorname{im}(A_{j+u+\ell}\to A_j)
 \ \subseteq\ \eta_j(p^uG).                                     \tag{6}
$$

The left inclusion follows by applying the transitions to $\eta_{j+u+\ell}$. More generally $\eta_j(p^uG)\subseteq\operatorname{im}(A_{j+u}\to A_j)$.

For the right inclusion first replace $X$ by $P$. The fiber of $X\to P$ is $(m+1)$-connective, and all $I^j$ are connective. This preserves each $A_j$ and each transition. Here and below truncations of spectra use the homotopy $t$-structure.

We need the following splitting over $D$.

$$
D\wedge I\simeq D\oplus V,\qquad
 D\wedge\widetilde p=(1,0),\qquad D\wedge(I\to S)=(p,0),
$$

where $V$ is a sum of positive suspensions of $H$. In fact $D\wedge H$ has $\pi_0=\mathbb F_p$ and $\pi_1=0$, since the cofiber of $S\to D$ is at least 2-connective. All its homotopy groups are killed by $p$. Choose a homogeneous basis. Each basis element is represented over $D$ by a suspended copy of $D$, and extends over the cofiber of $p$, namely the corresponding suspension of $H$. Their sum gives an equivalence by homotopy groups. The unit from $D$ lands in the bottom copy of $H$. Taking fibers gives the splitting, with $V$ contributed by the positive copies shifted down by one. The lift of $p$ selects the bottom $D$, since $\pi_0 V=0$.

For any $D$-module $B$, there is a natural equivalence

$$
I^j B\simeq (D\wedge I)^{\otimes_D j}\otimes_D B.
$$

The transition $I^{j+u}B\to I^j B$ vanishes on every term containing $V$ when $u\ge1$. Dropping a $V$-factor gives zero, and if one is retained the factor $p^u$ kills it as a $D$-module. The pure term is multiplication by $p^u$, followed by the inclusion defined by $\widetilde p^{\,j}$. For a factorization $I^\ell P\to B\to P$, the composite

$$
I^{j+u+\ell}P\to I^{j+u}B\to I^j B\to I^jP
$$

is the required transition, by associativity and naturality. This proves (6). The restriction $u\ge1$ is essential to this proof.

## 3. Counting the retained exponents

The bottom splittings after smashing with $D$ imply $N_j\subseteq\ker h$. Also $N_0=0,\ N_j\subseteq N_{j+1}$ and $pN_{j+1}\subseteq N_j$, the last relation following from $i_j\eta_{j+1}=p\eta_j$. Multiplication by $p^\ell$ on $P$ factors through the same $B$, by precomposing with $\widetilde p^{\,\ell}$. The Hurewicz map for $B$ is split injective by its module action. Naturality therefore kills $\ker h$ under $p^\ell$, using the isomorphism on $H_m(-;R)$ from $X$ to $P$.

The quotient $G/N_j\to G/N_{j+1}$ has kernel killed by $p$. It induces a surjection on torsion, and there is a reverse surjection on torsion onto $p\,\operatorname{tors}(G/N_j)$ by multiplication by $p$ on lifts. For an epimorphism of finite $p$-groups the sorted exponents decrease coordinatewise, by applying the map to all quotients $p^u M/p^{u+1}M$. This proves the successive bounds. Using $p^\kappa N_j=0$ in the same argument proves the total bound. All these arguments apply to the torsion summands because the relevant kernels are finite.

Intersecting (6) for $j=s+1$ with $\ker i_s$ gives

$$
K_{s,u+\ell}\ \subseteq\
 \ker i_s\cap\eta_{s+1}(p^uG)\ \subseteq\ K_{s,u}.                \tag{7}
$$

The middle term is the kernel of the epimorphism

$$
p^u(G/N_{s+1})\longrightarrow p^{u+1}(G/N_s),
 \qquad [x]\longmapsto [px].
$$

Its kernel is elementary and its free part contributes nothing to the kernel. The induced map on torsion is onto, since a lift of a torsion element is torsion whenever the kernel is finite. Its kernel dimension is therefore

$$
\sum_i\left((g_{s+1,i}-u)_+-(g_{s,i}-u-1)_+\right)= C_s(u).
$$

A drop by one contributes zero, an unchanged exponent greater than $u$ contributes one. For $u\ge\max(1,e)$ the middle term vanishes, supplying the required eventual vanishing. Equations (5) and (7) prove (1) and (2).

For (3), consider the indices counted by $C_s(u)$. If the original exponent is at most $u+k$, it cannot have dropped at every step in $T$ and still exceed $u$ at stage $s+1$. It is counted at least once among the $C_j(u)$ for $j\in T$. The other indices number at most $\rho_{u+k}(G)$. Apply (2). For (4), each of the first $\rho_{u+\kappa}(G)$ coordinates always exceeds $u$ and can drop at most $\kappa$ times. Each missing contribution at stage $s$ requires one such drop. Summation proves the bound.

**An obstruction from the first column.** If $p^2G=0$ and $E_2^{0,m+1}=0$, then $K_{0,1}=0$. One has $\eta_1(pG)\subseteq K_{0,1}$, since $i_0\eta_1(px)=p^2x$ and $\eta_1(px)=i_1\eta_2(x)$. Thus $pG\subseteq N_1$ and $C_s(u)=0$ for all $s\ge0,u\ge1$. Consequently $D_s(\ell+1)=0$, independently of $\rho_1(G)$. This is also (3) with $T=\{0\},u=1$. This obstruction only uses the indicated algebra of the tower, including the nested kernels.

## 4. A bound depending only on the range of degrees

Sufficient for the factorization in Theorem 1 is the nullity of

$$
I^\ell J\longrightarrow J\longrightarrow\tau_{\le d}J .
                                                                    \tag{8}
$$

To see this, take the function spectrum $B=F(D,P)$, a $D$-module by precomposition. The triangle $J\to S\to D$ gives a fiber sequence $B\to P\to F(J,P)$. The obstruction to factoring $I^\ell P\to P$ through $B$ is adjoint to the composite

$$
I^\ell JP\longrightarrow JP\longrightarrow P .
$$

The latter arrow factors through $(\tau_{\le d}J)P$. Indeed the fiber before truncation is at least $(d+1+c)=(m+1)$-connective and $P$ is $m$-truncated. Equation (8) now kills the obstruction. Only existence of a factorization is required.

Here are explicit permissible values of $\ell$, denoted by $L_p(d)$. Take $L_p(0)=0$. For $d>0$ take

$$
\begin{split}
 L_p(d)&=\left\lfloor\frac{d+2}{2p-2}\right\rfloor && (p\text{ odd}),\\
 L_2(d)&=\max\big(\{s\ge1:q_2(s)\le d\}\cup\{0\}\big),\\
 q_2(4k)&=8k-1,& q_2(4k+1)&=8k+1,\\
 q_2(4k+2)&=8k+2,& q_2(4k+3)&=8k+3.
 \end{split}                                                       \tag{9}
$$

Only positive $s$ occurs in the maximum. In particular the diagonal $h_0$-tower is exempt from the positive-stem vanishing line. The coarser $L_2(d)=\lfloor(d+1)/2\rfloor+1$ also works for $d>0$.

**Derivation.** Write $\mathcal A$ for the Steenrod algebra and use $\operatorname{Ext}^{s,t}_{\mathcal A}(M,\mathbb F_p)$ with internal degree $t$ represented by a target shift $\Sigma^t$. In the rest of this section cohomology is mod $p$. There is a short exact sequence

$$
0\to\Sigma H^*J\to H^*D\to\mathbb F_p\to0 .
$$

The Ext of $H^*D$ is concentrated on the diagonal by change of rings over the exterior algebra of the Bockstein. For $t-s>0$, the long exact sequence at internal degree $t+1$ therefore gives

$$
\operatorname{Ext}^{s,t}(H^*J,\mathbb F_p)
 \cong \operatorname{Ext}^{s+1,t+1}(\mathbb F_p,\mathbb F_p).
$$

The shifts here follow from $\operatorname{Ext}^{s,t+1}(\Sigma M,\mathbb F_p)=\operatorname{Ext}^{s,t}(M,\mathbb F_p)$. There are no nonpositive stems for $J$, which starts in degree one.

The classical positive-stem lower bounds at filtration $f>0$ are $t-f\ge (2p-2)f-2$ at odd primes and $t-f\ge q_2(f)$ at two. See [Mathew, Proposition 3.3](https://arxiv.org/pdf/1501.07561#page=6) for the odd bound and the coarser bound at two, and [Lin, Theorem 4.25, after Adams](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/lin-weinan.pdf#page=24) for the sharper positive-stem values. We use only the positive-stem statement. The Ext shift for $J$ was derived above to fix the convention independently. At $f=L_p(d)+1$ all positive sphere stems through $d$ vanish. Thus at filtration $\ell=L_p(d)$ the minimal resolution for $J$ has no generator of stem at most $d$.

For completeness, a minimal mod-$p$ resolution of a bounded-below finite-type spectrum $Y$ has stages $Y_0=Y$, $Y_{n+1}\to Y_n\to P_n$, where $P_n$ is a sum of shifts of $H$ corresponding to minimal generators of $H^*Y_n$. There are finitely many in each degree, and degrees are bounded below, so the sum agrees with the product. The cohomology map is a free cover. Its kernel desuspended once is $H^*Y_{n+1}$. Thus the generator degrees of $H^*Y_n$ are precisely the stems of the Ext basis at $n$. This is the minimal resolution argument used in [Mathew, Proposition 3.2](https://arxiv.org/pdf/1501.07561#page=5).

The canonical map $I^n Y\to Y$ factors through $Y_n$. Induct on $n$, using that the next transition is zero after smashing with $H$, and therefore has zero composite with every map to $P_n$. The stages here have finitely generated homotopy groups over $R$ by the fiber sequences. If $H^*Y_n$ vanishes through degree $d$, so does $\pi_*Y_n$ there. Otherwise the first nonzero homotopy group survives mod $p$ by finite generation and the bottom-degree Hurewicz isomorphism. Applying this argument to $J$ makes $J_\ell$ at least $(d+1)$-connective and proves (8). For $d=0$, (8) holds directly.

## 5. An exact identity along a target filtration

This independent refinement uses the **sphere** resolution. It does not require a choice of comparison with a minimal resolution of $X$. Write $B=H_m(X;R)$. Let $N\ge1$ be such that the sphere Ext groups in stems $1,\dots,d$ vanish for all filtrations $n\ge N$. For example $N=L_p(d)+1$ works.

**Theorem 2.** There is a sequence of surjections with elementary kernels

$$
B=B_N\twoheadrightarrow B_{N-1}\twoheadrightarrow\cdots
    \twoheadrightarrow B_0=F^N G,\qquad
 B_j=\operatorname{im}(A_N\to A_j)\quad(0\le j<N).
$$

For $v\ge0$, $F^{N+v}G=p^v F^N G$. If $0\le s<N$ and $r=N+v-s\ge2$, then

$$
\operatorname{rank}d_r^{s,s+m+1}
       =\rho_v(B_{s+1})-\rho_v(B_s).                               \tag{10}
$$

In particular for every $v\ge1$,

$$
\boxed{\ \rho_v(F^N G)=\rho_v(H_m(X;R))
       -\sum_{s=0}^{N-1}\operatorname{rank} d_{N+v-s}^{s,s+m+1}.\ } \tag{11}
$$

Only differentials crossing from a source to the left of $N$ into the single target filtration $N+v$ enter the sum. For $s\ge N$ one has $D_s(u)=\rho_u(B)$ for $u\ge1$. The group recovered by (11) is the high-filtration subgroup. For $v=0$ the last term of the proposed sum would be a first differential, so (11) is not asserted there.

**Proof of the tower comparison.** Write $Y_n$ for the minimal resolution stages of the sphere. There are splittings

$$
I^n\simeq Y_n\vee W_n
$$

with $W_n$ a sum of positive suspensions of $H$. They can be chosen so that each transition is the minimal transition on the first summand and zero in the other matrix entries.

Here are details of that assertion. Start with $W_0=0$. In $I\wedge W_n\to W_n$ the arrow vanishes, since $W_n$ is an $H$-module. The source is again an $H$-module. Decompose $H\wedge Y_n$ into suspensions of $H$ using a homogeneous basis dual to a basis of $H^*Y_n$ containing the chosen minimal generators. In the unit map from $Y_n$, the extra components are Steenrod operations on the minimal components, summed in each degree. A triangular change of target subtracts them. Taking fibers now splits $I\wedge Y_n$ as $Y_{n+1}$ plus the desuspension of those extra factors, with transition zero on the extra factors. Boundedness below and degreewise finiteness justify the changes of coordinates into products. All the new $H$-summands have positive degree, as $I^{n+1}$ is connective and $\pi_0(I^{n+1})=R$ has no $p$-torsion. The last equality follows from the bottom smash formula for connective spectra and $\pi_0I=pR$.

The factorization $S\to D\to H$ induces $q:I\to D$ by identifying the fiber of $D\to H$ with $D\xrightarrow{p}D$. The composite of $q$ with $\widetilde p$ is the unit. In the triangle $J\to I\to D\to\Sigma J$ the boundary is $D\xrightarrow{p}D\to\Sigma J$. It vanishes after smashing with $H$, so $q$ is onto in mod-$p$ homology. The products $q_n:I^n\to D$ of $n$ such maps are likewise onto in mod-$p$ homology by the Künneth isomorphism and the unit of $D$. They commute with transitions over multiplication by $p$. Since $W_n$ is positive, its map to $D$ vanishes.

For $n\ge N$, $H^*Y_n$ has one bottom generator and no other generators through degree $d$, by the sphere Ext assumption. Therefore $H^*D\to H^*Y_n$ is surjective through $d$, as the unit class maps to the bottom generator. It is injective in every degree by the preceding homology surjection. The fiber of $Y_n\to D$ has zero mod-$p$ homology through $d$, using surjectivity in degree $d+1$ as well. By the same finite generation and bottom Hurewicz argument it is $(d+1)$-connective. Hence $\pi_m(Y_n X)\cong B$ for all $n\ge N$. On these summands each transition between such stages is multiplication by $p$, with the other entries zero. This also shows why one needs control of the sphere stages and their maps, not just a list of dimensions in a single stem.

**Counting.** Use the $Y_N$-summand to identify $B_N$ inside $A_N$. Its projection to $A_{N-1}$ has image $B_{N-1}$ because the other summand maps to zero. The asserted surjections have elementary kernels as restrictions of the $i_s$. For $0\le j<N$ and $v\ge0$ the image of $A_{N+v}$ in $A_j$ is $p^vB_j$. For $j=N$ the same holds with $v\ge1$, exactly the range needed when $s=N-1$. In particular this proves the formula for $F^{N+v}$.

For the stated $s,r,v$, the group $K_{s,r-1}$ is the kernel of $p^vB_{s+1}\to p^vB_s$. Its dimension is the difference of the torsion lengths of these groups. Passing to $K_{s,r}$ replaces $v$ by $v+1$. The difference of these two kernel dimensions is (10), since the loss of torsion length under multiplication by $p$ on $p^vM$ is $\rho_v(M)$. Sum over $s$ to get (11). For $s\ge N$, $K_{s,u}$ identifies with $(p^u B)[p]$, proving the last assertion.

The diagonal sum in (11) is permissible because it telescopes between different subgroups. Summing unrelated columns in (1) would count the same summand multiple times. The high-filtration portion is consistent with [May–Milgram, Theorem 5](https://www.math.uchicago.edu/~may/PAPERS/34.pdf#page=2). Their comparison concerns the Bocksteins of integral homology.

[Sharp examples and audit](02-audit.md) · [Application to the three-sphere](03-application.md)

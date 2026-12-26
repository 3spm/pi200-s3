# A primary EHP comparison for the degree-73 third differential

Write $U_m(a,f)$ for the unstable Adams second page of $S^m$ in **absolute** homotopy degree $a$ and filtration $f$. The internal degree is $a+f$. Masks in square brackets use the ordered minimal bases of `compact.cpp`, starting at bit 1. In the ordinary three-sphere coordinates set

$$x = U_3(73,11)[1],\qquad y = U_3(72,14)[1].$$

Then $d_3[x]=[y]$ on the third page. The [signed equations](README.md#the-signed-equations) prove $d_2 U_3(73,12)=0$, so $y$ is nonzero on this page.

## Three comparison maps

Use suspension $E$, stabilization $S$ and the EHP map
$P:U_9(a,f)\to U_4(a-2,f+2)$. These commute with the unstable Adams differentials by [Baer, Proposition 2.1](https://arxiv.org/pdf/2609.23984#page=3). The primary calculation below uses their usual lambda resolution descriptions.

Also use the retraction
$$
 \rho: U_4(a,f)\longrightarrow U_3(a-1,f).
$$
Here are details justifying it on Adams pages. Let $C^\bullet$ be the mod-two Bousfield–Kan resolution, $F_m$ a minimal free unstable-module resolution of the degree-$m$ sphere module, and $B=BS^3$. The bottom inclusion $j:S^4\to B$ is adjoint to an equivalence $S^3\to\Omega B$. Use the diagram
$$
 C^\bullet S^3\longrightarrow \Omega C^\bullet S^4
              \xrightarrow{\Omega C^\bullet j}\Omega C^\bullet B .
$$
The left map is the suspension comparison. The canonical map into the looped resolution comes from the natural map from the free simplicial vector space on loops to the loops on the free simplicial vector space, extending the looped unit linearly. It is compatible with the unit and multiplication by linearity. The composite is this comparison for $B$ after the adjoint equivalence.

For clarity, the composite is an isomorphism from page two. In the [primary comparison](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/work/differentials/tracks.md), normalized desuspended cohomology indecomposables of the cosimplicial GEMs compute $\Omega F(M)$ for a free unstable-module resolution of $M$ when cohomology is the free unstable algebra $U(M)$. On this occurrence $\Omega$ denotes the left adjoint to suspension of modules. The scalar coefficients in this complex compute the page-two coordinates, with homotopy degrees lowered by one after looping. For $B$ the cohomology is polynomial on its degree-four class $z$. The module $M$ is spanned by $z,z^2,z^4,\ldots$, with injective top square. Thus $\Omega M=\Sigma^3\mathbb F_2$ and all positive derived loops vanish by the exact sequence in [Nguyễn Thế Cường, §3](https://www.viasm.edu.vn/Cms_Data/Contents/viasm/Media/file/ntcuong.pdf#page=3). So $\Omega F(M)$ is a free resolution of the three-sphere module. To make the basis comparison explicit, the primary matrices along the diagram above act contravariantly by chain maps
$$
 \Omega F(M) \xrightarrow{J}\Omega F_4 \xrightarrow{D} F_3 .
$$
Here $J$ comes from $j$ on normalized desuspended indecomposables and $D$ is the usual algebraic suspension comparison described below. Both preserve the bottom augmentation. Thus $D J$ is a homotopy equivalence between free resolutions of the same module. In particular the composite of the maps of Adams pages is invertible from page two.

Define $\rho$ by $\Omega C^\bullet j$ followed by the inverse of that composite on Adams pages. Then $\rho E=1$. On primary matrices $\rho$ is dual to
$$
 R:F_3\xrightarrow{(D J)^{-1}}\Omega F(M)\xrightarrow{J}\Omega F_4 ,
$$
using a chain homotopy inverse.
No assertion about exactness of $\Omega F_4$ in positive degrees is necessary.

## Primary computations

The columns list masks of the images of consecutive basis vectors. For stabilization the displayed basis is that of $S^{85}$, beyond instability in every bidegree used here.

| Group on $S^9$ | $P$ | $S$ |
|---|---|---|
| (76,9) | 1, 4 | 1, 0 |
| (75,11) | 2, 0 | 0, 3 |
| (75,12) | 1, 4 | 1, 0 |

At both (73,11) and (72,14) on $S^3$, $E$ has columns 1, 2. Thus $P U_9(76,9)[1]=E x$ and $P U_9(75,12)[1]=E y$.

To control the other output bit use the primary chain map
$$
 W_s:(\Omega F_4)_{s+1}\longrightarrow (F_7)_s .
$$
Start by sending the loop of the unique degree-eight generator of $F_{4,1}$ to the bottom generator in $F_{7,0}$ and the other generators to zero. Extend by free lifting into the exact target resolution. The augmentation obstruction vanishes by minimality. On cochains the column of $W$ from $U_7(73,13)$ to $U_4(73,14)$ is 4. But $W R$ is chain nullhomotopic, since its initial class lies in $U_3(7,1)=0$. Explicitly the initial augmentation coefficient vanishes and the homotopy lifts successively through the exact target. Hence $\rho U_4(73,14)[4]=0$. This argument uses no geometric naturality for $W$.

For the matrix of $P$, the algebraic EHP connecting homomorphism at the sphere of dimension 4 is left multiplication by $d\lambda_4=\lambda_3\lambda_0+\lambda_2\lambda_1$. In fact the connecting lift of a cycle $b\in\Lambda(9)$ is $\lambda_4 b$. By the usual cochain formula for the free lambda resolution, left multiplication by this cycle is dual to a chain map $F_{4,s+2}\to F_{9,s}$. The formula with coefficient $u$ is
$$
 d(w\otimes u)=dw\otimes u+\sum_{i>0}w\lambda_{i-1}\otimes Sq^i u .
$$
The chain identity follows by associativity. This initial class is nonzero, since $\lambda_4\notin\Lambda(4)$ and no other length-one word has its degree. It spans the kernel of $E:U_4(7,2)\to U_5(8,2)$, whose columns are 1, 1. Thus its mask in minimal coordinates is 3. The chain lift with this initial mask is unique up to homotopy because the resolution of the nine-sphere module is exact. Similarly the suspension columns come from $\Omega^{r-m}F_r\to F_m$ with initial coefficient one. This is the map dual to the inclusion of lambda complexes, identified by the same uniqueness argument.

## The stable input and the conclusion

Set $b=U_9(76,9)[1]$. Its stabilization is the first bit in the two-dimensional stable group at stem 67 and filtration 9. Multiplication by $h_0$ on these two basis elements has columns 0, 1, as read from the $Sq^1$ terms. So $S b$ is the unique nonzero class killed by $h_0$, namely $C''$. The other generator $X_3$ has nonzero $h_0$ product. The stable input is
$$
 d_2 C''=0,\qquad d_3 C''=nm\ne 0 .
$$
See [Isaksen, Wang and Xu, Table 6](https://arxiv.org/pdf/2001.04511#page=118) after inverting $\tau$. In the archived Kervaire sphere database the two generators have IDs 105 and 106 respectively. The single-term relation $h_0 C''=0$, the basis monomial $h_0 X_3$ and the nonzero classical third differential at (67,9) are also recorded there.

Now $d_2 b$ maps to zero under $S$ and under $P$, the latter since $P b=E x$ and $U_3(72,13)=0$. The two maps are jointly injective on (75,11) by the middle row of the table. Thus $d_2 b=0$. For any second-cycle representative $z'$ of $d_3[b]$, its stabilization represents the nonzero class $nm$. The last row forces $z'=U_9(75,12)[1+2c]$ for some bit $c$. Applying $\rho P$ sends this to $y$ regardless of $c$. Since $\rho P b=x$, naturality gives $d_3[x]=[y]$, as claimed.

## Reproducing the finite calculations

Run `python3 -B run.py ARCHIVE` with the unpacked archive, a C++20 compiler and Python 3.11 or later with SQLite deserialization. The script uses a temporary directory. It changes the dimension parameter and maximum word degree in `work/src/compact.cpp` to rebuild the six small resolutions. It checks the three-sphere matrices byte for byte through stem 73 against work/wide. The lift code expands Steenrod words in the target free modules, imposes instability at the lowered generator degrees and solves the chain-map equations by elimination. It checks the columns in the proof and reads the archived stable input. The topological comparisons and the ordinary incoming second differential are separate arguments.

# A single possible direction at filtration 17

We retain the principal tower, convergence, finite-source, signed comparison and exponent assumptions used in [no16](no16.md), [the Moore plane](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/batch_20261215/transfer/plane16.md) and [last13](last13.md). The numerical claims below are conditional on that same framework. We use the notation of [jump15](jump15.md), with $W_s=U(202,s)$, $V_s=U(203,s)$. A bare chart number is a binary mask. Let $e$ be the right $\eta$-product. On actual groups $Re=2$ by the [power identity](identities/power.md).

In $X_{13}$ let

$$
D=\langle24,38,20,4\rangle .
$$

For a half $x\in F^{13}X$ with leading symbol in $D$, including zero, the following implication holds.

$$
2x\in F^{17}X\quad\Longrightarrow\quad 2x\in F^{18}X.
$$

In particular $c_{17}\le1$. Indeed every half in question can first be normalized as in [jump15](jump15.md). The remaining space is contained in $D+\langle32\rangle$, so its map into the grade-17 doubles has rank at most one. If that rank is one, **every normalized half of a later double has leading symbol in $D$**. This last statement follows by taking the kernel of the induced nonzero map from the one-dimensional quotient.

## Two technical conventions

Use the relative stages $P[i,j]$ and the two-layer image groups of [sigma17](sigma17.md). The corresponding exact sequences and constructions for a suspended finite source are used throughout. A relative connecting class extends on its tail. One can subtract such a class and lift off its first layer when the leading symbols agree. Initial first boundaries are included in this procedure. A primary cycle that is a second cycle lifts through two more stages. Vanishing modulo second boundaries of its third obstruction gives a lift through three more stages, after changing a preceding choice. For a map trivial on reduced mod-two cohomology use the one-step refinement in [the partial product argument](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/batch_20261215/transfer/PROOF.md). The raw comparisons below use minimal coordinates, obtained by the primary scalar cancellations in the [signed comparison](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/bockstein_20261214/R_secondary.md).

We spell out the commutations needed when using a partial input. With a single extra stage at the upper end, two homotopic factorizations by cohomologically zero right maps give the same extension there in our dimensions. The ambiguity is the difference of the paths nulling the pullback of the obstruction in the next classifying GEM. Project onto the component of that GEM in the degree of the suspended final source. The original obstruction and pullbacks to intermediate complexes can be restricted to the lower-dimensional factors, as those complexes have strictly smaller dimension than this degree. The comparison homotopy factors through the original source, so that component of the path difference is zero. The same argument at a lower endpoint compares the choices after lifting off **one** layer. It applies also with two cells, by testing the two degrees separately or first restricting to the cell on which a specified comparison is made. All commutations here are suspended stable source identities in the stable range. A sign has no effect on a leading binary symbol.

One use below compares two successive steps at the upper end. Denote by $j$ pullback by top pinch, by $\alpha$ a lift of $\sigma^2$ to the Moore source, and by $\eta_M$ the smash of $\eta$ with its identity. Suppose a partial Moore map has first obstruction pure top in layer $t$. Compare $e\alpha$ and $\alpha\eta_M$ through layer $t+1$. Here and below operation order is functional order. Work on the connecting class in the two-layer fiber $P[t,t+1]$, with suspension understood. The two candidate extensions are obtained by nulling this connecting class after the two pullbacks. This description follows by lifting the first pullback off the first GEM and nulling its pullback in the last GEM, precisely the path model of the one-step refinement. The difference of the two nulls is additive and natural in the connecting class. A change supported on the last GEM contributes zero by the single-stage observation. Split off the pinch of a two-layer representative of the ordinary top symbol. This leaves only that last GEM, so it suffices to check a pure pinch.

On the pinch the comparison interchanges $\eta$ with the two successive $\sigma$'s. In a two-layer fiber the null from three such factors is independent of grouping. In fact, lift off the first GEM with the first factor and null in the second with the last factor. The intermediate path can be supplied on either side, with the same homotopy obtained by applying a GEM nullhomotopy along that path. Equivalently, changing a lift off the first layer adds a connecting image which pulls back trivially by the remaining factor, and the difference of two nulls for the first two factors pulls back trivially in the final GEM. Interchanging the last two factors now takes place on a single GEM after the first factor. Interchanging the first two gives zero difference on the first GEM by the dimension observation and any remaining difference pulls back trivially by the last factor. A change of the homotopy after projecting to the sphere is a sphere track of stable degree 16. It acts trivially on two layers because its only possible primary cell operation $Sq^{17}=Sq^1 Sq^{16}$ is decomposable and hence zero across those two cells. This verifies comparison through the stated upper end. We do not commute arbitrary longer partial products by this argument.

## Normalizing the obstruction

Choose a relative representative of $x$ on the tail starting at 13. Its double vanishes through 16 there. The omitted sources in grade 12 give zero through these stages by [protect](protect.md), [lift201](lift201.md) and [sigma16](sigma16.md). Thus there is a Moore extension $m$ on $M(201)$ through 16. Its continuing obstruction is the pinch of the double, using the chosen null through 16. This is the two-fiber calculation of [lock20](lock20.md). It follows also by taking the two homotopy fibers for the degree-two map and the tower restriction in opposite orders. The bottom extends along the whole tail.

Use the [extension $A$ of $\alpha$ over the Moore source](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/batch_20261215/transfer/rankcuts.md#the-other-intervals). On

$$
v\in\langle16,32,64,128\rangle\subset M(186,12)
$$

its four leading columns are $1536,2464,1280,256$, with bottoms $24,38,20,4$. Choose $v$ giving the bottom of $m$. Its top discrepancy from $Av$ in grade 13 can be removed by subtracting a pinch of $Z_{13}$ through 16 by [delta](delta.md). The pinch has zero bottom, and all third columns of $Z_{13}$ vanish modulo 4. Such a change can alter the obstruction at 17 only by an incoming ordinary boundary, which is harmless. For use through 19 below, take the pinched representative through 19 when $I_{13}=0$.

The input $v$ is a second cycle. Its third obstruction at $M(185,15)$ lies in $\langle1,2,4,264\rangle$ with no second ambiguity. On these four masks $A$ has columns $0,0,12,4096$. Since the leading $Av$ extends through 16, the output is zero modulo 4. Thus

$$
d_3v\in\langle1,2\rangle
$$

is pure top. In particular the bottom $u$ of $v$ extends through 15. The product $Av$ constructed from a lift of $v$ through 14 has zero literal obstruction at 16. It can therefore be compared to $m$ there. After matching the first symbol the difference starts at 14 on a Moore second cycle.

## Bounding the ordinary product

The primary $u\eta$ vanishes. Its next symbol at $U(186,14)$ is 0 or 3 by the $\eta$-cone, with no next primary change. Remove 3 by the second boundary of $U(187,12)[1]$. We claim that the resulting symbol at $U(186,15)$ has bit 8 zero.

Indeed take the obstruction of the extended $u$ beginning at $U(184,16)$. It extends on its tail, so its leading symbol is a second and third cycle. The second columns on $2,4,32$ are 16 and the other columns are zero. The third columns of 1 and 6 are 8 modulo 16 and those of the other basis elements vanish. The simultaneous space is

$$
\langle7,34,8,16,64,128\rangle .
$$

Its primary $\eta$ vanishes. The hidden $\eta$ on this basis has columns $8,6,0,0,0,6$, modulo the next primary and incoming second changes. Test 6 kills all these values and ambiguities. Thus the product extends through 17 and the test kills the obstruction at 18. On second cycles at $U(186,15)$, the tested third image is exactly bit 8. This proves the claim by the two-layer obstruction calculation. In particular it applies to the lift determined by the bottom of $v$, since changing layer 15 of $u$ changes the product only starting at 16.

For $\eta_M v$ the primary vanishes as well. Cancel the same bottom 3 using $d_2 M(188,12)[2]=58$. The residual symbol at 14 is pure top, on $U(187,14)$. Each top extends through 16 and its double $\sigma$-product has zero primary composite. Remove a pinch of such a lift. The bottom still has the bit-8 vanishing just proved. Now $\alpha$ on the bottom at 15 has columns $(2,2,0,8,0)$, hence gives at most 2 at $Z_{16}$. The upper-end comparison above applies because the obstruction of $v$ is pure top. We have computed the ordinary product of the bottom of $Av$ through 16, allowing subtraction of connecting images.

The remaining ordinary second cycles at 14 have basis $2,5,8,16,32,65$. Their primary $\eta$ is zero and their next images lie in $\langle4,16\rangle$, including next primary changes. We may consequently represent $ex$ starting at 16 in $\langle2,4,16\rangle$. Its $R$-image vanishes through 16. The primary columns $(1,0,2,4,0)$ and the sole incoming line 4 at $X_{16}$ exclude the 4 component at $Z_{16}$. The [signed tests on 2 and 16](last13.md#reading-the-trailing-obstruction) show that the grade-17 image under $R$ is in $\langle10,112\rangle$, before further ordinary boundary changes. Thus the only possibly nonzero grade of the double is represented by 112. This uses the identity $Re=2$ on the actual class.

## Bounding the coextension

Let $C$ denote the coextension of $\eta$ used in [lock20](lock20.md). Put $w=Cm$. It starts at 15 because $C M(201,13)=0$. We show

$$
w_{15}\in\langle2,4,8,16,32\rangle .
$$

First the pure top at $M(187,14)$ in the preceding calculation has no bit 1. The primary $\eta_M$ on the obstruction $d_3v$ vanishes. Its hidden values on the two pure tops are 0 and 40 by the ordinary $\eta$-cone and pinch. Bit 4 kills those values, every possible next $\eta_M$ contribution and the incoming second image. On the other hand the third column of the pure top 1 at $M(187,14)$ is 76, and the other pure tops give zero. The test therefore excludes 1.

The product $\eta_M m$ starts at 15, since its primary on $Av$ is zero. For this calculation we need the commutation with $A$ only through 15 from a lift through 14. After applying $A$ to the three remaining top columns $2,4,8$ at 14 we get top $8,16,32$ at $M(202,15)$. The canceled 58 would add 1048. The residual Moore second cycles at 14 contribute only 32 under $\eta_M$. The map $C$ kills all these masks and also every possible incoming second boundary from $M(203,13)$.

Here it is important to compare $w\eta$ with $C(\eta_M m)$ **after removal of two initial layers**. We give the lower-end check. Restrict the two-layer fiber $P[13,14]$ to the factors of its first GEM in degrees 200 and 201. This means pulling back the classifying map along the inclusion of that subproduct. The restriction of $m$ lifts to this smaller fiber by dimension. Both first pullbacks are null in this fiber. On the first GEM the nulls can be chosen there by cohomological triviality. The remaining classes on the next GEM are zero by the primary calculations. Indeed there are no scalar first boundaries on a sphere in minimal coordinates, and the only possible mixed first boundary on $M(202)$ here is $h_0 Z_{13}=0$.

The homotopy commuting $C$ and the suspended $\eta$, together with the two chosen nulls, gives a difference in $\pi_{204}P[13,14]$. Its projection to the restricted first layer vanishes by dimension. In the classifying map into the degree-204 fiber slot 2, the restrictions from degrees 200 and 201 have operation degrees 5 and 4 respectively. In each degree both coefficients are zero in that slot. These are the two Milnor coordinates in each degree, with no decomposable **products of classes** in this range of cohomological dimensions. Consequently the indicated slot splits off as a factor $K(\mathbb F_2,204)$ over this subproduct. The map from the original Moore source to that factor is trivial by dimension and the two nulls can be taken constant there. Thus the difference is represented on layer 14 with bit 2 zero. Its incoming second image is zero since the only nonzero column from $U(204,14)$ is $2\mapsto8$. This proves equality of the two tested products at layer 16. The freedom to choose the stated nulls suffices, since the goal is a representative of $w$ and its later obstruction is unchanged by subtracting a connecting class.

Now $\eta:W_{15}\longrightarrow V_{16}$ has only columns $1\mapsto8$, $64\mapsto16$. Their exclusion proves the asserted containment.

## Finishing the test

The pinch of the grade-17 double has coextension equal to its $\eta$-product. For 112 this has bit 128 in $Z_{18}$. The paid grade-17 lines 10 and $64+4p_{1251}$ do not affect that bit. By [last13](last13.md) there are no further ordinary incoming changes. Yet the obstruction of $w$ there is a third image from the indicated five-dimensional subspace of $W_{15}$, modulo the second image from $W_{16}$. All such values lie in $\langle16,32,64\rangle$. This contradiction proves the implication.

The [matrix verification](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/transport17.py) includes the two lower-end operation degrees, the entire earlier ambiguity of each tested third image and an independent reading of the primary resolution. The same argument for the coextension up to its grade-15 symbol applies to a longer Moore lift. If all top classes at 13 extend that far, the top normalization is available with the full length.

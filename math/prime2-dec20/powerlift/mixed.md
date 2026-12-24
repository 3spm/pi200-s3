# A restriction on all halves at filtration 20 and a differential in degree 199

Use the hypotheses of the [filtered Moore comparison](README.md) and the [original rank calculation](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/batch_20261215/transfer/rankcuts.md). In particular the assertions here use the original tower, two-cell and signed comparisons. Write U(n,s) for the ordinary second page and M(n,s) for the Moore-source page with top cell n. The masks in M list the top coordinates first, followed by the bottom coordinates. Addition of masks is binary exclusive or. The notation [4] means evaluation on the bit with value 4.

The results are

* In the original notation p₂₄₃₄ = 0. Every doubled symbol at filtration 23 requires a Moore boundary beyond the third differential. In particular m₂₀,₂₃ = 0.
* The ordinary third differential on mask 9 at U(199,26) is exactly mask 2 at U(198,29), with no second-boundary ambiguity. This determines p₂₂₇₆ = 1 and p₂₂₇₇ = 0.

These are simultaneous restrictions on the spectral sequence. The numerical pair bound does not use them.

## One comparison for both computations

Write L for the map from U(n,s) to M(n,s) constructed in the filtered Moore comparison. Its bottom is R. Its top is the extra comparison coefficient. The same map L must commute with the third differential at source and target, independently of the choice of nullhomotopy. We retain its free scalar u throughout. The checker first forms the ordinary and two-cell third differential equations without L. It uses the original R equations, the primary products and the previously established p₂₂₅₁ = p₂₂₅₇ = p₂₄₃₃ = 1. Separately it calculates the permitted coefficients of L from the minimal resolution through filtration 31. The subsequent tests involve neither a chosen point of the third differential system nor a choice of u.

## Filtration 23

Let p = p₂₄₃₄. The ordinary third column on 1 at U(201,20) has bit 4 equal to p. The new comparison gives

    L(1) = (6 + u·1 + w·32, 3) in M(201,20),
    [4] L(y) = u [4] y for y in U(200,23).

Here w may be arbitrary. All ten units of M(201,20) are second cycles. In the third column out of this group only the two top input bits 1 and 4 can contribute to the top test [4], each with coefficient p. The test kills the primary changes on top and the entire mixed second-boundary line 34 at M(200,23). Consequently

    (1 + u) p = [4] d₃ L(1) = [4] L d₃(1) = u p.

It follows that p = 0. This resolves the outstanding case of the [original filtration-23 restriction](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/batch_20261215/transfer/mid23.md). To see the implication directly, all third columns on pure top inputs are pinches of ordinary boundaries. On the four bottom units the images have possible representatives in the respective spans of 1, 2, 0 and 0. The mixed second boundary has nonzero bottom, and the primary top changes are in the span of 8 and 16. The ordinary third differential out of U(200,23) takes 1 to 4, while all other columns miss bit 4. Thus the possible bit 1 contribution from the bottom must vanish for a final cycle after removing ordinary boundaries. Use the ordinary incoming third column on 4 to remove bit 2, since p = 0 and the column has bit 2 set. Its bit 1 is zero by the ordinary third square. Of the remaining plane spanned by 8 and 16, the unit 8 has third image 32 modulo 16, and 16 is hit by the ordinary incoming third column on 8. Thus only ordinary boundaries remain. In the notation of the original proof c₂₃ = e₄,₂₃. The [interval rule](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/batch_20261215/transfer/rankcuts.md) at 23 gives e₄,₂₃ ≤ ∑_{i ≤ 19} mᵢ,₂₃, proving the assertion for all halves at 20.

## The third differential on mask 9

Let r = p₂₂₇₆, q = p₂₂₇₇. Its ordinary value is 2r + 4q. Now use L on 8 at U(201,27), where the ordinary third image is 16 modulo 64. In M(201,27) the image under L is

    top 4 + (1 + u)·8, bottom 96.

The bottom is the sum of the raw units 512 and 1024. In the target M(200,30), tests 16 and 2080 both kill primary changes and the second-boundary line 2080. On the four raw inputs 4, 8, 512 and 1024, the Moore third columns have representatives

    32,    16,    32,    16r + 32(1 + q).

The two tests of L(16) are u and 1. Both tests vanish on L(64). Commutation therefore gives 1 + u + r = u and 1 + q = 1. This forces r = 1 and q = 0, as claimed.

## Replay

Run **python3 -B mixed.py** here. The [checker](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/powerlift/mixed.py) recomputes the ordinary and Moore coefficient tests from the supplied comparison data. It compiles the primary comparison solver in a temporary directory, keeping the full family of solutions. It checks the relevant masks before testing every remaining binary choice.

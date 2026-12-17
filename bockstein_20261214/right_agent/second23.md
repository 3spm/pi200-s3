# A second independent incoming line at filtration 23

Under the inherited unstable tower, primary and secondary track identification, and genuine finite-source coefficient premises, the ordinary differential satisfies

    x in U(201,20)                1   2   4   8   32
    [2] d₃ x in U(200,23)        1   0   1   0    0

The brackets denote the mod-two dot product with a bit mask. This gives p2433 = 1 in the original joint chart. In particular the first and fourth columns separate on this functional. The archived higher-comparison result gives [28] d₃(8) = 1 and the entire ordinary second-boundary image at (200,23) is zero. The two incoming third-differential values are therefore independent. The earlier single line at 23 was already charged. The new line adds one to the required boundary dimension, hence one more loss for length. For generator accounting use dim C₂₃ ≥ 2 together with the existing source cost N₂₂ ≥ 1. The first charged line can overlap the previously charged double. Counting the rank increase only once preserves that overlap.

## The finite sources

Let A be the suspended Hopf cofiber with cells 201 and 203. Choose a suspended map α from A to the sphere of dimension 201 extending degree two on the lower cell. Such a map exists since 2η is zero. Put F equal to its cofiber, with cells 201, 202 and 204. These choices are in the stable range for the finite cell attachments. The first two cells form a mod-two Moore space. The quotient by the 201-cell is the suspension of A.

Sq¹ takes the bottom generator of F to the middle generator by Moore restriction. Sq² takes the middle to the top by the quotient. Sq² is zero on the bottom and Sq³ = Sq¹ Sq² is zero there as well. Thus Sq² Sq¹ takes the bottom to the top. In the Milnor ordering of the archive, the bottom-to-top coefficient is the second bit in degree three, pairing with ξ₂. Write H, J and R for the primary columns pairing with ξ₁, ξ₁² and ξ₂. The first two are the usual h₀ and η columns.

Write E(A;N,s) for the second page of the mapping tower from A shifted so that the upper cell is at N. Its raw coordinates are the top component in U(N,s) modulo J U(N−1,s−1), followed by the bottom component in ker J on U(N−2,s). These are exactly the actual Cη coordinates in the archive. In the raw cochains of F with upper cell N+1 the primary differential from the bottom to the other two cells is (H,R), in middle-then-top order. The differential from the middle to the top is J. Hence α has the one-filtration leading operation

    Φ(x) = (R x modulo the J image, H x) in E(A;n+2,s+1), for x in U(n,s).

For a direct verification of this operation, take a lift of x to two adjacent ordinary layers. On precomposing by α its first layer is zero since α is cohomologically zero. The next layer is the obstruction to extending that lift over F. In the first layer extend x by zero on the extra cells. The primary obstruction on F is exactly the pair above, with ambiguity J from a different middle component. This is the usual cofiber obstruction calculation. A different lift of x differs by a GEM class whose α-composite is zero. The argument works also for the singly desuspended attaching map, as used below.

## The two calculations of the connecting obstruction

Use P[a,b] for the interval of layers from a through b, and Lᵢ for a single layer, in the minimal coordinates of the project. Only the high-degree mapping groups are used. Let x be one of the five ordinary second cycles in the table. Choose a representative X through P[20,22]. Its obstruction in P[23,24] has a first symbol b representing d₃x in U(200,23). The leading α-operation on this obstruction is Φ(b) in E(A;202,24), by the preceding two-layer argument.

In each of the five cases choose y in U(202,20) so that Hx = 0 and Rx + Jy = 0. The tuple (x,y,0) on F is a primary cycle. Extend it through P[20,21] and adjust its restriction on the sphere to agree with X there. The difference on the sphere is an image from L₂₁. Every such correcting map extends over F since α is cohomologically zero. In particular the adjustment does not change the layer-20 tuple.

This extension supplies a null of Xα through P[20,21]. The last-layer representative w of Xα lies in the mapping group from A to L₂₂. Its bottom component v is determined by the obstruction of the preceding extension restricted to the Moore subcomplex of F. Indeed restricting α to the lower sphere of A gives degree two and restricting the null gives the Moore null for twice X. Comparing with the null supplied by X through layer 22 gives precisely the Moore top-cell obstruction. Equivalently apply naturality of the connecting map to the subcofiber of degree two. The archived Moore-source formula, equation (3) in work/differentials/hidden.md, gives

    v = T(201,20)x + D(202,20)y   modulo H U(201,21).

Here D denotes the ordinary second differential and T the degree-one secondary correction. The last ambiguity is zero in this case. No other coordinate of w is needed.

The connecting image of w in P[23,24] is the same as that of Xα by naturality for L₂₂ → P[20,22]. The first layer of this connecting image is zero, since α is cohomologically zero on the original connecting image. Thus w is a primary cycle on A. The next symbol computed from w is its actual coefficient second differential Dᴬ w. In the two-layer target, last-layer representatives are compared modulo the primary image by exactness. Computing the same class from X gives

    Dᴬ w = Φ(b) in E(A;202,24).

This uses only finite mapping towers and their connecting maps. In particular it does not require constructing a secondary resolution on F, or comparing independent off-cycle third-differential lifts. The upper component of w can be arbitrary for the test below.

## Coordinate checks and reproduction

On U(201,20), the H columns are (0,0,0,0,2,0) and the R columns are (2,2,2,0,0,0). The J columns on U(202,20) are (2,0,0). The chosen y values are 1,1,1,0,0. The T values are 24,0,24,0,0 and D(202,20) applied to 1 is 10. Consequently the v values are 18,10,18,0,0. Both H and R vanish on U(201,21), and D on that entire group is zero.

In the archived Cη coordinates E(A;203,22) has four top-only basis vectors followed by all five bottom unit vectors. The incoming J image on the top is spanned by 16. On E(A;202,24) the first four top coordinates survive the J quotient, including coordinate 8. The actual coefficient second differential into this group pulls test 8 back to 176 = 11 × 16, so

    [8] Dᴬ w = [11] v.

This kills every choice of the top component. On U(200,23), H is zero and R has columns (0,8,0,0,0). Hence [8] Φ(b) = [2] b. The five v values give the asserted table. All of the ordinary inputs are actual second cycles and the target has no second boundary. This is conditional on the inherited geometric premises and independent of any free-variable point.

From this directory run

    python3 -B replay23.py
    python3 -B replay23.py --archive ~/Downloads/Pi200-work-log.zip

The first uses the portable snapshots. The second compares every retained equation with the master archive, checks hashes, and re-extracts the primary terms and basis labels. The 60 ordinary and nine Cη coordinate certificates use 3,903 and 3,192 distinct equations respectively. The ordinary source is work/sub60/operations/u_low27_hidden28.json. The Cη equations and basis are numerical_upper_workspace/delta/ceta18/u_ceta18.json, u_ceta.ids and u_merged.res. The scalar replay is independent of the new joint cone search. To regenerate the snapshots, substitute --rebuild for --archive in the second command. The replay writes second23_rows.json, the chart equations for the five displayed columns.

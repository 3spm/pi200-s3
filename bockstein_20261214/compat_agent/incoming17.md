# A third boundary at filtration 17 from a common top cell

Use the inherited principal tower, minimal primary coordinates, stable pair-track comparison and width-28 ordinary secondary-equation premises. This calculation requires only the unstable resolution and the indicated secondary equations. It works in either δ branch. Write [k] for the binary functional given by taking the parity of the coordinates selected by mask k.

Put x = 8 in U(201,14), y = 32 in U(199,14). We obtain

    [80] d₃ x = 1  in U(200,17) modulo B₂.

Mask 80 selects coordinates 16 and 64. The existing U(201,14) ordinary chart has identically zero coordinate 16 on x, so this is p2407 = 1 in that chart. The independent boundary credit needs only the displayed mask-80 result.

## Composition with a common top cell

Let A be the wedge of spheres in dimensions 201 and 199, α the map from the 202-sphere to A with components η and ν, and C its cofiber. These are suspended maps in the abelian range. Write P[a,b] for the portion of the tower in filtrations a through b and L_a for its single layer, as in the archived work/differentials/double-eta.md. Use the same looping convention as there to remove decomposable primary terms. On C the two bottom generators map to the common top in dimension 203 by Sq² and Sq⁴ respectively. Indeed collapsing either bottom gives the ordinary Hopf cofiber on the other bottom. Every other positive Steenrod operation from a bottom is zero except as implied by these two, since the bottom restrictions to A are independent and there are no other cells. In degree four the second Milnor operation is decomposable, so only the first coefficient contributes.

Both x and y are raw second cycles. Their primary products coincide,

    ηx = νy = 32 in U(202,15).

Choose a lift u of the two bottom classes to P[14,16]. Its composite uα is zero on P[14,15]. More explicitly the leading product in layer 15 is the sum of the two equal entries and the product on layer 14 vanishes by the GEM property. Thus uα can be represented by some w in U(202,16). The next section computes a choice of w.

The connecting obstruction of u in P[17,18] has two leading symbols b and c representing d₃ x and d₃ y. Naturality of the connecting map under precomposition gives the connecting obstruction of uα by composing that obstruction with α. In minimal coordinates, the resulting class starts in layer 18 and has symbol ηb + νc. This is just the ordinary two-layer Hopf-product formula applied to the obstruction on P[17,18]. The same connecting obstruction, computed from the layer-16 representative w, has symbol D₂ w by naturality for the inclusion of L₁₆ into P[14,16]. Equality in P[17,18] implies equality of the two layer-18 symbols after the ordinary primary identity pairs are removed. Indeed the kernel from L₁₈ to this two-layer portion is the primary boundary image, zero in minimal coordinates. Hence

    D₂ w = ηb + νc in U(201,18).

Changing w by a second boundary does not change D₂ w. The quotient tests below also remove all choices of the bottom lifts.

## Strict calculation of w

Start on L₁₄ with a map from C having bottom coefficients x and y and top zero. The equal primary products allow a lift through P[14,15]. Its next top-cell obstruction represents w, modulo ηU(201,15) + νU(199,15). To see this, first make the restriction of the lift to A agree with u through layer 15. Their difference lies in the image from L₁₅ and any such correcting map on A extends across C, since α acts trivially into a GEM. This changes the top obstruction by the indicated ordinary images and primary boundaries only. The obstruction on the bottoms vanishes because x and y are second cycles. The top obstruction compares the null of the composite with α from this extension over C with the null on the bottoms supplied by the lift u through layer 16. Their difference is a layer-16 representative of uα. Equivalently, the top collapse identifies the obstruction in top cohomology with this difference of nulls. On the relevant output factor of degree 203 both the map and the null on the bottom wedge are unique up to homotopy by dimension.

For the computation use the strict factorization in work/delta/theory/nu-strict-test.md and the path-square argument of work/differentials/scalar.md, now with two bottom columns. The raw primary resolution has exactly one intermediate through absolute stem 202 on each input. Both intermediates are the very same basis factor, index 5 at (202,15). The entries are degree-two mask 1 on x and degree-four mask 3 on y. The next primary arrow from this factor to **every** (202,16) output is literally zero. Higher intermediates cannot reach these outputs by positivity. The first triangle therefore factors through the stated intermediate factors with no carry, and the projected second triangle is strict zero. In particular no choice of null of the cancelling pair of top operations contributes on the selected outputs. In the pair algebra the primary square on the chosen columns vanishes literally, so its section term vanishes by right-linearity. The secondary term that remains is the sum of the two raw columns evaluated on C,

    w = V² x + V⁴ y    modulo ηU(201,15) + νU(199,15).

The two columns can be evaluated in one calculation because the common intermediate annihilates the whole next projection. No separate off-cycle tertiary value is being assigned. These statements use the simultaneous geometric solution of the archived secondary equations.

## Binary tests and credit

The primary ambiguity images span masks 8 and 6. The raw second differential out of U(202,16) pulls mask 64 back to mask 7, annihilating both. The archived secondary equations give

    [7](V² x + V⁴ y) = 1.

The η columns on U(200,17) are 0,32,0,32,224,32,64 and the ν columns on U(198,17) are 8,0,0,16,0,0. Therefore [64]η = [80] and [64]ν = 0. Also [80] annihilates every incoming second boundary from U(201,15). Applying [64] to the preceding obstruction identity proves the claimed [80] d₃ x = 1 independently of all choices.

At filtration 17 one previous second boundary was charged, span 10. This new line is independent even of the full second-boundary image. Thus dim B₁₇ ≥ 2 and dim C₁₇ ≥ 2 in the ledger notation. The previous generator constraint N₁₇ + N₁₈ + dim C₁₉ ≥ 2 remains in force, and it contains no C₁₇ charge. Consequently the 17–19 block of 17 raw dimensions allows at most 14 for length and 13 for generator count. The 12–19 caps fall from 40/38 to 39/37. With the inherited other caps unchanged, this single improvement changes 76/73 to 75/72. This is conditional and does not determine either multiplicity.

## Reproduction

Run `python3 -B direct.py` here. The reader recomputes the primary factorizations and all 25 parity checks directly from an embedded subset of the archived rows. Its 210 distinct equations include 101 in the joint parity. To regenerate that subset use `python3 -B direct.py --rebuild ~/Downloads/Pi200-work-log.zip`. The two input hashes and all original one-based equation numbers are in `f17_xor.json`. The replay establishes the binary claims only, under the archived tower and stable-track premises.

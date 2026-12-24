# The first projective obstruction

Adopt the tower, unstable primary composition rule and secondary equations in the [degree-170 proof](moore170.md). Let Tᵢ retain layers through i. Write Pₙ for the Moore space with bottom cell in degree n. Let Y on P₁₇₀ have filtration 11 and coefficients 2 and 1 on the two cells, as in that proof.

**Result.** There is a filtration-11 map from the 169-fold suspension of real projective 15-space into T₁₃ with the two stated initial coefficients. This assertion concerns the coefficients. The restriction need not be the truncation of the specific actual map Y. A direct attempt to extend the auxiliary map A′ across P₇₅ smashed with real projective 4-space in filtration 9 is impossible.

## The auxiliary obstruction

Number cells of P₇₅ by e = 0,1 and projective cells by j = 1,…,4. Their product has degree 75 + e + j. On the Moore space only Sq¹ from the bottom is nonzero in positive degree. On the other factor the coefficient of Sqᵈ is the parity of the binomial coefficient (j choose d). Use the Cartan formula on the smash product.

A filtration-9 extension of A′ would have to be a primary cycle on all eight cells. In the ordinary differential from stage 10, read the second bit of the generator in absolute degree 79 on the cell (1,4). Its entire row on the cochain is

    bit 2 at (0,1) + bit 1 at (1,1) + bit 1 at (0,2).

Each summand is one by the two axis calculations for A′. In particular no choice on the other cells can make the sum zero. This calculation is for a proposed extension before composing with the two Kervaire maps.

## After composition

After these suspensions the 3-skeleton splits as the bottom Moore pair and a sphere in degree 172. In fact the attaching map of the third cell is a stable map of degree one above the bottom into the Moore spectrum. The possible nonzero element is the inclusion times η, detected by Sq² on the bottom. That square is zero on the degree-one projective generator. The top attaching map projects onto the split sphere with degree two up to sign. Collapsing the split sphere gives a three-cell complex Q with cell degrees 170, 171, 173. Its Sq¹ from the bottom and Sq² from the middle are both nonzero. The latter follows from the odd value of (2 choose 2). There are no other positive squares, since Sq³ = Sq¹Sq². The attaching map in Q is a Moore coextension of η. This also follows by projecting to the middle sphere and reading Sq².

The map on the bottom pair has a primary extension across Q. Indeed the primary η column on U(171,11) is zero, and Sq³ on the bottom vanishes. Its second obstruction on the top is read modulo the primary η image from filtration 12, whose columns are 4,4,0.

## Through fifteen cells

The cochain supported on the two initial cells with the specified entries is a primary cycle on the entire 31-skeleton. In fact the two separate cochains with these values individually are cycles, as the last primary computation below checks.

First restrict to the suspended real projective 13-skeleton. In the minimized primary complex at filtration 11 with top degree 182, the initial basis labels, in order, are

    (182,1), (179,1), (171,1), (170,1), (170,2).

Each entry specifies an absolute degree and a mask. In these coordinates the known pair is the sum of the third and fifth columns. There are no primary boundaries from filtration 10, which is empty between degrees 171 and 183, and there are no canceled filtration-11 coefficients in this bidegree. The calculation in [four.py](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/degrees/four.py) shows that **each of the third and fifth columns vanishes on all nineteen targets** of the second differential.

Now take any primary representative of the second differential on the 31-skeleton. Its restriction to the first thirteen cells is a primary boundary by naturality. Extend the cochain producing this boundary by zero on the remaining cells and subtract its primary differential. This gives a representative zero on the first thirteen cells. Every filtration-13 primary cocycle in the obstruction degree on the full skeleton is zero on cells 14 and 15. Indeed the five individual coordinate vectors of U(182,13) and U(183,13) belong to the span of the primary equations, as checked directly on the original words. The representative therefore restricts to zero on the first fifteen cells. This proves vanishing of the second differential on that skeleton, which gives the asserted lift through layer 13 after a permitted filtration-12 adjustment.

## Replaying the calculation

Run **python3 -B four.py** in this directory. The program reads the ordinary differential words, contracts each word by the Cartan formula against the 13-cell module, and cancels scalar pivots. On a given Sqᵃ the contraction uses Sqʰ on the cells and Sqᵃ⁻ʰ on the remaining factor. It checks the squared differential, restricts to degrees 151 through 187 and filtrations 5 through 14, and solves the secondary equations through operation width 18. Truncation drops equations. All tested entries vanish for every solution of the retained equations under the same finite-source comparison as the earlier project. The program separately evaluates the auxiliary obstruction, the initial primary cycles and the five coordinate tests directly on the original words. No numerical bound on (a,b) is inferred from this partial lift alone.

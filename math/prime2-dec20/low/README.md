# From the third differential on the seven-sphere to degree 201

The tower at two retains filtrations through s at stage T_s. The papers in this directory use two conventions for the first index. In [incoming](incoming.md) and [the Moore argument](h4.md), U_n(r,s) has absolute degree n+r. In [the suspension calculation](suspend5.md) the first argument is already the absolute degree. Thus U_5(62,11) in the first convention is U_5(67,11) in the second. Masks are decimal encodings of vectors over the field of two elements, with the first basis vector encoded by 1.

1. Read the first part of [incoming](incoming.md) up to the appeal to [the Moore argument](h4.md). This gives a representative through level 10. Use it in that argument and return to the rest of [incoming](incoming.md). The conclusion excludes an incoming boundary with bit 2 at U_5(62,11).
2. [The suspension calculation](suspend5.md) puts the suspended composite in filtration at least 12. With the incoming test this rules out bit 1 of the top at U(64,10) for the chosen extension A.
3. Use that fact in [the correction of the two products](corrected201.md). Its degree-201 element is a lift of the specific symbol in [the original partial lift](../lift201.md). It now has order two. This removes the one possible correction term from [the adjacent rank estimate](../identities/adjacent.md). The elementary rank identities in [the uniform theorem](../identities/adjacent-identity.md) use separate local notation.

The commands in the top-level verification script set the project directory to the bundled source directory. References to earlier lower-bound work are relative to source/lower_20261215. The main geometric identities are in [power](../identities/power.md) and [commutation](../identities/commute.md).

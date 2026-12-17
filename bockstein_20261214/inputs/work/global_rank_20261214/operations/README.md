# Simultaneous primary and hidden doubling in filtrations 12–26

**Outcome.** The actual primary and certified secondary leading doubling matrices admit one common low-band cycle, boundary, and doubled-space model with length **66** and generator count **62**. These equal the current allowances for filtrations 12 through 26. This bounded test therefore gives no additional numerical reduction.

The result is stronger than checking separate row ranks or assigning arbitrary orientations to previously paid double lines. It uses the actual matrix orientations, one shared secondary parameter assignment, the saved guarded third-differential point, and the same subspaces in every map. Its formal filtered group is

\[
C_2^{58}\oplus C_4^4.
\]

This group realizes the listed finite leading-operation constraints. It is not asserted to be a homotopy group, a complete spectral sequence, or a realizable Adams tower.

**Coverage supplement.** The one incoming third-differential source omitted by the original snapshot has now been proved zero by a separate exact primary replay. See [coverage_update.md](coverage_update.md) and [the shared source-vanishing receipt](../filtration9/source_vanishing_supplement.json). The baseline numerical certificate and its independent audit remain unchanged and hash-pinned; the supplement justifies the previously formal zero choice without changing 66/62.

## The genuine operations and the scope of their use

Write \(H_f\) for the primary \(h_0\) matrix and \(T_f\) for the first hidden doubling matrix, the degree-one coefficient of the secondary correction. The inherited theorem in `work/differentials/hidden.md` says that if an actual class has raw leading representative \(x\in\ker H_f\), then its double has leading representative

\[
T_fx+H_{f+1}z
\]

two filtrations later, with ordinary boundary indeterminacy also allowed. The same secondary assignment must be used throughout. No claim that an auxiliary algebraic operator commutes with higher differentials is used here.

The snapshot evaluates every free normal-form variable of the joined U secondary system at zero. The 69 queried matrices involve 125 shared free variables. This is one assignment, not an independent choice for each row. It lies on the \(\delta=0\) branch and has both low differential guards \(D_2U(200,12)=D_2U(201,12)=0\).

The chosen assignment passes 70 ordinary \(D_2^2\) input checks and 66 input checks of the genuine Moore-source identity

\[
\big(D_2T+TD_2\big)(\ker H)\subseteq\operatorname{im}H
\]

over the thirteen tested blocks. The latter is the necessary identity obtained from the second differential in the tower with a suspended Moore space as source. These checks concern the specific retained blocks; they do not assert a completion of every secondary or higher operation outside them.

## Exact agreement with the saved guard

Every one of the fifteen selected \(D_2\) kernels equals the certified complete cycle domain of the saved \(\delta=0\) guarded U family. Every selected incoming \(D_2\) image agrees with its exact guarded boundary space. For the three initial boundary slots this uses the zero-dimensional incoming source or the explicit guard \(D_2U(201,12)=0\).

The third differential is evaluated at the actual saved guard point, whose embedding preserves all 6,382 original differential coordinates. Thus this comparison checks the relevant complete kernels and boundary spaces, not merely the value of \(\delta\).

**The original snapshot omitted one incoming third-differential source:** \(U(201,9)\), which could map to \(U(200,12)\). It lies below that snapshot's primary window starting in filtration 10, so the baseline certificate recorded zero only as a formal choice. The separate coverage supplement now proves \(U(201,9)=0\), and hence this incoming map is necessarily zero. The possible third-differential sources into filtrations 13 and 14 are already zero-dimensional rows within the original retained primary resolution. The finite model's incoming-third-differential coverage is therefore closed in this window. Nevertheless **66 is not claimed to be the actual sphere's fourth-page dimension**: the evaluated parameter assignment is still a formal permitted point, not an identification of the actual geometric assignment.

Let \(Z_f\) be the selected third-cycle representative space and let \(B_f\) contain the selected incoming second and third boundaries. The only nonzero \(B_f\) in the window are

\[
B_{16}=\langle4\rangle,\quad B_{17}=\langle10\rangle,
\quad B_{22}=\langle4\rangle,\quad B_{24}=\langle57\rangle.
\]

The third-page incoming line at filtration 22 is the existing m19 credit. The outgoing third differential at filtration 25 removes the existing source direction of mask 2. There are seven selected outgoing losses and four selected boundary dimensions in a raw 77-dimensional window, leaving the formal selected quotient of dimension 66.

Every ordinary and selected secondary doubling image lands in the same selected target cycle space. Both operations preserve the selected boundaries. Their quotient maps therefore use one common collection of quotients \(Z_f/B_f\).

## Four exact double lines

After one homogeneous change of quotient basis, the only nonzero leading doubling links are:

| Source filtration and raw mask | Target filtration and raw mask | Operation |
|---|---|---|
| \(12,2\) | \(14,68\) | First hidden doubling |
| \(17,2\) | \(19,4\) | First hidden doubling |
| \(22,8\) | \(23,16\) | Ordinary \(h_0\) |
| \(24,4\) | \(26,4\) | First hidden doubling |

The target line at filtration 19 is **mask 4**. The line of mask 8 there is an ordinary ambiguity image and must not be substituted for this paid hidden-double direction.

There is no second hidden line competing with mask 16 at filtration 23 in this assignment. Indeed,

\[
D_2(200,21)=(0,1,0,0,1,0),\qquad
T_{21}=(0,2,0,0,2,0),
\]

so \(T_{21}\) vanishes on the complete second-cycle kernel. Similarly, \(T_{15}\) on its complete guarded kernel has only the already paid boundary image \(\langle10\rangle\) at filtration 17.

Put \(C_f=B_f\) except for adjoining the four target lines in the table. Then

\[
B_f\subseteq C_f\subseteq Z_f,\qquad
\sum_f\dim(Z_f/B_f)=66,\qquad
\sum_f\dim(Z_f/C_f)=62.
\]

The certificate records every raw basis, boundary, double space, and quotient basis. It also verifies that all four compositions \(H^2,HT,TH,T^2\) vanish on these quotient spaces. Thus the exponent-four condition cannot force a further loss from these leading maps at this common assignment.

## Why the filtered group is an exact formal witness

For each row in the table, take a cyclic order-four generator whose filtration is the source filtration and whose double has the indicated target filtration and raw representative. Give each remaining quotient-basis vector an independent order-two generator. On an order-four factor with generator filtration \(f\) and double filtration \(g>f\), the filtration subgroup is the whole factor through \(f\), its order-two subgroup from \(f+1\) through \(g\), and zero thereafter.

This produces exactly the selected associated-graded spaces and the four displayed double links. The other 58 basis directions have order two. The JSON lists all 62 cyclic factors, including raw representatives and filtration levels, so the group structure is concrete and reviewable.

This is a saturation witness for the bounded constraint system: any purported extra length or generator loss deduced solely from those constraints would also have to hold for this formal group, which already attains 66 and 62.

The covered incoming third differential cannot reject the model because its source is zero. Other unretained maps or higher operation data could still do so.

## Tensor obstruction at the same point

Let \(A\) and \(T\) denote the induced ordinary and hidden maps on the 66-dimensional graded quotient. The homogeneous basis above has one isolated \(A\)-link and three isolated \(T\)-links; all their source and target basis vectors are distinct. Therefore, for arbitrary \(d\times d\) matrices \(S,R\),

\[
\operatorname{rank}(A\otimes S+T\otimes R)
=\operatorname{rank}S+3\operatorname{rank}R\le4d.
\]

The four existing double dimensions already meet this bound. Allowing separate tensor weights on individual links does not change the normalized maximum. Two different filtration shifts alone do not produce a tensor advantage: these actual restricted maps have no remaining overlapping source or target pairs to exploit.

The accompanying `filtered_doubling_lemma.md` gives the general elementary statement and its precise limitations.

## Reproduction

The bounded calculation uses only Python's standard library and the included 281 KB input snapshot:

```bash
python -B check_doubling.py
```

To re-extract the primary and secondary matrices from the full archived workspace, run:

```bash
python -B extract_doubling.py --master /absolute/path/to/upper_merged_workspace
```

The extractor reads the archive and writes only beside these scripts. The input snapshot includes all symbolic normal-form entries, the exact guard columns and assignment, and input SHA-256 hashes. No master file is changed.

## Independent audit

`independent_audit.json` records a passing independent implementation in `../h0/audit_doubling.py`, which imports neither producer nor its binary-linear-algebra helper. It verifies all 47 archive hashes, evaluates all 69 affine maps at the single shared assignment, checks 27 guarded third-differential rows, and compares all 15 cycle and boundary spaces with its own independent low-band extraction. It verifies the common quotient descent, all 66 operation columns, ranks 1/3/4, the simultaneous basis, and all 62 explicit cyclic factors. Its fuller square checks cover 1,108 ordinary inputs and 1,016 Moore-source kernel inputs in the thirteen blocks.

The independent audit inherits the validity of the hash-pinned secondary normal forms; it does not re-solve the entire secondary system. It pins the baseline finite scope, including the historical source omission. The separate primary supplement closes that omission without changing the audited arithmetic or implying geometric realization.

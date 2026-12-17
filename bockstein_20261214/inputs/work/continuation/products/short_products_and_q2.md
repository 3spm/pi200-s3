# Short products and the location of the Q2 source

13 December 2026. Coordinates are the binary masks of the supplied minimal
resolutions. `U(n,s)` means the unstable second page in absolute stem `n` and
filtration `s`. All fresh products below use `prime2/wid35.res` directly.

## Results

The entire image of stable right factors of stem at most 27 and positive
filtration at most 9 in `U(201,24)` is the plane

\[
P=\langle4,8\rangle.
\]

Only the factor `g` contributes. Thus the previously untested factors in
stems 22–27 do not reach either of the two quotient directions of
`U(201,24)/P`, in particular the direction represented by mask 7.

The archived `Q2` source also lies in this plane. Consequently it cannot
remove that primitive direction. In fact, combining its archived third
differential formula with the new short products determines

\[
d_3(vQ_2)=[1]\in U_3(200,27),
\]

where the brackets mean reduction modulo the second-boundary space
`span{8,32}`. This proves that the product plane has a nonzero third
differential. It is **not** a plane of permanent classes.

No additional ordinary homotopy class or full-group lower bound is proved.

## 1. Regenerating a sufficient stable resolution

The small stable resolution was regenerated from the admissible-word
algorithm in `thirdpage/q2.cpp`, using only its stable-resolution component.
The exported range is stable stem 0–27, filtration 0–9, with Steenrod
operations through degree 28. The source is `medium_sphere.cpp`; its
generated admissible data are `medium_sphere.adm` and are converted to the
Milnor coefficients in `medium_sphere.res` by `scan_medium.py`.

The resulting resolution has 82 generators. All 280 dimension entries
agree with the BFC rank table in the recovered section-217 source. A
compact exact rank extract, with the source hash, is
`sphere_rank_reference.json`. The Milnor differential squares to zero on
all 960 contributing paths within operation degree 28. The generator
algorithm provides the minimal free resolution; these dimension and
square-zero checks additionally guard the conversion and truncation.

Every lift in the scan needs operations of degree at most 28. The
unstable resolution supplies exactly this width; the left sources lie
above its lower stem and filtration cutoffs. No unprovided operation is
silently set to zero. Stable factors in a bidegree of dimension greater
than one are all scanned separately, so their internal basis choice is
irrelevant to the total image.

The `Product` routine is the existing chain-lift algorithm in
`thirdpage/kappa.py`, with its stable-resolution dependency redirected to
the regenerated file. Nothing overwrites the historical `lin45.res`.

## 2. The exhaustive primary scans

| Target | Maps | Input columns | Nonzero factor | Source | Columns |
|---|---:|---:|---|---|---|
| `U(201,24)` | 81 | 380 | `g=(20,4)` | `U(181,20)` | `4,8,0,0,0,0,0` |
| `U(201,25)` | 81 | 360 | `sigma=(7,1)` | `U(194,24)` | `0,0,16` |
| `U(201,25)` | included above | included above | `g=(20,4)` | `U(181,21)` | `4,0,0` |

These are all nonzero maps in the stated range, including right factors
which do not survive the second page. The total primary image in
`U(201,25)` is `span{4,16}`. Its vector 16 is a second noncycle, so it must
not be counted as a third-page product.

The regenerated `g` calculation also reproduces the old control maps:

| Source | Target | g columns |
|---|---|---|
| `U(160,19)` | `U(180,23)` | `1,0,0` |
| `U(161,16)` | `U(181,20)` | `1,2,0` |
| `U(180,23)` | `U(200,27)` | `1,4,0,0` |
| `U(181,20)` | `U(201,24)` | `4,8,0,0,0,0,0` |

It follows that the `g^2` columns from `U(161,16)` are `4,8,0`.
However, the second differential there has columns `9,0,0`. Only the
second input is a second cycle among the two nonzero product inputs.
This distinction prevents an unjustified survival assertion about mask 4.
The mask-8 input does pass the second differential, but its third
differential has not been proved zero.

## 3. The Q2 source is contained in P

The independent BFC product table has the following five products,
each equal to the unique nonzero element of the displayed target:

| Factors | Target |
|---|---|
| `h0` and `S(58,6)` | `S(58,7)` |
| `h0` and `S(58,7)` | `S(58,8)` |
| `eta` and `Q2` in `S(57,7)` | `S(58,8)` |
| `h0` and `S(60,7)` | `S(60,8)` |
| `nu` and `Q2` | `S(60,8)` |

The source and target spaces in this table are one-dimensional. The
chart names identify the equalities as

\[
\eta Q_2=h_0^2D_2,\qquad \nu Q_2=h_0Mh_4.
\]

This check does not infer the products merely from matching chart names:
it reads the actual product-table rows. The extracted entries and the
three source hashes are in `chart/q2_relation_extract.json`. The verifier
reads them afresh from the supplied section-217 archive.

Fresh unstable products give

\[
\begin{aligned}
\eta:U(201,24)&\longrightarrow U(202,25),&[2,0,0,0],\\
\nu:U(201,24)&\longrightarrow U(204,25),&[0,4,0,0],\\
h_0:U(202,23)&\longrightarrow U(202,24),&[0,0,0,0],\\
h_0:U(204,24)&\longrightarrow U(204,25),&[0,0].
\end{aligned}
\]

For any `v` in `U(144,17)`, associativity and the two stable relations
make both `eta(vQ2)` and `nu(vQ2)` zero. The joint kernel of these two
Hopf maps is exactly `{0,4,8,12}=P`. In particular, the `v=e0` of the
archived `thirdpage/q2.md` cannot have a component outside P. This
conclusion does not require a new operation-58 lift or coordinates of
the long `Q2` product itself.

## 4. A sharper third-differential conclusion

`verify_d2_products.py` eliminates 141,998 raw affine equations from
`secondary/q19..q35.json` and `prime2/w22,w25,w27,w30,w35.json`. Every
reported coefficient is forced independently of free variables. Among
the resulting matrices are

\[
\begin{array}{c|l}
\text{source}&d_2\text{ columns}\\\hline
U(201,25)&0,32,0,0,40,0\\
U(202,23)&0,0,0,0\\
U(201,24)&0,0,0,0\\
U(202,22)&0,0,0\\
U(181,20)&0,0,2,0,0,0,0\\
U(180,23)&0,0,0,0.
\end{array}
\]

Thus `U_3(201,24)` has dimension four; `U_3(201,25)` also has dimension
four. The second-boundary space at `U(200,27)` is exactly `span{8,32}`.
Both generators of P are `g`-products of second cycles in `U(181,20)`.
There is no stable target for `d3(g)`. The target `g` matrix therefore
shows

\[
d_3(P)\subseteq\langle[1],[4]\rangle.
\]

The archived `Q2` calculation supplies

\[
d_3(vQ_2)=1+a\,8+b\,48,
\]

since `U(143,20)·Q2` has columns `8,0,48` and `(vt)g=1`.
Modulo the second-boundary space this is `[1]+b[16]`. Because `vQ2`
lies in P and `[1],[4],[16]` are independent modulo `span{8,32}`, its
third differential must be exactly `[1]`. Therefore

\[
[1]\in\operatorname{im}(d_3|_P),\qquad
\dim\ker(d_3|_P)\leq1.
\]

The raw operation-58 products in the last paragraph were not regenerated
here. They remain the explicit archived input from `thirdpage/q2.md`.
The stable arrow `d3(Q2)=gt` was checked again in the recovered chart.
The new deduction uses that input together with fresh operation-28 and
secondary calculations; it is not presented as a new tertiary chain
calculation.

The argument does not identify which of 4, 8, or 12 is `vQ2`, and it does
not determine the full matrix of `d3` on P. In particular it supplies no
surviving actual class from this plane. The direction 7 remains outside
the entire tested product image.

## 5. A second Hopf relation and its limit

An additional primary scan gives

\[
\nu\cdot7=g\cdot e_0\quad\text{in }U(204,25),
\qquad e_0\in U(184,21).
\]

The latter input is a second cycle and the `g` columns are `4,0,0`.
However, `nu` is zero on every input of `U(200,27)`. Differentiating this
relation therefore supplies no information on the third differential
of 7. The parallel eta relation found in the main continuation has the
same limitation. These concrete zero maps identify the obstruction to
this straightforward strategy; they do not rule out a higher crossing
argument.

## 6. Short products for the top56 problem

A separate short scan for the remaining three-cell correction gives
`span{18,40,82}` as the full product image in `B(191,25)` from right
stems at most 16 and filtrations 1–9. The top56 direction is outside this
image even modulo `span{1,82}`. There is the exact primary relation
`nu·B(188,24)[3]=58=56+2`; both terms whose difference is 56 need their
second-differential correction, so this is not a product formula on E3.
For every available right factor of stem at most 13, multiplication on
the putative fourth-differential target `B(190,29)` is zero except for
eta with columns `1,0,0,0`. Its source product on top56 is zero. This
only detects target mask1, already the third boundary in
`prime2/kobstruction.md`. Thus the short annihilator tests cannot see
the remaining target coordinates 2,4,8. These finite results are
replayed by `verify_b_short_products.py` from `stabletails/t21.res`.

## Replay and dependencies

From the work directory:

```sh
c++ -std=c++17 -O2 continuation/products/medium_sphere.cpp -o /tmp/pi200-medium-sphere
/tmp/pi200-medium-sphere continuation/products/medium_sphere
python3 -B continuation/products/scan_medium.py
python3 -B continuation/products/verify_g_controls.py
python3 -B continuation/products/verify_q2_location.py
python3 -B continuation/products/verify_d2_products.py
python3 -B continuation/products/verify_b_short_products.py
```

The stable generator needs `src/compact.cpp`; the Python product lift
needs `thirdpage/kappa.py` and `secondary/milnor.py`. The fresh unstable
data are `prime2/wid35.res` and the 22 secondary-equation files named in
`d2_product_certificate.json`. The Q2 product-table verification needs
`sources/PI200_section217_certificate.zip`; it extracts the table in
memory and does not need the temporary 40 MB CSV copy.

`package_manifest.json` lists the compact deliverables, their exact
dependencies, and the intermediate files which need not be retained.

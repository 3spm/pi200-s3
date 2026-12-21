# Degree 76 and degree 170

Read [s76.md](s76.md), [ord76.md](ord76.md) and [y170.md](y170.md) in that order. The construction gives an actual class of order two in degree 76, and an order-two class with second coordinate in degree 170. They are auxiliary results and do not by themselves change the feasible region in degree 200.

Run **python3 -B check.py** with Python 3.11 or later supporting SQLite deserialization, and a C++17 compiler called c++. The command rebuilds the low chart, the primary Moore comparison equations, and the secondary equations on ordinary, Moore and Hopf-cone sources. It uses temporary files only. It shares the primary and comparison sources in ../../source and the resolution helpers in ../low with the rest of the project. The two low basis identifications used by s76.md are checked in ../low/corrected201.py.

The stable-chart inputs use the Lin–Wang–Xu database in ../../source/lower_20261215/inputs/kervaire_database.zip. The file moore2.zip adds the two original tables for the Adams spectral sequence of the smashed Moore spectra and the cofiber of doubling on the Moore spectrum. All chart and tower assumptions used elsewhere in the project still apply.

## Corrections in degree 77

The same checker verifies the [degree-80 test](nubit.md), the [filtration-15 correction](corr15/README.md) and the [reduction from filtration 14](reduce77.md). Together they show that if the degree-76 involution can be chosen with right η-product of filtration at least 14, the product can be made zero without changing its leading symbol. The extra input eta.zip contains the original stable Cη cofiber table from the same database.

## From 76 to 170

The [James–Hopf comparison](hopf/hopf.md) and its [incoming-boundary test](hopf/h473.md) supply the hypothesis of the corrections above. Thus an order-two x can be chosen with xη = 0. The [Moore construction](moore170.md) gives an order-two element in degree 170 together with the prescribed top coordinate in degree 171. The [projective criterion](rp31.md) explains how an extension would imply b ≥ 1. See [the first obstruction](four.md) for the precise limit of a direct extension argument.

The additional replays are **python3 -B hopf/check.py**, **python3 -B moore170.py** and **python3 -B four.py**. All are included in the full verification script.

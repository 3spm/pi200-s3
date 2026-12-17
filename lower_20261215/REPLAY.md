# Replaying the lower bound

Start with [LIFTS.md](LIFTS.md) for the third split factor and [LOWER.md](LOWER.md) for the first two. This replay verifies the finite parts of the three-summand proof. It uses Python 3.11 or later with SQLite deserialization, a C++17 compiler available as c++, and a POSIX shell. It works offline. No API key is needed.

Extract Pi200-lift-replay.zip into an empty directory. From the directory containing the extracted lower_20261215 folder run

```sh
python3 -B lower_20261215/verify.py
```

Leave assertions on. The driver verifies input hashes when using the archive. It then rebuilds the low-degree resolution, the Moore comparison and secondary matrices, and the two-cell and three-cell products for the final detection. It compares outputs with the saved certificates. It uses an existing higher-degree resolution as input. The run writes generated sources, intermediates and binaries into the extracted tree or a temporary directory. The included SHA256SUMS uses paths relative to the extraction directory.

## Certificate map

| File | Calculation |
|---|---|
| [collective/scale61proof.json](collective/scale61proof.json) | Shifted fiber, primary comparison equation and last degree-61 differential |
| [root/scale/order.json](root/scale/order.json) | Order of the corrected lift and top term on the Moore extension |
| [bockstein/scale13.json](bockstein/scale13.json) | Filtration-13 product and doubles |
| [root/scale/selection.json](root/scale/selection.json) | Rank after selection and independence for all permitted product choices |
| [geometry/certificate61.json](geometry/certificate61.json) and [anu.json](geometry/anu.json) | Degree-61 secondary operation, the square to degree 131 and stable chart for the order proof |
| [collective/k13.json](collective/k13.json) and [shared/k42.json](shared/k42.json) | Correction in high filtration and the order-two degree-42 class |
| [root/core/certificate.json](root/core/certificate.json) | Factorization in the actual degree-62 group |
| [geometry/zeta.json](geometry/zeta.json) and [global/y_exact.log](global/y_exact.log) | Removal of the top-cell obstruction |
| [literature/nu65_facts.json](literature/nu65_facts.json) and [extend_eta.json](literature/extend_eta.json) | Stable relation and the compatible η-null choice |
| [shared/detection.json](shared/detection.json) | Nonzero filtration-12 symbol, incoming sources and the zero doubling column from filtration 11 |
| [root/extend/threecells.json](root/extend/threecells.json) and [xor_rows.json](root/extend/xor_rows.json) | Three independently recomputed sums of secondary equations |
| [collective/extend19.json](collective/extend19.json) | High subgroup in degree 73 and hidden η |

The inputs directory has a reduced archive of unchanged SQLite databases from [Lin, Wang and Xu](https://zenodo.org/records/14875701) and a reduced copy of the previous research archive containing its Moore chart. The sphere chart comes from the project's earlier certificate. The four tables used in the comparison in degree 65 are represented by an extract pinned to [Wang's revision 280a6c0](https://github.com/pouiyter/morestablestems/tree/280a6c0d9b9d20dabbbf5b32ab807943cb64b123). With a separate checkout of that revision, python3 -B lower_20261215/literature/check_nu65.py --tables PATH compares the extract to the complete CSVs. The default run checks the extract itself.

Older notes linked for background may mention optional experiments and the original full research tree. The command above runs all calculations used in this proof. In particular the preliminary estimates for the double in the degree-61 note and the separate test with tmf in the degree-63 note are unnecessary. The code does not formally verify the geometric comparisons, the stable chart inputs or the homotopy arguments. Those are identified in [LIFTS.md](LIFTS.md), [LOWER.md](LOWER.md) and their linked proofs.

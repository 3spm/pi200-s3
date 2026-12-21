# Handoff file map

## Portable new-chat ZIP

[START-HERE.md](../START-HERE.md) gives the current result. [THEORY-LEADS.md](../THEORY-LEADS.md) separates work in progress from the proof. The ZIP has the latest replay unpacked under its original paths, all four current CSVs, the compact master log and selected supporting notes. Some older links in those notes point to the full Mac folder.

The two optional checks run from this folder's parent, the root of the extracted ZIP. Python 3.11 or newer with assertions enabled is sufficient. No API key or network access is needed.

~~~sh
python3 -B batch_20261215/transfer/plane16.py
python3 -B batch_20261215/transfer/plane16check.py
~~~

The first checks integer inequalities and the second reconstructs the local matrix argument. These checks take the project's earlier chart and geometric premises as inputs.

## Full Mac folder

| Purpose | Location |
|---|---|
| Current bounds, proofs and pair list | [Log](../outputs/Pi200-work-log.md), [latest proof](../batch_20261215/transfer/plane16.md), [pairs](../outputs/Pi200-plane16-allowed.csv) |
| Upper-bound history | [Partial lifts](../batch_20261215/transfer/longer.md), [joint ranks](../batch_20261215/transfer/rankcuts.md), [jump counts](../batch_20261215/transfer/jumps.md) |
| Lower bounds | [Three split classes](../lower_20261215/LIFTS.md) and outputs/Pi200-lift-replay.zip |
| Bockstein papers and computations | bockstein_20261214/ and its certificates/ and inputs/ directories |
| Selected raw matrices and readers | outputs/Pi200-matrix-extract.zip. The three starting files are work/prime2/wid35.res, w35.res and w35.json |
| Large binary matrices | work/run/, work/wide/, work/replay/ and batch_20261215/extend/ |
| Earlier proof archives | outputs/ contains all available replay ZIPs, logs and checksum files |
| Original user attachments | Original-inputs/ contains the initial handoff, downloaded master log and the 323 MB supporting ZIP. The ZIP with the same name in outputs/ is different |
| Past paid worker proposals and reviews | research/runs/ and outputs/Pi200-live-evidence.md. These are historical evidence of work, not certified conclusions |
| Incomplete data | Files ending in .partial, including batch_20261215/extend/stopped-stage10/, are interrupted work |

The Mac folder indexes 17,781 files totaling 21.54 GB. The current replay, proofs, results, input archives and large matrices are local copies. Of the indexed paths, 14,637 older files totaling about 219 MB use relative links into the original project at ../2026-12-12/lopwe. Keep that project in place. Editing a linked file edits the original. Some old scripts also refer directly to Downloads. For a separate chat on another computer, use the portable ZIP.

The inventory files are files.tsv, working-links.tsv and links.tsv. Seven already-missing metadata targets from work/incoming/pilot11/ are recorded in unresolved-original-links.tsv. None is needed by the latest replay. The inventory excludes credentials, Python caches and old lock files. The historical runner is stopped. Opening the folder or checking the results does not launch paid work.

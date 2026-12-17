# Degree 200 at the prime two

[Current bounds and proof](batch_20261215/PROOF.md) ·
[Reusable matrix method](batch_20261215/ALGORITHM.md) ·
[Consolidated log](outputs/Pi200-work-log.md).

From this extracted directory run `python3 -B batch_20261215/replay.py`.
The full replay uses Python 3.11 or later, a C++17 compiler and a POSIX shell.
For the new calculation alone append `--quick` to use the included
prior certificates. Both modes run offline and use temporary copies.
Run from a fresh extraction so the hashes match.

The old upper and lower snapshots are combined. Their historical logs
are under outputs/history-*.md and their checksum lists refer to those
names. Earlier numerical claims in those files are historical. The
current proof specifies which assumptions and inputs are used.
The programs certify the finite calculations. The geometric and
convergence arguments are in the linked notes.

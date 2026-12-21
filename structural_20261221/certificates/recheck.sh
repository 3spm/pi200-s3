#!/usr/bin/env bash
# Run from an unpacked Pi200-verification directory. No regeneration of saved inputs.
set -euo pipefail
test -f proofs/grade26/transfer.py
check_one() {
    printf '\nRunning python3 -B %s\n' "$*"
    python3 -B "$@"
}
check_one bounds.py
check_one proofs/transfer29.py "$PWD/source"
check_one proofs/grade26/transfer.py "$PWD/source"
check_one proofs/grade26/secondary.py
check_one proofs/twentyone/check.py "$PWD/source"
check_one proofs/twentyone/four.py
check_one proofs/identities/structure_check.py

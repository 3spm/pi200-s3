#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
if test -e job.json; then echo "Already prepared. Use bash fetch.sh to collect."; exit 1; fi
python3 -m venv .venv
.venv/bin/python -m pip install -q 'huggingface_hub>=1,<2'
if ! .venv/bin/python -c 'from huggingface_hub import get_token; assert get_token()' 2>/dev/null; then
    .venv/bin/hf auth login
fi
.venv/bin/python launch.py start

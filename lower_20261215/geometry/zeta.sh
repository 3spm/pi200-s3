#!/bin/sh
set -eu
cd "$(dirname "$0")"
sh zq.sh
band=$(python3 -B build_order61.py 28 37 90 1 20)
${CXX:-c++} -std=c++17 -O2 order61.cpp -o order61
./order61 ../../work/secondary/power28.alg "$band".res "$band".json 2>"$band".log
python3 -B zeta.py "$@" >zeta-replay.json
cmp zeta.json zeta-replay.json
echo "All ζσ checks passed"

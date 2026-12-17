#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B generator.py
${CXX:-c++} -std=c++17 -O2 allres.cpp -o allres
mkdir -p cert3
(cd cert3 && ../allres 69 27 1 0 > log 2> timing)
python3 -B certify61.py > cert3/replay.json
cmp certificate61.json cert3/replay.json
echo "Finite x61 checks passed"
band=$(python3 -B build_order61.py 21 51 71 4 12)
${CXX:-c++} -std=c++17 -O2 order61.cpp -o order61
./order61 ../../work/secondary/power21.alg "$band".res "$band".json 2> "$band".log
python3 -B ../bockstein/build_product.py
${CXX:-c++} -std=c++17 -O2 -I../../work/src prod_low.cpp -o prod_low
echo 41 | ./prod_low ../../work/run g61 28 4 13 13 41 200 > g61.log 2>&1
python3 -B replay_order61.py "$band" > "$band".summary
cmp order61.json "$band".summary
echo "Finite doubling checks passed"
python3 -B anu.py > cert3/anu-replay.json
cmp anu.json cert3/anu-replay.json
echo "Stable chart checks passed"

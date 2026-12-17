#!/bin/sh
set -eu
cd "$(dirname "$0")"
base="$PWD"
W="$base/../../../work"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
mkdir u
cxx=${CXX:-c++}
"$cxx" -std=c++17 -O2 "$W/src/compact.cpp" -o compact
"$cxx" -std=c++17 -O2 "$W/baer/compare.cc" -o cmp
"$cxx" -std=c++17 -O2 "$W/secondary/sec.cpp" -o sec
"$cxx" -std=c++17 -O2 -I"$W/src" "$base/../../bockstein/prod_low.cpp" -o prod
(cd u && ../compact 76 65 1 0 >rows0-11.txt 2>log)
ln -s "$W/secondary/power28.alg" power28.alg
python3 -B "$W/secondary/write.py" u 28 1 20 4 76 y >&2
python3 -B "$W/secondary/write.py" u 28 1 20 37 76 band >&2
./sec power28.alg band.res d2.json 2>sec.log
./cmp power28.alg y.res "$W/baer/q198.res" 76 20 16 4 1 16 cmp76.txt </dev/null >cmp76.out 2>cmp76.log
echo 42 | ./prod u bar 24 6 13 12 42 70 >bar.out 2>bar.log
cmp band.res "$base/band.res"
cmp cmp76.txt "$base/cmp76.txt"
python3 -B "$base/check.py" "$tmp"
# Select the degree-61 lift and certify the uniform order argument.
python3 -B "$base/../../collective/scale61proof.py" "$tmp" > "$tmp/scale61proof.json"
cmp "$tmp/scale61proof.json" "$base/../../collective/scale61proof.json"
python3 -B "$base/../scale/order.py" "$tmp" > "$tmp/order.json"
cmp "$tmp/order.json" "$base/../scale/order.json"

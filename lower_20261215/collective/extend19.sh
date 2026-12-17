#!/bin/sh
set -eu
cd "$(dirname "$0")"
here="$PWD"
W="$here/../../work"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
mkdir u
cxx=${CXX:-c++}
"$cxx" -std=c++17 -O2 "$W/src/compact.cpp" -o compact
"$cxx" -std=c++17 -O2 "$W/baer/compare.cc" -o cmp
sed 's/if(!d)info.push_back/if(d<=2)info.push_back/' "$W/secondary/sec.cpp" > sec.cpp
"$cxx" -std=c++17 -O2 sec.cpp -o sec
(cd u && ../compact 76 79 1 0 >rows0-11.txt 2>log)
ln -s "$W/secondary/power28.alg" power28.alg
python3 -B "$W/secondary/write.py" u 28 1 20 4 76 y >&2
python3 -B "$W/secondary/write.py" u 28 1 20 37 76 band >&2
./sec power28.alg band.res eq.json 2>sec.log
./cmp power28.alg y.res "$W/baer/q198.res" 76 20 16 4 1 16 cmp76.txt </dev/null >cmp76.out 2>cmp76.log
python3 -B "$here/extend19.py" "$tmp"

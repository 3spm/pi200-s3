#!/bin/sh
set -eu
cd "$(dirname "$0")"
cxx=${CXX:-clang++}
if [ "${1:-full}" = full ]; then
  "$cxx" -std=c++17 -O3 pack.cc -o pack
  ./pack 210 7 3 b.res2 >full.out 2>full.log
fi
"$cxx" -std=c++17 -O3 extract.cc -o extract
"$cxx" -std=c++17 -O3 mixed.cc -o mixed
./extract b.res2 probes.bin 210 58 2 60 2 86 2 86 3 90 3 102 3 106 3 106 4 118 5 208 5 209 6 210 7 >extract.out 2>extract.log
for p in 2.58 2.60 2.86 3.86 3.90 3.102 3.106 4.106 5.118; do
  ./mixed b.res2 probes.bin "${p%.*}" "${p#*.}"
done >small.out 2>small.log
(cd ../control &&
 "$cxx" -std=c++17 -O3 group.cc -o group &&
 ./group 124 2 58 2 60 2 86 3 86 3 90 3 102 3 106 4 106 5 118 3 118 4 122 3 123 3 124 4 124 >control.out 2>control.log)
for p in 6.209 7.210 5.208; do
  s=${p%.*}
  ./mixed b.res2 probes.bin "$s" "${p#*.}" >"m$s.out" 2>"m$s.log"
done
sh extra.sh
sh more.sh
"$cxx" -std=c++17 -O3 aops.cc -o aops
./aops b.res2 3 118 4 122 5 145 6 170 5 194 6 198 7 202 6 209 5 209 7 210 6 210 >aops.out 2>aops.log
"$cxx" -std=c++17 -O3 hop.cc -o hop
./hop b.res2 probes.bin extra.bin >hop.out
python3 -B check.py

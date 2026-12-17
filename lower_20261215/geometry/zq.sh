#!/bin/sh
set -eu
cd "$(dirname "$0")"
b=../../work/baer
alg=../../work/secondary/power28.alg
python3 -B "$b"/buildY.py 28 80 18
${CXX:-c++} -std=c++17 -O2 "$b"/compare.cc -o zcompare
./zcompare "$alg" y80_18.res "$b"/q110.res 78 17 16 4 1 15 zmap.txt >zmap.out 2>zmap.log
awk '$2==70&&($3==13||$3==16)' zmap.txt

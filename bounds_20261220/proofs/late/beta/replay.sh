#!/bin/sh
set -eu
cd "$(dirname "$0")"
if [ "$#" = 0 ]; then sh ../rel/replay.sh; fi
cxx=${CXX:-clang++}
"$cxx" -std=c++17 -O3 b4a2.cc -o b4a2
./b4a2 218 6 4 r.res >r.new.out 2>r.new.log
"$cxx" -std=c++17 -O3 cert.cc -o cert
./cert ../rel/b.res2 r.res 105 5 209 >c5.out 2>c5.log
./cert ../rel/b.res2 r.res 105 4 209 >c4.out 2>c4.log
cp certificate.json certificate.ref
python3 -B gather.py
cmp certificate.ref certificate.json
python3 -B verify.py

python3 -B gray199.py

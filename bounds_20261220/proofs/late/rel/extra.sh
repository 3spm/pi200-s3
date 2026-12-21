#!/bin/sh
set -eu
cd "$(dirname "$0")"
./extract b.res2 extra.bin 210 206 3 206 2 208 4 209 5 >extra.out 2>extra.log
for p in 3.206 2.206 4.208 5.209; do
  ./mixed b.res2 extra.bin "${p%.*}" "${p#*.}"
done >add.out 2>add.log

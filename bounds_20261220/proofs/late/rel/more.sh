#!/bin/sh
set -eu
cd "$(dirname "$0")"
cases='3.91 4.102 3.107 4.107 3.108 3.110 4.110 3.114 4.114 3.115 4.115 3.116 4.116 3.117 3.118 4.118 3.119 4.119 3.120 4.120 3.121 4.121 3.122 4.122 3.123 3.124 4.124'
set --
for p in $cases; do set -- "$@" "${p#*.}" "${p%.*}"; done
./extract b.res2 extend.bin 125 "$@" >extend.out 2>extend.log
for p in $cases; do
  ./mixed b.res2 extend.bin "${p%.*}" "${p#*.}"
done >more.out 2>more.log

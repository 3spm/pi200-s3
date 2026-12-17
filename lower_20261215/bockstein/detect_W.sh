#!/bin/sh
# Direct small recomputation at exactly the required width and filtration.
set -eu
cd "$(dirname "$0")"
python3 -B build_product.py
python3 -B build_moore.py
python3 -B - <<'PY'
from pathlib import Path
src=Path('prod_moore.cpp').read_text()
needle='if(t==cone&&W[wd(B.raw[j])].a==t)continue;'
assert src.count(needle)==1
src=src.replace(needle,'if((t==cone || (getenv("ADD_ETA") && t==2)) && W[wd(B.raw[j])].a==t)continue;')
Path('prod_W.cpp').write_text(src)
PY
c++ -O3 -std=c++17 -I../../work/src prod_W.cpp -o prod_W
echo '131 9 1' >detect.in
for coefficient in nu W
do
  prefix=detect_$coefficient
  if [ "$coefficient" = W ]; then export ADD_ETA=1; else unset ADD_ETA; fi
  CONE=4 ./prod_W ../../work/wide "$prefix" 69 3 12 12 131 200 <detect.in >"$prefix.out" 2>"$prefix.log"
  awk '$1+$4==200' "$prefix.prod"
  tail -1 "$prefix.log"
done
python3 -B detection.py

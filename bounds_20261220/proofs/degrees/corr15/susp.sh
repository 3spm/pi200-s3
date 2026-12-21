set -eu
src=$1
n=$2
f=$3
m=$4
z=$5
dir="susp${n}_${f}_${m}_${z}"
mkdir -p "$dir"
path="$PWD/$src"
cd "$dir"
env DATA="$path" F=$f START=$n N=$((n+z)) ../susp $((m+z)) $f 1 0 >dims 2>log
rm -f stage*.bin

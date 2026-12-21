set -eu
n=$1; f0=$2; f=$3; m=$4; z=$5
dir="unst${n}_${f}_${m}_${z}"
mkdir -p "$dir"
cd "$dir"
env DATA="$OLD/work/wide" F=$f START=$n N=$((n+z)) ../unst $((m+z)) $((f-f0)) 1 0 >dims 2>log
rm -f stage*.bin

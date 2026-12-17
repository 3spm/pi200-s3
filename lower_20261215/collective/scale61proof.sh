#!/bin/sh
set -eu
cd "$(dirname "$0")"
sh ../root/core/replay.sh >/dev/null
echo 'Verified survival, order and extension in degree 61, filtration 8.'

#!/bin/bash
# bash render.sh <folder src episode> siap | 3d ["1 2 ..."] | gambar
set -u; M=$(cd "$(dirname "$0")" && pwd); EP=$(cd "$1" && pwd) || exit 1; export MESIN=$M; PY=${BPY_VENV:-$HOME/.cache/bpy8}/bin/python
case "$2" in
 siap) bash "$M/../reel8bit/render.sh" "$EP" siap;;
 3d) mkdir -p "$EP/3d"; for g in ${3:-1 2 3 4 5 6}; do rm -f "$EP/3d/$g.png"; echo $g; done | xargs -P3 -I{} sh -c '"$0" "$1/adegan.py" "$1/3d" .5 12 {} > "$1/3d/{}.log" 2>&1 || { echo "GAGAL slide {}"; tail -5 "$1/3d/{}.log"; }' "$PY" "$EP"; ls "$EP/3d"/*.png;;
 gambar) python3 -c 'import numpy, PIL' 2>/dev/null || pip install -q numpy pillow; python3 "$M/kompos.py" "$EP" && ls "$EP"/../slide*.jpg;;
 *) sed -n 2p "$0"; exit 1;;
esac

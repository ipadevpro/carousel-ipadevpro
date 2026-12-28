#!/bin/bash
# bash render.sh <folder episode> siap | cek3d "t1,t2,..." | 3d | cek "t1 t2 ..." | video
set -u; M=$(cd "$(dirname "$0")" && pwd); EP=$(cd "$1" && pwd) || exit 1; export MESIN=$M
V=${BPY_VENV:-$HOME/.cache/bpy8}; PY=$V/bin/python
if ! "$PY" -c 'import bpy' 2>/dev/null; then python3 -m venv "$V" && "$V/bin/pip" install -q bpy==5.3.1 numpy pillow || { echo "GAGAL memasang bpy"; exit 1; }; fi
python3 -c 'import numpy, PIL' 2>/dev/null || pip install -q numpy pillow
command -v ffmpeg >/dev/null || { echo "GAGAL: ffmpeg tidak ada"; exit 1; }
case "$2" in
 siap) "$PY" -c 'import bpy; print("bpy", bpy.app.version_string)';;
 cek3d) rm -rf "$EP/cek3d"; "$PY" "$EP/adegan.py" "$EP/cek3d" .75 16 "$3" > "$EP/cek3d.log" 2>&1 || { tail -20 "$EP/cek3d.log"; exit 1; }; ls "$EP/cek3d";;
 3d) n=$(nproc); for i in $(seq 0 $((n-1))); do "$PY" "$EP/adegan.py" "$EP/3d" .75 16 $i/$n > "$EP/3d-$i.log" 2>&1 & done; wait; grep -h -E "Error|Traceback" "$EP"/3d-*.log; echo "frame: $(ls "$EP"/3d/*.png | wc -l) dari 420";;
 cek) python3 "$M/komposit.py" "$EP" cek "$EP/cek.png" $3;;
 video) python3 "$EP/musik.py" && python3 "$M/komposit.py" "$EP" video && ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration,size -of csv "$EP/video.mp4" && ffmpeg -hide_banner -i "$EP/video.mp4" -af loudnorm=print_format=summary -f null - 2>&1 | grep -E "Input (Int|True)";;
 *) sed -n 2p "$0"; exit 1;;
esac

#!/bin/bash
# eye_strips <slug> [N,N,...]: owner 2026-12-24 "forget gemini. do it by eye".
# 16 frames per clip in 2 rows (newest take of each clip), 3 clips per sheet -> /root/review/strips/S_<slug>_<k>.jpg
# M_<slug>_C<nn>.jpg = a clip where food moves, 8 frames a second: count the pieces from start to end.
# Claude downloads every sheet and looks at every frame: object jumps/teleports, hands, faces, flips, stray text, hidden cuts. Then: tools/pre_render.py JOB --eye-ok "what was seen" (bin/finalize refuses to render without it).
KIT=/root/ugc-video-kit; s=$1; only=$2; J=$(ls -d "$KIT"/jobs/*" - $s" | tail -1); out=/root/review/strips/$s; mkdir -p "$out"; rm -f "$out"/*.jpg
for f in $(ls "$J/clips" | grep -E '^C[0-9]+(_r[0-9]+)?\.mp4$' | sed -E 's/(_r[0-9]+)?\.mp4//' | sort -u); do
  n=$((10#${f#C})); [ -n "$only" ] && ! echo ",$only," | grep -q ",$n," && continue
  take=$(ls "$J/clips/$f".mp4 "$J/clips/${f}"_r*.mp4 2>/dev/null | sort -V | tail -1); b=$(basename "$take" .mp4)
  d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$take")
  # 16 frames a clip, 2 rows of 8 (owner notes 2026-12-25: with 8 frames a vanishing jar, a second slice of bread and jumping cucumber were missed)
  ffmpeg -nostdin -v error -y -i "$take" -vf "fps=16/$d,scale=200:-2,drawtext=text='$b %{pts\\:flt}':x=2:y=2:fontsize=12:fontcolor=yellow:box=1:boxcolor=black,tile=8x2" -frames:v 1 "$out/R_$b.jpg" &
  while [ "$(jobs -rp | wc -l)" -ge 4 ]; do sleep 0.1; done
done; wait
mapfile -t L < <(ls "$out"/R_*.jpg | sort -V); k=0
for ((i=0;i<${#L[@]};i+=3)); do k=$((k+1)); part=("${L[@]:i:3}"); in=""; for x in "${part[@]}"; do in="$in -i $x"; done
  if [ ${#part[@]} -eq 1 ]; then cp "${part[0]}" "/root/review/strips/S_${s}_$k.jpg"   # vstack needs 2+ rows: a last sheet with ONE clip was silently missing (2026-12-25)
  else ffmpeg -nostdin -v error -y $in -filter_complex "vstack=inputs=${#part[@]}" "/root/review/strips/S_${s}_$k.jpg"; fi; done
# clips where food moves get their own sheet, 8 frames a second, 10 in a row (owner 2026-12-26: an onion fell twice between two of the 16 frames)
rm -f /root/review/strips/M_${s}_*.jpg
for n in $("${PY:-/opt/ugc-venv/bin/python}" "$KIT/tools/pre_render.py" "$J" --moving); do
  [ -n "$only" ] && ! echo ",$only," | grep -q ",$n," && continue
  f=$(printf 'C%02d' "$n"); take=$(ls "$J/clips/$f".mp4 "$J/clips/${f}"_r*.mp4 2>/dev/null | sort -V | tail -1); [ -n "$take" ] || continue
  r=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$take" | awk '{print int(($1*8+9.99)/10)}')
  ffmpeg -nostdin -v error -y -i "$take" -vf "fps=8,scale=240:-2,drawtext=text='$f %{pts\\:flt}':x=2:y=2:fontsize=13:fontcolor=yellow:box=1:boxcolor=black,tile=10x$r" -frames:v 1 "/root/review/strips/M_${s}_$f.jpg" &
  while [ "$(jobs -rp | wc -l)" -ge 4 ]; do sleep 0.1; done
done; wait
"${PY:-/opt/ugc-venv/bin/python}" "$KIT/tools/phone_view.py" "$J"   # overlays under the app's buttons and caption: look at qc/phone_view.jpg too
rm -f "$out"/.f*.jpg; ls /root/review/strips/S_${s}_*.jpg; ls /root/review/strips/M_${s}_*.jpg 2>/dev/null; true

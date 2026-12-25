#!/bin/bash
# eye_strips <slug> [N,N,...]: owner 2026-12-24 "forget gemini. do it by eye".
# One row of 8 frames per clip (newest take of each clip), 4 rows per sheet -> /root/review/strips/S_<slug>_<k>.jpg
# Claude downloads every sheet and looks at every frame: object jumps/teleports, hands, faces, flips, stray text, hidden cuts.
KIT=/root/ugc-video-kit; s=$1; only=$2; J=$(ls -d "$KIT"/jobs/*" - $s" | tail -1); out=/root/review/strips/$s; mkdir -p "$out"; rm -f "$out"/*.jpg
for f in $(ls "$J/clips" | grep -E '^C[0-9]+(_r[0-9]+)?\.mp4$' | sed -E 's/(_r[0-9]+)?\.mp4//' | sort -u); do
  n=$((10#${f#C})); [ -n "$only" ] && ! echo ",$only," | grep -q ",$n," && continue
  take=$(ls "$J/clips/$f".mp4 "$J/clips/${f}"_r*.mp4 2>/dev/null | sort -V | tail -1); b=$(basename "$take" .mp4)
  d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$take"); in=""
  for i in 0 1 2 3 4 5 6 7; do t=$(awk -v d="$d" -v i=$i 'BEGIN{printf "%.2f", d*(i+0.5)/8}')
    ffmpeg -nostdin -v error -y -ss "$t" -i "$take" -frames:v 1 -vf "scale=200:-2,drawtext=text='$b $t':x=2:y=2:fontsize=13:fontcolor=yellow:box=1:boxcolor=black" "$out/.f$i.jpg"; in="$in -i $out/.f$i.jpg"; done
  ffmpeg -nostdin -v error -y $in -filter_complex hstack=inputs=8 "$out/R_$b.jpg"
done
mapfile -t L < <(ls "$out"/R_*.jpg | sort -V); k=0
for ((i=0;i<${#L[@]};i+=4)); do k=$((k+1)); part=("${L[@]:i:4}"); in=""; for x in "${part[@]}"; do in="$in -i $x"; done
  if [ ${#part[@]} -eq 1 ]; then cp "${part[0]}" "/root/review/strips/S_${s}_$k.jpg"   # vstack needs 2+ rows: a last sheet with ONE clip was silently missing (2026-12-25)
  else ffmpeg -nostdin -v error -y $in -filter_complex "vstack=inputs=${#part[@]}" "/root/review/strips/S_${s}_$k.jpg"; fi; done
rm -f "$out"/.f*.jpg; ls /root/review/strips/S_${s}_*.jpg

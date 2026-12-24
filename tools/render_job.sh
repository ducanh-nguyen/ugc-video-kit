#!/bin/bash
# runs ON the render-only server: render_job.sh "<job folder name>" -> edit + QC grid + jump check, at most 2 at once.
# In the kit since 2026-12-24 (was only on the owner's render server). Set up a render server with: install.sh --render-only
KIT="$(cd "$(dirname "$(readlink -f "$0")")/.." && pwd)"; cd "$KIT" || exit 1
J="jobs/$1"; PY=/opt/ugc-venv/bin/python; mkdir -p "$J/edit" logs /root/render; L="logs/render_$1.log"
one(){ s=$(date +%s); "$PY" tools/auto_edit.py "$J" --captions --hd > "$J/edit/auto_edit.log" 2>&1; echo "rc=$? edit_seconds=$(( $(date +%s)-s ))"; "$PY" tools/mkqcgrid.py "$J" >/dev/null 2>&1 && touch "$J/edit/qcgrid/.done"; }
while :; do
  for n in 1 2; do exec 9>"/root/render/render$n.lock"; if flock -n 9; then one > "$L" 2>&1; cat "$L"
    F=$(ls -t "$J"/final/*_1080p60_captions.mp4 2>/dev/null | head -1); [ -n "$F" ] || { echo RENDER_FAILED; tail -5 "$J/edit/auto_edit.log"; exit 1; }
    "$PY" tools/jumpcheck.py "$F" 2>&1 | tail -4; echo RENDER_DONE; exit 0; fi; exec 9>&-; done; sleep 10
done

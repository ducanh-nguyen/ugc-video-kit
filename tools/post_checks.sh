#!/bin/bash
# post_checks.sh "<job dir>" : the checks after a render (jump check, glitch scan, script/dead-space check).
# Runs where the video was rendered (owner 2026-12-24 "rebalance it": the main server was at 0% idle while the
# render server sat half idle). The render server runs it inside render_job.sh, then remote_render.sh brings
# edit/post_*.txt and qc/ back; bin/finalize only reads the results (or runs this itself after a local render).
# The checks themselves are unchanged: same scripts, same arguments, same output bin/finalize parsed before.
KIT="$(cd "$(dirname "$(readlink -f "$0")")/.." && pwd)"; cd "$KIT" || exit 1
J="$1"; PY=/opt/ugc-venv/bin/python
F=$(ls -t "$J"/final/*_1080p60_captions.mp4 2>/dev/null | head -1)
[ -n "$F" ] || { echo "POST_CHECKS_NO_FINAL"; exit 1; }
rm -f "$J"/edit/post_*.txt
# the call to action starts 2.5 s after the caption zone does (see auto_edit captions.zones); used by the long-hold check
CTA=$("$PY" -c "import json,sys;z=json.load(open(sys.argv[1])).get('caption_zones') or '';print(float(z.split('-')[0])+2.5 if z else '')" "$J/edit/auto_report.json" 2>/dev/null)
"$PY" tools/jumpcheck.py "$F" ${CTA:+--cta $CTA} 2>&1 | tail -4 > "$J/edit/post_jump.txt"
"$PY" tools/glitch_scan.py "$F" --job "$J" --sheets "$J/qc/morph" > "$J/edit/post_glitch.txt" 2>&1
"$PY" tools/final_check.py "$J" > "$J/edit/post_final.txt" 2>&1; echo $? > "$J/edit/post_final_rc.txt"
basename "$F" > "$J/edit/post_done.txt"
echo POST_CHECKS_DONE

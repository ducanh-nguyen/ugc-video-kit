#!/bin/bash
# Usage: tools/reedit.sh "jobA+jobB" "jobC"   (job folder names inside jobs/; jobs joined by + run in parallel, groups run one after another)
cd /root/ugc-video-kit
ed(){ d="jobs/$1"; mkdir -p "$d/edit"; rm -f "$d/edit/qcgrid/.done"; echo "=== $(date +%H:%M) edit $1"; /opt/ugc-venv/bin/python tools/auto_edit.py "$d" --captions --hd > "$d/edit/auto_edit.log" 2>&1; echo "=== $(date +%H:%M) rc=$? $1"; grep -E "UNCOVERED|Error|CHECK" "$d/edit/auto_edit.log" | head -n 3; /opt/ugc-venv/bin/python tools/mkqcgrid.py "$d" && touch "$d/edit/qcgrid/.done"; }
for grp in "$@"; do IFS="+" read -ra JS <<< "$grp"; for j in "${JS[@]}"; do ed "$j" & done; wait; done
echo REEDIT_DONE

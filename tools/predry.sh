#!/bin/bash
# tools/predry.sh JOBDIR : 2026-12-25 (owner: "no mistakes that make us render over and over again"). Works out the trims and
# the 0.2 s pause cuts on the SOUND only (auto_edit DRYRUN: no picture render), up to 6 passes, so the one real render that
# follows is already tight. Run by bin/finalize before it takes a render slot. Never a gate: final_check still decides.
J="$1"; PY=${PY:-/opt/ugc-venv/bin/python}; cd "$(dirname "$0")/.."; T=$(date +%s); mkdir -p "$J/edit"
for i in 1 2 3 4 5 6; do
  rm -f "$J/edit/auto_report.json"
  DRYRUN=sound "$PY" tools/auto_edit.py "$J" --captions --hd > "$J/edit/auto_edit.log" 2>&1 || { echo "PREDRY stopped: dry run failed (edit/auto_edit.log)"; tail -n3 "$J/edit/auto_edit.log"; break; }
  [ -s "$J/edit/auto_report.json" ] || { echo "PREDRY stopped: no report"; break; }
  "$PY" -c "import json,sys;r=json.load(open(sys.argv[1]));print('PREDRY pass',sys.argv[2],'pauses left',r.get('pauses_left'))" "$J/edit/auto_report.json" $i
  [ $i = 6 ] && break
  "$PY" tools/pausefix.py "$J" || break
done
"$PY" tools/voice_cut.py "$J"; "$PY" tools/flash_plan.py "$J" 2>/dev/null; echo "PREDRY done in $(( $(date +%s)-T ))s"

#!/bin/bash
# watchdog.sh - one status pass over the kit (user 2026-12-12: "check if anything wrong/stopped/error, results every 15 min")
# Prints: RUNNING jobs, STALLED logs (running job, log quiet >10 min), ERRORS (new since last pass), DONE markers.
cd /root/ugc-video-kit/logs
NOW=$(date +%s); STATE=/root/.watchdog_last; LAST=$(cat $STATE 2>/dev/null || echo $((NOW-900)))
echo "== watchdog $(date +%H:%M) (server time)"
RUN=$(ps -eo pid,etimes,args | grep -E "flow_api.py|auto_edit.py|reedit.sh|fix_round|ffmpeg" | grep -v grep)
if [ -n "$RUN" ]; then echo "RUNNING:"; echo "$RUN" | awk '{printf "  pid %s %ds ", $1, $2; for(i=3;i<=NF&&i<12;i++) printf "%s ", $i; print ""}' | cut -c1-160; else echo "RUNNING: nothing"; fi
for f in $(find . -name "*.log" -mmin -240 -printf "%T@ %p\n" | sort -n | awk '{print $2}'); do
  age=$(( NOW - $(stat -c %Y "$f") ))
  last=$(tail -n 1 "$f" | cut -c1-120)
  done_mark=$(grep -cE "_DONE|REEDIT_DONE" "$f")
  new=$(awk -v t=$LAST 'BEGIN{}{print}' "$f" | grep -nE "Traceback|FAILED|PICKFAIL|MISSING|Error|error:|refused|429|captcha|No such file" | tail -n 3)
  if [ $(stat -c %Y "$f") -gt $LAST ] && [ -n "$new" ]; then echo "ERRORS in $f:"; echo "$new" | cut -c1-170 | sed 's/^/  /'; fi
done
NEWEST=$(find . -name "*.log" -printf "%T@ %p\n" | sort -n | tail -n 1 | awk '{print $2}')
if [ -n "$RUN" ] && [ -n "$NEWEST" ]; then a=$(( NOW - $(stat -c %Y "$NEWEST") )); [ $a -gt 600 ] && echo "STALLED? jobs are running but the newest log ($NEWEST) has been quiet $((a/60)) min: $(tail -n 1 "$NEWEST" | cut -c1-120)"; fi
echo $NOW > $STATE

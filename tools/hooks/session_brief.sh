#!/bin/bash
# kit brief: printed into every new Claude chat by a SessionStart hook on the editor's PC (owner 2026-12-24:
# every editor must get the same rules and results). Reads only this server's own kit folder.
KIT="$(cd "$(dirname "$(readlink -f "$0")")/../.." && pwd)"
# GitHub is the source of truth, the server only runs it (owner 2026-12-28): pull first, then print the rules.
# Never in the middle of a render; never over unsaved work (--ff-only). Every step has a time limit, the hook allows 20 s.
SYNC=""
if [ -z "$KIT_BRIEF_SYNCED" ]; then
  if ! timeout 6 git -C "$KIT" fetch -q 2>/dev/null; then SYNC="GITHUB_NOT_REACHED: these rules are the server's copy and may be old; run kit update before any work"
  elif [ "$(git -C "$KIT" rev-list --count HEAD..origin/main)" -gt 0 ]; then
    if pgrep -f '^([^ ]*/)?(bash|sh|python[0-9.]*) ([^ ]*/)?(finalize|auto_edit\.py|predry\.sh)( |$)' >/dev/null; then SYNC="KIT_OUTDATED: a render is running, so nothing was updated; run kit update when it is done"
    elif out=$(timeout 8 flock -w 5 "$KIT/.git/brief.lock" "$KIT/bin/kit" update 2>&1); then KIT_BRIEF_SYNCED="Updated from GitHub just now" exec bash "$KIT/tools/hooks/session_brief.sh"
    else SYNC="UPDATE_FAILED: the server is behind GitHub and could not update by itself; fix this before any work: $(echo "$out" | tail -1 | cut -c1-200)"; fi
  else SYNC="Same version as GitHub"; fi
else SYNC="$KIT_BRIEF_SYNCED"; fi
echo "=== UGC KIT $(git -C "$KIT" log -1 --format='%h %cd' --date=format:'%Y-%m-%d %H:%M') on ${KIT_EDITOR_NAME:-this server} ==="
echo "GitHub is the source of truth, this server only runs it. $SYNC"
ch=$(git -C "$KIT" status --porcelain 2>/dev/null); up=$(git -C "$KIT" rev-list --count origin/main..HEAD 2>/dev/null || echo 0)
if [ -n "$ch" ]; then
  echo "NOT_ON_GITHUB: $(echo "$ch" | wc -l) file(s) changed on this server only. TELL THE USER in your first reply; the chat that made a change saves it with kit save (another chat may still be working on it: ask, never save or undo it blindly):"
  echo "$ch" | head -12 | while IFS= read -r l; do f="${l:3}"; echo "  $f (last changed $(date -r "$KIT/$f" '+%m-%d %H:%M' 2>/dev/null || echo deleted))"; done
fi
[ "${up:-0}" -gt 0 ] && echo "NOT_PUSHED: $up saved change(s) never reached GitHub - run git push in $KIT"
echo "=== Rules enforced in code (tools/PLAYBOOK.md) ==="
awk '/^## ENFORCED IN CODE/{p=1} p && /^## START HERE/{exit} p' "$KIT/tools/PLAYBOOK.md"
echo "=== Before any work: kit update, kit doctor, read tools/PLAYBOOK.md START HERE; never work around a code check ==="
echo "=== Last 20 alerts (logs/alerts.log) - act on each new one ==="
tail -20 "$KIT/logs/alerts.log" 2>/dev/null | sed -E "s/[^ ]+@[^ ]+/<acct>/g" | cut -c1-220
crontab -l 2>/dev/null | grep -q "tools/guard.py" || echo "GUARD_NOT_INSTALLED: run kit doctor"
echo "=== Lanes running: $(pgrep -fc 'tools/lane.py') ==="

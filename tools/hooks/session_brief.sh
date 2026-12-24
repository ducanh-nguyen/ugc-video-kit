#!/bin/bash
# kit brief: printed into every new Claude chat by a SessionStart hook on the editor's PC (owner 2026-12-24:
# every editor must get the same rules and results). Reads only this server's own kit folder.
KIT="$(cd "$(dirname "$(readlink -f "$0")")/../.." && pwd)"
echo "=== UGC KIT $(git -C "$KIT" log -1 --format='%h %cd' --date=format:'%Y-%m-%d %H:%M') on ${KIT_EDITOR_NAME:-this server} ==="
n=$(git -C "$KIT" rev-list --count HEAD..origin/main 2>/dev/null || echo 0)
[ "${n:-0}" -gt 0 ] && echo "KIT_OUTDATED: $n newer update(s) on GitHub - run kit update before any work"
echo "=== Rules enforced in code (tools/PLAYBOOK.md) ==="
awk '/^## ENFORCED IN CODE/{p=1} p && /^## START HERE/{exit} p' "$KIT/tools/PLAYBOOK.md"
echo "=== Before any work: kit update, kit doctor, read tools/PLAYBOOK.md START HERE; never work around a code check ==="
echo "=== Last 20 alerts (logs/alerts.log) - act on each new one ==="
tail -20 "$KIT/logs/alerts.log" 2>/dev/null | sed -E "s/[^ ]+@[^ ]+/<acct>/g" | cut -c1-220
crontab -l 2>/dev/null | grep -q "tools/guard.py" || echo "GUARD_NOT_INSTALLED: run kit doctor"
echo "=== Lanes running: $(pgrep -fc 'tools/lane.py') ==="

#!/bin/bash
# Printed into every new Claude chat by a SessionStart hook (owner 2026-12-24: rules must load automatically)
echo "=== UGC KIT: rules enforced in code (from tools/PLAYBOOK.md) ==="
awk '/^## ENFORCED IN CODE/{p=1} p && /^## START HERE/{exit} p' /root/ugc-video-kit/tools/PLAYBOOK.md
echo "=== Before any work: ssh in, read tools/PLAYBOOK.md START HERE, follow every rule; never work around a code check ==="
echo "=== Last 20 alerts (/root/alerts.log) - act on each new one ==="
tail -20 /root/alerts.log 2>/dev/null | sed -E "s/[^ ]+@[^ ]+/<acct>/g" | cut -c1-220
echo "=== Lanes running: $(pgrep -fc 'tools/lane.py') ==="

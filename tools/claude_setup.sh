#!/bin/bash
# claude_setup.sh: Claude Code on a self-contained machine (install.sh --local), set up like the owner's server:
# Claude Code itself, the start-of-chat hook (kit brief) and the CLAUDE.md that points at START_HERE.md. Safe to run again.
set -e
KIT="$(cd "$(dirname "$(readlink -f "$0")")/.." && pwd)"; export HOME=/root
mkdir -p /root/.claude /root/claude-work
if [ ! -x /root/.local/bin/claude ]; then echo "Installing Claude Code..."; curl -fsSL https://claude.ai/install.sh | CLAUDE_INSTALL_ALLOW_SUDO=1 bash >/dev/null; fi
ln -sf /root/.local/bin/claude /usr/local/bin/claude
M=/root/.claude/CLAUDE.md
if [ ! -s "$M" ] || grep -q "UGC-KIT-STANDALONE" "$M"; then cp "$KIT/templates/claude/CLAUDE.md" "$M"
else echo "note: $M has the editor's own text, left alone"; fi
python3 - "$KIT" <<'P'
import json, os, sys
f = "/root/.claude/settings.json"; d = json.load(open(f)) if os.path.exists(f) and os.path.getsize(f) else {}
ss = d.setdefault("hooks", {}).setdefault("SessionStart", [])
if not any("bin/kit brief" in h.get("command", "") for g in ss for h in g.get("hooks", [])):
    ss.append({"hooks": [{"type": "command", "command": sys.argv[1] + "/bin/kit brief 2>/dev/null || echo 'UGC kit brief: not available'",
                          "timeout": 20, "statusMessage": "Loading UGC kit rules and alerts"}]})
    json.dump(d, open(f, "w"), indent=2)
P
echo "Claude Code ready ($(/root/.local/bin/claude --version 2>/dev/null | head -1))"

#!/bin/bash
# install.sh: set up (or repair) this kit on an Ubuntu server. Safe to run again.
set -e
KIT="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
[ "$(id -u)" = 0 ] || { echo "run as root"; exit 1; }
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y -qq ffmpeg python3-venv python3-pip git curl unzip >/dev/null
command -v gh >/dev/null || apt-get install -y -qq gh >/dev/null || echo "WARN: install gh (GitHub CLI) for kit update / kit suggest"
[ -x /opt/ugc-venv/bin/python ] || python3 -m venv /opt/ugc-venv
/opt/ugc-venv/bin/pip install -q --upgrade pip
/opt/ugc-venv/bin/pip install -q -r "$KIT/requirements.txt"
[ -n "$(ls "$KIT/models" 2>/dev/null)" ] || /opt/ugc-venv/bin/python "$KIT/tools/setup_models.py"
chmod +x "$KIT"/bin/* "$KIT"/tools/*.sh 2>/dev/null || true
for f in "$KIT"/bin/*; do n=$(basename "$f"); [ "$n" = kitenv ] && continue; ln -sf "$f" "/usr/local/bin/$n"; done
mkdir -p "$KIT/jobs" "$KIT/logs" /root/review
command -v gh >/dev/null && gh auth status >/dev/null 2>&1 && gh auth setup-git >/dev/null 2>&1 || true
[ -f /root/ugc-kit.env ] || { cp "$KIT/config/ugc-kit.env.example" /root/ugc-kit.env; chmod 600 /root/ugc-kit.env; echo "NEXT: fill in /root/ugc-kit.env (token + Flow accounts), then run: kit doctor"; }
echo INSTALL_DONE

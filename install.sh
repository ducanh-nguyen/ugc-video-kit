#!/bin/bash
# install.sh: set up (or repair) the UGC video kit on an Ubuntu server, settings included. Safe to run again.
#
# ONE COMMAND, on a fresh Ubuntu server as root. Either:
#   a) in your own terminal (it asks for the token hidden, so it never goes through chat):
#        curl -fsSL https://raw.githubusercontent.com/ducanh-nguyen/ugc-video-kit/main/install.sh | bash
#   b) all in one line (also works when Claude runs it for you):
#        curl -fsSL https://raw.githubusercontent.com/ducanh-nguyen/ugc-video-kit/main/install.sh | bash -s -- \
#          --token "<useapi token>" --a "<flow account A>" --b "<flow account B>" --name "<your name>" \
#          --inbox "<suggestion token from the kit owner>" [--c <account C> --d <account D> --e <account E>] --gemini "<Gemini key>"
#   On a Mac: install-mac.sh runs this file inside its own Ubuntu machine (--local; --prepare = everything except the keys).
#   c) a render-only server (2 extra renders for your main server): ... | bash -s -- --render-only
# It ends with a full check (kit doctor). DOCTOR_OK = ready to make videos.
set -e
[ "$(id -u)" = 0 ] || { echo "run as root"; exit 1; }
CFG="${KIT_CONFIG:-/root/ugc-kit.env}"; OLD=""
TOKEN="${UGC_TOKEN:-}"; ACC_A="${UGC_ACCOUNT_A:-}"; ACC_B="${UGC_ACCOUNT_B:-}"; NAME="${UGC_NAME:-}"; INBOX="${UGC_INBOX:-}"
ACC_C="${UGC_ACCOUNT_C:-}"; ACC_D="${UGC_ACCOUNT_D:-}"; ACC_E="${UGC_ACCOUNT_E:-}"; GEMINI="${UGC_GEMINI:-}"; RENDER_ONLY=""
CAPTCHA="${UGC_ANTICAPTCHA:-}"; LOCAL=""; PREPARE=""
while [ $# -gt 0 ]; do
  case "$1" in
    --token) TOKEN="$2"; shift 2;;
    --a|--account-a) ACC_A="$2"; shift 2;;
    --b|--account-b) ACC_B="$2"; shift 2;;
    --name) NAME="$2"; shift 2;;
    --inbox) INBOX="$2"; shift 2;;
    --c|--account-c) ACC_C="$2"; shift 2;;
    --d|--account-d) ACC_D="$2"; shift 2;;
    --e|--account-e) ACC_E="$2"; shift 2;;
    --gemini) GEMINI="$2"; shift 2;;
    --anticaptcha) CAPTCHA="$2"; shift 2;;
    --local) LOCAL=1; shift;;       # self-contained machine: own queue, Claude Code installed here with the kit's start-of-chat hook
    --prepare) PREPARE=1; shift;;   # install everything but ask for no keys (run again without it to enter them)
    --render-only) RENDER_ONLY=1; shift;;
    *) echo "unknown option $1"; exit 1;;
  esac
done
# a render-only server (extra render slots for a main server; no token, no Flow account, no settings file)
if [ -n "$RENDER_ONLY" ]; then
  export DEBIAN_FRONTEND=noninteractive; apt-get update -qq; apt-get install -y -qq ffmpeg python3-venv python3-pip git curl unzip rsync >/dev/null
  R=/root/render/ugc-video-kit; mkdir -p /root/render
  [ -d "$R/.git" ] || git clone -q https://github.com/ducanh-nguyen/ugc-video-kit.git "$R"
  [ -x /opt/ugc-venv/bin/python ] || python3 -m venv /opt/ugc-venv
  /opt/ugc-venv/bin/pip install -q --upgrade pip; /opt/ugc-venv/bin/pip install -q -r "$R/requirements.txt"
  /opt/ugc-venv/bin/python "$R/tools/setup_models.py"
  mkdir -p "$R/jobs" "$R/logs"
  echo "RENDER_SERVER_READY. Now on your MAIN server run: kit render-setup <this server's ip>"; exit 0
fi
# keep values already on this server (re-runs)
if [ -f "$CFG" ]; then
  old() { ( set -a; . "$CFG" >/dev/null 2>&1; eval "printf '%s' \"\${$1}\"" ); }
  case "$(old USEAPI_TOKEN)" in paste-your*) ;; *) [ -z "$TOKEN" ] && TOKEN="$(old USEAPI_TOKEN)";; esac
  case "$(old FLOW_ACCOUNT_A)" in your-*) ;; *) [ -z "$ACC_A" ] && ACC_A="$(old FLOW_ACCOUNT_A)";; esac
  case "$(old FLOW_ACCOUNT_B)" in your-*) ;; *) [ -z "$ACC_B" ] && ACC_B="$(old FLOW_ACCOUNT_B)";; esac
  case "$(old KIT_EDITOR_NAME)" in your-name) ;; *) [ -z "$NAME" ] && NAME="$(old KIT_EDITOR_NAME)";; esac
  [ -z "$INBOX" ] && INBOX="$(old KIT_SUGGEST_TOKEN)"
  ROLE="$(old KIT_ROLE)"
  [ -z "$ACC_C" ] && ACC_C="$(old FLOW_ACCOUNT_C)"; [ -z "$ACC_D" ] && ACC_D="$(old FLOW_ACCOUNT_D)"; [ -z "$ACC_E" ] && ACC_E="$(old FLOW_ACCOUNT_E)"
  [ -z "$GEMINI" ] && GEMINI="$(old GEMINI_API_KEY)"
  OLDCFG="$(cat "$CFG")"   # every other setting (render server, alerts, extra accounts ...) is kept, see below
fi
if [ -z "$TOKEN" ] && [ -f /root/.useapi.env ]; then TOKEN="$( ( set -a; . /root/.useapi.env >/dev/null 2>&1; printf '%s' "$USEAPI_TOKEN" ) )"; fi
# ask for anything missing, up front, so the rest can run unattended (only when a terminal is attached)
if [ -z "$PREPARE" ] && { [ -z "$TOKEN" ] || [ -z "$ACC_A" ] || [ -z "$NAME" ]; } && [ -r /dev/tty ] && ( : < /dev/tty ) 2>/dev/null; then
  echo "UGC video kit setup: a few questions, then it installs by itself (~10 min)."
  [ -n "$TOKEN" ] || { read -rs -p "useapi.net token (hidden): " TOKEN < /dev/tty; echo; }
  [ -n "$ACC_A" ] || read -r -p "Google Flow account A (email): " ACC_A < /dev/tty
  [ -n "$ACC_B" ] || read -r -p "Google Flow account B (email, Enter if none): " ACC_B < /dev/tty
  [ -n "$NAME" ] || read -r -p "Your name: " NAME < /dev/tty
  echo "More Flow accounts = more clips at once (3 lanes per account; the owner runs 4 accounts)."
  [ -n "$ACC_C" ] || read -r -p "Google Flow account C (email, Enter if none): " ACC_C < /dev/tty
  [ -n "$ACC_C" ] && { [ -n "$ACC_D" ] || read -r -p "Google Flow account D (email, Enter if none): " ACC_D < /dev/tty; }
  [ -n "$ACC_D" ] && { [ -n "$ACC_E" ] || read -r -p "Google Flow account E (email, Enter if none): " ACC_E < /dev/tty; }
  [ -n "$GEMINI" ] || { read -rs -p "Gemini API key (optional, clips are checked by eye; hidden, Enter to skip): " GEMINI < /dev/tty; echo; }
  [ -n "$CAPTCHA" ] || { read -rs -p "Anti-Captcha key (hidden; Enter if it is already saved on useapi.net): " CAPTCHA < /dev/tty; echo; }
fi
[ -n "$PREPARE" ] || { [ -n "$TOKEN" ] && [ -n "$ACC_A" ]; } || { echo "MISSING: token and Flow account A. Run again with --token ... --a ... --b ... --name ..."; exit 1; }

export DEBIAN_FRONTEND=noninteractive
echo "Installing system packages..."
apt-get update -qq
apt-get install -y -qq ffmpeg python3-venv python3-pip git curl unzip rsync cron openssh-client ca-certificates jq bc procps fonts-noto-color-emoji >/dev/null
KIT=/root/ugc-video-kit
if [ -d "$KIT" ] && [ ! -d "$KIT/.git" ]; then
  # an older copy of the kit (zip): keep it aside, bring its jobs, logs and models over
  OLD="$KIT.old-$(date +%Y%m%d-%H%M)"; mv "$KIT" "$OLD"; echo "Old kit moved to $OLD (jobs, logs and models are carried over)"
fi
[ -d "$KIT/.git" ] || git clone -q https://github.com/ducanh-nguyen/ugc-video-kit.git "$KIT"
if [ -n "$OLD" ]; then for d in jobs logs models; do [ -d "$OLD/$d" ] && [ ! -e "$KIT/$d" ] && mv "$OLD/$d" "$KIT/$d"; done; fi
git config --global --add safe.directory "$KIT"
[ "$ROLE" = owner ] || git -C "$KIT" config core.fileMode false   # the chmod below is not a "local edit" (2026-12-26: it blocked kit update on every new install)
echo "Installing Python libraries..."
[ -x /opt/ugc-venv/bin/python ] || python3 -m venv /opt/ugc-venv
/opt/ugc-venv/bin/pip install -q --upgrade pip
/opt/ugc-venv/bin/pip install -q -r "$KIT/requirements.txt"
echo "Speech models (about 900 MB, first time only)..."
/opt/ugc-venv/bin/python "$KIT/tools/setup_models.py"
chmod +x "$KIT"/bin/* "$KIT"/tools/*.sh 2>/dev/null || true
for f in "$KIT"/bin/*; do n=$(basename "$f"); case "$n" in kitenv|*.bak*) continue;; esac; ln -sf "$f" "/usr/local/bin/$n"; done
mkdir -p "$KIT/jobs" "$KIT/logs" /root/review

if [ -n "$LOCAL" ]; then bash "$KIT/tools/claude_setup.sh"; fi
if [ -n "$PREPARE" ]; then echo "PREPARE_DONE: everything is installed. Keys still to enter: $([ -f "$CFG" ] && echo no || echo yes)"; exit 0; fi

umask 077
{ echo "# /root/ugc-kit.env : this server's own settings (written by install.sh). Never commit, never paste into chat."
  INBOX="$(printf '%s' "$INBOX" | LC_ALL=C tr -cd 'A-Za-z0-9_')"   # drop a Windows BOM/CR (suggestion #17)
  printf 'USEAPI_TOKEN=%q\nFLOW_ACCOUNT_A=%q\nFLOW_ACCOUNT_B=%q\nUSEAPI_EMAIL=%q\nKIT_EDITOR_NAME=%q\nKIT_ROLE=%q\nKIT_REVIEW_DIR=/root/review\nKIT_SUGGEST_TOKEN=%q\n' \
    "$TOKEN" "$ACC_A" "$ACC_B" "$ACC_A" "${NAME:-$(hostname)}" "${ROLE:-editor}" "$INBOX"
  [ -n "$ACC_C" ] && printf 'FLOW_ACCOUNT_C=%q\n' "$ACC_C"; [ -n "$ACC_D" ] && printf 'FLOW_ACCOUNT_D=%q\n' "$ACC_D"; [ -n "$ACC_E" ] && printf 'FLOW_ACCOUNT_E=%q\n' "$ACC_E"
  [ -n "$GEMINI" ] && printf 'GEMINI_API_KEY=%q\n' "$GEMINI"
  [ -n "$LOCAL" ] && printf 'KIT_MODE=standalone\n'; true; } > "$CFG"
# keep every other setting that was already in the file (2026-12-24: a re-run wiped the render server, alerts and extra accounts)
printf '%s\n' "$OLDCFG" | grep -E '^[A-Z_]+=' | while IFS= read -r l; do grep -q "^${l%%=*}=" "$CFG" || printf '%s\n' "$l" >> "$CFG"; done
chmod 600 "$CFG"
# the captcha key lives on useapi.net, not here: hand it over and forget it (through stdin, never on a command line)
if [ -n "$CAPTCHA" ]; then
  UGC_T="$TOKEN" UGC_K="$CAPTCHA" /opt/ugc-venv/bin/python -c '
import os, requests
try:
    r = requests.post("https://api.useapi.net/v1/google-flow/accounts/captcha-providers", headers={"Authorization": "Bearer " + os.environ["UGC_T"]}, json={"AntiCaptcha": os.environ["UGC_K"].strip()}, timeout=40)
    print("Anti-Captcha key saved on useapi.net" if r.ok else "ANTI-CAPTCHA KEY NOT SAVED: useapi.net answered %d" % r.status_code)
except Exception as e: print("ANTI-CAPTCHA KEY NOT SAVED:", type(e).__name__)'
fi
echo "INSTALL_DONE. Checking everything:"
kit doctor

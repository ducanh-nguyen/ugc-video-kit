#!/bin/bash
# The user runs this: paste the 30-minute Multilogin API token (hidden); it is swapped for a
# no-expiry automation token, which is saved to /root/.multilogin.env. Nothing is printed.
read -rs -p "Paste your Multilogin API token (hidden): " T; echo
[ -z "$T" ] && { echo "Nothing pasted."; exit 1; }
R=$(curl -s -H "Authorization: Bearer $T" -H "Accept: application/json" \
  "https://api.multilogin.com/workspace/automation_token?expiration_period=no_exp")
unset T
A=$(printf '%s' "$R" | /opt/ugc-venv/bin/python -c 'import sys,json
try: print(json.load(sys.stdin)["data"]["token"])
except Exception: pass')
if [ -z "$A" ]; then
  echo "Multilogin refused it: $(printf '%s' "$R" | /opt/ugc-venv/bin/python -c 'import sys,json
try: s=json.load(sys.stdin)["status"]; print(s.get("error_code",""), s.get("message",""))
except Exception: print("no readable reply")')"
  echo "Copy a fresh API token from Multilogin (Info > Copy) and run this again. Needs a Pro 10+ plan."; exit 1
fi
umask 077; printf 'MULTILOGIN_TOKEN=%s\n' "$A" > /root/.multilogin.env; unset A R
/opt/ugc-venv/bin/python /root/ugc-video-kit/tools/ml_library.py check | head -1

#!/bin/bash
# The user runs this: paste the Upload-Post API key (hidden). Saved to /root/.uploadpost.env, never printed.
read -rs -p "Paste your Upload-Post API key (hidden): " K; echo
K="$(printf '%s' "$K" | LC_ALL=C tr -cd 'A-Za-z0-9._~+/=-')"
[ -z "$K" ] && { echo "Nothing pasted."; exit 1; }
umask 077; printf 'UPLOADPOST_KEY=%s\n' "$K" > /root/.uploadpost.env; unset K
/opt/ugc-venv/bin/python "$(dirname "$(readlink -f "$0")")/social_post.py" check

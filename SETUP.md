# New editor setup: one command

You need:
- an **Ubuntu 22.04/24.04 server** (8 vCores / 24 GB RAM / 200 GB disk recommended) you can log in to as `root`;
- your own **useapi.net token**, with your own **two Google Flow accounts** added on useapi.net;
- **Claude** (Max plan recommended): the Claude desktop app (Code tab) or Claude Code, on any computer.

No GitHub account is needed.

## Install (one command, ~10 minutes, ends with a full check)

**Option A: you run it (token stays private).** Log in to your server (`ssh root@<server-ip>`) and paste:
```
curl -fsSL https://raw.githubusercontent.com/ducanh-nguyen/ugc-video-kit/main/install.sh | bash
```
It asks 4 questions (token hidden, Flow account A, Flow account B, your name), then installs everything by itself. To also turn on the suggestion inbox, add ` -s -- --inbox "<suggestion token the owner gave you>"` after `bash`.

**Option B: Claude runs it.** In Claude, paste (fill in your values):
> SSH to root@<server-ip> and run: curl -fsSL https://raw.githubusercontent.com/ducanh-nguyen/ugc-video-kit/main/install.sh | bash -s -- --token "<useapi token>" --a "<flow account A>" --b "<flow account B>" --name "<your name>" --inbox "<suggestion token the owner gave you>"

Your token then appears in that chat. If that matters to you, use option A.

Either way it ends with `DOCTOR_OK`: you're ready. If it lists a problem, tell Claude.

## Every chat after that, any computer
Paste: **Connect to my server root@<server-ip> and follow /root/ugc-video-kit/START_HERE.md**

## Review page (once, optional)
Ask Claude: *"Set up my review page from review_page/README.md."* It becomes a private page in your own Claude account.

## Rules
- `tools/PLAYBOOK.md` is the only rule file. Don't edit it or anything else in the kit on your server: a local edit blocks `kit update`.
- Claude warns you (`KIT_OUTDATED`) when the owner has saved newer rules, and updates between steps.
- A new rule or fix you want: Claude applies it to your job only and sends it to the owner with `kit suggest`. The owner approves it, and then everyone gets it on their next `kit update`.
- To change your token or accounts later: run the install command again (it keeps what you don't change).

## Start-of-chat hook (every editor's PC, once)

So every chat on every computer starts with the same rules and the server's alerts, add this to `~/.claude/settings.json` on the PC (merge it into the file, never replace the file; put your own server's address in place of `<server-ip>`):

```json
{"hooks": {"SessionStart": [{"hooks": [{"type": "command", "shell": "bash", "timeout": 20,
  "command": "ssh -o BatchMode=yes -o ConnectTimeout=8 root@<server-ip> /root/ugc-video-kit/bin/kit brief 2>/dev/null || echo 'UGC kit brief: server not reachable'"}]}]}}
```

Check it: start a new chat; the first thing in it is `=== UGC KIT <version> on <your name> ===`. On the server, `kit brief` prints the same text.

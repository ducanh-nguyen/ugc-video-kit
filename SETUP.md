# On a Mac: everything on your own laptop, no server

You need:
- a **Mac with macOS 13 or newer, 16 GB of memory or more, 60 GB or more free** (200 GB is comfortable: videos fill about 5 to 10 GB a day);
- a **Claude** Max plan (recommended);
- your own **useapi.net** subscription and token;
- your own **Google Flow accounts** on Google AI Ultra, added on useapi.net (dedicated Gmail accounts, not your personal one; after adding one, don't sign in to it anywhere else). 3 clip lanes per account, so 4 accounts are as fast as the owner;
- your own **Anti-Captcha** key with money on it (every photo, clip and 1080p download uses one captcha).

No GitHub account, no Homebrew, no Ubuntu knowledge. In the Terminal app:
```
curl -fsSL https://raw.githubusercontent.com/ducanh-nguyen/ugc-video-kit/main/install-mac.sh | bash
```
It makes a small Ubuntu machine inside the Mac (the kit's tools are Linux tools), installs the same kit, library versions, speech models and Claude Code start-of-chat hook the owner's server uses, asks for the keys (hidden) and ends with `DOCTOR_OK`.

Then, in a new Terminal window:

| Command | What it does |
|---|---|
| `ugc` | opens Claude in the kit (the first time it asks you to sign in to Claude) |
| `ugc update` | gets the owner's newest version from GitHub and checks everything |
| `ugc doctor` | checks everything |
| `ugc setup` | enter or change the keys |
| `ugc files` | opens the `UGC-Videos` folder: put reference files in it, finished videos land in it |
| `ugc remote` | also shows this Mac at claude.ai/code |
| `ugc stop` | shuts the Ubuntu machine down |

Keep the lid open and the charger in while a batch runs: a sleeping Mac pauses it. Posting is separate: the profile names in `assets/cast/social_profiles.json` are the owner's accounts.

# On an Ubuntu server: one command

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

So every chat on every computer starts with the same rules and the server's alerts, add this to `~/.claude/settings.json` on the PC (merge it into the file, never replace the file; put the shared server's address the owner gives you in place of `<server-ip>`):

```json
{"hooks": {"SessionStart": [{"hooks": [{"type": "command", "shell": "bash", "timeout": 20,
  "command": "ssh -o BatchMode=yes -o ConnectTimeout=8 root@<server-ip> /root/ugc-video-kit/bin/kit brief 2>/dev/null || echo 'UGC kit brief: server not reachable'"}]}]}}
```

Check it: start a new chat; the first thing in it is `=== UGC KIT <version> on <your name> ===`. On the server, `kit brief` prints the same text.

## Same speed and checks as the owner (2026-12-24)

**Default: everyone uses the owner's one shared server and queue** (owner 2026-12-24). This section is only for adding capacity to that server, or for a separate server the owner explicitly asks for.

`kit doctor` shows each of these; the installer asks for the first two.

| What | Why | How |
|---|---|---|
| **Flow accounts** | 3 clip lanes per account. The owner runs 4 accounts = 12 lanes; 1 account = 3 lanes = about 4x slower. | Installer asks for C, D, E. Later: `bash install.sh --c <email> --d <email> --e <email>`. `fq accounts` lists what the queue uses. |
| **Gemini clip checker** | Optional and off since 2026-12-24: clips are checked by eye (`tools/eye_strips.sh`). | Not needed. Only for `GEMINI_QC=on`: `bash install.sh --gemini <key>`. |
| **Render server** (optional) | 2 extra finals at once (owner has one). | On a 2nd Ubuntu server: `curl -fsSL https://raw.githubusercontent.com/ducanh-nguyen/ugc-video-kit/main/install.sh \| bash -s -- --render-only`. Then on your main server: `kit render-setup <render-server-ip>` and follow the one line it prints. |
| **Posting + Facebook shares** (only if you post) | Upload-Post posts to IG/Threads/TikTok/YouTube/FB; Multilogin is for the manual Facebook shares. | `bash tools/uploadpost_key.sh` and `bash tools/ml_token.sh` (each asks for its key hidden). |

Re-running `install.sh` keeps every setting already on the server.

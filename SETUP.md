# New editor setup (once, about 20 minutes)

You need:
- an **Ubuntu 22.04/24.04 server** (8 vCores / 24 GB RAM / 200 GB disk recommended) you can log in to as `root` with your SSH key;
- your own **useapi.net token**, with your own **two Google Flow accounts** added on useapi.net;
- **Claude** (Max plan recommended) in the Claude desktop app or Claude Code, on any computer.

No GitHub account is needed.

## 1. Install
In Claude, say: **SSH to root@<server-ip> and run: curl -fsSL https://raw.githubusercontent.com/ducanh-nguyen/ugc-video-kit/main/install.sh | bash**

It installs ffmpeg, Python and its libraries, the speech models (~1 GB) and the kit in `/root/ugc-video-kit`, and puts the `kit` command on the PATH. Running it again is safe.

## 2. Your settings file (fill it in yourself; never paste the token into chat)
On the server: `nano /root/ugc-kit.env`, then fill in your useapi token, Flow account A and B, and your name.

## 3. Check
Claude runs `kit doctor`. It must end with `DOCTOR_OK`.

## 4. Every chat, any computer
Paste: **Connect to my server root@<server-ip> and follow /root/ugc-video-kit/START_HERE.md**

## 5. Review page (once)
Ask Claude: *"Set up my review page from review_page/README.md."* It becomes a private page in your own Claude account.

## Rules
- `tools/PLAYBOOK.md` is the only rule file. Don't edit it or anything else in the kit on your server: a local edit blocks `kit update`.
- A new rule or fix you want: Claude applies it to your job only and writes it up with `kit suggest`; you send that text to the owner. Once the owner saves it, everyone gets it on their next `kit update`.

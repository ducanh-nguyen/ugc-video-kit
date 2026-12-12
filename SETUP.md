# New editor setup (once, about 20 minutes)

You need:
- an **Ubuntu 22.04/24.04 server** (8 vCores / 24 GB RAM / 200 GB disk recommended) that you can log in to as `root` with your own SSH key;
- your own **useapi.net token**, with your own **two Google Flow accounts** added on useapi.net;
- a **GitHub account** that the kit owner has added to the private repo (read access);
- **Claude** (Max plan recommended) in the Claude desktop app or Claude Code on any computer.

## 1. Install (Claude does this)
 In Claude, say: *"SSH to root@<server-ip> and install the UGC kit from github.com/ducanh-nguyen/ugc-video-kit by following its SETUP.md."* Claude runs:
```bash
apt-get update && apt-get install -y gh git
gh auth login                      # you open the link and type the code; Claude never types your password
gh repo clone ducanh-nguyen/ugc-video-kit /root/ugc-video-kit
bash /root/ugc-video-kit/install.sh
```
`install.sh` installs ffmpeg and Python, the Python libraries, the speech models (~1 GB), and puts `kit` and the helper scripts on the PATH. Running it again is safe.

## 2. Your settings file (you fill it in, not Claude)
```bash
cp /root/ugc-video-kit/config/ugc-kit.env.example /root/ugc-kit.env
chmod 600 /root/ugc-kit.env
nano /root/ugc-kit.env             # token, Flow account A and B, your name
```
Never paste the token into chat.

## 3. Check
```bash
kit doctor                         # must end DOCTOR_OK
```

## 4. Every chat, any computer
Paste: **Connect to my server root@<server-ip> and follow /root/ugc-video-kit/START_HERE.md**

## 5. Review page (once)
Ask Claude: *"Set up my review page from review_page/README.md."* It becomes a private page in your Claude account.

## Rules
- The playbook (`tools/PLAYBOOK.md`) is the only rule file. Don't edit it or anything else in the kit on your server: a local edit blocks `kit update`.
- A new rule or fix you want: tell Claude, it applies it to your job and sends it to the owner with `kit suggest`. Once the owner saves it, everyone gets it.

<!-- UGC-KIT-STANDALONE: written by tools/claude_setup.sh from templates/claude/CLAUDE.md -->
# This computer is the UGC video kit's main server
- You are already ON the server (an Ubuntu machine inside the editor's own Mac): run commands here directly, never SSH to it. Where the playbook says "SSH in", just run the command.
- This is a self-contained install (`KIT_MODE=standalone`): its own queue, its own useapi.net token, Flow accounts and captcha key. The owner's shared server is not used and not needed.
- Every chat: follow /root/ugc-video-kit/START_HERE.md first. The only rule file is /root/ugc-video-kit/tools/PLAYBOOK.md; keep no rules anywhere else.
- Never edit kit files here (a local edit blocks `kit update`); send ideas with `kit suggest`.
- Several chats can run here at once and share the kit and its queue. Check what is running before editing a job; never touch another chat's job.
- Scratch files go in /root/claude-work, never in the kit (it is a PUBLIC GitHub repo).
- `/mnt/mac` is the folder `UGC-Videos` in the editor's Mac home folder. Files the editor gives you are there. Copy every photo sheet they must look at and every finished video there too, under `/mnt/mac/<batch>/`, and tell them the name. Work in `jobs/`, never directly in `/mnt/mac`.

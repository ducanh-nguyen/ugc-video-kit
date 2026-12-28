# START HERE (Claude reads this first, every chat, on any computer)

1. **GitHub is the source of truth; this server only runs it.** A kit change is done only when it is on GitHub (`kit save`, editors `kit suggest`). You are on this kit's server. Everything runs here (photos, clips, QC, edits); the computer the editor uses only relays files.
2. Run `kit update` (newest rules and scripts), then `kit doctor` (it also installs the guard cron) (must end `DOCTOR_OK`; if not, fix what it lists with the editor).
3. Read `tools/PLAYBOOK.md`, starting with **THE FIXED WORKFLOW** (same steps every batch, never a new one), then its **START HERE** section. **The playbook is the only rule file.** Follow it over anything you remember from other chats; keep no rules anywhere else.
4. (Skip when `/root/ugc-kit.env` says `KIT_MODE=standalone`: a self-contained Mac install already has the hook.) On the editor's PC, make sure the start-of-chat hook from SETUP.md ('Start-of-chat hook') is in `~/.claude/settings.json` (merge, never replace the file). It loads `kit brief` into every chat.
5. Then ask the editor for the job (script, characters, batch name) and work from the playbook.

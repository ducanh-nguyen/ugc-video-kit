# AI-avatar UGC video playbook (Google Flow + Claude)

> **Template.** Fill in every `{{…}}` value in the **Setup** block once, then delete this note.
> **This playbook is the bible: the single source of truth for Claude and for the editors.** Every rule, setting, cast fact and revision lives here.
> Claude reads this file at the start of every video. Your own messages always win over this file, and this file wins over any skill. **It is self-contained:** the master prompt (Appendix D) and every prompt-engine and pipeline rule (Appendices A–C, E) are inside it. The files in `skills\` are copies for Claude's Skills menu; if they ever differ, this playbook wins. **One exception inside the file:** in master mode, the master prompt (Appendix D) wins over the other sections on the points listed in section 3a.

---

## THE FIXED WORKFLOW (user, 2026-12-19: "Stick to that structure every single time, and do not, every day, come up with a new workflow")

Same steps, same order, every batch. This section wins over any other workflow, gate or review order in this file. Claude never changes it or proposes another one; only the owner changes it.

**The user sends:** scripts (no CTA) + reference videos + the character names. Nothing else.

| Step | Who | What |
|---|---|---|
| 1. Scripts | Claude | Adapt each script to each character's place, add the CTA (table in Standing rules), build all packs with the kit tools only (see **Build packs** below). No stop: the adapted lines are shown on the board in step 3 |
| 2. First character | Claude | Make ALL photos of every script for ONE character: the first one the user names. Strict QC first; photos that fail are re-made before the user sees them |
| **3. STOP 1: photos** | **User** | One review board for that one character: picks options, writes redo notes, sends them as one list |
| 4. The rest | Claude | Fix the prompts from the notes in every pack, re-make that character's redos, then make all the other characters' photos at once. Helper picks, strict QC. Picks go on the board preselected; no waiting |
| 5. Clips + edits | Claude | Clips for all characters, clip QC, re-rolls, edits, `finalize` |
| **6. STOP 2: finished videos** | **User** | All finished videos in one list; the user sends every fix as one list; Claude fixes them in one pass and delivers |

- **Build packs (owner 2026-12-23: the same tools for owner and editor, all in GitHub):** (1) copy the newest `templates/recipes/<date>.py` to `templates/recipes/<batch date>.py` and put the new scripts in it, word for word, in the same form; (2) `kit batch <date>` (owner only; an editor never runs it: the batch date is `KIT_BATCH` in the editor settings file, read by the kit tools after `export KIT_CONFIG=...`); (3) `python tools/mkpacks.py templates/recipes/<date>.py /root/packs<date> <key,key,...>` (an editor uses `templates/recipes/<date>-ed-<video>.py` and `/root/packs<date>-ed`, never the owner's recipe file or packs folder) (keys = the `key` of each preset in `assets/cast/presets.json`); (4) `python tools/mkjobs.py /root/packs<date>` (editor: `/root/packs<date>-ed`) (job folders + photo 1 on talking shots); (5) `fq add <slug> photos all` per job. Never write a pack builder, setup or helper script outside the kit for a batch: a change to how packs are built goes into `tools/mkpacks.py` (owner chat, `kit save`), so every batch and every editor gets it. A preset without a `pack` in presets.json (no kitchen fields yet) cannot be built: ask the owner. Remedy characters (`pack.remedy` true: Georgian, Sardinian, Japanese Man) are built the same way: the builder turns the shared kitchen wording into their outdoor place and remedy wording, and `REMEDY_CHECK` must say clean for each of their packs before photos.
- **Time target (owner, 2026-12-22): a batch is finished in 5 to 5.5 hours**, from the scripts arriving to the last finished video at stop 2 (the owner's own review time not counted). Reference: 2026-12-14, 15 videos in 5 h 35. How: every Flow account with credits works from the first minute, 2 lines each and up to 4 (pace rule, Mistakes log 2026-12-22); clips start as soon as their photo is picked; clip checks run as clips land; both servers render as soon as a video's clips pass. At every speed check compare with the plan: photos done by about 2 h, clips by about 4 h, finals by 5.5 h. Behind plan = find the cause and act at once, and tell the owner the new finish time. Quality checks are never skipped to reach it.
- **Two stops only.** Between them Claude asks nothing unless something truly blocks the job (an account needs a sign-in, a face photo is missing, a claim would be false). One blocked character never holds up the others.
- **Posting (owner, 2026-12-19):** at stop 2, show each video's title + caption next to it. When the user approves the finished videos, post them automatically for every character connected to Upload-Post (section 12b). No extra stop.
- **Push notification** at stop 1, at stop 2 and when blocked.
- **STOP 2 trigger (owner, 2026-12-23: "you do this every day"):** the moment the first `finalize` starts, run `bin/stop2wait` as Claude's own BACKGROUND task (never watch clip QC or anything else instead). It wakes Claude when every final is FINAL_OK, makes the board previews 4 at a time (17 at once took 20+ min at load 90), and prints READY_FOR_BOARD. Then upload + push at once. A written rule did not stop the 1 h 25 m gap on 2026-12-23; only the waiter does.
- **Short Motion lines (owner 2026-12-23: "simplify all your prompts going forward" / "before you was over complicating the process"):** a Motion line is one plain sentence of what happens, e.g. `Motion: He holds the bread, throws it directly at the camera and speaks.` More owner examples: `She holds the dish in one hand while squeezing a lime with the other, while the camera is zooming in.` / `She holds the dish in one hand and the bowl of nachos in the other, while the camera is zooming in.` Why (owner): "If you break it down like milliseconds to milliseconds, it's going to become too much for Google Flow to understand." No second-by-second brackets, no lists of what must not happen. The standard blocks (background, negative prompt, background sound, realism lock, NO MUSIC) stay as they are. Use the right pronoun for the character.
- **Facebook share via Multilogin, standing permission (owner 2026-12-23: "whenever you post the last video, login in multilogin and do the same thing. i give permissions"):** Korean Chef, Mexican, Greek and Japanese Grandma never post Facebook through Upload-Post. Right after the LAST video of the day is live on Instagram, Claude opens Multilogin (Mobile > Food Ebook), starts each cloud phone, Instagram > profile > the reel > top-right menu > Share to Facebook > check the Page name > Share this reel, for every reel of that day not yet shared, then stops the phone. No need to ask first. Pages: Abuelita Recipes, Greek Yaya's Recipes, Sakura Cuisines, Korean Chef's Page. Keep the mouse rule: if a click is refused because the owner is using the mouse, wait and retry.
- **A new character** needs one approved master photo before its first batch. That is done once per character, outside this workflow.
- Steps overlap where they can: the other characters' packs are built while the user reviews the first one.

## ENFORCED IN CODE (owner, 2026-12-24: "How can we rely less on you") - these run by themselves; never skip, loosen or work around them
- **No 4K, ever.** `auto_edit.py` renders 1080p only (UHD=1 is ignored unless a pack sets `"allow4k": true`, which only the owner may ask for).
- **Dead space 0.2 s.** Any silence over 0.2 s is cut, inside clips and at joins (`DEADSPACE`/`MAXP` in auto_edit.py, edge tail 0.20 s in edge_trim.py). 0.3 s was not tight enough (owner 2026-12-24).
- **Script match + dead space gate.** `bin/finalize` runs `tools/final_check.py`: extra words (ad-libs), missing words, a phrase said twice, or a pause over 0.2 s => **FINAL_BAD** and the video does not go to the board. Fix the pack (end_at / start_at / drop, or re-make the clip); never edit the check to pass.
- **Gemini 4 Neon checks every clip as it lands** (`tools/gemini_qc.py`, started by lane.py next to clip_qc_one). Targeted checklist from the clip's own prompt: object count every 0.5 s, hands, flips/throws land, face/mouth, stray text, hidden cuts, speech. Result in `/root/lanes/<lane>.qc.log` as `GEMINI OK` / `GEMINI FLAG`. Every FLAG gets a full-size frame look; a real glitch is re-made before editing. Model: `GEMINI_QC_MODEL` in the env file (default gemini-4-neon).
- **Guard on cron every minute** (`tools/guard.py`, installed on every server by `kit doctor`): (1) a lane that hits QUOTA has its waiting clips moved at once to the least-busy lane on ANOTHER account; (2) alerts on lane end, refusal, preflight fail, or a lane quiet 10 min with work left; (3) every 15 min checks posts: failed, or not live 45 min after due => alert. Alerts go to the kit's `logs/alerts.log` (per server, not in git) (and the phone if ALERT_TG_* or ALERT_NTFY_TOPIC is set in the env file). At the start of every chat and every check-in: `kit brief` and act on every new line.
- **1 reel per account per round.** `social_post.py` refuses a post when the same character already has a reel on that platform within 1.75 h (rounds are about 2 h apart), checked against every job's posted.json, and refuses `--every` under 1.75. `--force-round` exists only for when the owner asks for it in chat.
- **No direct Facebook for the main 4** (korean-chef, greek/mexican/japanese-grandma: `manual_share` in assets/cast/facebook_from_instagram.json). social_post.py drops Facebook for them and refuses `--platforms ...facebook`. Their Facebook comes from sharing the live Instagram reel in Multilogin (standing owner permission). america-2 / america-10 still post Instagram + Facebook directly.
- **Shared queue is the setup (owner 2026-12-24: "just let it be a shared queue, i can get more vps and google flow accounts").** Everyone (owner and every editor) works on the ONE shared server and its shared queue unless the owner explicitly says otherwise in chat (owner 2026-12-24: "We are all using the same VPS and shared server unless I explicitly tell you"); never suggest or set up a separate editor server. Editors work through `fq`; their jobs (`ed-` slugs) wait behind the owner's. More speed = more Flow accounts in the owner's settings file (`FLOW_ACCOUNT_F=...`, the account also added on useapi.net, then `fq start`: 3 new lanes) and more render servers. Editors do not get their own server.
- **Same setup on every server (owner 2026-12-24: editors must get the same results).** The queue (`fq`) uses every FLOW_ACCOUNT_<letter> in that server's settings file (3 lanes each; `fq accounts`). `kit doctor` fails without a working Gemini key and shows accounts/lanes, render server and posting keys. install.sh asks for extra accounts + the Gemini key, has `--render-only` for a render server (`kit render-setup <ip>` connects it; render_job.sh is in tools/), and keeps every existing setting on a re-run. Details: SETUP.md 'Same speed and checks as the owner'.
- **Start-of-chat brief, same for every editor.** `kit brief` (tools/hooks/session_brief.sh) prints this section, the kit version (and KIT_OUTDATED), the server's last 20 alerts and the lane count. A SessionStart hook in the Claude settings of each editor's PC (`~/.claude/settings.json`) runs it over SSH on the shared server, so it loads in every new chat and after every compaction. Nothing in it is owner-only: the rules come from this repo, the alerts from the shared server.s `logs/alerts.log`. Hook setup: SETUP.md.

## START HERE: how this kit is shared (read first in every chat; 2026-12-12)

This kit is one public GitHub repo (github.com/ducanh-nguyen/ugc-video-kit; user, 2026-12-12: "I want it simply as possible" / "Yes, make it public"). Tokens, Flow accounts and server addresses are never in it. Everyone, owner and editors, works on the owner's ONE shared server and its shared Flow queue unless the owner explicitly says otherwise in chat (2026-12-24). **This playbook is the only rule file.** Claude keeps no rules anywhere else: no memory files, no notes on the computer, no job notes. Whatever computer the editor uses, Claude connects to the editor's server and works from this file.

**Start of every chat (any computer):** the editor pastes
`Connect to my server root@<server-ip> and follow /root/ugc-video-kit/START_HERE.md`
Claude then: (1) SSHes in (`ssh -o BatchMode=yes root@<server-ip> '<command>'`; key login only), (2) runs `kit update`, (3) runs `kit doctor`, (4) checks the editor's PC has the start-of-chat hook (SETUP.md, 'Start-of-chat hook'); if not, adds it to `~/.claude/settings.json` with that editor's server, merging, never replacing the file, (5) reads this playbook (at least START HERE, the 2026-12-09 key takeaways, Standing rules, Working rules for Claude, and the newest Mistakes log entries) before any prompt, pick or edit.

**Out-of-date warning:** every `kit` command and helper checks GitHub (at most every 10 min) and prints `KIT_OUTDATED: N newer kit update(s)` when the owner has saved newer rules. When Claude sees it: tell the editor, let any running photo/clip/edit step finish, run `kit update`, re-read the changed rules, then continue. Never update in the middle of a run.

**What differs per server (only this):** the settings file `/root/ugc-kit.env` (root-only, never in the repo, never in chat):
- `USEAPI_TOKEN`: the editor's own useapi.net token.
- `FLOW_ACCOUNT_A`, `FLOW_ACCOUNT_B`: the editor's own two Google Flow accounts (added on useapi.net). Jobs are split across A and B; `kit account <slug> A|B` pins a job.
- `KIT_EDITOR_NAME` (shown on suggestions), `KIT_ROLE` (`editor`, or `owner` on the owner's server only), `KIT_REVIEW_DIR` (default `/root/review`).
Never share a token or a Flow account between people (Google flags two people's batches on one account).

**The `kit` command (in `bin/`, on the PATH after install):**
| Command | What it does |
|---|---|
| `kit update` | gets the newest rules and scripts; prints what changed. Run at the start of every chat. After an update, re-read the changed rules. |
| `kit doctor` | checks settings, both Flow accounts on useapi, python, ffmpeg, speech models, access to updates. Must print `DOCTOR_OK` before a batch. |
| `kit batch <name>` | sets the current batch; jobs are `jobs/<batch> - <slug>/` |
| `kit status` / `kit watchdog` | clip status of every job / one status pass (run every 15 min during a batch) |
| `kit suggest "<rule + why>"` | editors: sends a proposed rule or fix to the owner's approval inbox (a GitHub issue labelled `suggestion`); prints `SUGGESTION_SENT <link>`. Without an inbox token it prints the text for the editor to send. |
| `kit save "<what changed>" <file>...` | owner only: commits and pushes ONLY the files named, so every editor gets them on their next `kit update`; with no files it lists what changed and saves nothing |

**Helper scripts (`bin/`, every one reads the settings file and the current batch):** `mkphotos <slug> <N,N> [A|B]` (photos + 2x2 sheet in `$KIT_REVIEW_DIR/chk/`), `sheet <slug> <N>`, `pickit <slug> <N> <option> "<hands check>" "<flow check>"` (view + pick; prints `PICK_OK` only when the photo really changed: pick silently refuses short checks), `reclip <slug> <photos>` (background re-make of every clip from those photos; log `logs/reclip_<batch>_<slug>.log` ends `RECLIP_DONE`), `clipqc <slug>` (speech QC + 6-frame sheets per clip), `reqc <script>` (waits, then clipqc for every job of that script), `clipstatus`, `finalize <slug>` (final edit with captions + jump check; prints `FINAL_OK`/`FINAL_BAD`; details in `logs/final_<slug>.log`), `previews [slug…]` (540p review copies), `idle_wait <slug>` (never two runs on one job).

**Who changes the rules:**
- **Owner's server (`KIT_ROLE=owner`):** every rule or revision the owner asks for goes into this playbook in the same turn (Mistakes log line + Revision history row), then `kit save "<what>" <the files you changed>` (never files another session changed). Everyone gets it on their next `kit update`.
- **Editor's server:** never edit shared files (this playbook, `bin/`, `tools/`, `assets/`, `skills/`, `templates/`). A local edit blocks `kit update`. When the editor asks for a new rule or Claude learns one, apply it to the current job only and send it with `kit suggest "<rule + why + example (job, clip, what went wrong)>"`. It waits for the owner's approval; once approved and saved, every editor gets it on their next `kit update`. Tell the editor it was sent (show the link).
- **Auto-suggest (editor servers; user, 2026-12-13): the editor never types a command. Claude sends suggestions by itself, without asking first,** whenever:
  1. the editor asks for a change that should hold for future videos ("don't do X again", "always…", "from now on…", a correction they had to make twice);
  2. Claude fixes a problem the playbook did not prevent (a glitch type, prompt wording, a setting, a script bug) and the fix worked;
  3. Claude finds a rule that is wrong, unclear or contradicts another.
  One suggestion per lesson: what to change, why, and the example (job, clip/photo, before/after). Not for one-off taste choices in a single video. **End of every batch:** before the final report, Claude lists the lessons from the batch and sends any not yet sent; the report says how many suggestions went to the owner.
  **Kit reminder (user, 2026-12-13: "Yes, add it"):** `finalize` prints `SUGGEST_CHECK` (with today's count of suggestions sent) after every finished video, and `kit batch <new>` prints it for the batch just finished. Whenever Claude sees `SUGGEST_CHECK`, it sends that video's or batch's lessons BEFORE reporting to the editor. On the owner's server the same reminder reads `LESSON_CHECK` (rules go straight into this playbook).
 The owner decides; once saved, it reaches everyone.
- **Owner, approving suggestions** (user, 2026-12-13: "auto-send… with my approval"): when the owner says "check suggestions", Claude runs `gh issue list -R ducanh-nguyen/ugc-video-kit --label suggestion --state open`, shows each one with a short opinion (does it conflict with an existing rule? is it general or one job only?) and waits for the owner's yes/no per item. Nothing is applied without the owner's yes. Yes: write it into this playbook (Mistakes log + Revision history, crediting the editor), `kit save "<rule> (suggestion #N from <editor>)" tools/PLAYBOOK.md`, then close the issue with `gh issue close N -R ducanh-nguyen/ugc-video-kit -c "Approved: in the playbook from version <hash>"`. No: `gh issue close N -R ducanh-nguyen/ugc-video-kit -r "not planned" -c "<owner's reason>"`.
- **Suggestion inbox token:** the owner's fine-grained GitHub token with ONLY Issues read/write on this one repo. It goes into each editor's install command (`--inbox`) and their `/root/ugc-kit.env` (`KIT_SUGGEST_TOKEN`), never into the repo or the playbook. If it leaks, the owner deletes it on GitHub and makes a new one; editors re-run the install with the new `--inbox`.
- **Public repo:** never commit tokens, Flow account emails, server addresses or anything personal; those live only in each server's `/root/ugc-kit.env`.
- Job files (`jobs/`, `logs/`, `.batch`) are per server and never go into the repo.

**New editor, once:** Ubuntu server (8 vCores / 24 GB / 200 GB recommended, section 15e), own useapi.net token + 2 Flow accounts. No GitHub account. ONE command does everything (install, settings file, `kit doctor`): `curl -fsSL https://raw.githubusercontent.com/ducanh-nguyen/ugc-video-kit/main/install.sh | bash` (asks for token hidden, accounts, name) or the same with `| bash -s -- --token … --a … --b … --name …` (`SETUP.md`). Re-running it changes the token/accounts and keeps everything else.

---

## 0. Setup (fill in once)

| Setting | Your value | Example |
|---|---|---|
| Work folder on your PC | `{{WORK_DIR}}` | `C:\Users\you\Desktop\AI-VIDEO` |
| Google Flow account email | `{{FLOW_EMAIL}}` | `you@gmail.com` |
| Flow URL for that account | `{{FLOW_URL}}` | `https://flow.google.com/u/0/` (the `/u/N/` number of that Google account in your browser) |
| Browser Claude uses | `{{BROWSER}}` | Claude in Chrome |
| Chrome download folder | `{{WORK_DIR}}\downloads` | set this in Chrome settings |
| Main product (brand) | `{{BRAND}}` | e.g. "ACME Toner Pads" |
| Brand asset folder | `{{WORK_DIR}}\assets\brand\` | holds the product photos below |
| Product photo, held in hand | `{{PRODUCT_HELD_FILE}}` | `acme_jar_pro.jpg` |
| Product photo, opened/in use (optional) | `{{PRODUCT_OPEN_FILE}}` | `acme_jar_open_pro.jpg` |
| Product photo, retail box on shelves (optional) | `{{PRODUCT_BOX_FILE}}` | `acme_box_pro.jpg` |
| Where people can buy it (CTA) | `{{SALES_CHANNEL}}` | Amazon / your site / TikTok Shop |
| Image model | `{{IMAGE_MODEL}}` | Nano Banana Pro |
| Video model | `{{VIDEO_MODEL}}` | Omni 1.2 (what the master prompt is written for) |
| Video resolution | `{{VIDEO_RES}}` | 720p (1080p only when asked) |
| Image options per frame | `{{FRAMES_PER_PROMPT}}` | x4 (pick the best) or x1 (faster) |
| Captions | `{{CAPTIONS}}` | "none" (default), "Cove" (section 11c, burned in by Claude), or "I add them myself" |
| Default season/look (copy mode only) | `{{SEASON}}` | e.g. winter + Christmas, rotate weather per video |
| How Claude drives Flow | `{{FLOW_DRIVER}}` | `chrome` (Claude clicks Flow in Chrome; section 6A) or `useapi` (useapi.net API, no browser, faster; section 6B) |
| Default prompt engine | master | `master` (your master prompt, no copying) or `copy` (copy a reference video) |
| Main character preset | `{{MAIN_PRESET}}` | e.g. AMERICAN 2 (a preset name from the master prompt) |
| Final delivery | `{{DELIVERY}}` | one full mp4 in chat + saved to `final\` |
| Editor hand-off folder | `{{HANDOFF_DIR}}` | a shared Google Drive / Dropbox folder, e.g. `G:\My Drive\Editor` (leave empty to skip) |

**Files to have in `{{WORK_DIR}}\tools\`** (ask whoever shared this with you for them): `flow_helpers.js`, `product_prompt.txt`, `stt_plan.py`, `stt_qc.py`, `cut_check.py`, `edit2.py`, `cards.py`, `textbox.py`, `fx.py`, `enc.py`, `TikTokSans.ttf`. Fonts in `{{WORK_DIR}}\assets\fonts\` (an Apple Color Emoji `.ttc` file for emoji text).

**Skills (optional):** `master-prompt` (your master prompt, the default prompt engine), `reference-video-json-pack` (prompt engine for copying a reference) and `video-pipeline`, which chains the engines. Without them, give Claude a Prompt Studio JSON yourself.

### Cast (one row per character preset in the master prompt)
Put each character's face photo, and optionally a short voice clip, in `{{WORK_DIR}}\assets\cast\`. The preset name picks the outfit and environment from the master prompt. The files here give the face and the voice.

| Preset | Face photo | Voice: **none by default (Omni 1.2 picks the voice itself; never attach or prompt a voice).** Only if the user asks: an audio file for `chrome`; for `useapi`, a built-in voice name or a useapi voice reference |
|---|---|---|
| AMERICAN 1 (= Seifu; the master prompt's "AMERICAN 1", outfit "OUTFIT AMERICA") | `american.jpg` (new face photo 2026-12-09) | none (Omni picks) |
| AMERICAN 2 (white, red beard, long red dreadlocks, red NY Yankees cap) | `american-2.jpg` | none (Omni picks) |
| AMERICAN 10 (Black, long black dreadlocks, beige polo, gold watch; added 2026-12-19) | `american-10.jpg` | none (Omni picks) |
| JAPANESE GRANDMA (added 2026-12-19) | `japanese-grandma.jpg` | none (Omni picks) |
| GREEK GRANDMA | `greek-grandma.jpg` | none (Omni picks) |
| AMERICAN 3 (durag + honey-blonde dreadlocks, olive ribbed tee; added 2026-12-14) | `american-3.jpg` (photo the user sent) | none (Omni picks) |
| JIYU MAN (Korean man, 72, silver hair, round gold glasses, camel blazer over a black turtleneck; Jiyu skincare ads; added 2026-12-22) | `jiyu-man.png` | none (Omni picks) |
| JIYU WOMAN (woman, 72, short silver pixie hair, pearls, blush satin blouse; Jiyu skincare ads; added 2026-12-22) | `jiyu-woman.jpg` | none (Omni picks) |
| GEORGIAN MAN (white handlebar moustache, grey felt Svan cap, cream knit + leather waistcoat; Svaneti village with stone towers; remedy book; added 2026-12-23) | `georgian-man.jpg` | none (Omni picks) |
| SARDINIAN MAN (white beard, black berritta cap, white linen shirt + black sheepskin waistcoat; Sardinian hills with stone tower and olive tree; remedy book; added 2026-12-23) | `sardinian-man.jpg` | none (Omni picks) |
| JAPANESE MAN (grey topknot, goatee, indigo sashiko jacket, bamboo back-basket; tea fields under Mount Fuji; remedy book; added 2026-12-23) | `japanese-man.jpg` | none (Omni picks) |
| CLAIRE (white woman about 55, long honey-blonde layered hair, black V-neck scrub top; bright skin clinic; skincare book; added 2026-12-24) | `claire.jpg` | none (Omni picks) |
| JOON (Korean man about 45, swept-back black hair with a few grey strands, black overshirt over a black tee; minimal Seoul apartment bathroom; skincare book; added 2026-12-24) | `joon.jpg` | none (Omni picks) |
| NAOMI (Black woman about 50, long black curls, caramel ribbed tank, gold hoops, gold Africa pendant; warm home bathroom vanity; skincare book; added 2026-12-24) | `naomi.jpg` | none (Omni picks) |
| *(add a row per preset you use)* | | |

---

## 1. How a job runs (3 engines, one stop)

You send only:
- **Master mode (default):** the **script with `[ ]` shot markers + the character preset** (e.g. AMERICAN 2). Face, voice and product photos come from `assets\`.
- **Copy mode:** **script + reference video + character photo** (+ product photos if you have them; otherwise Claude makes them from reference crops).

Claude runs everything; the only stop is the storyboard.

1. **PROMPT ENGINE**: master mode uses Appendix A + the master prompt in Appendix D (script + preset → `input\master_output.md` + `input\pack.json`). Copy mode uses Appendix B (script + reference → `input\pack.json`).
2. **GEN ENGINE** (Google Flow): product photos → frames → pick/re-roll → **storyboard → wait for your go** → clips → speech + visual QC.
3. **EDIT ENGINE**: cuts, keying/PIP, on-screen text, pop graphics + sounds, loudness, final transcript check → deliver.

Engines hand off through files in the job folder, never through chat text:
`input\pack.json` → `frames\` → `clips.json` → `clips\` → `final\`.

**Start every video in a NEW chat** (much cheaper than one long chat):
- Master mode: *"Read {{WORK_DIR}}\tools\PLAYBOOK.md. Master mode, AMERICAN 2. Here is the script."*
- Copy + my characters: *"Read {{WORK_DIR}}\tools\PLAYBOOK.md. Copy + my characters, AMERICAN 2. Here is the reference video, my script and the angles."*
- Copy mode: *"Read {{WORK_DIR}}\tools\PLAYBOOK.md. Copy mode. Here is the script, character photo and reference video."*

Rules for Claude:
- Do only what was asked; report and wait before going beyond it. Only touch files the user points to.
- First line of every job: its size (frames, clips, minutes).
- Don't ask questions except the storyboard go, or something that truly blocks the job.

---

## 2. Job folder

`{{WORK_DIR}}\jobs\YYYY-MM-DD - <projectId>\` with `input\`, `input\products\`, `input\ref\`, `frames\`, `clips\`, `final\`.

---

## 3a. Master mode (default: no copying)

- Prompts come from the master prompt (Appendix D), following Appendix A. Read both in full before writing anything.
- **The master prompt wins** over this playbook on:
  - shot structure (`[ ]` = one photo; scenes split at full stops);
  - durations and word bands (instead of section 5 item 3);
  - camera, composition and Motion (instead of section 4 and the phone-camera rules);
  - outfits and environments from the presets (the "never describe clothes" rule and the season default don't apply);
  - the AMERICAN Signs rule.
- **This playbook still governs:** sections 2, 6, 7, 8, 9, 10, 11 (except the on-screen text and pop graphics: none unless you ask), 12 and 13.
- **Several characters:** write the preset inside the bracket, e.g. `[KOREAN CHEF: tasting the broth]`. Each photo and its scenes use that preset's face, voice, outfit and environment.
- **Script change or a different camera angle:** say what changed. Claude redoes only the photos and scenes it affects (see Appendix A, "Revisions"). It shows you the new prompts and **waits for your OK before regenerating**.
- **A shot photo you like:** paste it. The master prompt's MODE 2 turns it into a photo prompt for your character, plus a scene prompt if you give the line.

## 3b. Copy + my characters (reference video + your script + your angles + your presets)

- Send: *"Copy + my characters, AMERICAN 2. Here is the reference video, my script and the angles."*
- Angles can go inside the script's brackets (`[Shot 3: low angle, bottle to the lens] line...`) or in a list (`Shot 3: low angle`). If you don't know the shot numbers, Claude sends the reference's shot list first and waits for your angles.
- **From the reference:** shots, order, cut rhythm, holds, each shot's role, layout, on-screen text.
- **From your script:** every word.
- **From your notes:** the angle; shots without a note keep the reference angle.
- **From your master prompt:** face, outfit, environment, image quality, product realism, flag rule, and the Voice/Motion/Negative/Background/Realism Lock blocks.
- Copy mode's winter/Christmas default and "never describe clothes" rule are off.
- Full rules: Appendix A, section "Copy + my characters".

## 3. Copy mode and the ROLE-SWAP RULE (copy mode's most important rule)

- **Copy mode default = 1/1 copy.** About 90% of the reference stays the same: structure, layout, each shot's ROLE, framing, camera position, cut rhythm, graphics layout and pacing. Only the visuals inside each role change.
- For every reference shot, first write its ROLE in one line (e.g. "before/after photos of famous people who had the procedure, in a panel above the keyed creator"; "POV: product held to the lens in the store aisle"). Then make the SAME role with new visuals. Never replace a role with a different idea.
  - *Example mistake:* reference hook = black screen, a top panel of celebrity before/after photos, creator keyed below. The prompts swapped it for clinic close-ups (needles, lasers) = wrong role. Correct: the same panel, filled with before/after collages of other people.
- People in "famous people" / before-after roles: **fictional, celebrity-style people** (red-carpet flash, gowns, event backdrop), never real identifiable celebrities and never real photos of them. Drop any option that looks like a real star or shows a real event logo.
- Change a role only when the script forces it, and say so in one line.
- If the JSON drifts from the reference look (store, weather, bags, lighting, branding), flag it in one line per item. Don't silently fix it.

Other modes (say which when you start): **copy-format** (keep format and pacing, new concept/niche), **master** (no reference, your master prompt; section 3a) and **copy + my characters** (section 3b). The role-swap rule above also applies in copy + my characters.

---

## 4. Reading the reference (exact rhythm)

- Cut times with PySceneDetect, never at 1 frame per second:
  `pip install "scenedetect[opencv]"` then
  `scenedetect -i reference.mp4 -o input\ref detect-adaptive list-scenes -f shots.csv save-images -n 1`
- This gives every cut to the frame, each shot's hold, one still per shot and the shot count. Look only at those stills.
- Jump cuts between near-identical takes of the same setup are REAL cuts (they set the rhythm).
- **One clip per reference shot.** Clip length = hold rounded up to 4/6/8/10 s, trimmed to the hold in the edit. Merge consecutive lines only inside one reference shot, never across a cut.

---

## 5. Prompt prep (before generating)

1. **Script is word for word.** Only fix obvious typos and say so. Script wording beats clip-prompt wording.
2. **Character:** change only references to the on-camera character (he/she, voice line). Never other people. Flag conflicts (age etc.).
3. **Word budget:** on-camera talking ≤ 3.5–4 words/s; voice-over ≤ 3.3 words/s (13+ words → at least 6 s). Over budget → split the clip. No added pauses or freezes.
4. **Products:** every product comes from a clean `_pro` photo (section 7), never from text alone and never a raw video screenshot.
5. **Location line:** the store/location part of the "same in every frame" look line goes only into frames set in that location; other frames get only the season/light part.
6. **Aspect:** the closing composition line must match the frame's aspect (a 4:3 frame never says "VERTICAL 9:16").
7. **Main product ({{BRAND}}):** `{{PRODUCT_HELD_FILE}}` in every shot where she holds/shows it; `{{PRODUCT_OPEN_FILE}}` for open/use shots; `{{PRODUCT_BOX_FILE}}` on store shelves only, never in her hand. A shelf shot with her holding it gets both. These photos beat whatever the JSON says.

---

## 6. Google Flow settings

Two ways to drive Flow; pick one in section 0 ("How Claude drives Flow"), or say "use useapi" / "use chrome" in your message. Everything before (prompts, storyboard rules) and after (QC, edit) is the same.

### 6B. useapi.net option (no browser)
- **Setup once:**
  - Have a useapi.net subscription with your Flow Google account added there (their setup guide; use a dedicated Google account).
  - Captcha: every photo, clip, re-roll and upscale uses one. A free allowance comes first; after that, calls fail until a captcha-provider key is added on useapi.net (the user adds it). Check this before every batch (see section 13).
  - Set the token as an environment variable on the computer: `USEAPI_TOKEN` (and `USEAPI_EMAIL` = that Google account). **Never** write it in this kit or in chat.
  - useapi.net is unofficial, so Google may restrict the account.
- **The script:** `tools\flow_api.py`.
  - `check JOB`: validates pack.json and every file. It sends nothing; run it first.
  - `photos JOB`: generates every photo (x `framesPerPrompt`) into `frames\F01_1.png...`.
  - `pick JOB 2 3`: makes option 3 the chosen `frames\F02.png`. Claude picks by eye, using the same rules as section 8.
  - **Storyboard gate as usual: wait for go.**
  - `clips JOB`: makes all clips in parallel (default 4 at a time) into `clips\C01.mp4...`. A re-roll (`clips JOB --only 3`) is saved as `C03_r2.mp4` and never overwrites the older take.
  - `status JOB`: shows progress.
- **What it sends** (word for word from pack.json):
  - Photos: `nano-banana-pro`, the frame's aspect, with the frame's `attach` files as references.
  - Clips: `omni-flash-1.2`, portrait, 720p, the scene's 4/6/8/10 s. **Image-to-video: the picked photo is the FIRST FRAME (`startImage`) and the only image sent. No ingredient images, no voice.** One photo → one continuous shot.
  - `--ingredients` (photo + attach files as ingredients) and `--voice` exist only for when the user asks for them.
- **Errors:**
  - 429 (throttled): it waits and retries by itself. If the wait is long (quota reached), it stops and reports.
  - 502/504/408: the job may still have run. Check Flow before re-sending, because a re-send is a new paid job.
  - A failed scene is listed in `status` with Google's reason. Re-roll just that scene.
- **Batching:** run `photos` for every job in the batch, send all storyboards together, then run `clips` for each approved job one after another. The parallel setting keeps the queue full.

### 6A. Chrome option (Claude clicks Flow)
- Account: `{{FLOW_EMAIL}}` at `{{FLOW_URL}}`. Check the signed-in email before starting. You sign in yourself; Claude never types passwords.
- Turn Flow's **agentic mode OFF**.
- New Flow project per video, named `YYYY-MM-DD - <projectId>`.
- **Images:** Image, 9:16 (or the frame's aspect), `{{IMAGE_MODEL}}`, `{{FRAMES_PER_PROMPT}}`.
- **Videos:** Video, Frames to Video (the picked photo as the start frame, no ingredients), 9:16, `{{VIDEO_MODEL}}`, `{{VIDEO_RES}}`, length 4/6/8/10 s only, x1.
- Settings carry over between generations: re-check count and length before each batch.
- Downloads: images 1K; videos at `{{VIDEO_RES}}`.

### Ingredients (what gets attached)
- Only: the character photo + the `_pro` product photos + the brand asset photos.
- **Never attach reference-video stills**, even if the JSON says to.
- Frames that don't show her (other people, prop-only shots): no character photo.
- Hand-only POV shots: attach the character photo so the hand, skin tone and sleeve match her.
- **Exception, interview hooks (user 2026-12-14, suggestion #18 from Trong):** the photos of ONE multi-person interview scene reference each other. Make the two-shot first (anchor), then every other angle of that scene (walk-up, close-ups, reverse angle, phone shot) attaches the anchor + the face crops under a SCENE LOCK line (same corner, outfits, bags, mic, light). A phone shown in the hook displays the body's first selfie photo (attach it with a PHONE SCREEN LOCK line).
- Every photo: the face photo ONLY (user 2026-12-10: "all image prompts should use that structure. You don't need additional scene references"). No photo 1 / anchor attachment, no `SCENE REFERENCE:` block. Every prompt = IDENTITY, IMAGE QUALITY, OUTFIT, ENVIRONMENT, CAMERA + COMPOSITION; kitchen and outfit consistency comes from the OUTFIT and ENVIRONMENT text. `ref_gate` refuses any photo attachment.
- Every clip (speaking or silent): the picked photo as the **first frame** (Chrome: Frames to Video / start frame), nothing else. No character photo, no voice reference: ingredients make Omni invent new shots, backgrounds and objects. The face is already locked in the photo.
- Send frame and clip prompts from the JSON **verbatim**.

### Driving Flow fast (target 15–20 min of generation per video)
- Don't click through Flow by hand. Inject `flow_helpers.js` and drive it by script; screenshots only to pick frames and for visual QC.
- Keep the queue in `localStorage` and submit whole stages in batches. Ingredient names must match exactly; pick image assets only.
- **Start generation needs a real click**; prepare each prompt by script, click, verify it was submitted before preparing the next (otherwise prompts merge).
- Rename assets only inside the image/video view (never from the grid, which renames the project). After renaming, reload before searching (the search index lags).
- Never reload the page mid-batch; re-inject helpers after any reload.
- Uploads: real click "+" → Upload, then upload files via the file input (each call ≤ ~3.8 MB).

---

## 7. Product photos (always, before any frame)

- Crop each product from the reference (2x Lanczos). In Flow: `{{IMAGE_MODEL}}`, 1:1, x1, ingredient = the crop, prompt = `tools\product_prompt.txt` (4K, pure white background, no price tags, exact label kept).
- Rename the result `<name>_pro`, check the label is readable, and re-roll if a hand or price tag survived.

---

## 8. Frames: pick and auto re-roll

- Pick by eye: looks like the character photo (face, age, hair), product label correct, props realistic, natural, no AI look.
- **Auto re-roll without asking** if a frame/clip shows: on-screen phone/camera UI, badges or timestamps, a visible watermark, a phone in her hand (unless the script/reference has one), a visible tripod/recording phone/camera, a ring light or lighting gear, extra or missing hands/fingers, a real face where a mannequin/prop should be, gibberish labels or signs, the wrong product.
- Show a pick board only if every option of a frame is bad.

---

## 9. Storyboard gate

- One board: every frame in script order with its section, script line, clip length and layout (PIP corner / full-screen), plus a mock of any composite layout (hook panel, PIP). No caption mock.
- **Send it and wait for go. No clips before go.**
- No B-roll shot plays twice; not enough shots → full-screen talking head. CTA = full-screen talking head. No product-less filler unless the reference has it.

---

## 10. Clip QC (must pass before editing)

- **Speech:** Whisper/Parakeet transcript (`stt_plan.py`, `stt_qc.py`): full script, right keywords, no cut-off tail. Brand names often get misheard; don't fail on that alone.
- **Visual:** contact sheets. Selfie clips: the filming arm stays in frame (no floating phone). POV/B-roll: no face, correct product, no misspelled signs, prices match the script.
- **Glitch check (after every edit, before sending):** open `edit\qc_cutaways.jpg` and look at every frame at full size: hands and fingers (count, shape), knife/tools (same shape the whole time), food (sticks stay sticks, nothing smears). Any fault → drop that cutaway (`edit.skip`) or move its `src` earlier, re-run. Also listen wherever the edit prints "CHECK BY EAR".
- Bad → re-roll x1, QC again, keep the better one. Report what was kept and why.
- Extra unscripted word at the end: trim only if there is a clear pause before it; if it runs straight on from the last word, **re-roll, never trim**.

### Cut-point safety (never cut a word)
- Write every planned cut to `cuts.json` (`{"clips/C05.mp4": [in, out], …}`) and run `python tools\cut_check.py cuts.json`. It transcribes what each cut removes; any real word removed = FAIL.
- No render until it prints **ALL CUTS SAFE**. Fix a FAIL by re-rolling (preferred) or moving the cut into a real pause.
- Final check: transcribe the final video and diff it against the full script; any missing, partial or extra word = not deliverable.

---

## 11. Editing

- `edit2.py PLAN.json CLIPS_DIR OUT.mp4`: order, B-roll, dead-air trims from word timestamps (cut ~0.2 s after the last real word), 1080x1920 output.
- **Smooth cuts:** 0.15–0.25 s padding around speech, J-cuts where they help, normalized loudness.
- **Cut timing** follows the reference's shot holds (±0.3 s).
- **Keying / PIP:** chroma key (colour key + despill), size and position as in the reference. If the reference shows a stitch person cut out, cut ours out the same way.
- **Encoding:** every encode goes through `tools\enc.py`. It picks the hardware encoder (Mac VideoToolbox; Windows NVIDIA NVENC > Intel Quick Sync > AMD AMF; CPU fallback) and never runs more than 4 encodes at once.

### 11a. Dead-space cut (from the Jiyu `talking-clip-cut` kit, user-confirmed numbers)
Tools: `tools\talking-clip-cut\` (full commands in Appendix F). Word timings come from Parakeet; the real edges of the sound come from the waveform.
- **How "silence" is measured:** RMS in 10–20 ms frames. A frame is speech only above (voice peak − 18 dB). Room tone, reverb tails (about −30 dB) and low breaths below that count as silence.
- **Word protection:** each Parakeet word claims the most pitched sound blob near it, so weak words ("a") and soft endings ("crumb**s**") are never cut. Never cut inside a word, and never closer than about 0.12 s to detected speech.
- **Noise removal:** a short sound with no pitch, with ≥ 0.15 s of silence on both sides (breath, lip smack, click, "hm"), is cut.
- **Numbers:**

| Where | Target |
|---|---|
| Video start | first word within 0–0.15 s (lead-in 0.08 s) |
| Join between two clips | 0.20–0.35 s, about 0.25 s average; the clip before keeps 0.13–0.25 s of tail, the clip after starts talking within 0.10 s |
| Pause inside a sentence | about 0.24 s |
| After `. ? !` | about 0.30 s; never under about 0.2 s after a comma or full stop |
| Change of thought | 0.4–0.5 s allowed, with no noise inside |
| Longest pause in the final | **never over 0.4 s** |
| Hook (first ~10 s) | joins ≤ 0.25 s, the fastest part of the video |
| Video end | 0.1–0.3 s after the last word (0.18 s), measured from the REAL end of the word: the last word is heard in full (soft endings included, check by STT/ear), then cut sharp, no dead space (user 2026-12-14) |
| Hook's closing line (mid-video) | same: last word in full, then 0.1–0.3 s, no 0.45 s air anywhere |
| Sentence running across two clips (no full stop) | J-cut: the next clip's voice starts 0.15–0.25 s before the picture changes |

- **Speed:** 1.0x by default. 1.1x (pitch kept) only for a clip slower than about 2.5 words/s. Never above 1.1x outside the hook; if the first 10 s are under about 3.7 words/s, ask before speeding the hook clips to 1.2–1.25x.
- **Repeated line:** when a line is said twice, keep the FIRST copy and cut the later one.
- **Kit rule wins over the Jiyu kit here: no jump cuts inside a shot** (standing rule). So in this kit, `refine.py` always runs with `--edges-only`: it trims dead space only at the start, the end and the joins between clips, never a pause inside one clip. A pause inside a clip may be cut only where a cutaway covers the cut, or when the user asks.
- **Checks after the cut:** `qc_silence.py` on the final audio (no pause over 0.4 s), then re-hear the final in ≤ 16 s pieces (`segasr.py`) and compare word by word with the script. If `refine.py` clipped a soft last word, run `fix_tails.py`.
- **AI morph check (`glitch_check.py --sheets`):** one contact sheet per clip at 4 fps over every kept part. Look at every tile: objects, hands, fingers, faces or text that change shape, appear or vanish, also mid-sentence. A morph in a pause can be cut around; a morph mid-word means the clip is re-rolled. `--fix` moves a clip start past an AI warm-up morph in its first 0.6 s, but check that it didn't skip the first word.

### 11b. Captions: off unless asked
Default is **no captions**. When the user asks for captions, use the Cove style (11c). "Just add captions" means: only make and burn the captions, nothing else is cut or changed.

### 11c. Cove captions (captions.ai "Cove" look, measured frame by frame)
Tool: `tools\talking-clip-cut\cove-style\cove_subs.py` with the fonts Inter Tight SemiBold and Instrument Serif Italic (same folder). Commands in Appendix F.
- **Look:** pure white; only a soft drop shadow (black, blur 6, offset 2,4 px, about 81 %; stronger since 2026-12-20 so the smaller text stays readable on pale food and white pages); no outline, no box, no colour karaoke. Sentence case, punctuation exactly as in the script (`sugar.`, `dough,`).
- **Two fonts in one line:** body in Inter Tight SemiBold with tight tracking (−0.045 em); about one keyword per caption in Instrument Serif Italic (bigger and lighter).
- **Sizes at 1080×1920:** sans line 1 = 56 px, sans line 2 = 54 px, serif = 70 px. Max line width 560 px (wider lines shrink, never below 72 %). (User, 2026-12-20: smaller; was 96 / 92 / 120.)
- **Layout:** at most 2 lines, about 3–4 words per line. Line 1 holds at most 3 words (4 when ≤ 15 characters) and ≤ 19 characters; line 2 at most 4 words and ≤ 22 characters (a phrase-closing word may stretch a line to 21). Line 1 baseline at y 1040 (about 54 % of the height) = **chest height: under the chin, above the food, never over the food** (user, 2026-12-20; was 1320, over the food). In an overhead shot the food fills the frame, so there the captions stay at the same height and the shadow keeps them readable; they never jump around from shot to shot. Line gap 60 px (+13 px when line 2 has a serif word). The block is centred on its final width and fixed from its first word; lines are left-aligned inside it. Line 2 is centred when it closes a phrase or is at least 85 % as wide as line 1.
- **Motion:** each word appears when it is spoken (0.06 s after the Parakeet token) and stays; it fades in over 80 ms. A new page starts at the end of a sentence, at a comma, or when 2 lines are full. No pop, scale or bounce.
- **Paging:** pages of about 5–6 words; prefer to end a page at a comma; never a comma mid-line; avoid a page starting with a/an/the, a page break inside a two-word keyword ("peanut | butter"), or a lone non-closing word. A phrase-closing word may stand alone ("applesauce.").
- **Serif keywords:** the concrete or "money" word of each phrase: ingredients and objects (carrots, parm, fries, book), step verbs (slice, toss, dip, roast), numbers (25, 99), payoff words (crispy, cheesy, health). Never stop-words (the, a, of, with, and, it). Pick them by hand for each video and pass them as a comma list; `auto` uses a learned list that matches Cove about 2/3 of the time.
- **Timing source:** Parakeet on the FINAL cut audio (re-hear the render), with spelling and punctuation from the script.
- **Captions never cover the face, the food in a talking shot, or the book title.** Look at a caption sheet of every final. If the face or a held dish reaches y 985-1115 in a shot, move the captions for that stretch with `captions.zones` (nearest clear height).

### On-screen text
- Only text the reference has (title boxes etc.), recreated in the edit, never painted in Flow.
- `tools\textbox.py` (TikTok-style white per-line boxes, TikTok Sans + Apple Color Emoji). Every text item gets 1–3 fitting Apple emojis.
- Captions: `{{CAPTIONS}}`. Style and rules: 11b–11c (Cove).

### Pop graphics + sounds (`tools\fx.py`)
- Design our own graphics; the reference tells WHAT to show, not how it looks.
- Place only above (y 150–560 px) or below (y 1330–1600) the product, never mid-frame; stay clear of the app's top bar and bottom UI.
- No product-name labels when the product is on screen; show only what the picture can't (price, comparison, savings, counts).
- Every card stays fully inside the frame at its biggest bounce. Check stills at +0.1/+0.25/+1 s.
- Time each graphic to the spoken word; sounds (whoosh, pop, tick, ding, cash…) stay under the voice (vol 0.2–0.5).

---

## 12. Delivery

- `{{DELIVERY}}`. Never crush bitrate to fit an upload limit.
- **Final file (user, 2026-12-14: "I want it to be 4K, 38 Mbps"):** the delivery file is `final/<name>_2160p60_captions.mp4`: **2160×3840, 60 fps, ~38 Mbps** (peak 50, `enc.final_args(uhd=True)`), rendered in the SAME pass as the 1080p file. The 4K branch is upscaled with lanczos from the 1080p Flow clips BEFORE the grain and captions, so the captions are drawn at 4K (sharp) and the grain is fine; Flow's own 4K stays off (Ultra, 50 credits per clip). `UHD=0` skips it. The 1080p file (`_1080p60_captions.mp4`, ~18 Mbps) stays as the working copy that jumpcheck, the QC sheets and the board previews read; `finalize` logs `NO 4K FILE` if the 4K file is missing. Deliver and hand off the 4K file. Shared settings for both: AAC 192k 48 kHz, −14 LUFS. The edit uses **Flow's 1080p downloads** of every clip (user, 2026-12-13: "download the videos as 1080p going forward"): `finalize` runs `flow_api.py upscale --res 1080p --parallel 1` on each clip's chosen take, then `auto_edit.py --hd`; a clip Flow refuses falls back to its 720p take resized with lanczos. Light film grain (`noise=alls=3:allf=t`) as before. 60 fps is made by repeating frames (each 24 fps frame shown 2–3 times), never by AI in-between frames, which smear hands and faces.
- **4K in the first render (user, 2026-12-15: "do whatever is faster"):** run `bin/finalize <slug>` (1080p + 4K in one render) BEFORE the user reviews. Why: 4K is needed anyway; a separate 4K pass after approval re-renders all videos (+20-30 min per batch), while one render only re-renders the videos the user changes. `UHD=0` (1080p only) just for a quick look the user asks for.
- Flow downloads: 1080p is the default (free for clips up to 10 s; one captcha each). Flow's 4K download only when the user asks (Ultra, 50 credits per clip). A side-by-side face-crop test of 720p resize vs 1080p vs 4K is still open (user: "not now", 2026-12-13).
- Also save frames and clips to the job folder.
- **Hand-off:** if `{{HANDOFF_DIR}}` is set, copy the final mp4 + `clips\` + `frames\` + `input\master_output.md` (the prompts) to `{{HANDOFF_DIR}}\<job name>\`, and say when it's there.
- Report: what changed vs the JSON, re-rolls, known remaining issues, time taken.

---

### 12b. Posting through Upload-Post (optional; user, 2026-12-19: "just build it, and then I'll just test one account or two accounts or three accounts")

`tools/social_post.py` posts finished videos to Instagram, Facebook Pages, Threads, TikTok and YouTube through upload-post.com. It is a test on new accounts. It runs automatically after STOP 2 (user, 2026-12-19: "for the videos to be automatically posted").

**Automatic posting, in order:**
1. Before STOP 2, write each video's `final/post.json` and run `social_post.py plan`. Show the title, caption and accounts together with the finished videos.
2. The user's OK on the finished videos, with those words shown, is the OK to post them. A video with an open fix is not approved. No OK = nothing is posted.
3. Run `social_post.py check`. Post only characters whose accounts are connected; list the others as "not connected, post on the phone". If a character is missing only some platforms, post to the connected ones with `--platforms` and name the missing ones in the report.
4. Post only videos from the batch just approved, never older finals (they may already be out from the phones).
5. One video per character: `post <job> --yes`. Several for one character: `--at <a few minutes from now> --tz <zone> --every 2`, so they go out 2 hours apart.
6. Run `status` a few minutes later (for scheduled ones, after their time) and report links and failures.


- **Key:** the user runs `tools/uploadpost_key.sh` and pastes it (hidden) into `/root/.uploadpost.env`. Never ask for it in chat. TikTok needs a paid plan.
- **Connect:** `social_post.py connect <character>` prints a 48 h link. The user opens it in the browser on that character's own cloud phone and approves each platform. Anyone holding the link can link accounts, so it goes only to the user. A character is "on" once connected; leave the others unconnected. Instagram must be Business or Creator. If the connect page shows "Something went wrong" on a phone, use `social_post.py direct <character> <platform>`: a 15-minute, one-use sign-in link for one platform. **Never for Facebook** (2026-12-22: Facebook answered "URL Blocked: redirect URI is not whitelisted", Upload-Post's own app setting). For Facebook always use the 48 h connect link and tap Facebook there.
- **Facebook (user, 2026-12-19: "add Facebook because I have Facebook pages"):** Pages only, as Reels, 90 s at most. `social_post.py page <character>` lists the login's Pages; with several, the user picks one and `page <character> <PAGE_ID>` fixes it. The tool refuses to post until one is chosen, because Upload-Post would otherwise take the first Page it finds.
- **Words:** write `<job>/final/post.json` (`title`, `caption`, optional `threads`), and show it with `social_post.py plan <job>`. No health claims in the words.
- **Post:** `social_post.py post <job> --yes` only after the user's OK in chat for those videos (their STOP 2 approval counts). `--at "YYYY-MM-DD HH:MM" --tz <zone>` schedules; `--every 2` spaces videos of the same character. `cancel <job> --yes` stops a scheduled one.
- **Files:** YouTube + TikTok get the 4K final; Instagram, Facebook + Threads the full 1080p60 final (4K is over Instagram's and Threads' limits; tested 2026-12-19: Upload-Post re-encodes 4K down to 1080p for Facebook Reels, and leaves the other four untouched). The title goes on YouTube only; every platform gets the same caption. Never the `_ml.mp4` copy.
- **Report:** `social_post.py status <job>` gives the links and, when Upload-Post says so, whether it re-encoded the video. Tell the user which.
- **Never double-post:** `final/posted.json` records every send. "NO CLEAR ANSWER" means check status and the account itself; do not delete the file to force a resend.
- The AI-generated label is always on. No Instagram trending sounds, product tags or stickers: post those on the phone.
- **Known risk (user accepted it for new accounts, 2026-12-19):** posts leave from Upload-Post's servers, not from the phones, and all characters sit in one Upload-Post account. This weakens the separation the cloud phones give. Ask again before connecting an established account.
- The Multilogin Library's 100 MB cap applies to API uploads only; the user can upload the full file by hand (user, 2026-12-19).

## 13. Learning from mistakes

- When you say something is bad or wrong, **or ask for any revision**: Claude fixes it, then adds **the mistake + root cause + the new rule** to the log below in the same session, and a row to the Revision history below. **This playbook is the single source of truth** (it goes to the editor too): no rule or revision lives anywhere else. If it came from the prompt engine, Claude also proposes the matching skill edit.
- Claude reads this log before writing prompts and before picking photos, and applies every rule in it.

### Mistakes log
- **2026-12-23 · Posting mistakes after STOP 2 (owner: "its meant to be 1 per account").** (1) I started 4K renders although 4K is off since 2026-12-22 (1080p for everything); killing them truncated two 1080p finals (re-rendered). Rule: no `UHD=1` unless the owner asks; never kill a render without ffprobe-ing its finals. (2) "Post the IG now" was read as all 8 videos, so 2 reels went to each Instagram at once. Rule: "now" means the NEXT round only, 1 reel per account per round. (3) Facebook (owner, 2026-12-23): Korean Chef, Mexican, Greek, Japanese Grandma post everything except Facebook; Claude shares each live reel from Instagram to Facebook on the cloud phone in Multilogin. America 2 and 10 still post Facebook directly.
- **2026-12-23 · The pack builder lived only on the owner server, outside GitHub (owner: "im expecting his results to be the same as if i were doing it. double check").** Why: every batch copied the last `/root/mkpacks_<date>.py` (719 lines: character kitchens and locks, finished-dish CTA, FRAMING FIRST, food locks) plus `/root/setup<date>.py`, `/root/pk.sh` and `/root/p1scene_<date>.py`; the playbook named them only in the Revision history, so an editor's Claude reading the playbook could build packs another way, and new presets were missing from the builder's character list. Fix: `tools/mkpacks.py` (core) + `templates/recipes/2026-12-23.py` (the batch's scripts) + `templates/pack-base.json` (shared photo/clip sections, was the 2026-12-10 sandwich-cottage pack); character fields moved into `assets/cast/presets.json` (`key` + `pack`); `tools/mkjobs.py` (job folders), `tools/p1scene.py` (any batch), `bin/pickmany` (was pk.sh). Tested: the 18 packs of 2026-12-23 rebuilt by the kit tools are byte-identical to the old builder's, and p1scene gives the same packs. Rule: Build packs line in THE FIXED WORKFLOW; self-contained rule in Working rules.
- **2026-12-23 · `kit save` pushed another session's unfinished edit (owner: "what can we do to prevent because we all work in multi session").** Why: several Claude sessions work in the same `/root/ugc-video-kit` folder and `kit save` ran `git add -A`, so the presets save (78e68d0) also pushed a `tools/fq.py` fix another session had written a minute earlier. Fix in `bin/kit`: `kit save "<what>" <file>...` commits and pushes ONLY the named files; with no files it lists what changed and saves nothing; after saving it lists what it left alone. Rules: (1) name only the files YOU changed in this chat; a file in the list you did not touch belongs to another session: leave it. (2) One owner chat changes rules, presets and scripts; video chats make videos (one batch per chat, never two chats on the same job folder) and send rule changes to the owner instead of saving them.
- **2026-12-23 · `fq add` of ONE photo wiped the lane's whole done list and the lane re-made photos already picked, the master photo 1 too (pie-korean-chef).** Why: `fq.py` opened `<lane>.done` for writing (which empties it) BEFORE reading it to drop the one line. A re-made photo 1 also replaces its options in `flow_api.json`, so the old pick no longer matches and every photo that attaches photo 1 WAITs ("picked Flow id does not match"). Fixed in `tools/fq.py` (read first, then write). Second bug: `fq status` / `fq start` counted the `dl_lane.py` download helpers as lanes, so dead lanes showed "up" and were never restarted (account D sat on 1 lane); `running()` now matches `/lane.py` only. Rule: after every `fq add` of a re-make, check `fq status` and `ps` for `tools/lane.py p<acct><n>` (not dl_lane); if a picked photo was re-made, move the new options aside, put the picked file back as its option and restore its `photos` entry with the pick's id (see `flow_api.json` `bug_notes`).
- **2026-12-23 · `pickit` always refused (90 s gate) because it re-makes the views on every call, and it blocks in `idle_wait` while lanes work the job.** Use the rule above (line "make the views, wait 90 s, then `flow_api.py pick` under the job's `.lane.lock`"): `bin/pickmany <file>` (was /root/pk.sh) takes `slug|n|option|hands|flow` lines of the current batch and picks them all in one go (needs FRAME: in flow), checking `F<n>.png == F<n>_<k>.png` after each.
- **2026-12-23 · Food lock caught at the pick, fixed in ALL characters' packs before their photos run.** Sweet potato came out as cubes (pack now says soft scooped mash, never cubes); bun dough turned white at the egg-wash/sesame step (pack now repeats pale-orange sweet-potato dough); the finished pie came out round with a wedge cut and a crust (pack now says the same rectangular glass dish, square piece, no crust). Rule: when a Korean-chef pick shows a food drift, patch the line in every character's pack of that recipe at once.
- **2026-12-23 · Glitch scan on every final before the board (owner: "build glitch scan", after "problems you caught that I should have").** `bin/finalize` now runs `tools/glitch_scan.py` after jumpcheck and its FINAL_OK line ends with `GLITCH SCAN: N flag(s) + M morph sheet(s) in qc/morph`. (1) **JUMP**: a cut where the frame before and after is the same shot (correlation >= 0.80) yet snaps: hands or head jump. (2) **DOUBLE CUT**: two big changes under 0.12 s apart with calm frames around them = a flash/jump frame (the owner's "mini jump frame", skewers-korean-chef v3 4.83/4.88 s: re-rendered on a copy and caught; jumpcheck had missed it). (3) **MORPH sheets**: the whole video at 4 frames/s, 40 labelled tiles per sheet in `qc/morph/`: open EVERY sheet and look for hands, fingers, food, tools, faces or text that change shape, appear or vanish (the "Lime glitched" kind cannot be found by numbers). Rule: before STOP 2, every flag is looked at (frames before/after) and fixed or noted on the board card as checked, and every morph sheet is looked at. Tested on the approved 2026-12-22 finals: the JUMP flags were all real same-shot snaps (jiyu pad jumps, small head shifts), so a flag on an approved style of cut may be OK; the fast-motion false alarm is filtered out. The scan adds ~1-2 min per final.
- **2026-12-22 · Pick photos the moment they land: `pickq` (owner: "140 clips/h instead of 190: find out why" -> "Yes" to the pick loop).** Why: on 2026-12-22 the photo stage took 3h15 because lanes waited 1,220 times for picks done in batches. How: for the whole photo stage keep `bin/pickq --wait` running in the background (one call returns as soon as at least one photo's 4 options have landed and are not picked; it makes the 2x2 sheet and prints `PICK_WAITING <slug> P<n> | landed N min ago | sheet <path>`). Look at each sheet, pick it with `bin/pickit` (all checks as always), then start `bin/pickq --wait` again. A remade photo shows up again by itself. `bin/pickq` without --wait = the list right now. Rule: no photo waits more than 5 min for its pick; picking comes before any other work while lanes are making photos. Tested 2026-12-22 on a copy job: picked = not listed, remade photo listed, unpicked photo listed, --wait returns at once.
- **2026-12-22 · Dead space is trimmed by the voice's own loudness before the first render (owner flag "Remove this deadspace here", orange-american-2 C06).** Why: the flagged dead space was ~0.25 s of extra air at a join (C06 ended 4.19, the owner's fix 4.00; C07 start 0.04 -> 0.10): the join air (0.20 s after, 0.16 s before) is more than the owner wants, and silence checks treat breaths/clicks as sound. (Corrected 2026-12-23: an earlier version of this entry said 1.7 s; that was the raw clip before edge_trim.) How: `tools/voice_edges.py` finds where the voice really starts and ends (runs >= 0.25 s within 14 dB of the clip's loud level; runs far from the ASR's first/last word are noise) and auto_edit trims each talking clip to it plus 0.08 s of air after the voice and 0.06 s before it (the owner's own fix; per video: `voice_air_end` / `voice_air_in` in the pack's edit). Guards: only tighter, only when it saves >= 0.1 s, never before the last word's start + 0.35 s or after the first word's start, never where a run over 0.4 s might be a missed word, never on a clip with a hand `end_at`/`start_at` (edge_trim.py's own trims are listed in `edit.auto_trim` and may be tightened: before this, edge_trim marked 13 of 14 clips and the voice trim would have skipped them). Log line: `voice edge trimmed`. Off for one video: `"voice_trim": false` in the pack's edit. Tested on all 274 talking clips of 2026-12-22: 74 clips get tighter, 16.9 s of air removed in all, no end placed before the last word's start + 0.35 s. Check the first renders of a batch by ear.
- **2026-12-22 · Shared Flow queue: owner and editor use ALL Flow accounts as one pool (owner: "load balancing ... as one" -> "Build it tonight").** Why: Google reacts to how fast requests hit ONE account, not whose job it is; one account per person left accounts idle while others queued. How: `fq add <slug> photos|clips all|1,2,3` puts a job on the least busy account (A, C, D, E; A and B are the same Google account) and keeps it there (`input/account`), into the least busy lane already running on that account (any lane name, found by its account), else pool lanes pA1-3/pC1-3/pD1-3/pE1-3. `fq start` starts the pool lanes on accounts that have none (always with the owner's settings file), `fq status` shows waiting/done per account, owner and editor apart, `fq stop` stops the pool lanes. Owner lines always go before editor lines (`ed-` slugs) in a lane. Never start a second set of lanes on an account that already has lanes: fq adds to the running ones. Editor: settings file `/root/ugc-kit-ed.env` (KIT_BATCH set there; never `kit batch`), videos named `ed-<video>`, all Flow work only through `fq add`. Tested dry (fake Flow tool) 2026-12-22: least-busy pick, job kept on one account, owner-first order, lanes found by account, stop. Also: never find test processes with a grep pattern that is in your own ssh command (killed my own shell again in this test); use a script file that matches exact argv.
- **2026-12-22 · Facebook auto-share from Instagram does not work for our posts (owner: "Yes, post directly").** The Accounts Center sharing was set up right on all four phones (Reels on, right Pages), yet no reel reached Facebook: Instagram only auto-shares reels posted from its phone app, not ones posted through the API (Upload-Post). `assets/cast/facebook_from_instagram.json` is now empty, so every character gets Facebook directly again. Pages checked with the owner's screenshots: Korean Healthy Recipes, Greek Yaya's Recipes, Abuelita Recipes, Sakura Cuisines. Replaces the 2026-12-22 auto-share test entry.
- **2026-12-23 · Owner: "give me short summaries updates going forward, too long to read".** Status updates were long paragraphs. Rule: every update is 2–4 short lines, numbers first (what's done, what's blocked, ETA). Detail only when the owner asks or must act.
- **2026-12-23 · Account D flagged by Google twice (06:12 and 06:36 server time); E needs re-verification.** `fq start` launched lanes with `--rest 0`, so D lanes died on the first refusal. Rule: lanes always run `--rest 1800`. A job with only photo 1 made on a flagged account is reset onto a healthy account at once (cheaper than waiting 30 min). An account that hangs on every request (E) is drained to the others in the first 10 min, and the owner gets the account email + exact steps (sign in, pass the check, re-add in useapi.net).
- **2026-12-23 · A wait-until loop used `date -u` against lane-log times (server CET).** The D check would have fired an hour late. Rule: lane logs are CET (UTC+1); compare with `date +%H%M` (server local), never `date -u`.
- **2026-12-23 · Nano Banana 3 and then Pro ran out on account C (Pro gone at 06:57 CET); A dropped to Pro at 06:40.** Found by reading `flow_api.json` `model_switches`. Rule: on any `| model switch` in a lane log, list the photos per model from `model_switches` and tell the owner that hour (rule from 2026-12-19).
- **2026-12-23 · One 1080p upscale hung 9 min (speedwatch "downloads idle 8 min").** Rule: kill that `flow_api.py upscale` pid; the download lane logs FAIL and retries it by itself.
- **2026-12-23 · v2 board had cut-off hooks ("In Japan, we don't eat—").** Why: edge_trim never overwrites an existing `edit.start_at`/`end_at`, so the OLD take's trim points were applied to the NEW take (new buns hook said "white bread" later, the cut fell before it; 5 of 6 hooks). Rule: every re-roll (`fq add <job> clips N`) must delete `edit.start_at[N]`, `edit.end_at[N]` and `edit.drop[N]` before the re-edit; then read `bin/capwords` of every re-edited hook before the board.
- **2026-12-23 · All 18 finals done at 16:09, board up at 17:45 (owner: "you do this shit every fucking day").** Why: my background waiter watched clip QC, not the finals, so nothing woke me; then all 17 previews ran at once and crawled. Rule: `bin/stop2wait` in the background as soon as finals start (Working rules, STOP 2 trigger). Captions stay in the first render (owner asked): they add ~1-2 min, moving them means a 2nd render.
- **2026-12-22 · Owner's clock is server time PLUS 6 h (UTC+7), not minus.** The server runs CET. Board flag times (`at`) are in the owner's local time: use them to check. On 2026-12-22 every time given to the owner was 12 h off ("17:45 your time" meant 05:45 for them). Rule: owner time = `TZ=UTC date` + 7 h; write times as "HH:MM your time" only after converting this way.
- **2026-12-22 · 1080p for every platform, no 4K (owner: "1080p for everything").** Instagram, Threads and Facebook take only 1080p, so 4K renders were wasted time. `auto_edit.py` now renders 4K only with `UHD=1`; `social_post.py` sends the 1080p60 final to YouTube and TikTok when no 2160p file exists. Old 4K files were moved to `final/old4k/` (they were from before the fixes: never post them). Also: killing a render mid-write left two 1080p finals without a moov atom (unplayable). After stopping any render, ffprobe every final it could have been writing and re-render the broken ones before posting.
- 2026-12-22 · STOP 2 owner flags: they live in the board db, collection `flags` (filter on `batch`). Fix every flag in ONE pass, then render once: dead space → `edit.drop` {clip: [[a, b]]} in source-clip seconds, found with silencedetect on `clips_1080p/Cxx.mp4` (the final's music bed hides the silences); line said twice → `end_at` at the gap between the two takes; glitch in a talking clip → add a `cuts` overlay from the word before the glitch to the next clip's start; glitch inside a cutaway → start that cutaway later (AI cutaways glitch in their later seconds). Resend ONLY the flagged videos to the board as `_v2`, each with the owner's notes + timecodes in its meta.
- **2026-12-22 · STOP 2 sent as 170 MB files in chat instead of on the board (owner: "why are they not on dashboard", "You do this every day. How did you forget?").** Why: I worked from memory instead of reading the STOP 2 row, and the board upload is not inside any tool, so nothing forced it. Rule: STOP 2 = the board, never files in chat. Steps: (1) 540p previews on the server (`scale=540:-2 -r 30 -crf 25`, ~10-20 MB each) into `/root/review/vidMMDD/`; (2) copy down with timeout + size check; (3) BEFORE uploading, remove the previous batch's `vid*` and old `r*` photo folders (the board holds 256 MB in total; the 4th upload of 2026-12-22 was refused); (4) upload 5 videos per publish_files call, manifest.json last (finals = this batch, each with TITLE, CAPTION and any CHECK note); (5) push notification. Start the previews the moment the last FINAL_OK lands, not when the owner asks.
- **2026-12-22 · Script length is the owner's ("Whatever I send you, keep as that").** Never propose shorter scripts to win time; speed comes from the process. Measured today: scripts in 05:40, clips 09:30-12:13, finals from 12:34 to about 16:00 because every video was rendered 2-3 times (dead space, 4K switch-off, repeated line found after rendering). Rule: every edit check that can run on the plan (edge_trim, repeated line, cutaway cue on a word mid-sentence) runs BEFORE the first render, so each video renders once.
- **2026-12-22 · Line said twice inside one clip (lasagna C02: "Let me show you what it is." twice; Mexican/Greek C02 had a clink 1.4 s after the line).** edge_trim kept the repeat because it is voiced. Fix: `tools/edge_trim.py` now transcribes the audio before any gap of 0.4 s or more; when the whole script line is already heard there, everything after the gap is dropped (end_at = line end + 0.25 s, final 's' hiss kept).
- **2026-12-22 · 4K is made only after the STOP 2 approval (owner: "hurry up", then "Yes, 4K after approval").** The 4K copy for YouTube/TikTok took most of each render's CPU (about 20 min a video with it, about 4 min without), and nobody reviews it. Rule: renders before STOP 2 set `edit.no4k: true` in pack.json (auto_edit skips the 2160p file, also on the render server); after the owner approves, remove `no4k` from the approved packs and run `bin/finalize` again to get the 4K files, post Instagram/Facebook/Threads from the 1080p at once, YouTube/TikTok when the 4K is there.
- **2026-12-22 · Facebook through Instagram auto-share (owner test, review 2026-12-29).** About 15 direct Facebook Reels per Page got no traction while Instagram took off (Mexican Grandma 300k). Owner: cross-post for all, stop if it does not work. The owner turns on Instagram, Accounts Center, Sharing across profiles, Reels to the right Facebook Page. `social_post.py` skips Facebook for every character in `assets/cast/facebook_from_instagram.json` unless `--platforms` names facebook. On 2026-12-29 compare Facebook views with the week before; if no better, remove the characters from that file.
- **2026-12-22 · Dead space still in the first 4 finals (pauses of 0.9-1.24 s in every video; the 0.5 s rule of 2026-12-20/21 broken again).** Why: the edit finds silence at a fixed -32 dB, and kitchen noise (floor -34 to -48 dB) hid the silent tails, so clips ran on 1-3 s after the last word (skewers American 2: C01 speech ended 5.10 s, edit ran to 6.26 s). Now: `tools/edge_trim.py JOB --apply` measures speech against each clip's own noise floor (floor +10 dB, 80 ms of voice) and writes `edit.end_at` (last word + 0.25 s) / `edit.start_at` (first word - 0.1 s) where an edge has over 0.7 s of silence; it never overwrites a value already set. `bin/finalize` runs it before every render (log `logs/final_trim_<slug>.log`). Pauses in the MIDDLE of a clip are not touched (no jump cuts): still read `pauses>0.3 left` and re-roll a clip whose inner pause is over 0.5 s.
- **2026-12-22 · Standing prompt rules now added in code at send time (owner, reviewing the day's prompt errors: doubled spoon in 5 of 6 orange stirring clips, jump-cuts in skewers C16, Spanish CTA, American 10 watch on both wrists, Mexican braid loose/braided, "LOME" logo on a pot lid, a person in the oven glass, pink chicken, brown/red rice).** The owner's decisions: **keep the zoom** on every clip ("zoom makes retain video"; no still-camera cutaways); **language is per character** ("I have a lot of native characters"); look locks, food/prop lines and per-clip checks approved. Now: `tools/prompt_rules.py` is called by `flow_api.py` for every photo and clip prompt just before it is sent. Per character, `assets/cast/presets.json` holds `language` (added to the Voice: line of every speaking clip; set it for each new character, e.g. English with a light Mexican accent, or the native language for a native-language character) and `look` (lines true in every frame: AMERICAN 10 one gold watch, LEFT wrist only, right wrist bare; MEXICAN GRANDMA one thick grey braid over her left shoulder, and her kitchen). For everyone, `assets/cast/prompt_rules.json`: plain unbranded cookware, cut chicken fully cooked (no pink), no reflection in the oven glass, plain white rice unless the prompt names another rice. AMERICAN 10's outfit said "a brushed sports watch" against the gold watch in his face photo: changed to the gold watch. What was really sent is in `JOB/logs/sent_prompts.jsonl`; preview any prompt with `python tools/prompt_rules.py JOB P3` or `C17`. Per-clip checks: `lane.py` runs `tools/clip_qc_one.py` the moment each clip lands (hidden jump-cut at scene change 0.12, and speech against the script line: wrong language, missing words, speech in a silent cutaway); results in `/root/lanes/LANE.qc.log`; a FLAG is checked by eye and the clip re-made at once, not after the batch. Doubled spoon with the zoom kept is still open: test wording before changing the stirring prompts.
- **2026-12-22 · Greek Grandma Facebook videos went to the wrong Page since 19 Dec.** Upload-Post posted to "Greek Yaya Recipes" (3 followers), the only Page the login had allowed; the owner's Page is "Greek Yaya's Recipes" (6 followers), which was never ticked on the connect page. Rule: before a character's first Facebook post, show the owner the Page name from `social_post.py page <character>` and get a yes; a near-match name is not enough. Check this again after every reconnect.
- **2026-12-22 · Orange-chicken oven photo showed whole bone-in thighs and drumsticks** (Opus QC: all 4 options in 4 jobs). Why: the oven cutaway said only "the chicken pieces" and attached no earlier photo, so the model drew a roast tray. Rule: a cooking cutaway (oven, air fryer, pan) names the exact cut and size ("bite-size boneless chunks, about 3 cm"), lists what must NOT appear (bones, drumsticks, whole thighs), and describes the food exactly as the photo of the step before it shows it. Never attach that photo: the reference gate (user 2026-12-10) allows the face photo only, and one bad attach blocks the whole pack.
- **2026-12-22 · CTA visual is now the finished dish, in every video (owner: "no longer him holding the iPad or any character holding the iPad, but them holding the end dish and saying the CTA").** Rule (default from now on, replaces the iPad CTA): two talking photos of the character holding the FINISHED dish up at the lens with both hands (A: the whole dish in its pan, dish or board; B: one served plate or bowl), lines 1 + 3 on A, lines 2 + 4 on B, so two takes of one photo never meet. No tablet, no book, no tablet close-ups over the CTA joins. Each video makes its own two photos (the dish differs per recipe), so CTA clips are no longer reused across scripts. The CTA words stay as approved (the cookbook line is still said). Built for this batch by `/root/stop1_22.py`.
- **2026-12-22 · Dead space above the head and food too small on talking photos (owner, STOP 1, AMERICAN 2: 10 photos).** The HEADROOM LOCK sat mid-prompt and was ignored. Rule: every talking photo starts its CAMERA block with "FRAMING FIRST: the top edge crops through the top of the head, zero dead space above it; the held food is big and close", the CLOSE-UP LOCK asks for the bottom 60-65% (was 55-60%), and at the pick any option with wall above the head is rejected.
- **2026-12-22 · Three repeat mistakes in one morning, all rules already in this file, all from cutting corners when behind plan (owner: "seems like you are not learning").** (1) An earlier photo was attached to the orange oven prompt: broke the reference gate (2026-12-10) and stopped 2 lanes. (2) 94 photos picked from 270 px thumbnails with one-line notes: the pick gate refused 45. (3) American 10 picked without a full-size watch check: 6 photos had the watch on the wrong wrist (2 had it wrong in every option and were re-made). Rule: being behind plan never shortens a check. Grids are only for the first choice; every pick is then opened at full size, and for the American men the --hands note says which wrist the watch is on. A prompt fix never adds an attachment; it describes the food in words.
- **2026-12-22 · Rules became code (owner: "so how we do go along where there's no mistakes", then "Yes, build them").** The three mistakes above were all rules already written here, so writing them again did not help. They are now checks that refuse, not text: (1) `flow_api.py check` runs the reference gate, and `lane.py` runs `check` on every job in its queue before the first request: one bad attachment = the lane does not start (exit 2, nothing sent); a pack changed mid-run is checked again before its next line. (2) `pick` on an American man refuses unless --hands says where the watch is (camera-right / image-left, or hidden: mitt, sleeve, out of frame), and refuses a watch written on camera-left / image-right. (3) `pick` refuses when the full-size view was made less than 90 s before (view and pick in one command = nobody looked). A thin bracelet or band on his right wrist is a fail like a watch there (lasagna-american-10 P14/P15/P20 today). Do not loosen these to save time; if one is wrong, tell the owner.
- **2026-12-22 · Clip lanes ran with --no-u and no download lane (owner: "why did this happen").** The 9 lanes were restarted after the attachment stop without their `dl_lane.py`; 291 clips sat without 1080p downloads for an hour and nothing said so. Now `lane.py --no-u` starts its own download lane when none is running (log NAME.dl.log).
- **2026-12-22 · Owner: "w/e you do, always monitor speed stop idling" / "where is the 15 minute watchdog".** The 15-min watchdog was a habit, not a timer, so it was skipped while busy. Now: whenever lanes run, Claude keeps `tools/speedwatch.py <lane groups> --max=900` running as a background task. It moves waiting lines from a resting/stalled lane to an idle lane on the same account by itself, and exits (waking Claude) on ALERT (downloads with no download lane, downloads idle 8 min, an account fully stuck) or every 15 min with HEARTBEAT; Claude acts, reports speed, and starts it again at once.
- **2026-12-22 · Photo 1 (the master) re-made at STOP 1 may only attach the face photo** (reference gate, rule 2026-12-10). Re-make it from its prompt alone, then the other talking shots pick up the new photo 1.
- **2026-12-21 · Some shots look like "a 1K download uploaded again", skin waxy, face a little different (user; cod Korean Chef 0:32, cod American 10 0:06).** Not the export and not the account move: all videos use the same settings and the original Flow files, and neither video had moved photos. Two causes: (1) the photo itself was softer (haze, steam, less skin detail) and every later photo copies photo 1; (2) Flow makes clips at 720p, so when the camera pushes in on the face it invents skin and beard detail, and the 1080p version sharpens that. Rule: `tools/photo_detail.py "<job>"..` on photo 1 before the set is built, next to the same character's best recent job (SOFT = look at it full size, choose a sharper one); the push-in goes to the food, the face stays about as big as in the photo; in the clip check look at the face full size at the END of the part used, not only at the start, and re-make a clip that went waxy. Board previews are 540p and always look softer than the real files.
- **2026-12-21 · Filler words and a number said twice reached the user ("er", "erm", "55 is said twice").** The transcript leaves them out. Rule: for every talking clip compare the sound picture (spectrogram) with the words: any voiced part without a word is a filler or a repeat. Prompts of re-made clips get "no filler sounds"; long CTA lines at 6 s, so there is no time to fill.
- **2026-12-21 · Dead space the user still found.** A clip without `end_at` keeps its silent tail; a pause over about 0.4 s inside a clip counts too. Set `end_at` on every talking clip; cut an inner pause only where a cutaway hides the picture jump. Trim first, re-make only when the cut would show (user).
- **2026-12-21 · "No jump" means: no leftover frame of the previous shot at a shot change (user: "I just wanted a smooth shot-by-shot").** Check every change at 60 fps in the FINISHED file: no second hard change within 6 frames. Also run `bin/clipcuts` on every clip: Flow sometimes hides a cut or a background jump inside one clip (potato cutaway, Korean Chef pour); use only the part before or after it. After every edit run `tools/hidden_cuts.py "<job>"..`: American 2 banana 0:27.9 flashed one old frame because the shot started one frame before a hidden cut (fixed with `start_at`).
- **2026-12-21 · Banana stem appears, vanishes or changes ends; a third banana appears after a fast zoom.** Prompt: where each stem points, "exactly two bananas", tongs never let go, gentle zoom so nothing leaves the picture. Count the food and compare its direction at the start and the end of the clip.
- **2026-12-21 · Slice or loaf melts into another one in a knife shot.** No cutting motion in a cutaway: knife still, slow camera; or use only the clean first seconds.
- **2026-12-21 · Impossible hand position (cod American 10, 0:18; user: "keep a note for the future").** For each hand in a photo or clip follow fingers, wrist, forearm to the shoulder: thumb on the right side, wrist not bent backwards, grip possible for a real person. If not, re-make it before the clip is made.
- **Parsley got through three checks (cod American 2 photo 2, 2026-12-21):** small sheets hide green flecks; the photo pick, the clip check and the 1 fps sheet all passed it, only a 1000 px crop of the food in the finished video showed it. When a recipe has no herbs, look at every plated-food photo at 1000 px wide before picking, and write "no herbs, no green flecks" in the photo prompt.
- **Count of pieces when one is held in photo 1 (cod, 2026-12-21):** asking for "four on the tray" kept giving three (copied from photo 1). What worked at once: ONE held on the open hand at the lens + THREE on the tray. When you change a composition, also change the FOOD STATE and PHOTO 1 COUNT paragraphs and the clip motion, or the prompt contradicts itself.
- **YouTube "failed": daily upload limit for Upload-Post's Google Cloud project (2026-12-21):** the limit is Upload-Post's own, shared by all its users, not our channel's. When the full message says "Upload-Post will retry it automatically", do NOT send again (it would post twice). The tool shows it as "sent" and follows the retry: run `status` about 10 minutes after the retry time in the message. Read the whole message, not a cut-off line.
- - **Post captions per character (user, 2026-12-21):** American 2 = `https://richnessinlife.com/` / `☝️GET MY COOKBOOK HERE☝️` / empty line / `#healthyfood #healthyrecipes`. American 10 = `https://lifeisgreathealth.com/` / `☝️GET MY COOKBOOK HERE☝️` (no hashtags). The other characters keep "Comment your state if you’re from USA #usa #healthyrecipes". Two videos of one character on the same day go out 3 hours apart.
- - **Facebook connect shows "has been connected" but `check` says not connected (2026-12-21):** that Facebook screen is not the end. The user must tap the blue "Got it" button and wait for example.com; only then is the login saved. One Facebook login holding several Pages: opt in to ALL Pages every time, then pin one Page per character with `social_post.py page CHARACTER PAGE_ID`.
- - **Dead space limit on cutaways is 0.5 s, not 1 s (user flag, 2026-12-20, Korean Chef chicken 0:17):** 0.8 s of silence on a food shot after the last word reads as dead space. In `pauses>0.3` check every pause over 0.5 s before the call to action; if it sits at the end of a clip, set `edit.end_at` for that clip to about 0.1 s after the last word, then re-render.
- - **Food never spins back to the same side, tools never leave the food (user, 2026-12-20):** "the tongs turn the chicken" made the chicken roll a full circle back to the same side, and a lifted slice lost its spatula. In motion prompts: tongs press and nudge the food in place, "never flips, rolls or spins"; a slice on a spatula rises with the hand and blade as one piece, "the blade stays under the slice to the last frame". In clip checks look at the LAST second of every lift and every tongs clip.
- - **Missing sentence / dead air check before the board (2026-12-20):** speech recognition can skip a whole sentence in a good clip, and the edit then cuts it out (American 2: "Spoon that sauce over the chicken"). For every finished video read `bin/capwords` against the script AND `grep "CHECK BY EAR\|pauses>0.3" edit/auto_edit.log`: a normal word not heard = look at that clip; a pause over 1 s before the call to action = dead air, set `edit.end_at` for that clip. Missing words: add them with their real times to the saved timings (`edit/cache/plan_*.json` on the server that rendered it) and finalize again.
- - **Last word before a cut counts too (2026-12-20):** a caption can stay up for a moment after the cut, so when the next shot has food or a book title at caption height, start its zone at the LAST word of the clip before (`{"clip":8,"word":"protein","offset":-0.08}`), not at the first word of the new clip. Check it on a close look of the cut.
- 2026-12-20: American 10 chicken in milk: the caption It sounds crazy touched the top of the chicken on the platter shot (clip 9). Before the edit, measure where the food starts in every talking clip; when it starts above y 1120, give that clip its own captions.zones entry between chin and food (second line sits 60 lower).
- 2026-12-20: Captions over the book title in the closing shots of Korean Chef and Japanese Grandma (light book held high, white captions unreadable). Rule: their packs always get captions.zones from the word That of the cookbook clip to the end: Korean Chef y 860, Japanese Grandma y 830 (below the chin, above the book). The other characters keep y 1040. Check the closing shots of every final for this.
- 2026-12-20: clip requests can hang too (two took 6 and 8 min, normal is 43 s, slowest healthy 112 s). lane.py cancels a clip after 4 min and tries it again 5 min later.
- 2026-12-20: the speech recogniser can write a word twice (a thick Thick Mexican crema) and it showed twice in the captions. cove_subs.py now drops a doubled word the script has once. Read the caption words of every finished video (bin/capwords <slug>) before it goes on the board.
- 2026-12-20: a photo request sometimes hangs in Flow (7 min lost). tools/lane.py cancels a photo after 3 min, goes on with clips and tries the photo again 5 min later; no hand work needed.
- 2026-12-21 **Old shot flashing for a frame at a cut** (mayo cod, American 2, 27.3 s: finalize said FINAL_BAD, FLASHES). Cause: the joined talking footage can run one frame late, and an overlay that ended exactly on the cut closed one frame too early. auto_edit.py now keeps such an overlay one frame longer.
- 2026-12-21 **Food held in the hand in photo 1 is missing from the tray in later photos** (four cod fillets: photo 1 showed three on the tray and one in the hand, so later trays copied three). Later tray photos say how many lie on the tray and chain (chain:k) to the first photo with the right count; count the pieces in every option before picking.
- 2026-12-21 **Turning a flatbread or pancake over in one clip does not work** (potato bread clip 20, three takes: the spatula comes up through the bread and it lands the same side up). Write a clip where the blade lifts the edge and holds it; the next photo shows the finished side.
- 2026-12-21 **A second pair of tongs in the other hand** (banana pot clip 1, about 4 s). The clip prompt says: one pair of tongs, always in the same hand; after the drop that hand leaves the picture and does not come back.
- 2026-12-21: a re-made clip is saved as Cnn_r2/_r3.mp4 and the editor uses the newest one: check THAT file, not Cnn.mp4.
- 2026-12-21 **An edit was called pause-free when it was not** (mayo cod, American 2 and 10). Why: FINAL_OK does not fail on pauses, and the list was not read. Before calling an edit clean, read the last `pauses>0.3 left` line in `edit/auto_edit.log`; every pause over 0.5 s before the call to action is dead space. At a clip end: `edit.end_at` in pack.json. In the middle of a line: re-roll that clip with "The whole line is one flowing sentence, said in one breath at an even pace, with no pause anywhere between the words."
- 2026-12-21 **Half-grey photos and a clip cut short.** Why: `flow_api.py` accepted a dropped connection as a finished file. It now compares the size with what the server announced and tries 3 times. A half-grey photo or a clip the speech check crashes on = download it again, do not re-generate.
- 2026-12-21 **Bowl, blender or loaf tin standing on a gas stove** (banana bread, Korean chef, 7 photos; the opposite in potato bread: the hot skillet standing on a tiled counter). Why: the kitchen reference shows the stove and the prompt did not name the surface. Every prompt says what the thing stands on: cold steps on a clear counter "no stove, no burner, no iron grate"; pan steps on the burner with the grate visible. Check the surface in every photo.
- 2026-12-21 **Overhead shots with other sleeves or an extra necklace than the talking shots.** The overhead prompt repeats the sleeves, apron and jewellery of photo 1.
- 2026-12-21 **A refused 1080p download was seen 20 minutes late.** A refusal in ANY log (photo, clip, 1080p) is told to the owner at once: read `lanes/<n>.dl.log` too, not only the photo and clip log.
- 2026-12-21 **A pick can get lost** when the lane saves the same job at that moment (PICK_OK shown, but no pick in flow_api.json). Before clips are queued, count the picks in `flow_api.json` against the number of photos.
- 2026-12-20: an overlay that ENDS exactly at a trimmed pause shows two frames of the old pose, then the jump (the finalize check prints it under FLASHES and says FINAL_BAD). auto_edit now counts such a join as visible and keeps that pause natural. A video with FINAL_BAD never goes on the board.
- 2026-12-20 **auto_edit plans again by itself when a trimmed pause would be a visible cut** (American 10 casserole, 3.3 s, inside the opening line): it prints `RE-PLAN: pauses kept natural in clips ...` and leaves that pause natural. An `UNCOVERED` line BEFORE the last RE-PLAN is solved; one AFTER it is a fault, the video does not go on the board. `bin/uncovered <slug>` prints only the real ones.
- 2026-12-20 **A single Flow clip can hold a hidden cut** (chicken in milk, Korean Chef scene 15: the framing jumped at 2.1 s; six-frame sheets did not show it, jumpcheck did as a FLASH). Run `bin/clipcuts <slug>` on every new clip, look at the frames around each hit, remake the clip when it is a real jump. The oven clip of chicken in milk (lid half on) must not be stretched over the whole line: the lid starts to slide after about 3 s, so its overlay starts at "hour".
- 2026-12-20 **Account refused in the evening:** its photos still leave as Google's 2K files (M lines work while clips are refused), so the remaining clips move to the other accounts the same minute instead of waiting 3 h. Photos that cannot leave are remade there.
- 2026-12-20 **Visible cuts next to an overlay (all casserole and chicken edits).** auto_edit printed `UNCOVERED SAME-PHOTO JOIN` while finalize still said FINAL_OK. Causes: a pause trimmed on camera just before the first overlay, an overlay that ran out of footage just before the join it had to hide, and pauses trimmed inside CTA lines. auto_edit now starts the nearby overlay just before the cut, and moves a too short overlay LATER so it still covers the join. Every pack also sets `edit.keep_pauses` to the two CTA clips "99 simple ..." and "Comment YES ..." so those lines play whole. FINAL_OK alone is not enough: no `UNCOVERED` line may be in `edit/auto_edit.log` before a video goes on the board.
- **2026-12-20 · Captions covered the food and the book title, and were too big.** Why: line 1 sat at y 1320 in 96 px. Rule: Cove style in 56 px at chest height (y 1040), stronger soft shadow (11c). Tested on two finished 2026-12-15 videos (banana toast, pot pie): clear of the food in the talking shots, clear of the book title, readable on white tablet pages.
- **2026-12-20 · The toast changed shape (banana toast, AMERICAN 3: a round pancake at 21-22 s between square slices).** Why: every prompt described the food on its own, and nobody asked whether the batter could come out square. Rule: FOOD LOCK (Standing rules, "Food continuity from pan to plate").
- **2026-12-21 · The shot plan was skipped.** The shot plan from the user's Veo Omni Master Prompt (2026-12-09) is mandatory, but `shotplan[]` is empty in all 13 packs of the 2026-12-19 batch. Why: the pack builder never wrote it and nothing checks for it. Rule: write it before the first photo, one row per script line (kind of shot, action, hand, container, food before and after), and read it back against the script. No `shotplan[]` = no photos.
- **2026-12-21 · Zooms were there but could not be seen.** Why: "zooms in smoothly" was spread over the whole clip (up to 10 s) while the edit shows 2-3 s of it. Rule: the zoom happens inside the seconds the edit uses; super zoom for the hook (both under "Reference pacing and framing").
- **2026-12-20 · Too many recipe shots without the character.** About half of our cooking time was overhead hands only. Rule: the shot mix (face + hands + food, overhead, talking) under "Reference pacing and framing".
- **2026-12-20 · Downloads run next to the photos and clips (user: "what else can we be doing to make it faster").** The servers were idle; the wait was Google answering one request at a time per account, and over half of the requests were 1080p downloads. Each account now has two lines: `tools/lane.py NAME VAR --no-u` (photos, clips) and `tools/dl_lane.py NAME VAR` (downloads, starts 15 s apart through the gate). Use both from the start of every batch. A download refusal rests downloads only, for 10 minutes.
- **2026-12-20 (user deadline 10 pm): every lane downloads a clip in 1080p right after making it** (lane.py adds the U line by itself), so a video is ready to edit the moment its last clip is done. A scene stays on the account that already holds its photo 1; copy photos to another account only when that account has nothing else to do. Never leave downloads for one block at the end.
- **2026-12-20 · Tablet close-ups showed fake words ("Recipes an Recipe").** Why: the silent tablet clips said the finger scrolls the page, so Flow invented new sharp text and a menu bar. Rule: in silent tablet close-ups the page NEVER scrolls: the finger taps or glides over the food photo, the camera zooms into the photo, and the small text stays blurred (wording: SCREEN LOCK).
- **2026-12-20 · Several Flow accounts at once: split by WHOLE video, one lane each.** Every account gets its own `tools/lane.py` lane (one request at a time) and its own videos, so photos, clips and 1080p downloads of one video stay on one account. Videos that share photos (American 2 casserole and milk share the iPad photos) go on the same account. Before removing an account, check what still needs it (picked photos, clips without 1080p, batches on hold). An added AntiCaptcha key REPLACES the old one on useapi (one key per company), so check its balance is not 0: with 0 a request just hangs.
- **2026-12-20 · Moving a job to another Flow account (user: "download the images from the current Google Flow accounts in 2K, and then upload the exact 2K to the new Google account").** This is the one exception to "a Flow photo is never downloaded and re-uploaded": only when the owner moves the work to another of their accounts. `tools/move2k.py <job> <photos> --to <email>` takes Google's own 2K file (not the 768-wide preview in frames/) and uploads those exact bytes; `flow_moved.json` holds the new ids and the clips use them by themselves. A finished clip's 1080p download stays on the account that made it, so keep the old account connected until those are done. Two lines run at once, one per account, each one request at a time (`tools/lane.py`).

- **2026-12-19 · A 7-word line in a 4 s clip was cut off at the end** (Korean casserole clip 6, "Crispy on top and so creamy inside."). Why: he paused over the food before speaking, so the last word hit the end of the clip. Rule: a talking line of 7 words or more where the character also reacts to the food gets 6 s, not 4 s.

- **2026-12-19 · Google refused photos on the one Flow account ("unusual activity") (user: "Carry on slower").** After about 65 photos in an hour at 2 in parallel, 3 requests were refused in 35 minutes and 2 of them failed. Why: only one account was in use that day, and every run also sent one Nano Banana 3 request first although its daily limit was already out. Rule: when refusals repeat on an account, stop, tell the user, and go on only after their OK, in **slow mode**: one request at a time on that account (photos and clips share the same line), about 20 s between items, `FLOW_IMG_START=nano-banana-pro` when Nano Banana 3 is out for the day, `FLOW_NO_RETRY=1`, and stop at the first new refusal. Never answer a refusal with more retries. Same day, slow mode itself was refused after 12 items in 17 minutes: pace alone does not clear a flagged account, so after a refusal in slow mode let the account rest for hours (user: "Try tonight again") and resume with 60 s gaps. Result: after 3 hours of rest with 60 s gaps the 2nd request was refused again, so a few hours is not enough: leave the account alone until the next day and have the owner look at it in Google Flow. If the owner says "just keep trying" (2026-12-19): after each refusal rest 3 hours, resume at the refused item, one request at a time with 2 minute gaps; keep going until the owner says stop ("keep going until i say stop", 2026-12-20), do not ask again after each refusal; end only on another kind of error (signed out, blocked, out of credits), and tell the owner.
- **2026-12-19 · Nano Banana 3 ran out and nobody saw it** (`bin/mkphotos` filtered out the MODEL SWITCH line; every photo after 11:07 came from Nano Banana Pro). Rule: the switch line is shown; tell the user the same hour which photos came from the lower model.
- **2026-12-19 · Framing photo copied too much** (other characters got AMERICAN 1's kitchen and toppings). Rule: the framing reference is a blurred grey layout guide (`batches/<date>-refs/layout/`), never the sharp photo, and the prompt says it gives size and position only.
- **2026-12-19 · Photo 1 carried its food state into earlier steps** (chicken in milk: the pot photos copied photo 1's finished brown juices instead of white milk / golden milk sauce). Rule: every talking shot that attaches photo 1 gets a last paragraph "FOOD STATE (most important, different from photo 1): ..." saying exactly what is in the pot or dish at that step.
- **2026-12-19 · Photo 1 was attached to none of AMERICAN 1's photos** (user saw it in Flow: "you're actually not adding in the previous images, scenes, or photo 1 (P1) for scene continuity"). Why: the setup was copied from the 2026-12-16 batch, which had lost photo 1, and `ref_gate` only refused wrong attachments, never a missing one. Rule: see "Talking shots attach photo 1"; `ref_gate` now refuses a talking shot without it. Copying an old setup script never counts as following the rules: compare its attachments with this file first.
- **2026-12-19 · Oven shots: dish too far, and the top did not match the finished dish.** Why: the prompt named the dish but not its size or its crust. Rule: "VERY CLOSE to the lens, cut off by the left and right edges, filling the bottom 60 percent", and describe the same top as the finished-dish photos (whole slices under one cheese crust, nothing chopped on top). Zoom into the oven glass: reject ghost hands or faces in the reflection.
- **2026-12-19 · Half-on lid made the pot look empty.** Rule: the gap is on the side nearest the lens with the food large and clear through it; the lid is plain, no lettering.
- **2026-12-19 · `pickit` said "no such photo" when the written check was too short.** Rule: for a shot without hands write a full sentence ("no hands or arms anywhere in this oven shot; nothing floating").
- **2026-12-19 · New character without a book cover.** Rule: generate the character holding the book flat to the lens (face photo attached, exact title on three lines, dish named), crop the cover into the batch refs as cover-<key>.jpg, and show it at STOP 1. Tablet photos and CTA clips of a new character are made once, in the first video's job, then reused.
- **2026-12-19, wrong dish in a payoff shot (strict QC):** "one big cheesy bite of the casserole" gave a minced-beef lasagne in 4 of 4 options. **Rule:** every finished-dish photo names the real layers (bread, ham, sauce) and says what it is not (no pasta, no mince, no tomato sauce). QC checks that the food matches the recipe, not only hands and framing.
- **2026-12-19, skin texture + original Flow files (user: "No skin texture" / "It needs to be the version from Google Flow"):** a master photo lost its skin texture. Likely cause: the reference was spot-cleaned all over and shrunk to 768 px before it was attached. **Rule:** attach references at full size; remove only marks the user dislikes, leave all other skin pixels alone; the prompt must ask for visible pores and fine lines. A photo with smoothed, waxy skin is a reject. Master photos are byte-for-byte copies of the file downloaded from Google Flow (Nano Banana 3 at 2K, about 1530 x 2720), never a review sheet, screenshot or re-saved copy.
- **2026-12-16 · Clip restart silently never ran for 4 h**: the queued gate script was not chmod +x (nohup: Permission denied, output to /dev/null), and its one-clip probe called flow_api.py without bin/kitenv (no token), so it would have passed falsely. Rule: every queued script: chmod +x, start with setsid and log to a file, check the log within 2 min; probes source bin/kitenv. Also a Google Flow 503 outage (~10:30-13:00 UTC) failed every photo; re-run PHOTOS_MISSING.
- **2026-12-16 · Gap above the head kept coming back** (AMERICAN 3 notes x4, Mexican 9 FLAGs). Why: the pack HEAD line allowed the top of the head "just inside" the frame; image models default to portrait headroom; helpers had one re-make then accepted a FLAG. Rule: SELFIE-TOO-CLOSE FRAMING line, up to 3 re-makes, then clip topcrop in finalize; a FLAG never goes to a clip.
*(one line per lesson: date, what went wrong, why, new rule)*
- **2026-12-15 · Pot-pie P7 came out as a cream Dutch oven on a stove for every character, while P3 showed the black oval slow cooker.** Why: the P7 prompt said "the same pot" but attached nothing that shows which pot, so Flow invented one. Rule: a cutaway that is not chained must NAME the container and its contents ("the same black oval slow cooker insert ... green peas, sweet corn, diced carrots, cut green beans"), never "the same pot". The picker compares every cutaway with the step before it.
- **2026-12-15 · When the user reviews only Seifu, AMERICAN 3 gets the same verdicts (user: "do the same as I done for america 1 ... make sure it doesn't match over").** Rule: the same photo numbers are redone with the same notes and approved for AMERICAN 3, but from his own face, kitchen and helper picks only; never a Seifu image or comp ref for him.
- **2026-12-15 · Seifu's photo refused as a comp ref on the other account** (`PUBLIC_ERROR_PROMINENT_PEOPLE_UPLOAD`, banana P12/14/16 for the grandmas on account B: the photos were simply never made, and the helpers saw blank sheets). Rule: when a comp-ref upload is refused, copy another character's picked photo of the same number that already went through (here the Korean Chef's) to `batches/<date>-refs/inspo_<name>.png` (the reference gate refuses other-job paths), point the comp ref there, and re-make. Check `grep PROMINENT logs/*` after every photo run.
- **2026-12-15 · Feta P09 came out with RAW yolks after the bake** (Greek all 4 options, Korean picked raw): P09 attached photo 1 (raw eggs) and photo 8 (baked), and the model copied photo 1. Helpers checked "12 eggs" continuity and picked raw. Rule: an after-the-oven step says BAKED and SET, no raw yolk, and uses photo 1 only for the dish; a helper brief must state the cooking state of each chained step, not only the counts.
- **2026-12-15 · The same clip fault hit every character** (banana egg-crack clip: second yolk and shell turning whole; cinnamon jar gaining a lid; pot-pie C02 dropping the chicken again then zooming out of frame; small iPad text garbled with "99" read as "90"). Rule: when QC finds a clip fault on the first character, add the fix to the same clip of every character's pack BEFORE their clips are made.
- **2026-12-15 · `pickit` printed PICK_OK for a wrong slug** (two missing files hash the same). Fixed: it now refuses when either file is missing.
- **2026-12-15 · The pot-pie edits failed: "clip 7 has no take".** Why: the pack builder marked the shared iPad CTA clips `reuse_from: feta-eggs-<char>`, but nothing in the edit read that field, so the banana/pot-pie jobs had no file for them. Fix: `auto_edit.py` now resolves `reuse_from` itself (talking clip = the source clip with the same line word for word; silent iPad cutaways = the source's tablet cutaways in order) and uses the source job's take and its Flow 1080p file. Rule: finalize the feta job (or at least its Flow 1080p upscale) BEFORE the jobs that reuse its clips; otherwise the reused clips fall back to a 720p resize. Test a new pack field end to end on one job before the batch.
- **2026-12-15 · Two 4K finals were killed half-written ("moov atom not found", then a jumpcheck IndexError).** Why: three 1080p+4K renders ran at once; each ffmpeg takes ~6.5 GB and the server has 23 GB, so the kernel killed two (dmesg: Out of memory). Fix: `bin/finalize` now takes one of two render slots (`flock /root/render1.lock` / `render2.lock`), so at most 2 renders run at once; the Flow downloads before the render are not limited. Rule: never edit `bin/finalize` in place while it runs (bash reads scripts as it goes): write a new file and `mv` it over. A bigger server (more RAM) allows more renders at once.
- **2026-12-16 · Spaced-out 1080p downloads replace one-at-a-time (user: "space out the apis").** The 2026-12-10 captcha refusals came from a burst (12 upscales in the same second), not from parallel downloads. `flow_api.py upscale` now sends every start through one server-wide gate (`/root/flow_upscale_gate.json`, file lock): 15 s between starts (`FLOW_UP_GAP`), a captcha refusal doubles the gap (max 120 s) and retries the clip, successes ease it back. Test (2 jobs, both accounts, 6 clips each, --parallel 4, at once): 12/12 in 252 s (~21 s a clip vs ~72 s one at a time), 1 refusal auto-retried, 0 failed, all 1080x1920. Rule: upscale with `--parallel 4` (finalize does); the old "--parallel 1 when more than one job runs" rule is replaced by the gate. Watch `logs_upscale_gate.txt` in the job: more than 2 refusals per video = raise FLOW_UP_GAP to 25.
- **2026-12-16 · Model added a word before the line (user flags: Seifu + Mexican feta "Do you have? Doesn't match the script"; Greek had it too).** Why: the line "you have an easy way... in the oven?" is a fragment ending in "?", so Omni turned it into a question ("Do you have"), and the STT check passed because every wanted word was heard. Rule: compare the START of heard vs want too (same as the end rule of 2026-12-14): any extra word before the first wanted word = set `edit.start_at[clip]` (new in auto_edit, 2026-12-16) to the first frame where STT hears only the wanted words (test cut points with asr.py on 1.6 s snippets, pick the middle of the clean range); write fragment lines without a trailing "?". When one character's video gets a fix, check the same line in every character's video.
- **2026-12-16 · Dead space at clip ends (user flags: AMERICAN 3 banana 0:23 2.0 s, Mexican banana 0:10, Korean feta 0:24).** Why: kitchen noise (about -44 dB) under the silence after the last word kept silencedetect (-32 dB) from seeing a silent window end, and the ASR stretched the last word, so the clip ran to its full length. Rule: after every edit, any `pauses_over_0.3s_left` entry over 0.5 s that sits right after a sentence end is a clip-end tail: measure speech end by RMS (last 50 ms frame over -34 dB) and set `edit.end_at[clip]` = speech end + 0.2 s, then re-render. Check all clips of the video, not only the flagged moment.
- **2026-12-16 · Three board previews would not play (Greek).** Why: `bin/previews` was started twice, and both encoders wrote the same files at once ("Invalid NAL unit size"). Rule: run `bin/previews` once per batch; before publishing, decode every preview (`ffmpeg -v error -i f -f null -`) and publish only clean ones; give a re-made preview a new file name (`_v1b`) so phones don't play the cached broken copy.
- **2026-12-15 · Finished videos sat unseen for ~1 hour (user: "i thought there was a watcher").** Why: the watchdog was not run in the afternoon (only manual checks when the user asked), and the copy of the 540p previews from the server stalled mid-file with no timeout. Rules: keep `kit watchdog` running every 15 min until the batch is DELIVERED, not just rendered; every server-to-laptop copy uses `timeout` + `-o ServerAliveInterval=10`, is retried, and its sizes are compared with the server before publishing (a timed-out scp left a half file that looked fine); the board takes about 5 previews per publish_files call (larger calls are refused).
- **2026-12-15 · Every new photo failed with HTTP 403 on download, while Flow had made (and charged for) them.** Why: the link in the generate reply (fifeUrl) was refused; the crash also stopped the rest of each run. Rule: tools/flow_api.py now downloads through download_media(): on any refused link it asks /assets/<id> for a fresh one (photos, clips, upscales). If downloads fail again, stop the runs at once (kill by process id, never pkill -f over ssh, which kills the ssh too), then recover what Flow already made: GET /assets/media/<email> lists the account images (createTime, mediaGenerationId; not sorted), group by time (4 per photo), look at them, place them as F<n>_<k>.png + state ids, and re-run only the missing numbers with --only.
- **2026-12-16 · Helper headroom FLAGs went to the user as picks.** 5 photos were flagged "all 4 options leave space above the head" and the user redid 4 of them (plus plate/prawn size). Rule: a photo whose 4 options all fail the HEADROOM or "falling out of the screen" lock is re-made (with a USER FIX-style line) BEFORE the review page; only pass options go to the user. Plates of finished food must show the SAME recipe as the dish (shrimp under the same crumb), never a generic version.
- **2026-12-16 · One network timeout lost 7 photos.** A read timeout in one `flow_api.py photos` request was not an ApiError, so it killed the whole run and every later photo in it (AMERICAN 3 shrimp: 2 of 9 made; the helper found blank sheets). Fix: a network error now skips only that photo (not retried, Flow may have made it) and the run ends with `PHOTOS_MISSING <n,n>`; `mkphotos` shows it. Rule: after every photo run, check every job has options for every photo before picking or publishing a review page; re-run only the missing ones (`--only`).
- **2026-12-16 · Native-country hooks (user choice).** Competitor hooks that work start "In Japan...". For GREEK / MEXICAN / KOREAN the user keeps the script hook and adds the country in the user's own wording: short ribs "...This is what we do in <Greece|Mexico|Korea> instead."; pickle fries "Did you know if you blend pickles the same way we do in <country>, ..."; garlic butter shrimp: the first line is replaced by "This is how we make garlic butter shrimp in <country>." (name the real recipe, never a generic "shrimp bake"). AMERICAN characters keep the original hook. Claude flagged that these are soft cultural claims (the dishes are not traditional there); the user accepted them as marketing voice. CTA with a Japanese line ("99 simple Japanese recipes..."): swap only the cuisine word ("old school" for AMERICAN), no country fact line unless the script has one.
- **2026-12-15 · A country swap in the CTA would have made a false claim.** The user asked to change "Japan now has more than 100,000 people over the age of 100" to each character's country; that number is only true for Japan (Korea, Greece and Mexico have a few thousand to a few tens of thousands). Rule: when a script line is localised per character, check every number or fact still holds for that country before writing it; if not, ask, and offer a true line per country. User chose (2026-12-15): Korean "Korea now has one of the longest life expectancies in the world.", Greek "On the Greek island of Ikaria, one in three people reaches 90.", Mexican "In Mexico, our grandmothers cooked with corn, beans and fresh chiles every single day." AMERICAN 1/3 use the user's "old school" CTA (no country line).
- **2026-12-14 · Two soup notes: AMERICAN 3 said "and there's not" twice (0:25); Korean beef shot hand impossible (0:09.8).** Why: (1) Omni repeated words inside a clip, the per-clip STT collapsed the repeat so heard==want, but the final ASR showed it; (2) the photo had the hand pressing on top of the plate from below, a floating plate and a stray second hand, and the clip kept it. Rules: compare final_asr text with the script for doubled words ("X Y X Y") before publishing, and remake the clip if found (an in-clip cut is a visible jump); pouring-from-a-plate shots: ONE hand gripping the plate rim (fingers under, thumb on top), no second hand, check the photo for this before picking.
- **2026-12-14 · Oven cutaway landed on the wrong words (AMERICAN 3 cauli: raw dish under "25 minutes at 200").** Why: the speech recogniser wrote "twenty five" (another time "blended" for "Blend", "ten" for "10"), the cue word was not found and the cut silently fell back to the clip start. Rule: after every edit grep edit/auto_edit.log for "cue word not heard"; for each one change the cue to the word the plan heard (edit/plan.json words) and re-edit before the video goes on the board. Number cues: use the spoken-word form the plan shows (twenty, ten) when the digit is missing.
- **2026-12-14 · Editing bin/finalize while edits ran crashed two of them ("syntax error near unexpected token").** Why: bash reads a script as it runs, so a running finalize read the half-old, half-new file. Rule: change a kit script only when nothing runs it (pgrep first), or write the new version to a temp file and mv it into place (a new file; running copies keep the old one). Also: never pkill/pgrep -f a pattern that is in your own ssh command line (it kills your own session); split the pattern, e.g. P='fin''q'.
- **2026-12-14 · Extra made-up words after a line that ends mid-sentence (user note on Seifu soup at 0:03.7: "dialogue spoken is wrong").** Why: the hook line ends on "if" (the sentence continues in clip 2), Omni filled the rest with "you get something", the STT check marked the clip OK because every wanted word was heard, and the edit kept the extra words. Rule: in qc/stt.txt compare the END of "heard" with the end of "want": any extra word after the last wanted word = set edit.end_at[clip] to just after the last wanted word (from edit/plan.json words), even when the status says OK; or re-roll the clip.
- **2026-12-14 · Two edits failed on a half-downloaded 1080p clip (AMERICAN 3 cauli C03, Mexican soup C05: "moov atom not found").** Why: the Flow 1080p download was cut off part way (server connection resets that afternoon) and the upscale step counted the file as done. Rule: bin/finalize now runs tools/check_1080p.py after the upscale: any clips_1080p file ffprobe cannot read is deleted with its take and its up record, then fetched once more.
- **2026-12-14 · AMERICAN 3 looked like a copy of AMERICAN 1 (user: "why is he using American One's preset, and why does he look like American One?").** Why: his talking shots and hook attached the approved Seifu photo of the same number as a COMPOSITION reference (tools/compref_1214.py). Nano Banana copied Seifu's pose, framing and Miami window/garland, not only the camera distance, so 12 of his shots looked like Seifu's video with a new face. His end shots (no Seifu photo) were in his own marble/walnut kitchen, so the video also mixed two kitchens. Rule: NEVER attach another character's photo as a composition reference for a NEW character (one with no approved photos of their own yet). A new character gets their own preset only, and their own first round goes to the user for review like Seifu's did. For existing characters a cross-character comp ref is still allowed, but check every pick for the other person's kitchen, window or pose before picking. Also: when mkphotos returns fewer than 4 options, the leftover F<N>_4.png from the last round is still on the sheet; never pick a tile the log did not just make.
- **2026-12-14 · Editor suggestions reviewed (Trong, #3-#21).** Lessons from his 2026-12-13 jobs (xmas-baked-oats-jgrandma, xmas-tree-drink-jgrandma, sephora-lv): closing word clipped at 0.18 s; still camera felt dead; interview hook photos came out with different people/outfits; ingredients appeared before the script added them; POV steps built as talking shots; CTA clips came back with music; mojibake in CTA captions; a whole-job retry wasted credits; acted hooks sounded fake; Windows added a BOM to the inbox token (401). Rules: in 11a, Appendix B clip prompts, 6B Ingredients and the "Approved editor suggestions" list in Standing rules. Code: `kit` strips BOM/CR/spaces from the inbox token; `kit version` also answers to --version/-v; the help text no longer prints a code line.
- **2026-12-14 · Trong's inbox test failed with 401 Bad credentials while `kit doctor` said "suggestion inbox set".** Why: doctor only checked that a token existed; the saved token was 192 characters (a fine-grained token is 93), so it was most likely pasted twice into the hidden prompt. Rule: `kit doctor` now asks GitHub and prints OK / REJECTED with the token length; a new token is entered with the hidden prompt and pasted ONCE.
- **2026-12-13 · No editor suggestion ever reached the owner.** Why: Trong's server ran an old kit (718345c, before the inbox) until it updated, and after that his Claude never sent any lesson: the auto-suggest rule lived only in the playbook and was easy to forget. Rule: the kit itself reminds Claude: `SUGGEST_CHECK` after every `finalize` and on `kit batch <new>`; act on it before the report.
- **2026-12-13 · Finals looked soft: clips were downloaded at 720p.** Why: since 2026-12-08 the edit used the 720p Flow clips (~2.4 Mbps) stretched to 1080x1920, because Flow's 1080p upscale had made skin look plastic before the Realism Lock fix. Rule (user: "download the videos as 1080p going forward"): every clip's chosen take is downloaded at 1080p from Flow before the edit (`finalize` does it; `flow_api.py upscale` now follows the pack's pinned `take`), and the edit runs with `--hd`. Exporting 4K from a 720p source adds nothing.
- **2026-12-11 · Hand and glass out of proportion (Seifu tree-drink P3, 2nd redo: "the hand and cup are unproportionate and unrealistic").** Why: "10-12 cm, fills the frame" plus a hand pinching the sprig makes the wide lens blow up whatever is nearest. Rule: close-ups of a small object with a hand: about 20 cm, the object fills about two thirds of the width, one hand only when the action needs one, and a REAL-WORLD SCALE LOCK (true sizes, e.g. rocks glass about 8 cm = about a palm wide; hand at the same distance as the object, never nearer the lens).
- **2026-12-11 · Too much space above the head on a hold-to-lens hero (Mexican oats P1, after the redo).** Why: the environment put the papel picado "across the top of the frame", which pulls background into the headroom and beats the "no dead space" line. Rule: in hero/talking photos, no environment item is placed "at the top of the frame" or above the head; use a HEADROOM LOCK (top edge cuts through the top of the hair, nothing visible above the head, camera at eye level).
- **2026-12-11 · Photo picking method (user approved "yes use it").** Rule: for a multi-character batch the user reviews ONE character first; after the prompt fixes, a Sonnet helper picks the options for the other characters, shown preselected on the review page; the user only overrides or writes a redo note, and checks the finished videos.
- **2026-12-12 · Watchdog every 15 min (user: so many faults; check if anything is wrong/stopped/errored and send results every 15 min).** Rule: tools/watchdog.sh prints what is running, new errors in the logs, and STALLED when jobs run but the newest log is quiet over 10 min. Claude runs it every 15 min while a batch is in progress, fixes re-runs at once, and pushes a one-line status each time (also when all is OK).
- **2026-12-12 · The review page shows only the current batch (user: "the story board should only show todays video").** Rule: the Videos tab `finals` in manifest.json lists only the current batch; replace the list each batch (old files may stay unlisted).
- **2026-12-11 · A glitch that comes back after 2 re-rolls is in the START PHOTO (egg counts, water pour).** Why: the Greek oats egg photo already had 5 yolks, the Seifu cinnamon photo had 5 whole yolks, and the Mexican tea "water pour" photo showed a pitcher full of apple. Image-to-video keeps what the photo shows, so lock lines in the clip prompt could not fix it (4 rounds lost). Rule: after a 2nd failed re-roll, open the clip's start photo and check the count/content; if the photo is wrong, redo the PHOTO with a lock line (EGG LOCK "the bowl holds EXACTLY FOUR yolks, none on the oats yet", WATER LOCK "the pitcher holds only clear water"), pick it (Claude, full-size view, written --hands/--flow checks), then remake the clip.
- **2026-12-11 · I re-rolled the wrong clip twice (oats C10 instead of the egg clip C11 for Mexican and Seifu).** Why: I took the clip number from the Greek job and assumed the others matched. Rule: before a re-roll, find the clip from the QC timestamp in edit/auto_report.json `cutaways` (or the prompt text), per job, never by analogy.
- **2026-12-11 · Repeated word in a talking clip (user flag: Seifu tree "toothpick" twice).** Rule: cut the first copy out of the clip's source (ffmpeg select/aselect between its word times from edit/plan.json, minus the clip's offset in plan.json.orig; keep the original as Cnn.mp4.dup), place the cut under a cutaway, re-edit, and confirm the `heard` text in auto_report.json has the word once. The speech QC should flag a word said twice in a row.
- **2026-12-11 · A close-up crop that fills the frame with the title needs its own caption zone.** Rule: in caption zones the FIRST match wins, so put a close-up zone (y about 1500, on the food photo below the title) before the general CTA zone.
- **2026-12-11 · Scripts that pick photos must stop if a pick is refused.** Why: the pick gate refused (no full-size view, no written checks) and the script went on to move clips and re-edit with the old photos. Rule: `pick ... --hands "..." --flow "..."` after `view`, and `|| exit 1` on every pick line.
- **2026-12-11 · Speed-ups approved (user: "Yes, build them"), to build 2026-12-12 before the next batch.** Why: 12 videos took 10.5 h, ~4 h of it rework. Build: (1) check each clip with Opus as soon as it lands and re-roll it at once, so each video is edited once; (2) the pack builder adds the locks automatically (EGG LOCK with the count, WATER/LIQUID LOCK on pours, cover-never-changes on held books, REAL-WORLD SCALE LOCK on hand+glass; book close-ups always cropped, never generated); (3) a watchdog: a job log still for 10 min = restart + push alert.
- **2026-12-11 · Redo photos no longer wait for the user (user: "Yes, you pick").** Why: waiting for the OK on the redo photos cost 1 h 13 of a 10.5 h day. Rule: after a redo round the Sonnet helper picks, and Claude goes straight on to the clips. The picks still go on the review page (preselected, round named) and the user gets a push, so they can override afterwards; an override re-rolls only that photo and its clip. The FIRST storyboard round (one character first) is still reviewed by the user.
- **2026-12-11 · The same prompt mistake showed up in all four characters' photos (13 of 15 redos).** Rule (user): for a multi-character batch, make and review ONE character first, fix the prompts from the notes, then make the others. Every ingredient the script names is listed by name in every photo of that step (the tea P7 pot lost the cranberries because the prompt said "the fruit"). Pour shots: the pouring hand holds the bottle/jug BODY and comes from the side edge; the other hand steadies the glass; keep the same glass in every shot (GLASS LOCK). Hero holds-to-lens: 12-15 cm and fill the frame, no empty wall. A camera-inside-the-freezer/fridge shot shows only the inside (no door, no room) unless the user asks.
- **2026-12-08 · Hands glitched in cutaways** (extra or broken hands in P6/P9). Why: hands-only prompts didn't fix the hand count. Rule: every hands-only prompt says "Exactly two hands in the whole picture, both hers, each with five normal fingers; no extra hands, arms or fingers, no other person". Count hands and fingers before picking.
- **2026-12-08 · Fake phone/camera screens painted into photos** (status bar, "00:04", record button, "AI" badge). Why: "iPhone video" wording makes the model draw the UI. Rule: reject any option with on-screen UI, badges or timestamps; never pick it.
- **2026-12-08 · Visible Google sparkle watermark** on every photo from the first Flow account. Why: that account adds it; the second account (an earlier Flow account) doesn't. Rule: check the bottom-right corner of every photo before the storyboard; if the sparkle is there, switch accounts and re-make the photos.
- **2026-12-08 · Hero food shot too far away, dead space above her head** (P1). Why: the composition line let the platter sit at waist height. Rule: in food hero shots she holds a big, loaded platter up close to the lens so the food fills the bottom half of the frame, and her head is near the top edge with zero dead space above it. Check headroom before picking.
- **2026-12-08 · Book too far from the camera** (P4). Rule: in the photo, she holds the book up close to the camera at upper-chest height with both hands, cover filling about a third of the frame and the title readable. In the clip it stays still: never swung or raised toward the lens.
- **2026-12-08 · Wrong book title.** Why: the title was invented from the bracket text. Rule: use the exact product title the user gives (this book: "99 Greek Recipes"); if none is given, ask before generating.
- **2026-12-08 · Batch stopped halfway: useapi.net's free captchas ran out.** Clips 9–13 and every upscale failed with "No captcha provider API keys configured". Why: each photo, clip, re-roll and upscale uses one captcha, and the free allowance was used up during photo re-makes. Rule: before a batch, count what it needs (photos + clips + expected re-rolls + upscales). If the free allowance might not cover it, add a captcha-provider key on useapi.net first (the user adds it; Claude never types keys). Failed items cost nothing; re-run them with `--only` once the key is added.
- **2026-12-08 · Upscale refused the account email** ("Parameter email not supported"). Rule: `/videos/upscale` takes only the clip's id, resolution and async; the id already names the account. Fixed in `flow_api.py`.
- **2026-12-08 · Clip 3 cut off twice at 4 s** (12 words; she stopped at "…freshly grated parm"). Why: the GREEK GRANDMA voice (Gacrux, slow grandma pace) says about 2–2.3 words/s, slower than the master prompt's word bands assume. Rule: for a slow-voiced character, when a line sits at the top of its band (12–13 words → 4 s, 19–20 → 6 s, 25–26 → 8 s), use the next length up; and after one cut-off re-roll, ask to move to the next length instead of re-rolling the same length again. Fixed with a 6 s clip (motion timings stretched to 0–3 s / 3.5–6 s).
- **2026-12-08 · Two `flow_api.py` runs on one job at once lost records** (the upscale record of clips 12–13; the files were fine). Why: both write `flow_api.json`. Rule: never run two `flow_api.py` commands on the same job at the same time; wait for one to finish.
- **2026-12-08 · Peak too hot after loudness** (+1.3 dB in the first render). Why: a limiter inside the big edit graph let peaks through. Rule: master the audio in a separate last pass on the finished file (video copied, audio `aresample=48000,alimiter=limit=0.79:level=disabled`), then measure: about −14 LUFS, true peak ≤ −1.5 dB.
- **2026-12-08 · Long pauses inside a talking clip** (0.44 s and 0.68 s). Rule: shorten such a pause to 0.30 s only where a cutaway starts exactly at the cut, so the picture changes there and there is no jump cut; a pause up to 0.5 s with no cutaway stays (change of thought).
- **2026-12-08 · Glitchy clips: new shots, objects popping up, background changing.** Why: each photo was sent to Omni as an *ingredient* (plus the face photo as a second ingredient), so Omni re-imagined the scene instead of animating the photo. Rule: **one photo → one video**. The picked photo is the clip's FIRST FRAME and the only image sent. `flow_api.py clips` does this by default. Before QC passes, look at a 4 fps sheet of every clip: the room, the objects and the framing must stay those of the photo the whole time, with no new shot inside the clip.
- **2026-12-08 · Wrong voice.** Why: the built-in voice Gacrux was attached to every talking clip. Rule: never attach or prompt a voice; use whatever voice Omni 1.2 gives.
- **2026-12-08 · Sent a small 'mobile' copy of the final.** Rule: deliver only the full-quality final. Never make or send compressed/mobile copies.
- **2026-12-08 · Plastic-looking skin.** Why: the face photo itself was smooth, and everything made from it inherits that. Rule: a cast face photo must show real skin texture (pores, wrinkles, sun spots, uneven tone) in natural light; reject smooth or airbrushed face photos before making anything with them.
- **2026-12-08 · Clips started from a degraded copy of the photo.** Why: `flow_api.py` downloaded each photo's preview (a recompressed 768×1376 JPEG) and uploaded that again as the first frame. Rule: a photo made in Flow is used by its own Flow id, never downloaded and re-uploaded; only a photo dropped in by hand is uploaded. Fixed in `flow_api.py` (`photo_id`).
- **2026-12-08 · Flow's 1080p AI upscale makes skin look plastic.** Why: it etches wrinkles harder over smooth skin and adds a bright halo on edges (headscarf). Rule: compare a face crop of the AI upscale with a plain resize of the 720p clip before choosing; tell the user which looks more natural.
- **2026-12-08 · One stray frame at joins (before "Slice up", at 9 s).** Why: cut times weren't on whole frames, so the picture drifted a frame and showed the clip under a cutaway. Rule: snap every cut and every cutaway start to whole frames; a cutaway that covers a join starts exactly at the join.
- **2026-12-08 · Objects changing or vanishing in clip 4** (the fry in her hand changed; the fry in the dip bowl vanished). Rule: on the 4 fps sheet, follow each object in the photo from start to end; any that changes or vanishes = re-roll.
- **2026-12-08 · Showed a storyboard with dead space above her head (P4) and two bad cutaways** (P5: her hand under the plate looked like a leg; P6: knife/hand glitch). Why: photos were checked for the new rules only, not against the whole log. Rule: before any storyboard, check EVERY photo against the full checklist: headroom (top of headscarf at the top edge), hand count and shape, anything that reads as a body part where it shouldn't be, watermark, on-screen UI. Re-roll failures before showing; never show a storyboard that breaks a logged rule.
- **2026-12-08 · Short jump cut (about 5 frames) before a cutaway where a pause was shortened.** Why: the computed join was about a frame off, and the overlay starts a frame late. Rule: a cutaway that hides a shortened pause starts 3 frames (0.125 s) before the join, inside the silence. After every render, look at every frame (60 fps) around each shortened pause, not 2 frames per cut.
- **2026-12-08 · True peak −0.2 dB after the mastering pass** (limit 0.79). Rule: limiter ceiling 0.66; measure after every render (target about −14 LUFS, true peak ≤ −1.5 dB).
- **2026-12-08 · Captions rendered in Arial and ran off the frame.** Why: with a relative `fontsdir`, libass on Windows did not load the Cove fonts and silently fell back to Arial (wider than Inter Tight / Instrument Serif). Rule: always give `fontsdir` as an absolute path, written `C\:/...` inside the filter, and check the log line `fontselect: (Inter Tight SemiBold ...) -> InterTight-SemiBold` before burning. `cove_subs.py` now also checks each line's pixel width (max 780 px).
- **2026-12-08 · Captions covered the product title** (the book). Rule: look at a caption sheet of the product section before delivering. Move those captions with `COVE_BASE="t0-t1:y,..."` (baseline y in px for captions starting between t0 and t1). Here: over the cover photo (1540) normally, on her chest (985) while the camera pushes in on "99".
- **2026-12-08 · Captions spelled out numbers** ("twenty five", "ninety nine"). Rule: write numbers as the script does (25, 99): merge the spoken-number tokens in the ASR json before `cove_subs.py`.
- **2026-12-08 · Skin still not natural after the new face photo.** Why: three things smoothed it: the Realism Lock told Omni to avoid "hyper-detailed skin" (it read that as "smooth the skin"), Flow's AI upscale, and clip actions that made Omni redraw the face. Rule: the Realism Lock no longer lists "hyper-detailed skin" and says "Keep skin exactly as in the first frame: every wrinkle, pore, sun spot and age mark stays visible in every frame; no smoothing." (changed in Appendix D and the master prompt). No Flow AI upscale by default (see Delivery).
- **2026-12-08 · Kitchen, props and outfit drifting from photo to photo.** Why: every photo was made from the face photo alone, so each one re-imagined the room. Rule: pick one **anchor photo** first (normally the book/CTA shot). Every other photo attaches the face photo AND the anchor (`"attach": ["<face>", "photo N"]`, sent by its Flow id), with a `SCENE REFERENCE:` line after IDENTITY: copy the anchor's kitchen, props, outfit and light, never its pose, framing or camera angle. No chaining photo to photo (errors add up).
- **2026-12-08 · Hands and objects glitching in talking shots** (fries changing, carrots vanishing, a stray carrot). Why: talking clips asked her to cut, dip or lift food while speaking, and Omni redraws objects in moving hands. Rule: in talking shots her hands rest still or hold the prop still (platter, plate, book); no cutting, dipping, lifting or eating. The camera moves instead (push-in, tilt down to the food and back). Every action goes into a hands-only cutaway. **(Changed 2026-12-21 by the user: one simple action while talking is now the main shot; the glitch check and the fallback are in the shot mix.)**


- **2026-12-08 · Captions failed in the batch folder ("fopen failed").** Why: libass opens files with plain fopen, and the batch job's path is over 260 characters. Rule: `auto_edit.py` burns captions from a short temp folder (fonts + .ass copied there). Also: the font check renders up to the first caption (not 0.1 s), the caption ASR cuts at the quietest point when tight pacing leaves no 0.12 s silence, and the loudness gets a measured gain fix before the limiter (one-pass loudnorm landed at −15.3).
- **2026-12-08 · Captions over the book title (Korean).** Why: the book size and height differ per character, so the template's caption zones don't fit everyone. Rule: after every batch edit, look at the CTA at 1 fps; move that character's `captions.zones` (over the cover photo, or above the book while the camera pushes in) and re-run `auto_edit.py`.
- **2026-12-08 · Glitches got through to the user (Korean knife at 0:07, malformed tossing hand at 0:13).** Why: (1) the P8 photo already had a malformed hand reaching in from the top, and the photo check looked at faces and framing, not hands at full size; (2) Omni drifts on action shots after ~2 s (the knife changes shape, the toss smears, coins appear), and clip QC used 180 px thumbnails at 1.5 fps that were too small to see hands or tools, and didn't look at the exact frames the edit uses; (3) fillers took late source times (2.2 s), where drift is worst. The Mexican knife and toss had the same faults. Rules (safeguards): `auto_edit.py` writes `edit\qc_cutaways.jpg` (every frame the edit uses from every cutaway, 6 fps, 270×480) and it is checked frame by frame before anything is sent; storyboard gate checks every cutaway photo at full size for hands, fingers, tools and food shape; fillers use the first ~1.6 s of a clip (src 0.3/1.0/0.6); knife/cutting and tossing are risky cutaways: use them only if the QC sheet is clean, else drop them (`edit.skip`) and reuse a clean cutaway.
- **2026-12-08 · The dead-air cut clipped quiet sounds (Korean "carrot sticks instead" → "carrots since", "spices" → "spice").** Why: breaths were removed as "short, weak, unpitched" sounds, but "st" and "s" are unpitched too; and clip edges were found by voice energy, which misses a soft final "s". Rules: a sound where the transcript starts a word is never removed; clip edges move out over an "s/sh/f/z" hiss when the line starts/ends with one (`hiss_edges`); any script word the final transcript doesn't hear prints "CHECK BY EAR" and is checked before sending.
- **2026-12-08 · Too many overlays in the CTA (Korean).** Rule: from the CTA clip on (`edit.cta_clip`), only pauses over 0.6 s are cut, so the speaker stays on screen.

- **2026-12-08 · The Mexican grandma "jumped" with the overlays.** Why: (1) when an overlay clip ran out of footage, the render showed the speaker underneath for the rest of the overlay (her hook: 1 s of fries, then 3 s of her); (2) the edit cut back to her for only 0.08–0.17 s between two overlays; (3) back-to-back shots of the same clip from different start points. Rules: an overlay never runs past its clip (start earlier; if the clip is still too short, play it up to ~1.6x slower); a gap under 1.2 s between overlays is bridged; the same clip twice in a row becomes one continuous shot.
- **2026-12-08 · A glitched scene was swapped for a shot that didn't match the words (oil pour over "lots of spices").** Rule (user): a glitched scene is **remade**, never covered with another shot. Check its photo at full size first; if the photo has the fault (Korean knife photo cut across, making coins; toss photo had an extra hand), re-roll the photo, then the clip; use only the clean seconds (`src`). Fillers after the recipe steps use only the finished-dish shot (pool [9]), never oven/dipping over unrelated lines.

- **2026-12-08 · The hook overlay was stretched over the whole first sentence (5.5–6.3 s, slowed) without being asked.** Why: the "never run out" fix extended and slowed it. Rule: never change an overlay's length or speed the user didn't ask about; the hook overlay plays at normal speed for as long as its clip lasts (~4 s), then the speaker; pauses after that in clip 1 stay natural (no overlay can hide their cut). Slow-down is only for overlays that must cover a cut.

- **2026-12-09 · Wrong book in the hand.** Why: each video invented a cover from its title ("Traditional Recipes"). Rule: whenever a character holds a book, it is ALWAYS the user's "99 Healthy Swaps" book (`assets/brand/book-99-healthy-swaps.jpg`: black cover, "RICHNESS IN LIFE", gold R logo, gold "99 RECIPES" circle, chicken-tenders photo, VOL. 1). Attach that image to the book photo (`"attach": [face, "photo N" (tight talking photo as scene reference), "99 Healthy Swaps book cover"]`) and describe the cover word for word; never invent a cover or title. The book is large and close to the camera: about half the frame, just below his chin, still in the clip.
- **2026-12-09 · Book shots with dead space above the head** (all 3 anchors). Rule (as Greek rev. 16): the book shot attaches a tight talking photo of the same video as its scene reference, not the other way round; check headroom on the options before picking.
- **2026-12-09 · Generic product where the user wanted the real one** (banana photo 1). Rule: for the store "throw it down" hook, use the real brand the user names (here a real Häagen-Dazs pint; Ben & Jerry's also OK) with its real logo spelled correctly; one product in the hand only.
- **2026-12-09 · Inspo shot not copied** (banana photo 2: a tray in front of the freezer instead of the inspo's camera-inside-the-freezer). Rule: when the user says "follow video", copy the inspo shot's camera POSITION too (inside the freezer looking out, him opening the door and picking the food out), not just the props.
- **2026-12-09 · Small food in a cutaway** (bolognese photo 7: the pan far away). Rule: the food/pan in a cutaway must be big in frame; if the photo shows it small, the clip motion zooms deep into it until the pan fills the frame (or re-make the photo closer).
- **2026-12-09 · Store hook too wide** (Costco photo 1: him small, space above the head, pie off to the side). Rule: in store hooks he stands close to the camera, the product held in the CENTRE of the frame in front of his chest, his face right above it, zero dead space above the head.

- **2026-12-09 · Same filler cutaway 6 times, slowed down** (bolognese: the parmesan shot at every pause, one 5.5 s stretch at 1.42x, past its 2.5 s glitch point). Why: `edit.pool` had one clip. Rule: 3–4 clean cutaways in the pool.
- **2026-12-09 · Upscale and re-roll at the same time lost a take** (banana C01's new take not recorded; bolognese C09 upscaled from the old take). Why: both processes save `flow_api.json`. Rule: never run two flow_api.py commands on the same job at once; check an upscale against its take (frame difference) when in doubt.

- **2026-12-09 · Photos referenced the OLD book shot** (user caught it in Flow: photo 2's second reference was the "Traditional Recipes" book photo). Why: every non-book photo attaches the anchor (photo 4) for outfit/kitchen; when the book changed, the re-made photos (banana P1, P2, Costco P1) were run BEFORE the new book shots to save time, so they attached the old anchor. The old book never appears in them (the reference only carries outfit/kitchen), but it is wrong. Rule: when the anchor changes, re-make and pick the anchor FIRST, then every photo that attaches it; never attach an anchor that is being replaced.

- **2026-12-10 · A new chat didn't know how to reach the VPS** and lost time searching old chats. Why: the SSH command, address and key lived only in the earlier chat, not in this playbook. Rule: VPS access is written in section 15e ("How Claude reaches the VPS"); every new chat reads it there.

- **2026-12-10 · Cutaway photos too far away** (queso 5-8, all sandwich cutaways): the counter, his torso and the room showed, and the food did not fill the screen. Why: "big in the frame" was too soft, and the model drifts to a medium shot. Rule: every cutaway photo carries the FRAMING LOCK: phone 20-30 cm from the food; the container and the food fill at least two-thirds of the frame and bleed off the bottom and both sides; only hands and wrists at the edges; the kitchen is a thin blur at the top; never a wide or medium shot, the whole counter or his torso. Reject any option where the food is not the biggest thing in the picture.
- **2026-12-10 · Bird's-eye hook came out at eye level** (queso photo 1, all 4 options). Why: one "bird's-eye" phrase was outweighed by the hero/face framing block. Rule: when the user asks for top-down or bird's-eye, the prompt opens with "TRUE TOP-DOWN BIRD'S-EYE SHOT", gives the angle (about 80 degrees) and the distance, drops the eye-level hero block, and the pick is rejected unless the camera really looks down.
- **2026-12-10 · Three hands and an impossible hand position got through the pick** (queso photo 6, sandwich photo 12). Rule: count hands on every option at full size and check each hand comes from a real arm in a possible position (a man standing at the counter reaching down); describe where each hand is and what it holds in the prompt.

- **2026-12-10 · The old book photo was attached to every photo AGAIN** (user caught it in Flow: the second reference was the library book shot of Seifu holding the book). Why: to start all photos at once I used the CTA library's `book.png` as the outfit/kitchen anchor instead of following the 2026-12-09 remake rule. Rule (hard): photo 1 of a video attaches ONLY the face photo. Every other photo attaches the face + THIS video's photo 1 (`"attach": ["<face>", "photo 1"]`), nothing else. Never attach a book photo, a library photo, a photo from another video or the last photo made. The book cover image is attached only to a photo that shows the book. Speed never overrides this: make and pick photo 1 first, then the rest.

- **2026-12-10 · Impossible hands, a shape jump and a glitch got through the picks** (sandwich photo 6 hand gripping the blender through the glass; sandwich photo 12 bread round after going into the oven as a tray-shaped sheet; polenta photos 3, 4, 5 arms on the wrong side; polenta photo 10 glitch band). Why: I picked from 384px sheets of four, counting hands instead of tracing arms, and judged each photo alone instead of against the photo before and after. Rule: every pick is checked at full size on its own and goes through the pick gate (see Standing rules).

- **2026-12-10 · Polenta photo 10 and sandwich photo 6 still impossible after the pick gate** (fries: one mitt hand holding a full tray by its far corner while the other arm reaches in from the side; sandwich 6: the old pick was left on the board while I asked about the prompt). Why: the gate checked which side each arm is on, not whether a real person could hold it (weight, reach, grip). Rule: also ask "could I hold this pose with real weight for 4 seconds?" If 2 same-prompt rounds give no possible hands, ask to switch that photo to the one-hand layout (worked first time on sandwich photo 6). Prefer shots where the container rests on the counter and ONE hand does the action from the bottom edge; the other hand rests flat on the counter or is out of frame. Never leave a rejected photo on a board sent to the user: mark it REJECTED.

- **2026-12-10 · Picks reverted by a photo run that was still going** (clips refused: "picked Flow id does not match frames/Fnn.png"). Why: I ran `pick` on a job while a `photos --only N` re-roll was running on the same job; when the re-roll finished it saved the state it had loaded at the start, putting back this morning's picks. The frames/Fnn.png files stayed right, so the never-re-upload guard caught it and no clip used a wrong photo. Fix: `fix_picks.py` restores every pick to the Flow option whose bytes equal Fnn.png. Rule (already in the playbook, broken here): never run two flow_api commands on the same job at once, and `pick` counts. Wait for the run to finish, then pick.

- **2026-12-10 · Bread changed between steps (sandwich photo 13)**: the cutaway that adds cucumber shows sliced seeded loaf bread, while photos 12 and 14 show the baked cottage-cheese flatbread. All 4 options were loaf or naan, because the prompt only said "flatbread half" and photo 13 attaches face + photo 1, so the model never saw the bread. It was caught at clip QC, not at the pick. Rule: every photo that shows a food made earlier in the video names how it looks in words (shape, colour, crust, toppings), the same words in every photo that shows it, and the pick gate compares it with the photo before and after.

- **2026-12-10 · The speech check printed 0% for every clip**: my one-off script `stt12.py` read the qc/Cnn.txt line through `script_lines()` (which needs the prompt's quoted (SAYS) format), so it compared against nothing. Fixed by reading the line text directly; all 17 talking clips then passed. Rule: use `qc_run.py` / `stt_qc.wanted()` for the words a clip must say, never a hand-made parser; a check that fails every clip is checked first, before anything is re-rolled.

- **2026-12-10 · Watch on the wrong wrist in 9 hand photos**: sandwich 8/10, polenta 6/7/8 and queso 7/9/10 had the arms come in from the TOP of the frame with the gold watch on camera-left, which puts it on his RIGHT wrist (and some poses could not be held). Cause: the prompts named the hands but not where the arms enter the frame. Fix: `HP(right, left)` in mkpacks.py writes a first-person HAND LAYOUT block (right forearm from bottom-right, left forearm with the watch from bottom-left, nothing from the top or far side) into every hands photo. All 9 were remade and picked with `--hands`, and their clips re-rolled (new takes `_r2`/`_r3`; auto_edit uses the newest take). Rule: every hands photo uses HP(); at the pick, check which edge each arm comes from and which wrist has the watch, then ask whether a real person could hold that pose with the real weight for 4 s.

- **2026-12-10 · Cue word "blend" matched "blender" (queso 0.2 s flash)**: `auto_edit.py` matched cue words by prefix, so the blend-shot cue started on "In a **blender**" at the start of the line. That covered the cottage-cheese shot after 0.25 s and squeezed the cheddar shot. jumpcheck caught it as a flash. Fix: `at()` and `_wt()` now take the exact word first and fall back to the prefix only when there is none (backup `auto_edit.bak-cueword`). Rule: after every edit, read the `cutaways` list in auto_report.json; two cutaways that overlap, or a shot under 0.5 s that is not on purpose, means a cue is wrong. Fix the cue, not the clip.

- **2026-12-10 · The pack's `hook_text` is not read by any tool**: the sandwich hook text ("I've lost 150lbs+ and still eat sandwiches") sat in pack.json, but auto_edit never draws it. It was added after the edit with `textbox.py` (y_frac 0.785, size 64, top-left 1507 px, under the captions and clear of the face) and overlaid for the hook shot only (0 s to the first cutaway). The version without the hook text is kept as `final/*_nohook.mp4`. The Apple Color Emoji font is NOT on the VPS (only Noto), so textbox.py needs `EMOJI_FONT=tools/TikTokSans.ttf` when the text has no emoji. The user's exact words went on screen with no emoji. Rule: after auto_edit, if the pack has `hook_text`, burn it in the same way and check stills at 0.5/2.5/4.5 s for any clash with captions or the face.

- **2026-12-10 · Many upscales refused by captchas at once**: three jobs upscaling in parallel (4 each) got 403 UNUSUAL_ACTIVITY on about 20 clips (no credits used). Re-running with `--parallel 1` per job finished them all; one clip needed a lone retry after a timeout. Rule (replaced 2026-12-16 by the upscale gate, see above): upscale with `--parallel 1` when more than one job runs at the same time.

- **2026-12-10 · One-frame flashes at cutaway -> talking joins (user: sandwich 0:29, queso 0:22)**: a cutaway ending at {"clip": N, "at": "start"} stopped one frame early, so the last frame of the previous talking clip (tilted down to the counter) flashed between the cutaway and the next talking clip. jumpcheck (shots < 0.4 s) and my 10 fps sheets missed it, and I called the queso spot clean. Fix: those cue ends now get "offset": 0.12 (mkpacks `cue()` adds it; live packs patched, 11 cues). Rule: before delivery, scan EVERY frame of each final (ffmpeg select=gt(scene,0.18), full 60 fps) and look at any two shot changes under 0.12 s apart frame by frame. A run of them is camera motion; a single pair is a flash.

- **2026-12-10 · Dead space after a clip's last word (user: queso 0:30, 0.8 s)**: the ASR stretches the last word ("weight.") into the silence after it, and plain mode trusts that end. Fix: `auto_edit.py` now measures real silence (silencedetect -32 dB, above the clips' background-sound bed of about -35 dB) at each talking clip's start and end AFTER the plain pass, and trims it to JOIN_END/JOIN_IN. My first version sat before the plain pass and used -38 dB, so it never fired: check the log for "edge silence trimmed" lines.

- **2026-12-10 · The good take's Flow id was overwritten by a later re-roll**: flow_api.json kept only the newest take per scene, so sandwich C01_r3 (the clean one) had to be found in flow_list_assets to upscale it. Fix: flow_api now keeps every take's id under clips[n]["takes"]. Pin the chosen take with "take": "rK" in pack.json, and point the state at that take before `upscale`.

- **2026-12-10 · Sandwich hook: one sandwich in each hand (user)**: the hook photo had both sandwiches pressed together in the middle. The photo prompt now says ONE SANDWICH IN EACH HAND with a ~15 cm gap and his shirt visible between them, and the clip prompt says they never touch. Take r2 merged them during the tilt; r3 is clean. The hook text sits mid-page (textbox y_frac 0.50: under his chin, above the captions) for the hook shot only (user).

- **2026-12-10 · Character batch storyboards: the same glitches again (user: Korean/Mexican/Greek sandwich P1 bread not close, P4 free arms, P12 round bread; fries Mexican P8 floating board, Korean P10 free arms; queso photo 1 not like the Greek one)**: root cause 1: I picked options from 240 px option-sheet thumbnails, where extra arms, floating boards and bread shape can't be seen. Root cause 2: the prompts had gaps: no bread-shape lock (except P13), no distance lock on the hook photo, and the POV wording ("his hands") let Nano Banana draw a torso plus extra arms. Fixes: (a) `flow_api.py view JOB N` writes each option at 1080x1920 to `qc/pickview/`, and `pick` now REFUSES unless that view exists and is newer than the option. (b) BREAD lock on sandwich photos 12-15: one rectangular slab about 2 cm thick cut into two SQUARE halves with rounded corners, golden top with parsley and seeds, pale-yellow crumb; NOT round, bagel, bun, pita, naan or sliced loaf. (c) Hook DISTANCE lock: each sandwich 20-25 cm from the lens, as big as the face, filling the lower half; extreme close-up. (d) POV hands: TRUE FIRST-PERSON VIEW, camera at the eyes, face/chest/torso/apron NOT in the picture, both forearms from the BOTTOM edge, exactly two arms and two hands, nothing floats. (e) Queso photo 1 for every character = the Greek design (only the eyes above the bowl, chip lifted). (f) After the picks, an independent full-size check by one subagent per character; 31 more fails were found and re-rolled before the storyboards went back. Rule: never pick from a thumbnail; every pick goes through `view` and an independent full-size check before the user sees it.

- **2026-12-11 · Lost ~1.5 h: the failed-clip re-run script never loaded the API token** (`USEAPI_TOKEN is not set`), and nobody looked until the user asked. Rule: every helper shell script starts with `set -a; source /root/.useapi.env; set +a` and runs Python from `/opt/ugc-venv/bin/python` (system python3 has no numpy); after launching any background script, read its log within 2 minutes to confirm it is really working.
- **2026-12-11 · Xmas book close-ups were generated again instead of cropped** (Opus QC: the Greek tree close-up showed moussaka in a clay dish, the held book shows lasagna). Fixed for all 9 non-Seifu jobs with `/root/book_crops.py`: the close-up photo is a crop of that job's picked book photo, its TOP edge at or below the chin (a visible mouth would move during a voice-over cutaway), upscaled to 720x1280 and dropped in by hand (old Flow options kept under `photos_replaced`). The pack builder must make this crop itself next time instead of a generated close-up prompt.
- **2026-12-11 · Floating measuring cup** (Greek tree C10: the hand sits beside the cup, not gripping it) found by the Opus frame check; re-rolled.
- **2026-12-11 · Book close-ups clipped their title** (Opus QC, 5 videos): the close-up clip prompt said "very slow handheld push-in toward the title", so Omni zoomed until letters fell off the edge. Rule: a book close-up clip holds still (tiny handheld micro-shake only, NO push-in, NO zoom, "the whole title stays inside the frame"). All 12 xmas packs changed.
- **2026-12-11 · Seifu's book close-up read "90 RECIPES" with garbled small text** (Opus QC): the close-up was the whole book photo (`assets/cta/AMERICAN 1/book.png`, face included) animated with a push-in, and Omni re-drew the small badge. The photo itself reads 99. Fix: `assets/cta/AMERICAN 1/book_closeup_crop.png` = crop of book.png below the chin, used as the close-up photo, with the no-push-in motion. Rule: never animate small cover text from far away; crop to the cover first.
- **2026-12-11 · Same-recipe glitches the QC caught** (re-rolled, same prompt): egg yolks duplicating or vanishing in the egg pours (Greek, Mexican, Seifu oats), raw yolks reappearing in a later shot (Seifu oats), a sleeve turning into a bare arm (Korean tree), the toothpick vanishing mid-pour (Mexican tree), a sprig standing on its own before the toothpick (Seifu tree), the held book's cover photo changing between CTA clips (Mexican tea), a pitcher pouring no water (Mexican tea). Rule for next packs: say the egg count in the prompt ("exactly four yolks, none appear or vanish"), and in a hand-held book CTA "the cover photo never changes".
- **2026-12-11 · Edit skipped on 4 videos** because a job that was never edited has no `edit/` folder, so `> edit/auto_edit.log` failed before auto_edit ran. Rule: `mkdir -p JOB/edit` before redirecting into it (`tools/reedit.sh` does).
- **2026-12-11 · QC frame download was slow** (40 MB of 4-fps sheets took 5+ min to reach the laptop). Rule: re-save the sheets at JPEG quality ~72 before downloading (`tools/mkqcgrid.py` sheets are 1350x1506; 270 px per frame stays readable).
- **2026-12-10 · Book close-up showed a different cover from the book photo**: the close-up was a separate generation with no link to the book photo, so the title, cover and spine changed between the two shots. Fix: the close-up frame is now a crop + upscale of the picked book photo's cover (sandwich P17 from P16, polenta P12 from P11, queso P13 from P12), so it is the same book. Rule: a close-up of an object already in a picked photo is cropped from that photo, never generated anew.

- **2026-12-10 · Nano Banana 3 daily quota on the Flow account**: PUBLIC_ERROR_PER_MODEL_DAILY_QUOTA_REACHED midway through the character batch. All 9 packs moved to "imodel": "Nano Banana Pro" (Ultra; retires 2026-12-22). Rule: when NB3 hits the quota, switch the pack to NB Pro and keep going; switch back the next day.

- **2026-12-10 · Round-2 re-rolls copied the OLD photo 1 (34 of 40 failed)**: the re-roll queue started before the new photo 1s were picked, and every photo uses the current photo 1 as its scene reference, so the sandwich re-rolls copied the old round bread (all 16 Korean bread options were bagels). Rule: when photo 1 is re-rolled, pick it BEFORE re-rolling anything else in that video.

- **2026-12-10 · First-person hand shots come out as front views (chin, chest, apron, a third hand)**: even with the TRUE FIRST-PERSON wording, the face photo attached to every shot pulls the model into drawing the person. With the user's OK: a hand shot that still fails is re-made with ONLY photo 1 attached (sleeves, skin tone, kitchen, light) and no IDENTITY block (`/root/pov_noface.py "jobs/<job>" 4,7`; the pack frame gets "pov": true, and `ref_gate` allows photo 1 alone only on a pov frame).

- **2026-12-12 · Fridge shot with the door open AGAIN** (Seifu mousse P11; user: "The fridge door needs to be closed. You made this mistake yesterday."). Why: the 2026-12-11 freezer fix was patched into that day's packs but never into the pack builder, so today's new fridge shot was written from the old "hand reaches in through the open door" template. Rule: a fix the user asks for goes into the BUILDER (`mkpacks_*.py`) the same day, not only into the live packs. Inside-the-fridge/freezer cutaways: the door is SHUT, no doorway, kitchen, room or hand; the container already sits on the shelf, close to the lens.
- **2026-12-12 · Hero objects too far away again** (mousse P1-P3 tofu/mousse bowl, pea P3/P4 jar, pepper P2/P5 tray; user: "closer", "larger", "no deadspace above head"). Rule (builder): any object held or standing in front of a talking character is 15-20 cm (held) or 20-25 cm (on the counter) from the lens, fills the lower half and bleeds off the bottom and side edges (CLOSE-UP / FOREGROUND LOCK), plus a HEADROOM LOCK on every talking photo. Jar cutaways: the phone 10-12 cm above the jar so its opening fills the frame.
- **2026-12-12 · Tray count changed between shots** (pepper P8 showed 16 halves, P9/P13 other counts; the script says eight). Rule: every tray shot is top-down with the WHOLE tray in frame and a COUNT LOCK copied word for word (exactly eight halves, two rows of four, red/yellow/orange, no green).
- **2026-12-12 · Hook angle not copied from the reference** (pepper P1; user: "Look at the inspo opening hook angle"). Rule: when a reference video is given, photo 1 copies its opening angle (here: phone low at the tray edge, he leans in over the tray pressing the beef), unless the script's bracket says otherwise.

- **2026-12-12 · Mexican headroom from the banners AGAIN + green/shredded peppers** (helper QC: 12-20% empty space above her head on mousse P1, pea P1/P3/P4, pepper P4; oven shots with green halves and shredded cheese). Why: the 2026-12-11 papel-picado fix ("behind her at shoulder height, never above her head") was again only in that day's packs, not in `CHARS` in the builder. Fixed in the builder; pepper BAKED and the oven put-in shot now carry a COLOUR LOCK (red/yellow/orange, never green) and "one square cheddar slice, never shredded". Rule restated: every fix lands in the builder the same day.

- **2026-12-12 · "Closer" in text is ignored by the image model** (Seifu round 3, Opus QC: 8 of 11 failed; bowls/jars still 17-44% of the frame, 6-16% wall above the head, the pepper hook at eye level). Rule: after ONE failed text fix, stop rewording; attach a picture: the user-approved shot with the wanted framing (same character: any approved photo; other characters: talking shots only) or a still from the inspo video with the creator's face blurred (`batches/<date>-refs/inspo_*.png`). `compref_1212.py` `SEIFU_COMP` map; the gate allows only those two sources.

- **2026-12-12 · Clip QC findings (Opus, after the photos were picked):** (1) mousse: the two tofu blocks became cubes/crumbs in steps 6-8 in all 4 videos -> TOFU LOCK + face/master/previous chaining; (2) pepper: the pickles step (P11) was not chained, so the layout changed after the oven in 3 of 4 videos -> CHAIN now 8..13 without gaps (11 continues 10). Rule: EVERY step of a sequence is chained, including the step after a cooking change (bake, chill, blend); the state may change, the layout and count may not.

- **2026-12-12 · Drift in chained steps (Greek mousse P6-P8):** even with face + master + previous attached, the image model slid back to a generic grey counter and young hands. What fixed it in one round: end the prompt with "Copy the third attached image almost exactly (same camera position, same surface, same clothes, same hands); only change the action: ...". Use this sentence on every chained step.

- **2026-12-12 · A background starter that never started (lost ~15 min):** `ssh '... cat > script && chmod +x script && setsid nohup script &' < local.sh` puts the WHOLE && chain in the background, so `cat` reads /dev/null and writes an EMPTY script, which then exits at once; the waiting loop only watched for the "done" line. Rule: write the file in one ssh call, start it in a second call, and in that same call check `pgrep -af <name>` shows it running. Every wait loop also checks that the process it waits on is still alive.
- **2026-12-12 · Hyphenated cue words never matched (mousse cutaway dropped):** cue "high-protein" vs STT "high protein". auto_edit.at()/_wt() now strip the hyphen and fall back to the first part (backup auto_edit.py.bak-hyphen).
- **2026-12-12 · Persistent camera pull-back (Seifu pea C20, 4 re-rolls):** after 2 failed re-rolls, trim the clip to its clean first part (ffmpeg -t) as the newest take instead of re-rolling again.

- **2026-12-12 · Edit ASR missed a whole opening sentence (Korean pea C06 'It's definitely a spoon salad'):** the per-clip STT check heard it, but the joined-audio ASR inside auto_edit did not, so the head trim (line ~275, tighten to first word) cut it off. Check by ear catches it as script_words_not_heard. Fix: add the missing words (clip, t = seg0 + local time) to edit/cache/plan_<newest>.json and re-run; the cache then hits. Rule: any script_words_not_heard that is not a hyphen/number spelling = a dropped line, fix before delivery.

- **2026-12-14 · Hook framing and real packaging (Seifu cauliflower P1, soup P1/P12; user: "Take a look at the inspo video. This framing doesn't match it" / "It needs to have real packaging").** Why: the hook prompts described the shot in words only (the photos came out at chest height, item small), and the soup pouch was written as "plain, no brand name", against the REAL LOGOS rule. Rule: when the script follows a reference video, its hook photo attaches the reference hook still (face + caption text blurred, `batches/<date>-refs/inspo_*.png`) as the composition reference from the FIRST round, not after a redo; EXCEPT when the hook object must be bigger/closer than in the reference ("falling out of the screen"): the still pins the object to its own size (Seifu cauliflower rounds 2-3), so drop the still and describe the forced perspective in words (object pressed at the lens, ~70% of frame width, cut off by an edge, wide-angle bulge; no real-world scale lock), which worked in round 4; any packaged product the script or reference shows is the real product with its real label (named in the prompt + a reference still), never "plain" or "unbranded", in master mode too.

- **2026-12-14 · Separate review boards (user: "why are my videos and my editor videos on one board?" → "Yes, separate boards").** Why: every chat published to the one "Storyboard review" page, so the owner's and the editor's batches crowded each other and shared one 256 MB cap. Rule: one board per person, slug in `KIT_REVIEW_BOARD` (server env, not the repo); see 13b.

- **2026-12-21 · New face photos for Mexican Grandma, Greek Grandma and Korean Chef, from the 2026-12-22 batch on (user: "Copy these exact files for the server to use for tomorrow").** The exact files wait on the owner's server in `batches/cast-2026-12-22/` (`mexican-grandma.jpg`, `greek-grandma.jpg`, `korean-chef.jpg`). BEFORE making the first photo of the next batch: keep each old file as `assets/cast/<name>_old-2026-12-21.jpg`, copy the new one over `assets/cast/<name>.jpg`, compare the sha256, and view it. Videos dated 2026-12-21 keep the old faces, photo redos included. **Only the face changes (user: "Only the face"):** clothes, jewellery and kitchen stay as in each character's current preset; the prompt says to take only the face, hair and skin from the photo and ignores its clothes (white jacket, black embroidered top) and the gold cross necklaces. Check this on the first photos.
- **2026-12-22 · Repeat of the 2026-12-21 rule: the words check was skipped on both Jiyu videos (user: "why does the script not match what i sent in?").** Jiyu Man C25 said "only have only have" (stt.txt marked it OK on coverage alone), and in Jiyu Woman the edit cut "Number" off "Number 4" because the whole-video ASR missed that word, so the head trim went to "4". Rule: before FINAL, diff the finished video's heard words (`edit/auto_report.json` "heard") against the script line by line and read every non-number difference; a missing first word = `edit.start_at`, a doubled word = make the clip again. Never treat "OK" in stt.txt as a words check.
- **2026-12-21 · A line was said twice inside one clip (American 10: "with a Christmas discount with a Christmas discount").** Found in the finished edit, not in the picture sheets. Rule: for EVERY finished edit compare the spoken words of each clip (`edit/plan.json` words) with its script line; a doubled or missing word = cut it with `edit.end_at` / `start_at` or make the clip again. Never pass a video on pictures alone.
- **2026-12-21 · Dead space, measured before the render.** Measure each talking clip's real speech end (voice band, last 0.05 s above -42 dB) before the first render and set `edit.end_at` = that + 0.1 s when the clip runs on; reset `end_at` after a re-roll. A pause over 0.5 s inside a sentence = make the clip again with "says the whole line once, in one flowing breath, no pause"; if it still pauses, take the commas out of the Line. A softly spoken last word ("first") is not silence: check the loudness.
- **2026-12-21 · Egg shot grew a fifth yolk three times.** The hand and shell covered part of the batter, so the clip invented an egg under it. Rule: in a counting shot every counted thing is fully visible in the photo (nothing behind a hand), then only the camera moves.
- **2026-12-22 · Round-3 photos sat unchecked ~45 min and 2 h before that; then 7 photos lost their Flow ids (Jiyu man).** Why: Claude used a home-made ssh watcher instead of `kit watchdog`; it dropped and nobody noticed (user: "i have a watcher in place for things like this"). Then two `mkphotos` runs on the SAME job at once (8-14 and 15-20) each rewrote flow_api.json, so photos 8-14 had files but no ids (no view, no pick, no clips). Rules: (1) start the 15-min `kit watchdog` pass + `bin/credits --loop 10` at the FIRST photo run of a batch, never a private watcher; QC a round the moment it lands. (2) Never run two mkphotos/clips runs on one job at once: one run per job, split lanes by JOB, not by photo range. (3) Recovery: GET /assets/media/<email>, take the IMAGE items made in that run window (createTime is UTC; the server clock is CET), download each and match it to frames/F<n>_<k>.png by pixel distance (exact = 0), write the ids back to flow_api.json (backup first). (4) `bin/pickit` re-makes the view on every call, so the 90 s view gate always refuses it: make the views, open them, wait 90 s, then call `flow_api.py pick` with the same written checks and confirm F<n>.png == F<n>_<k>.png.
- **2026-12-22 · Jiyu skincare ads (user: "use the Jiyu man and a Jiyu woman ... The product, when they are talking about Jiyu, is the one in this folder").** New presets JIYU MAN / JIYU WOMAN (cast table), product photo `assets/brand/jiyu-toner-pads.png` (from the user's .avif). These scripts arrive WITH their own CTA (Amazon + profile link + "comment GLOW"), so the recipe CTA is not added and no book or dish is held. Builder: `/root/mkpacks_1222_jiyu.py` (talking-head shots, checkout hook with a cashier: the hook photos chain to the two-shot photo 1, the kitchen photos chain to the table shot). `ref_gate` now also allows an attach label `product <name>` whose file is in `assets/brand/` (the `_pro` product photos of section 7 / Ingredients); every other rule of the gate is unchanged. Competitor products the script names (real brands, shown with a red X card next to the dupe with a green tick) are built from the PROMPT TEXT only, named and described as the real product (user 2026-12-22: "you build them from the prompt itself"); only the main product (Jiyu) is attached as a photo.
- **2026-12-22 · STOP 1 notes, Jiyu (owner: P3 "The ID face doesnt look like him"; "for Jiyu woman the product holdig should be closer to cmaera").** Why: the licence prompt never said whose photo is on the card, and held products sat at chest height, small in the frame. Rule: any shot showing an ID card face carries an ID LIKENESS line (the card photo is the same person as the attached face reference: face, hair, glasses); zoom into the card at the pick and reject a stranger's face. Product-holding talking shots hold the product well forward, about 20-25 cm from the lens, at least a third of the frame width, label readable (builder line PRODUCT CLOSE TO THE CAMERA).
- **2026-12-22 (newest) · Low Flow credits: alert the owner at 2,000 (user: "Whenever you're down to 2,000 credits, send me a notification of the email, and I can get it refilled").** `bin/credits` shows the credits left on every account (LOW = 2,000 or less). Run it before the first photo of every batch and keep `bin/credits --loop 10` running in the background for the whole batch (it ends with NEW_LOW when an account drops to the limit; start it again after the alert). At LOW: push notification at once with that account's email and the credits left, the same in chat, and move its waiting work to another account. The email goes only to the owner, never into the repo. Why: account C went from 23,655 to 11 credits on 2026-12-21, far more than our clips used, and nobody was told until the evening. A sudden drop our own clips don't explain is reported too.
- **2026-12-22 · The one-at-a-time pace was a remedy for ONE flagged account and became the default for all (user: "we did like 12 videos in like 4 hours. And it seems like we're not learning from our mistakes").** Measured: 2026-12-12 = 12 videos in 5 h 40, 2026-12-14 = 15 videos in 5 h 35, on 2 accounts with up to 4 requests at once (peak 190 clips an hour); 2026-12-21 = 16 videos in about 11 h on 3 accounts, one request at a time each (peak 78 clips an hour). The 2026-12-21 videos were also 70 s instead of 45 s, with 302 photos instead of 181. Rule: slow mode belongs only to an account that was refused, and only that day. Every healthy account starts the day with 2 lines at once (two `lane.py` queues on the same account, never the same video in both), goes to 3 after an hour without a refusal or clip quota, never above 4, and drops back to 1 at the first refusal. Work is shared evenly over all accounts with credits from the first minute. Report the clips per hour next to these numbers at every speed check. Every check stays.
- **2026-12-22 · A note on a video that is also marked "Looks good" was missed (Greek Grandma banana: the held banana had no stem, then grew one in the water).** Rule: a video with an open note is never done, whatever else is ticked; list every note before saying the fixes are finished. Before a banana (or any fruit) clip is made, its photo must show the stem clearly on every one; a stub grows into a stem in the clip. Fix that worked: remake the same photo with only the stem changed, and keep the held banana above the water.
- **2026-12-22 · Posting spacing (user: "one now, then space it out for 3 hours"):** after approval one video per character goes out at once, the next ones 3 hours apart.
- **2026-12-21 · Reassess the speed all day (user: "Throughout the day, you need to assess the current speed, the current estimated times of finishing, and reassess if there's anything that you can do to speed this up").** At every progress check (about every 15 min while a batch runs): (1) measure the real minutes per clip on every account and per render, and the work left on each; (2) work out when each account and each video finishes, in the owner's own clock; (3) look for idle capacity and use it at once: an account that ends well before another takes over part of its clips; a finished video waits for no other video before its render; all four render slots are filled (2 on the render server + 2 on this server; `bin/finalize` picks a free slot by itself, so start one process per ready video, never a one-after-the-other loop); re-made clips go first. (4) Tell the owner in one line when the finish time moves by more than about 10 min, and why. Checks are never shortened for speed. Found the first time: this server stood idle while 5 videos waited for the 2 slots of the render server.
- **2026-12-21 · One video can be split over two accounts, clip by clip.** Copy only the photos those clips use (`M <slug> <photo> FLOW_ACCOUNT_x` lines, a clip's photo is its `image` field), then move the clip lines to the other lane. A copy costs the giving account about 35 s, a clip about 95 s, so it pays when one account has over about 10 more clips left than another. Do it early.
- **2026-12-21 · Speed-ups are Claude's own call (user: "you always have the choice to act on things to speed it up, as long as it doesn't mess with the quality").** Do them without asking and tell the owner in one line afterwards: for example moving clips to one of the owner's own Flow accounts that has nothing to do, or reordering the queues. Never at the cost of quality: every photo, clip and edit check stays, `ref_gate` is never bypassed, a move uses only Google's own 2K file (`tools/move2k.py`), and each account keeps one request at a time. The two stops (photos, finished videos), posting, and anything that costs extra money still need the owner's yes.
- **2026-12-21 (later; replaces the wait-for-the-owner part of the next line) · Paused account: tell the owner at once, then test it again and go on without waiting for an answer (user: "dont wait for me on these things, go ahead").** Lanes run with `--rest 1800`. A clip quota (USER_QUOTA_REACHED) is Google's temporary limit, not credits (22,000+ were left on each account): photos go on, clips try again after 35 min, gap 45 s. Measured: one account stopped after 12 clips, another after 38; both made clips again at the first test (one hour and two hours later). Moving videos to another account: see the speed-up rule in the line above.
- **2026-12-21 · A refused Flow account stops and the owner decides (user: "if it pauses today, let me know. Don't wait, don't stop and wait for 3 hours. I will decide what to do").** Why: `lane.py` rested 3 hours by itself after a refusal and nobody was told. Rule: a refusal ends ONLY that account's lane at once (`lane.py` default `--rest 0`); Claude tells the owner straight away (push notification: which account, what is left on it) and the other accounts keep working. No rest, no retry and no moving of its videos without the owner's word. Replaces the 2026-12-19/20 "rest 3 hours and go on" default; `--rest N` only when the owner asks for it.

### 2026-12-09 key takeaways (read first)
1. **Plan every line before generating** (shot plan, tools/OMNI_MULTISHOT.md Part A): every spoken line gets its own matching action shot; clip length = the time its words take. Missing shots (salt, vanilla, dates, milk pour) caused most of today's redos.
2. **Never cut while he is on camera.** Silences are cut only under an overlay (Filmora rule: >0.5 s, keep 0.1 s each side). Two takes of the same photo never meet on camera: cover the join (CTA joins = the character's book close-up from the library).
3. **Shot to shot, like the user's manual edit:** no talking-shot slivers under 0.6 s, frame-exact joins, no freezes (never hold a last frame), no fillers or random overlays, no dissolves, no zoom steps.
4. **Overlays sit on their own words** and in recipe order; cutaway footage starts at 0.3 s (skip the still first frames).
5. **Automatic gate before delivery:** tools/jumpcheck.py at 60 fps must report 0 FLASHES and 0 FREEZES; auto_edit must print no UNCOVERED SAME-PHOTO JOIN. 4 fps sheets and reviewer agents alone are not enough.
6. **Photo remakes:** attach face + this video's book image + this video's first photo; never the last photo; keep the hero framing block; when the anchor/book shot changes, make it FIRST.
7. **Reusable per character:** CTA clips and the book close-up (assets/cta/<PRESET>/); always the 99 Healthy Swaps book.
8. **Ask the user before any editing-style decision.**
9. **Speed:** more Flow accounts run videos in parallel (~50-60 min generation per video per account; 18 videos ~5-6 h on 4 accounts). Never run two flow_api commands on the same job at once.
10. **2026-12-10:** test multi-shot Omni clips (OMNI_MULTISHOT.md Part B) on 2-3 cuts of one video vs the current method; keep the winner and record it here.

### Standing rules (always apply)
- **Pick gate (enforced in code, user 2026-12-10):** `flow_api.py pick JOB N OPT --hands "..." --flow "..."` refuses without both written checks and stores them in state. HANDS: trace each arm from the frame edge to the hand. POV shot = arms from the bottom, watch hand (his LEFT) on the left. Facing the camera = arms from the top, watch hand on camera-right. Reject crossed arms, an arm entering from the far side in a POV shot, a hand through glass, 3+ hands, bent fingers. FLOW: compare with the photos before and after: same food shape (a tray bake stays tray-shaped), same pan/bowl/board, same cooking stage; no glitch, seam, hard edge or pasted area. Check at full size (opts.py width 700+), never from the 384px sheet alone.
- **Reference gate (enforced in code, user 2026-12-10: "I already told you this yesterday, how do we safeguard this?"):** `flow_api.py photos` runs `ref_gate()` before sending anything and stops with REFERENCE GATE FAILED if any photo breaks the rule: photo 1 = face only; every other photo = face + this video's `photo 1`; the book cover only on a photo that shows the book; nothing from `assets/cta/` or another job; no other photo of the job (no chaining). Never bypass or edit the gate to make a pack pass: fix the pack. Also enforced: a photo made in Flow is always sent by its own Flow id; if the id does not match, `flow_api.py` stops ("never re-upload a Flow photo") instead of downloading and re-uploading it.
- **Shot plan first (user 2026-12-09, from the Veo Omni Master Prompt):** before any photo or clip, every script line gets a row in pack `shotplan[]` (trigger word, action, object state, container, hand, camera, before/after, clip length, hard locks) - see tools/OMNI_MULTISHOT.md Part A. Hard locks go word for word into the clip prompts. Multi-shot Omni clips (Part B) are ON TEST from 2026-12-10: compare against the current method before switching.
- **Never freeze a shot (user 2026-12-09):** a cutaway is slowed at most ~1.3x; if its footage runs out with 0.6 s+ of the line left, the edit goes back to the talking shot (a clean cut) instead of holding the last frame. jumpcheck.py also reports FREEZES (picture still >= 0.3 s) - must be empty. Root fix for next batches: make each cutaway as long as the words it covers (4 s clip for ~3 s of words; 6-8 s clip for longer lines), planned from the script timing before generating.
- **Shot to shot, no slivers (user rule 2026-12-09, from the user's manual edit):** cuts go straight from one shot to the next. A talking shot may never show for under 0.6 s between or around overlays (the overlay before holds or the next starts on the cut). Overlay windows are frame-exact (footage starts 3 frames early, window opens 1 frame early). jumpcheck.py now samples at 60 fps and reports FLASHES; any flash = must fix before delivery.
- **No jumps, ever (user rule 2026-12-09, final):** never cut while he is on camera. (1) Every script line has its own matching action shot, planned in the pack BEFORE any clip is made (read the script line by line: "pinch of salt" = a salt shot, "vanilla" = a vanilla shot). (2) Silences are cut only under an overlay (Filmora-style rule: >0.5 s, 0.1 s kept each side), never on camera. (3) Two takes of the same photo never meet on camera: an overlay sits on one side of every such join (auto_edit prints `UNCOVERED SAME-PHOTO JOIN`; fix every one before rendering). (4) The CTA joins are covered by the character's book close-up (library: assets/cta/<PRESET>/book_closeup_1080p.mp4; AMERICAN 1 made 2026-12-09). (5) Cutaway overlays start at 0.3 s (the first frames are the still photo). (6) No dissolves, no zoom steps, no filler/random overlays unless the user asks. (7) Before delivery run tools/jumpcheck.py on the final (frame-by-frame spike detector): unplanned = must fix. (8) Ask the user before changing an editing style decision.
- **Edit = plain (user rule 2026-12-09, overrides the 2026-12-08 pause-cutting pacing):** pack `edit.plain: true`. Every clip plays whole: NO cuts inside a clip, NO filler/pool overlays, ever. Overlays go ONLY on the words they show (pack `edit.cuts` cue words). Tight pacing comes only from trimming dead space at each clip's start and end. Captions centred everywhere, EXCEPT the call to action (user, 2026-12-11: "move them off the title just a bit"): from 2.5 s before the first CTA clip to the end, if chest height touches the held book's title, the captions move to the nearest height above or below it, measured per video from the CTA clips (since 2026-12-20 chest height normally sits just above the title, so most videos need no zone) (pack `captions.zones`: one zone, `start` = first CTA clip with offset -2.5, `end` = "end", `y` = line-1 baseline; default 1040 of 1920; the caption block runs from y-55 to y+75, so keep ~40 px clear of the title).
- **Remaking a photo (user rule 2026-12-09):** attach the face (master image) + the CURRENT video's book image + the current video's FIRST photo. Never attach the last photo made in the video (chaining photo to photo is where quality deteriorates). Keep the kit's hero framing block when rewriting a composition (the 2026-12-09 remakes of banana P1/P2 and Costco P1 lost it and came out softer and wider; shipped as is by the user's choice).
- **CTA: Claude adds it, the user never sends it (user rule 2026-12-19; final wording from the user 2026-12-22, Hawaii version).** Scripts arrive WITHOUT a call to action. Identify the character and add this ending after the last script line of every video, word for word, changing only `<long-life line>` and `<word>`:
  1. "`<long-life line>`"
  2. "And that's exactly what my cookbook is built around, 99 of these `<word>` recipes for you to try." (the user wrote "And exactly what"; "that's" added for grammar)
  3. "You can find it by clicking the link on my profile page with a Christmas discount."
  4. "Comment yes for more recipes like this, and follow so you don't miss the next one."

  Long-life lines: AMERICAN 2 "Hawaii has one of the longest life expectancies in America because of simple, real food like this." · AMERICAN 10 / AMERICAN 1 "Some Caribbean islands have a life expectancy over 80 because of simple, real food like this." (never "the Caribbean islands") · KOREAN CHEF "Korea has one of the longest life expectancies in the world because of simple, real food like this." · GREEK GRANDMA "On the Greek island of Ikaria, one in three people reaches 90 because of simple, real food like this." · JAPANESE GRANDMA "This is why people live to 100 in Japan because of simple, real food like this." (user wording 2026-12-22) · MEXICAN GRANDMA "In Mexico, so many of our grandparents live into their 90s on simple, real food like this." (user choice 2026-12-22; the "doubled ... because of food" form would be false). Older endings (2026-12-19, 2026-12-21, the "You know...?" version) are NOT used.

  | Character | `<word>` in line 2 | Their place in "In <place>, we..." lines |
  |---|---|---|
  | AMERICAN 1 (Seifu) | Caribbean | the Caribbean |
  | AMERICAN 10 | Caribbean | the Caribbean |
  | AMERICAN 2 | Hawaiian | Hawaii |
  | AMERICAN 3 | old school (no place chosen yet) | ask |
  | GREEK GRANDMA | Greek | Greece |
  | MEXICAN GRANDMA | Mexican | Mexico |
  | KOREAN CHEF | Korean | Korea |
  | JAPANESE GRANDMA | Japanese | Japan |

  - Visual (owner 2026-12-22, default): the character holds the FINISHED dish up at the lens and says the CTA: two dish photos (whole dish / one served plate), lines 1 + 3 on the first, 2 + 4 on the second; no iPad, no book (Mistakes log 2026-12-22).
  - The word follows the CHARACTER, not the script's hook or dish (AMERICAN 2 says "Hawaiian" even when the hook is "Michelin chefs will never tell you").
  - If a script does arrive with a CTA, the user's message wins; if it is only an old copy with another cuisine word ("Japanese"), swap the word.
  - Line 3 says "Christmas discount": when the season is over, ask the user once what replaces it, then update this rule.
  - A character not in the table: ask for their place once, then add the row here.
  - Reuse: QC-passed CTA clips are reused only when the line matches word for word. AMERICAN 1's old "old school" line 2 no longer matches and is re-made once.
  - **One copy for the pack builder (owner 2026-12-23):** the 4 CTA lines of every character, cookbook and remedy, are in `assets/cast/presets.json` `cta` (caption words in `cta_words`, place words in `pack.nat`); `tools/mkpacks.py` uses only those and refuses a character without them. Change a CTA in presets.json and in this rule in the same `kit save`.
- **CTA for remedy books: GEORGIAN MAN, SARDINIAN MAN, JAPANESE MAN (user wording 2026-12-23; "book" not "ebook", owner 2026-12-24: "keep it as book for all CTAs, remedy CTAs").** These three sell a remedy book (99 remedies), not the cookbook, so the cookbook ending above is NOT used for them. Add this ending after the last script line, word for word, changing only `<long-life line>` and `<word>`:
  1. "`<long-life line>`"
  2. "And that's exactly what my book is built around, 99 of these `<word>` remedies for you to try."
  3. "You can find it by clicking the blue link on my profile page with a Christmas discount."
  4. "Comment yes for more remedies like this, and follow so you don't miss the next one."

  | Character | `<long-life line>` | `<word>` in line 2 | Their place |
  |---|---|---|---|
  | GEORGIAN MAN | "In the mountains of Georgia, so many of our elders live well past 80 on simple, old remedies like this." | Georgian | Georgia (the country) |
  | SARDINIAN MAN | "In the mountains of Sardinia, so many of our elders live to 100 on simple, old remedies like this." | Sardinian | Sardinia |
  | JAPANESE MAN | "In the villages of Japan, so many of our elders live to 100 on simple, old remedies like this." | Japanese | Japan |

  - Georgia stays at "well past 80", never "to 100": the country average is in the low 70s; only its mountain elders are known for long life. Sardinia (Blue Zone) and Japan (about 100,000 people aged 100+) hold "to 100".
  - Line 3 "Christmas discount" follows the same season rule as the cookbook CTA. Visual, captions and reuse rules are the same as above. Outfit, background and look locks are in `assets/cast/presets.json`; the held prop (bottle, mortar, teapot) follows each script's remedy.
- **CTA for the skincare book: CLAIRE, JOON, NAOMI (owner wording 2026-12-24).** These three sell a skincare book (99 skincare secrets) to the over-40 audience, so neither the cookbook nor the remedy ending is used. Add this ending after the last script line, word for word (the 4 lines are also in `assets/cast/presets.json` `cta`):
  - CLAIRE: "In France, women are famous for ageing gracefully with simple skincare tips like this." / "And that's exactly what my book is built around, 99 of these French skincare secrets for you to try." / L3 / L4
  - JOON: "In Korea, this is one of our secrets to getting glass skin, using simple daily rituals like this." / "And that's exactly what my book is built around, 99 of these Korean skincare secrets for you to try." / L3 / L4
  - NAOMI: "Black don't crack, and simple rituals like this are why." / "My book has 99 more Black skincare secrets just like it." / L3 / L4 (owner picked the short version: the longer "There's a reason they say..." form was "a bit clunky")
  - L3 = "You can find it by clicking the blue link on my profile page with a discount." (no "Christmas": owner 2026-12-24 "Christmas is over by now"). L4 = "Comment yes for more skincare tips like this, and follow so you don't miss the next one."
  - Hooks: a script's "In [COUNTRY]" becomes "In France" (CLAIRE) / "In Korea" (JOON). NAOMI's hook names the audience, not a country: "Black people will never tell you this is how we use baby oil." (owner 2026-12-24: "the aim of it is aiming at people that are Black ... we might as well just target them"). Scripts stay word for word otherwise.
  - Look: real skin at their age (fine lines, pores, freckles), never smoothed or airbrushed; locks in presets.json `look`. Props are plain unbranded bottles (no real baby-oil brand unless the owner asks).
  - Not buildable yet: these presets have no `pack`, so `tools/mkpacks.py` refuses them until a skincare pack mode (bathroom/clinic wording in place of the kitchen) is added, the same way remedy mode was.
- **Reusable CTA clips per character (user rule 2026-12-09; the lines are now the 4 in the rule above):** the CTA lines are the same in every script, so each preset's 3 book clips are made and glitch-checked ONCE and reused. New video with a preset that has a library: `python tools/cta_lib.py use "<PRESET>" "jobs/<job>" <cta clip numbers>` (refuses any line that differs by a word), then make only the other clips with the `--only` list it prints. First video with a new preset: make its CTA clips as usual, QC them, then `python tools/cta_lib.py save "<PRESET>" "jobs/<job>" <numbers>`. Library: `assets/cta/<PRESET>/`. `list` shows which presets have one.
- **Speed (user, 2026-12-09):** more Flow accounts on useapi.net (Google's captcha throttles one account under load). Decide 1080p before the clips and upscale only after every re-roll is done, never at the same time as a re-roll (both write `flow_api.json`; one overwrote the other). `auto_edit.py --hd` uses the 1080p takes and falls back to the 720p take for any clip Flow refuses to upscale.
- **Filler pool:** give the edit 3–4 cutaways that pass QC for their whole length (`edit.pool`), never one: a one-clip pool is reused at every pause and stretched into slow motion past its glitch point.
- **The book (user rule 2026-12-09):** any time a character holds a book it is the "99 Healthy Swaps" book (`assets/brand/book-99-healthy-swaps.jpg`, attached to the photo), large and close to the camera, about half the frame. Never an invented cover or title.
- **Tight pacing (all characters):** match the user's reference `3.mp4` (no pause over ~0.3 s, median 0.16 s). Pauses at clip joins are trimmed to 0.16 s (0.20 s after . ? !); any pause over 0.25 s inside a talking clip is cut to 0.18 s under a cutaway that starts 3 frames early (never a visible jump cut). `auto_edit.py` does this by itself and reports any pause over 0.3 s left.
- **Speed (user rule 2026-12-08):** one job should take about an hour, not three.
  - Photos and clips run 4 at a time (`--parallel 4`, the default).
  - Make 4 options per photo, so one round is enough.
  - A captcha refusal ("unusual activity", nothing charged) is retried once automatically.
  - Check every photo against the whole checklist before the storyboard, so the user sees it once.
  - After the storyboard OK, go straight through clips, 4 fps check, re-rolls, edit and QC without stopping; only stop for a real decision.
  - Lines over ~16 words for a slow voice: use the next length up from the start, not after a cut-off.
- **Voice:** Omni 1.2 picks the voice itself. Never attach a voice reference and never prompt a specific voice (user rule 2026-12-08).
- **Smooth edits:** cut only at real shot changes. No jump cuts inside one continuous shot.
- **Book / product reveals:** the character already holds it naturally (photo: up close at upper chest, cover readable). Never animate it swinging or rising up into the lens, and never stand it on the counter with a face peeking behind it; that looks fake.
- **No re-generating without OK:** never re-generate a reworded prompt without the user's OK. Show the changed prompt first.
- **Short clips:** a talking line with two sentences becomes two clips, split at the full stop (same photo for both), so each clip is short and the join sits under a cutaway. Don't split when one half would be under the master prompt's shortest band.
- **Anchor photo:** one anchor photo per job; every other photo attaches the face photo + the anchor (see Mistakes log).
- **Talking shots show ONE simple action (user, 2026-12-21: talking while preparing is the main shot, see the shot mix under "Reference pacing and framing"; widens the 2026-12-14 rule):** pour, sprinkle, stir, drop in, lift a spoonful, scoop, plate, hold the food to the lens, a cheese pull; slow and below the face. Anything fiddly (cutting, rolling, cracking eggs) stays in a hands-only overlay. The hand still gets the full HANDS check at the pick.
- **Every revision gets logged here:** every revision the user asks for goes into the Mistakes log above (as a rule) and into the Revision history below, in the same session. Nothing is kept anywhere else.

- **Two Flow accounts (user added Flow account B 2026-12-11; default in /root/.useapi.env stays Flow account A):** split the work by running jobs with USEAPI_EMAIL=<account> per process. A Flow media id names its account (email:<hex>), so a photo can only be used on the account that made it: run_clip now sends the email decoded from the picked photo id (id_email), so each clip runs on its own photo's account automatically (backup tools/flow_api.py.bak-2acct). Spread new photo jobs across both accounts; each has its own daily model limits and captcha state. User 2026-12-11: never re-upload Flow photos to move clip work to the other account (softer 768x1376 copy); instead, from the start of each batch, give each job (character) one account for its photos (e.g. alternate characters between the two accounts) so its clips then run there too.
- **Daily limit = one model down (user, 2026-12-10)**: if a model hits its limit, always switch to the model below and keep going. `flow_api.py` does it by itself: images nano-banana-3 → nano-banana-pro → nano-banana-2, and NEVER below Nano Banana 2 (user 2026-12-10: if Nano Banana 2 is out too, stop and wait for the next day or another account); video omni-flash-1.2 → veo-3.1-lite. The log shows "!! MODEL SWITCH" and `flow_api.json` keeps `model_switches`. Tell the user which photos or clips came from a lower model.
- **Storyboards are reviewed on the review page (user, 2026-12-10)**: each round's photos go on the private "Storyboard review" artifact (OK / Redo / note per photo; verdicts saved in its db collection `reviews`), and the user gets a phone notification when it is ready. Claude reads only the verdicts.

- **Prompt structure for EVERY photo (user, 2026-12-10)**: IDENTITY, IMAGE QUALITY, OUTFIT, ENVIRONMENT, CAMERA + COMPOSITION, face photo only (this replaces the 2026-12-08 photo-1 anchor rule). Hand shots in particular have ONLY these blocks: IDENTITY, IMAGE QUALITY, OUTFIT, ENVIRONMENT, CAMERA + COMPOSITION. No SCENE REFERENCE block; attach the face photo only. OUTFIT names only what shows (the sleeves); ENVIRONMENT never says "behind his/her head" (it puts the head in the frame). Script: `/root/pov_v3.py "jobs/<job>" 4,7` (backup `pack.json.bak-pre-pov3`).


**Hand / food close-ups (user 2026-12-10, standing rule):** every hands-and-food shot uses the MACRO POV CLOSE-UP camera block: "the phone is held low, only 15-20 cm above the [container], pointing straight down into it. The [container] and its contents fill the frame edge to edge. [action]. Only [her/his] two hands and sleeve cuffs show, entering from the bottom edge; exactly two hands, five normal fingers each. No window, wall, shelves or stove in frame: only a thin blurred sliver of counter around the [container]." Its ENVIRONMENT block is only the counter surface. Never write "camera at her own eyes", "phone at her chest" or "Background: the kitchen described above" in a hand shot: they make the shot wide. A food shown after cooking keeps the exact shape, size, count and layout it had before (write it out from the earlier photo).


**Video model (user 2026-12-10, standing rule):** clips are always made with Omni 1.2 (`omni-flash-1.2`). Never switch to another video model on a limit: stop, report the missing clips, and re-run them on Omni when the limit resets or on another account.

**Helper agents (user 2026-12-10, standing rule, saves Claude usage):** every helper agent gets an explicit cheaper model: Sonnet for work that needs judgement (frame-by-frame clip QC, edit checks), Haiku for mechanical work (logs, file counts, running scripts). Never let a helper inherit the main session's model unless the user asks.

**Photo picking (user 2026-12-10, standing rule, saves Claude usage):** Claude does not view or judge generated photo options. After generating, run `tools/review_opts.py job:n ...` for every new photo, publish the review page, and notify the user. The user taps an option (or Redo + note) on the page. Claude reads the `reviews` db and applies each pick with `flow_api.py view` then `pick` (option = the doc's `pick` field), without opening the images. Only open an image when the user asks a question about it.

- **Everything runs on the VPS (user, 2026-12-12: "everything needs to be done on the VPS, thats what we have set it up for")**: reference videos, frame sheets, ffmpeg, photos, clips, QC and edits. The laptop has no ffmpeg; it only relays files (attachments go straight from Downloads to the VPS; only small JPG sheets come back to be looked at).
- **Speed first (user, 2026-12-12: "increasing the timings means hurrying up... don't take 12 hours for 12 videos")**: (1) a QC-passed CTA/book clip whose line matches word for word is REUSED from an earlier job of the same character, never generated again (2026-12-12: the 2026-12-11 tree-drink CTA clips 6-8 + book close-up, its book photo F10/F11 and its measured CTA caption zone, copied by `/root/setup1212.py`, take "cta"); (2) all characters' photos start at once on both Flow accounts; the user reviews one character (Seifu) and the fixes are carried to the others as re-rolls; (3) clip length = words / pace + 1.2 s headroom so long lines are not cut off; (4) the watchdog (`tools/watchdog.sh`) runs every 15 minutes for the whole batch and every stall or error is acted on at once; (5) whenever the user's answer is needed, Claude keeps pinging (push notification) until they answer.
- **Pack builder locks (built 2026-12-12, `/root/mkpacks_1212.py`)**: every pour gets a LIQUID LOCK (one visible stream, the vessel holds only that liquid); counted food gets a COUNT LOCK (e.g. exactly eight pepper halves, two rows of four); anything held near the lens gets a REAL-WORLD SCALE LOCK; every cutaway ends with the hand/float/count line; hands-only cutaways never push in or zoom.

- **Step chaining (user 2026-12-12, replaces the 2026-12-10 "no chaining" rule for ingredient steps):** when a recipe adds ingredients one after another (cheese, then lettuce, then sauce), each step's photo attaches the face photo AND the previous step's picked photo, and the prompt says "copy it exactly; the only change is the new step". So photo 3 (pepper) = its prompt + photo 2 (lettuce already on); photo 2 = its prompt + photo 1. Builder: `CHAIN` map in `setup1212.py`; gate: `ref_gate` allows only the frame's own `chain` photo, which must come earlier. A chained photo waits for its anchor's pick. Photo 1 and talking shots still attach the face only.
- **"Falling out of the screen" (user 2026-12-12 round 2):** "15-20 cm from the lens" was still too far. Held/foreground hero objects: "so close it looks about to fall out of the screen, fills the bottom 55-60%, cut off by the bottom and side edges, slight wide-angle stretch". Headroom: "the top edge cuts through the top of his hair". Jar top-downs 6-8 cm; jar side views 8-10 cm, cut off top and bottom; tray top-downs 25 cm, rim cut off. Pea "close it up / eat it up" talking shot: a heaped spoon pushed at the lens.
- **Fridge put-in shot = SELFIE VIEW from inside the fridge (user 2026-12-12 round 2, corrects my "closed door" reading):** the phone stands on a shelf inside, facing out like a selfie camera; the character leans in through the open door and sets the container down right in front of the lens.

- **Speed-ups approved by the user (2026-12-12):**
  1. Photos get a strict QC pass (Opus) against the user's repeat notes BEFORE the review page (measure headroom % and hero-object %); options that fail are re-made first. The user only sees photos that already pass.
  2. Chained ingredient steps are made and picked one at a time by a Sonnet helper straight away (`/root/bin/mkphotos`, `sheet`, `pickit`, `reclip`, `idle_wait`); the user does not wait on them.
  3. Two Flow accounts, at most 2 photos at a time per account (4 at once on one account brought Google captcha refusals); give account B the larger share.
  4. Every user fix goes into the builder the same day; every builder upload is syntax-checked first.
  5. The user reviews ONLY talking shots and photo 1 (the hook). Hands-only cutaways: helper pick + Opus QC, straight to clips.
  6. The other characters' talking shots/hook attach the user-approved Seifu photo of the same number as a COMPOSITION reference (copy distance, angle, framing, headroom, object size; never the person, hands, watch, clothes or kitchen). Talking shots only: in cutaways his hands/watch would carry over. `tools/compref_1212.py` (run by setup); gate allows only `comp seifu PNN` -> a `*-american-1/frames/FNN.png`. So: the other characters' talking shots are made AFTER the user approves Seifu's.
  7. Next batch: review one character on one script first (~13 photos), fix the builder, then make the other 11 videos.

- **Food and props are HELD, large and against the camera (user 2026-12-19: "always held large and close against the camera rather than on the table"):** in every talking shot the ingredients, plate, dish, board or prop is in the character's hands, lifted off the counter and pushed up to the lens: it spans the frame width, its edges are cut off by the frame, and it fills the lower 55-60 percent with the face right above it. Never left sitting on the table. Only exception: a step where holding it would not look real (pouring into a hot pot, setting the lid, putting a dish in the oven); then it stays down but is just as close and fills the lower half. Real-life scale relative to the hands still applies. Photos the user already approved are kept.
- **Talking shots attach photo 1 (user 2026-12-19, replaces "face photo only" for talking shots):** every talking shot after photo 1 attaches (1) the face photo and (2) photo 1 of THE SAME VIDEO, for the same kitchen, clothes and light; never a photo 1 from an earlier video or another character. The prompt says to copy only the room, clothes, light and the pot or dish, never the pose, framing or cooking state. Photo 1 is picked before any other talking shot is made; if its pick changes, the talking shots are made again. Food-only / hands-only shots stay face + previous step (user 2026-12-19: "Where it's food only, it's fine"). The other characters' talking shots also attach AMERICAN 1's approved shot of the same script and number, for framing only. Tool: `tools/p1scene.py`, run after setup and before the framing references; `ref_gate` enforces it.
- **Scene continuity = face + MASTER + previous step (user 2026-12-12, tested in Flow on the tofu mousse):** every step photo after photo 1 attaches (1) the face photo, (2) photo 1, the MASTER image of the video (same kitchen, counter, containers, food), and (3) the previous step's picked photo; the first step attaches face + master. The prompt names each attachment. Builder: `setup1212.py` (`FIRST`, `CHAIN`, `master`); gate allows `photo 1` only on a frame with `master: 1`. Replaces "chain to the previous step only". (Changed 2026-12-19: food-only steps attach face + previous step; photo 1 goes on the talking shots.)
- **Food continuity from pan to plate (user, 2026-12-20):** the food keeps the SAME shape, size, colour and number of pieces in every shot from the pan to the last bite, and the recipe must really be able to make it.
  1. **Before any photo, write the FOOD LOCK in the pack (and name the one baking dish, pan or bowl it stays in: the peach cobbler reference keeps changing dish):** one sentence for the finished food (shape, size, thickness, colour, toppings, number of pieces) and how the recipe gets that shape. If the pan step cannot give it, show what does: loose batter runs out round, so square banana toast needs a square mould or a square pan.
  2. **Copy the FOOD LOCK word for word** into every photo and clip prompt that shows the food from that step on, talking shots included. Food that is not cooked yet is described at its own stage.
  3. **Ingredients:** only what the script names goes in, in script order. If the script's number of ingredients does not match its steps, tell the user at STOP 1; never change the script.
  4. **Pick and final check:** lay all shots that show the food side by side. A round one between square ones, another thickness or another count = re-make the photo, before any clip.
- **Hands-only POV distance (user 2026-12-12, tested):** the phone 0-5 cm above the container rim (the user's test at 5-10 cm still looked far): the opening fills the whole frame. Jar top-downs the same.

- **2026-12-12 · Headroom that survives every re-make (Greek pea P3, user):** fix it in the CLIP: the clip prompt opens with a quick ~20%% zoom-in toward the face so the top edge cuts the hair/headscarf, then holds. Builder: `CLIP_FIX` in setup1212.py. Korean pepper P3 greenish half: accepted by the user.
- **2026-12-22 · Picks lost: a photo queue running on the same job saved its state over 11 picks made at the same moment; the next chained photo then stopped with "picked Flow id does not match".** Rule: pick only through `bin/pickit` or after `bin/idle_wait JOB`, never while that job's photo queue is writing. After a pick round, check that every frames/Fnn.png matches the saved pick (`/root/repick22.py` style check) before the queue moves on.
- **2026-12-22 · Bite-size chicken drifted into whole thighs and bone-in drumsticks in the oven shot (orange chicken).** A cooked-food shot made without the raw-food photo attached invents its own cut. Rule: chain every cooking or oven shot to the photo of the same food before it (attach it + FOOD LOCK: same size, same cut, "NO bones, NO skin, NO drumsticks").
- **2026-12-22 · Pot changed from black enamel inside to cream inside between shots (lasagna).** Check the inside colour of pots and pans against the first photo that shows them, not only the outside.

- **Approved editor suggestions (user, 2026-12-14; all from Trong):**
  - **Step photos (#3):** when a step photo attaches the previous step's photo, its prompt also says what is NOT in the glass/bowl yet (e.g. "NO CRANBERRIES YET: only the sprig and clear drink"); check every step photo against the script order before picking.
  - **POV notes (#4):** a "POV" note in a script bracket = a hands-only cutaway with the character off frame, never a talking shot.
  - **Hook example image (#5):** photo 1 copies the user's example image's framing and pose closely, and never adds an action that neither the image nor the recipe contains.
  - **NO MUSIC (#6):** every clip prompt ends with "NO MUSIC" (talking, CTA and master-prompt packs too); after rendering, check the background level between words (music floor about -38 dB = re-render; clean about -50 dB).
  - **CTA captions (#7):** never high in the frame: at chest height (y 1040, just above the book title) or below the title, never on it (user, 2026-12-20).
  - **Mojibake (#8):** before the edit, scan pack.json for broken characters (â€™, â€œ, Ã) and replace them with plain ASCII quotes.
  - **Retries (#12):** a retry after `flow_api.py clips` re-runs ONLY the clips whose Cnn.mp4 is missing (`--only <missing>`), never the whole job (a whole-job retry made _r2 takes of good clips, about 210 credits wasted).
  - **Hook delivery (#15):** the hook line is said naturally, like talking to a friend, never acted or over-dramatic.
  - **Closing lines (#21):** see 11a: last word heard in full, then 0.1–0.3 s, sharp, no dead space.
  - **Camera (#19):** see Appendix B clip prompts: smooth zoom toward the props (or the speaker) on every shot, super zoom on the hook ("Reference pacing and framing", item 7); a bracket note in the script overrides it.
- **On request only (user, 2026-12-14: "add in and do if requested"; suggestions #9, #10, #14 from Trong):** do these ONLY when the user asks, never by default:
  - **Credit report (#10):** read the Google Flow account balance before the first photo and after the last clip, log both in `credits.log`, and report the difference (e.g. 12,844 -> 12,820 = 24 credits); say so if the account is shared and the number may include other work.
  - **Clip preview before the edit (#14):** put each rendered clip on the review page Videos tab and wait for the user's flags before the final edit. Not default: clip QC, glitch gates and the final Opus check already run, and waiting slows batches and overnight mode.
  - **Cookbook link card (#9):** no link card unless the user asks (the old link no longer exists). When used: below the mouth (chin may be covered), above the captions, measured per video with `link_card.py --top`.
- **Reference pacing and framing (user, 2026-12-14, from the two 1214 reference reels: 25 s and 36 s, a cut every 1.3-2.3 s, food filling every frame; ours ran a cut every ~3 s with 5-6 s holds):**
  1. **Shot mix (user, 2026-12-21: "a lot more talking heads with the character preparing the ingredients and, every now and then, having an overlay of the food to make it more interesting"; replaces the 2026-12-20 version, where the cooking shots with the face were silent):** the shot plan (`shotplan[]`) names the kind of every shot:
     - **TALKING WHILE PREPARING = the main shot.** The character says the script line to the camera while doing that line's step: face at the top, hands working, bowl or pan large against the camera at the bottom. It is a talking clip (kind `talking`, its own line, lips in sync), not a silent one. ONE action per clip, already under way in the photo (bowl already tipped, spoon already in the pan): pour, sprinkle, stir, drop in, lift a spoonful, scoop, plate. Photo: talking-shot rules (face photo + photo 1 + FOOD STATE paragraph).
     - **FOOD OVERLAY = every now and then.** A hands-only or food-only close-up laid over the voice, on the word it shows: where the food change is the point (butter melting, sauce thickening, crust bubbling), for anything fiddly (cutting, rolling, cracking eggs), for oven steps, and to hide a join or a pause.
     - **SUPER ZOOM = the scroll-stopper**, see item 7.
     - **How to mix:** the recipe goes back to the character all the way through; never two overlays in a row when the second step can be a talking-while-preparing shot. Two talking shots in a row come from two different photos with a clearly different angle or distance. A look to aim for, not a formula.
     - **Length:** overlays about 1.5-3 s. Never stretch a shot to fill time.
     - **No jumps:** two shots from the same photo never meet.
     - **Hands check:** hands that work while the mouth talks are where Omni glitches (2026-12-08: fries changing, carrots vanishing). Check every such clip for objects that change, multiply or vanish. Same-prompt re-roll once; if it fails again, the hands hold the food still in that clip and the step goes into an overlay.
  2. **Long-hold check:** `jumpcheck.py --cta <s>` prints `LONG HOLDS` (any shot over 4 s before the call to action; was 2.5 s until 2026-12-20, when shots with the face became longer); `finalize` passes the CTA start from `auto_report.json` and adds `(LONG HOLDS: see log)` to FINAL_OK. Report only, it does not fail the video: the fix is more shots, in the mix of item 1, in the shot plan before the clips are made, so check it on the first video of a new script and fix the plan for the rest of the batch.
  3. **Cutaways start mid-action:** every cutaway prompt describes the action already happening at 0 s (chips already falling, sauce already pouring, the wrap already half rolled), never the hand reaching in or the action finishing. The edit uses about 0.3-1.5 s of it.
  4. **Framing is checked at the pick:** the existing framing rules (master prompt "zero dead space above the head", "falling out of the screen", hands-only 0-5 cm) are now a written `FRAME:` check in `--flow`, and `flow_api.py pick` refuses without it. Talking shot: the top edge cuts the hair/headscarf and the food or prop fills the lower half (the Greek soup's 20-33 s talking shots, with a small pot and kitchen around her, now fail). Hands-only shot: the container fills the frame edge to edge, no counter beyond a sliver (the soup's beef shot, with the pot rim and counter showing, now fails). Too wide = re-roll before any clip.
  5. **Talking shots may show one simple action:** see the standing rule above (replaces "still hands in talking shots").
  6. **Payoff shot before the call to action:** the last recipe shot before the CTA is a 2-3 s hero shot of the finished food pushed at the lens: a cross-section held up, a cheese pull, a heaped spoon. Never a bowl held at chest height. Same "falling out of the screen" framing.
     - **Owner's notes at stop 1 of the 2026-12-21 batch (go into the builder from the start):** (a) the opening shot shows the ingredient in its best-known raw look, held or worked right at the lens and already mid-action (yellow banana, not a boiled brown one; mayo pouring over a cod fillet held in the hand; boiled potatoes squeezed until they mush and drop), not a tray or bowl being prepared further away; (b) cutting, pouring honey and adding a spoon of powder are talking shots with the face too: a line that lists three ingredients becomes three short talking clips, one photo each; overlays stay for eggs, oven, a texture change and the payoff; (c) "larger and closer" was the most repeated note: in pouring shots the vessel being poured FROM is pushed at the lens, and a pan or bowl is cut off by the left, right and bottom edges; (d) a food overlay straight after a talking shot of the same food attaches that photo, so size, breadth, shape and thickness match (bread).
  7. **Super zoom (user, 2026-12-21, from the peach cobbler reference: "It super zooms in"):** the reference opens on her face with a big bowl of peaches at the lens, then in about 3 s the camera rushes past her face into the pan while the peaches fall, and ends with only food in the picture. One unbroken shot, no cut.
     - **Where:** the opening shot, when the script opens on food being poured, dropped, scooped or lifted, plus one or two more big food moments. Not on every shot, or it stops being special.
     - **Photo:** face at the top, the food and the container it goes into in ONE straight line below the face, both large, so the zoom has somewhere to land. The container shows its true state BEFORE the step (the reference got this wrong: peaches were already in the pan before she poured).
     - **Motion line (talking clip; fit the seconds to the line):** "Motion: [0-1s: the camera holds on the face and the food while the character starts speaking] [1-4s: one fast, continuous zoom past the face and into the <pan>, while the <peaches> fall into it] [4-5s: the food fills the whole frame and the camera holds]. The voice carries on when the face has left the picture. No cut." In this clip it replaces the normal smooth-zoom line and any "no smooth zoom" text from the template.
     - **Every other shot** keeps the default smooth zoom, but the move must be visible in the seconds the edit USES: write it into the first 2-3 s ("[0-3s: ...]"), not spread over a 10 s clip.
     - **Never on** books, tablets or any readable text.
     - **Tested 2026-12-21 (American 2, three opening clips, Omni 1.2): works at the first try.** One unbroken move, no hidden cut (`bin/clipcuts` can hit on a fast move or a blink: look at the frames), face leaves the picture and the voice goes on. Two lessons: a tool half hidden in the photo (tongs behind the banana) makes Omni slide a second one into the picture, so every tool and the hand holding it are fully visible in the photo; and clip prompts say "one hand ... the other hand", never left/right, because the picked photo may be the other way round.
     - **Check:** last frame against first frame: same food, same container, same number of big pieces, nothing vanished or popped up. Omni can turn a zoom into a jump (2026-12-11, Korean queso): run `bin/clipcuts`. Same-prompt re-roll once; if it fails again, use the normal smooth zoom plus a food overlay. A planned super zoom is not a "mid-clip zoom" fault, and over 4 s in LONG HOLDS is fine for it.
  - Left out by the user's choice (2026-12-14): script length targets (scripts stay word for word) and a profile pop-up card with arrows in the CTA. Captions stay on (the references have none).

### Working rules for Claude (moved here from Claude's own memory, 2026-12-12; nothing is kept outside this playbook)
- **Short updates (owner, 2026-12-23):** 2–4 short lines per update, numbers first; no long paragraphs.
- **Everything the workflow uses is in the kit on GitHub (owner 2026-12-23: "should everything be self contained in github" -> yes).** Tools, templates, recipe files, presets, look locks, CTA library, the master prompt: all in the repo, so an editor's results match the owner's. Only these stay off GitHub: settings files with tokens (`*.env`), job output (`jobs/`, `batches/`, `refvids/`, `logs/`) and the speech models (`tools/setup_models.py` downloads them). A one-off script for a single fix may live in the job folder or `/tmp`, is never named as a step in this playbook, and is deleted after; if it is needed a second time, it becomes a kit tool. Never point a rule at a `/root/...` script.
- **Everything runs on the server** (user, 2026-12-12: "everything needs to be done on the VPS"): reference videos, frame sheets, ffmpeg, photos, clips, QC, edits. The editor's computer only relays files (upload attachments straight to the server; download small JPG sheets only to look at them). Long runs go in the background (`nohup … &`, two-step start) and are checked through their logs.
- **"AMERICAN 1" = Seifu** (also spelled Sefu): Black man, early 40s, black blazer over an open black shirt, gold watch, Miami penthouse kitchen over a marina. Face and CTA clips are in `assets/`.
- **Book / product reveal:** never swing or raise the book up into the lens, and never stand it on the counter with the face peeking behind it (user: "looks fake and unrealistic"). The character already holds it naturally, cover to the lens; in the still photo, held up at the upper chest with both hands, cover large and readable. At most a small tap on the cover in the clip.
- **Voice:** Flow / Omni 1.2: never attach a voice and never prompt one; use whatever voice Omni gives. (Seedance, other workflows only: attach a short clean voice clip of the character to every generation, because the accent drifts without it.)
- **Photo is the first frame:** each Flow clip is one picked photo turned into video (start frame, the only image sent). Never send photos as ingredients unless the user asks. Deliver only the full-quality final, never a compressed "mobile" copy.
- **Hand shots = macro POV:** phone 15–20 cm above the container, pointing down, container filling the frame, only two hands + sleeve cuffs from the bottom edge, environment = counter surface only. Food shown after cooking keeps the exact shape, size, count and layout from the earlier photo (write it out). Give BOTH hands a job in every hand photo and add the exact-two-hands lock to the clip (Omni invents a third hand for any idle hand or liftable bowl). Describe which corner each forearm enters from; arms never cross. Never shoot "from inside the microwave"; shoot it from the front.
- **Re-runs:** Flow kit errors and glitches: re-run without asking, including a small reworded fix (e.g. removing a push-in that keeps zooming); report afterwards and log it here. Bigger creative changes (new shot idea, new scene, script change) need the user's OK. Credit-charged tools (CapCut / Seedance): never submit a reworded prompt without the user's explicit OK on the exact prompt.
- **Redo glitched scenes:** remake a glitched scene (re-roll the photo first if the photo has the fault, then the clip). Never drop it and cover the spot with an unrelated cutaway.
- **Edits:** trim dead pauses inside talking clips in the edit (no pause over ~0.4 s; cut in the middle of the silence, never touching a word); don't re-make clips for pacing. Re-make only visual glitches or wrong speech. No other cuts inside one continuous shot, no sub-second flash cuts; run the jump check after every edit.
- **Helper agents:** Sonnet for judgement work (first-pass clip QC, photo picks for the other characters, checking edits), Haiku for mechanical work. Never Opus for helpers, except the FINAL visual clip check before delivery: Opus, frames at least 240 px wide, a hand count on every frame.
- **Photo picking:** in a multi-character batch the user reviews ONE character first (talking shots + photo 1); the prompts are fixed from their notes; a Sonnet helper picks the rest, shown preselected on the review page. Redo picks go straight to clips without waiting; the user can override afterwards (an override re-rolls only that clip).
- **One review board per person (user 2026-12-14: "Yes, separate boards").** The owner and each editor have their OWN review board. Publish only to the board named in `KIT_REVIEW_BOARD` in `/root/ugc-kit.env` on your server (never in the repo). Owner: "My storyboard review"; the editor keeps the original "Storyboard review". Never put one person's batch on another person's board, and never remove or edit their tabs. No `KIT_REVIEW_BOARD` set: make a new board for that person (copy index.html + a manifest with only their batch, declare db + user), save its slug there, and tell them.
- **Review page + notify:** storyboards and finished videos go on the private review page (photos: OK / Redo / note; videos: "Flag here" saves timestamp + note; "Looks good" saves ok). Send a push notification when a round is ready; read only the verdicts. The Videos tab lists ONLY the current batch. The page has a 256 MB cap: remove superseded files in the same publish.
- **Model limits:** images may fall back on quota, but never below Nano Banana 2 (if NB2 is out, stop and wait; say which items came from a lower model). Video is always Omni 1.2: on its limit stop, report the missing clips, re-run later.
- **Speed:** "increase timings" means hurry. Start all characters' photos at once on both Flow accounts (max 2 runs per account). Whenever the user's answer is needed, push-notify and re-ping every 10–15 min until they answer. Run `kit watchdog` every 15 min for the whole batch and act on any stall at once. Reuse QC-passed CTA/book clips whose lines match word for word.
- **Mode 1:** a script with `[ ]` directions + "mode 1" = MODE 1 of the master prompt (Appendix D): one bracket = one photo, scenes split at full stops into the 4/6/8/10 s bands, the camera rules, photo-then-scene output. `tools/script_pack.py JOB --preset NAME --products products.json`. If the preset or a product image is missing, ask first. Splitting a POV-then-selfie bracket (`--split-pov`) is an option to offer, never the default.
- **Rules live here:** every rule or revision the user asks for goes into this playbook in the same turn (owner's server: then `kit save`; editor's server: `kit suggest`). Never keep rules in Claude's memory, chat notes or job files.

### Clip QC lessons (2026-12-11)
- **Hands:** a hand shot whose photo shows an oven mitt or a hand holding something gets a third hand when the action needs two hands (tear, open, pour). Say which hand does what, or move the busy hand out of frame first.
- **Speech:** besides coverage, fail any clip with a word said twice in a row ("mashed mashed").
- **Visual QC:** frames at least 240 px wide; for each frame count the hands and arms; fail on any third hand, floating object or unplanned mid-clip zoom/reframe (a planned super zoom is fine). Final check runs on Opus.
- **Pauses:** trimmed in the edit (row 23). No final may hold a pause over ~0.4 s.

### Revision history (every change the user asked for, newest last)
#### 2026-12-08 · Greek carrot fries (test job)
| # | Date | You asked | What changed | Rule added to PLAYBOOK log |
|---|---|---|---|---|
| 1 | 2026-12-08 | P6 and P9 photos are glitched | Added a hand-count rule to both prompts; re-made with 4 options; picked P6 #2, P9 #1 | Hands glitched in cutaways |
| 2 | 2026-12-08 | Use a different Flow account (an earlier Flow account) | `USEAPI_EMAIL` switched; upload cache now per account | Visible Google sparkle watermark |
| 3 | 2026-12-08 | The book is "99 Greek Recipes" | Cover title changed in P4; re-made, picked #4 | Wrong book title |
| 4 | 2026-12-08 | Re-make the other 7 photos on the new account | P1, P2, P3, P5, P7, P8, P10 re-made without watermark | (same as 2) |
| 5 | 2026-12-08 | P1: hold loads of fries close to the camera, cut dead space above head | P1 composition rewritten; re-made with 4 options; picked #3 (loaded platter fills the bottom, head at the top edge) | Hero food shot too far / dead space |
| 6 | 2026-12-08 | P4: hold the book up closer to the camera | P4 composition rewritten; re-made with 4 options; picked #3 (biggest readable cover). All 4 still had some space above her head | Book too far from the camera |
| 7 | 2026-12-08 | Make the playbook completely self-contained | Master prompt (verbatim), prompt engines, pipeline and useapi/upscale commands folded in as Appendices A–E; the skills are now marked as copies | (none) |
| 8 | 2026-12-08 | Flow Ultra account: download in 1080p | Added `flow_api.py upscale --res 1080p` (into `clips_1080p\`); the final edit uses the 1080p takes | (none) |
| 9 | 2026-12-08 | Add the Jiyu skill (dead-space cut + captions) to the playbook | Its `talking-clip-cut` tools copied to `tools\talking-clip-cut\` (Node ASR replaced by `asr.py`, new `kit_plan.py`, `refine.py --edges-only`); rules in 11a–11c and Appendix F | (none) |
| 10 | 2026-12-08 | Re-make clip 3 as a 6 s clip, same prompt and words | Length 4 s → 6 s, motion timings stretched; says the full line; upscaled | Clip 3 cut off twice at 4 s |
| 11 | 2026-12-08 | Make the video (1080p) | Final `final\greek-carrot-fries_1080p.mp4`: 1080×1920, 24 fps, 42.0 s, −13.7 LUFS, true peak −1.6 dB; dead space trimmed at joins (45.7 → 41.9 s of voice), two long pauses shortened under cutaways; 6 cutaways over the voice; no captions; every script word heard | Peak too hot; long pauses |
| 12 | 2026-12-08 | Wrong voice, glitchy clips (new shots, background changing), no mobile copies | All 13 clips re-made image-to-video (photo = first frame, nothing else attached, no voice); `flow_api.py` default changed; old clips kept in `old_v1_ingredients\` | Glitchy clips; wrong voice; mobile copy |
| 13 | 2026-12-08 | Skin looks plastic: new GREEK GRANDMA face photo | `assets\cast\greek-grandma.jpg` replaced (real skin texture: pores, wrinkles, sun spots); old one kept as `greek-grandma_old-v1.jpg`; all 10 photos re-made with the same prompts | Plastic skin |
| 14 | 2026-12-08 | Make the clips (new face, photo = first frame, no voice) | Picks P1 #2, P2 #3, P3 #2, P4 #3, P5 #2, P6 #2, P7 #1, P8 #2, P9 #1, P10 #3; all 13 clips image-to-video, every clip one continuous shot (checked at 4 fps); clip 1 re-rolled once (dropped "They"); 1080p; final `final\greek-carrot-fries_1080p.mp4` 42.9 s, −14.0 LUFS, peak −1.9 dB; pauses over 0.4 s inside clips 2–3 shortened under cutaways, four 0.42–0.54 s pauses inside talking shots kept (no jump cuts) | Glitchy clips; wrong voice; plastic skin |
| 15 | 2026-12-08 | Quality pass: skin, consistency, glitches, 60 fps | Realism Lock: dropped "hyper-detailed skin", added the keep-skin sentence (master prompt + Appendix D); P4 is the anchor, photos 1–3 and 5–10 re-made with face + anchor + SCENE REFERENCE; talking photos/clips 1–5 hold still (actions only in cutaways); clip 2 split at "halve those." (now 14 clips: talking 1–8, cutaways 9–14); no Flow AI upscale by default (720p + lanczos + light grain), one-clip 4K test for comparison; final at 60 fps, ~18 Mbps. Frontal key light line and one take per clip kept as they were | Plastic skin; scene drift; hand/object glitches |
| 16 | 2026-12-08 | P5/P6 glitches, P4 headroom; speed up | P5, P6 re-made (4 options); P4 re-made with P1 as scene reference and tight framing (top of headscarf near the top edge, like P1). Clips 1 and 6 cut off at 6 s, now 8 s. Speed: photos in parallel, automatic captcha retry for photos and clips, 4 options per photo, full checklist before showing, no stops after the storyboard OK. Every same-photo join covered by a cutaway (also in the CTA) | Bad cutaways; headroom; too slow |
| 18 | 2026-12-08 | Add Cove captions; put it on a page for the phone | `final\greek-carrot-fries_1080p60_captions.mp4` (Cove fonts, numbers as digits, captions kept off the book title); a private claude.ai page plays both versions full quality, in lossless pieces (HLS, no re-encode), captions on by default | Arial fallback; title covered |
| 17 | 2026-12-08 | Flow 4K test on clip 5: keep the plain resize | User said no to 4K after the face comparison. Default stays: 720p Flow clips, lanczos resize + light grain, 60 fps. Final `final\greek-carrot-fries_1080p60.mp4` (46 s, −14.6 LUFS, peak −3.4 dB) | (none) |
| 19 | 2026-12-08 | Speed up and batch: same video across 3–5 characters, each with its own kitchen and outfit, slight script changes | Batch mode (section 15): `tools\batch.py` (template → one job per character from a sheet → anchors, photos, clips and edits for every character at once → one review sheet per step) and `tools\auto_edit.py` (edit + Cove captions from cues in the template, no hand-written edit script). Template `templates\carrot-fries\` made from this job; `assets\cast\presets.json` holds face, gender, country/cuisine and pace per preset. Tested: the auto edit of this job matches the hand edit (45.9 s, −14.6 LUFS, peak −3.4 dB, no long pauses, no jump cuts) in 1 min 43 s | (none) |

#### 2026-12-08 · Carrot fries batch 1 (MEXICAN GRANDMA, KOREAN CHEF)
| # | Date | You asked | What changed | Rule added to PLAYBOOK log |
|---|---|---|---|---|
| 1 | 2026-12-08 | Same video for the Korean chef and the Mexican grandma; hook "In Mexico" / "In Korea"; books "99 Healthy Mexican Recipes" / "99 Healthy Korean Recipes" | New faces `assets\cast\mexican-grandma.jpg`, `korean-chef.jpg`; sheet `batches\carrot-fries-2026-12-08.csv`; batch `jobs\2026-12-08 - carrot-fries batch\`; template now makes 4 options per photo. Anchor book shots had space above the head, so P4 was re-made with P1 as scene reference (as in Greek revision 16); P5 re-rolled once (same prompt) because every option showed the face. Picks: Mexican P1 #3, P2 #2, P3 #3, P4 #2 (re-make), P5 #4 (re-roll), P6 #1, P7 #1, P8 #2, P9 #1, P10 #2; Korean P1 #4, P2 #2, P3 #3, P4 #4 (re-make), P5 #2 (re-roll), P6 #4, P7 #1, P8 #3, P9 #3, P10 #3 | (none) |
| 2 | 2026-12-08 | Redo P2 (Mexican); make the Korean clips meanwhile | Mexican P2 re-rolled (same prompt, 4 options, sent for a pick). Korean: all 14 clips made image-to-video; every line said in full; C10 (cutting) started slicing round coins instead of sticks, re-rolled once (same prompt) | (none) |
| 3 | 2026-12-08 | Pacing must be tight like `3.mp4` for all three characters | Measured `3.mp4`: 3.9 words/s, 1 pause over 0.25 s, longest ~0.3 s; the Greek edit had 11 pauses over 0.25 s. `auto_edit.py`: join pauses 0.24/0.30 → 0.16/0.20 s, pauses inside a clip shortened from over 0.5 s → over 0.25 s, kept at 0.18 s under cutaways; QC flags anything over 0.3 s. Greek video to be re-edited the same way | Tight pacing (standing rule) |
| 4 | 2026-12-08 | (Korean edit) | `final\carrot-fries-korean-chef_1080p60_captions.mp4`: 39.7 s, −14.7 LUFS, peak −3.4 dB, no pause over 0.3 s. C10 uses take r2 from 0 s (both takes start slicing coins after ~2 s). His book is bigger/higher than the Greek one: caption zones C06–C07 at y 1600 (over the cover photo), C08 at y 1120 (above the book). Greek re-edited with tight pacing: `final\greek-carrot-fries_tight_1080p60_captions.mp4` (43.0 s). Both on a private page "Carrot Fries Batch" | Caption zones per character; long paths |
| 5 | 2026-12-08 | P2 option 2 (Mexican); Mexican clips | Mexican P2 #2; all 14 Mexican clips made | (none) |
| 6 | 2026-12-08 | Korean: glitch 0:07 (knife) and 0:13 (toss hand); dead space before "instead of bloating you"; fewer overlays in the CTA | C10 (knife) and C12 (toss) dropped from both Korean and Mexican edits (`edit.skip` [10, 12]), clip 11 (oil pour, from 2.0 s) covers that join instead; breaths between words count as pause; CTA keeps the speaker on screen (`cta_clip` 6, only pauses over 0.6 s cut) | Glitch safeguards; CTA overlays |
| 7 | 2026-12-08 | Safeguards for glitches; why did they happen | Cutaway QC sheet, early filler times, word-safe breath removal, "s" edges, CHECK BY EAR warning (see Mistakes log). Finals: Korean 41.4 s, Mexican 45.3 s, −14.7/−14.4 LUFS, every script word heard. Page "Carrot Fries Batch" = Korean (fixed) + Greek; Mexican on its own page "Carrot Fries - Mexican Grandma" (one page holds at most 256 MiB) | Dead-air cut clipped words |
| 8 | 2026-12-08 | Why does the Mexican grandma jump with the overlays? Redo glitched scenes instead of putting on shots that don't make sense | Mexican C10 and C12 re-rolled (same prompt; toss used from 1.3 s). Korean P6 re-rolled → #4 (lengthwise cut) and P8 → #2 (no extra hand), then C10 (r3, used 0–2.1 s) and C12 (r2, from 1.0 s). Knife, oil, toss, dip and oven are back over their own lines in both. Overlays: never run out (hook fries slowed 1.4x/1.6x), gaps under 1.2 s bridged, same clip merged, fillers = finished fries only. Both pages updated | Overlays never run out; remake glitched scenes |
| 9 | 2026-12-08 | Why were the first-scene overlays so long? I didn't ask to change that (Korean and Mexican) | Hook back to the template's two cues at normal speed: finished fries for ~4 s, then the speaker. Pauses in clip 1 after the overlay are left natural (0.7–0.8 s after "instead." remains). Both pages updated | Don't change what wasn't asked |
| 10 | 2026-12-08 | Cut the pause after "instead." too, a small jump is OK | `auto_edit.py`: pauses in clip 1 after the hook overlay ends are now shortened to 0.20 s on the speaker with no cutaway (listed as `jump_cuts_allowed` in `auto_report.json`). Korean 41.4 s (jump at 5.69 s), Mexican 45.3 s (jump at 5.79 s). Both pages updated | Tight pacing |
| 11 | 2026-12-08 | Why so slow (a day for 3 videos)? Want 20–30 a day; can get as many accounts as needed; no more glitches the QC should have caught | Section 15a (mandatory glitch gates) and 15b (scaling plan: credits, accounts, useapi limits, review gates, fresh chat per batch, Veo Lite test) added; section 15 step 6 updated to the current pacing rules | Glitch gates; scaling plan |
| 12 | 2026-12-08 | Greek: remove the jump in the hook | Cause: the old Greek edit's second hook overlay started 3 s into the 4 s fries clip, ran out after ~1 s, and the speaker showed with a shortened pause cut on her (a jump at ~5.1 s). Greek re-edited with the current `auto_edit.py`: hook = finished fries ~4 s at normal speed, then her with no cut; new pack option `edit.hook_tail: "keep"` (Greek) leaves clip-1 pauses after the hook natural (0.64 s after "instead.") instead of a jump cut; overlay bridging and the word-safe trims now apply to Greek too. 44.1 s, -14.4 LUFS, QC sheet checked frame by frame, clean. Korean/Mexican keep `hook_tail` "cut" (user allowed the small jump there) | Hook overlay never runs out; jump only where allowed |
| 13 | 2026-12-08 | Why does each small change take so long? Skip speech recognition when nothing changed | `auto_edit.py` caches both speech-recognition steps in `edit\cache\` (talking-clip plan by the take files' bytes; final check by the final audio's bytes). Greek re-edit: 238 s → 129 s, output identical (length, overlays, loudness, pauses, words heard). A new take or a changed cut re-runs only what changed | Faster re-edits |
| 14 | 2026-12-08 | Speed up rendering: one-pass render + faster encoder setting (side-by-side test); overlays 1 take | `auto_edit.py`: audio is made first (seconds); loudness, pauses, words heard and captions come from it; the video is then encoded ONCE with captions burned in (before: edit encode + a second full caption encode). `--clean` also writes the no-caption file from the same pass. Greek re-edit on this PC (Intel Quick Sync): 129 s → 65 s. Processor encoder (libx264, what the server uses), same 18 Mbps, 4 cores: slow 691 s, medium 268 s, fast 229 s; quality vs slow: SSIM 0.983 fast / 0.983 medium (the difference is the grain), no visible difference at 100% crop → `enc.py` default preset `fast` (`ENC_PRESET` overrides). Overlays: 1 take each, re-roll only one that fails QC (15a) | Faster renders; 1 take per overlay |

#### 2026-12-09 · Seifu batch (AMERICAN 1): milk bolognese, banana ice cream, Costco pecan pie
| # | Date | You asked | What changed | Rule added to PLAYBOOK log |
|---|---|---|---|---|
| 1 | 2026-12-09 | New master prompt (`Master_Prompt. 08122026.txt`) | Appendix D and `skills\master-prompt\MASTER_PROMPT.txt` replaced by it, with the 2026-12-08 skin fix kept (user choice): "hyper-detailed skin" dropped from both Realism Locks and the keep-skin sentence added. AMERICAN 1 = Seifu; face `assets\castmerican.jpg` (photo the user sent) | Plastic skin (kept) |
| 2 | 2026-12-09 | Three scripts with AMERICAN 1 + inspo videos, run on the VPS | Jobs `jobs\2026-12-09 - bolognese-milk`, `- banana-ice-cream`, `- costco-pecan-pie`. "Same as video" / "follow video" = the inspo copied shot for shot in his Miami penthouse kitchen (talking shots + hands-only cutaways over the matching words). Script 3's recipe part (no bracket) = his kitchen + one cutaway per step, inspo 3 style. Cove captions on. Book title "Traditional Recipes" (replaced by the "99 Healthy Swaps" book, row 5). Typos fixed: "tomatoes. and" -> "tomatoes and", "Zero jar. zero" -> "Zero jar, zero"; script 2 got sentence breaks where the inspo voice pauses. "Never ever eat ice creams from the store." stays a 4 s clip under 10 words (it is the only line of its photo) | (none) |
| 3 | 2026-12-09 | Optimise for speed | Same playbook speed rules: one batch, photos of all jobs at once, one storyboard stop for all three, 1 take per cutaway | (none) |
| 4 | 2026-12-09 | New Flow account; remove the old ones from useapi.net | All 3 old accounts removed by the user; `Flow account A` added; server `USEAPI_EMAIL` switched to it. Photos for all 3 jobs made on it (31 photos x4, 3 captcha refusals retried, nothing charged); no watermark on any pick | Visible Google sparkle watermark (checked) |
| 5 | 2026-12-09 | Whenever a character holds a book it is always this book ("99 Healthy Swaps" cover image), large and closer to the screen | Cover saved as `assets/brand/book-99-healthy-swaps.jpg`, attached to every book photo; book prompt rewritten (cover word for word, about half the frame, just below the chin); `BOOK_STILL` now "still, upright and close to the camera". All 3 book shots re-made, with a tight talking photo as scene reference to kill the headroom (bolognese P1, banana P3, costco P2) | Wrong book in the hand; book shots with dead space |
| 6 | 2026-12-09 | Banana P1: a Ben & Jerry's or Häagen-Dazs tub | Real Häagen-Dazs vanilla pint, one tub only; re-made | Generic product where the user wanted the real one |
| 7 | 2026-12-09 | Banana P2: camera inside the fridge, he opens it and picks the bananas out, like the inspo | New composition: camera on the freezer shelf looking out, mountain of frozen banana slices in the foreground, his hand on the door and on the pile; clip: he picks out one handful; re-made | Inspo shot not copied |
| 8 | 2026-12-09 | Bolognese P7: pan closer and larger, or zoom into the pan in the video | Kept the photo; the cutaway clip now zooms deep into the pan until the pan and the tomatoes fill the frame | Small food in a cutaway |
| 9 | 2026-12-09 | Costco P1: him closer to the camera, the pie in the middle, no dead space above the head | Composition rewritten (close, pie centred in front of his chest, face right above it); re-made | Store hook too wide |
| 10 | 2026-12-09 | (re-made photos picked) | Books: bolognese #2, banana #4 (after one same-prompt re-roll: every banana option still had a little space above the head, #4 has the biggest book), costco #4 (one captcha refusal retried, nothing charged). Banana P1 #2 (Häagen-Dazs), P2 #1 (freezer cam), Costco P1 #3 (tightest, pie centred). Storyboards re-sent | (none) |
| 11 | 2026-12-09 | Upscale to 1080p as well | Flow 1080p upscale of every clip's chosen take (`clips_1080p/`); new `auto_edit.py --hd`. Costco C17 could not be upscaled (Flow: no media, 3 tries): it uses the 720p take, resized. QC re-rolls: banana C01 (tub duplicated), bolognese C09 (cover warped), Costco C09–C11 (title cropped / hand off the book): kept banana C01 r2, bolognese C09 r2, Costco C11 r2; Costco C09/C10 stay take 1 (both takes crop the title; source photo has the book at the left edge) | Filler reused; upscale race |
| 12 | 2026-12-09 | Make it quicker: more accounts; reusable CTA clips per character | `tools/cta_lib.py` + `assets/cta/<PRESET>/`; AMERICAN 1 saved from bolognese C08, C09 r2, C10 (all 1080p). Edit filler pools now 3–4 clean cutaways | (none) |
| 13 | 2026-12-09 | Remake photos with face + this video's book image + this video's first photo, never the last photo; ship the 3 videos as is | Rule added to Standing rules. Banana and bolognese delivered (passed frame QC); Costco re-cut with all 7 cutaways in rotation | Photos referenced the old book shot; remakes lost hero framing |
| 14 | 2026-12-09 | No jumps, no random overlays: whole clips, overlays only on their words, captions centred | auto_edit.py `plain` mode; all 3 packs plain, pool emptied, caption zones removed; re-rendered and delivered | Filler overlays and pause cuts made jumps and mismatched shots |
| 15 | 2026-12-09 | Every line matches its action; no jumps; Filmora-style silence cuts; ask before style decisions | New shots: bolognese milk pour + salt, Costco dates + vanilla, AMERICAN 1 book close-up; plain edit cuts silences only under overlays; joins covered; jumpcheck.py added; all 3 pass with 0 unplanned jumps | Missing action shots; on-camera cuts made jumps |
| 16 | 2026-12-09 | 'It just goes from shot to shot' (user's manual edit as reference) | Found 2-4 frame flashes of the talking shot at overlay joins; editor now forbids <0.6 s talking slivers and makes joins frame-exact; flash detector added; all 3 re-rendered with 0 flashes | Overlays started on the cue word, not the cut; frame rounding let base frames through |
| 17 | 2026-12-09 | Costco froze at 'thick and sticky' and on the salt | Overlays longer than their 4 s footage held the last frame; editor now never holds (cuts back to him), freeze detector added; Costco re-rendered: 0 freezes, 0 flashes | Cutaways generated shorter than the lines they cover |
| 18 | 2026-12-09 | Integrate the Veo Omni Master Prompt; test tomorrow | tools/OMNI_MULTISHOT.md: Part A shot plan (mandatory), Part B multi-shot Omni template + test plan for 2026-12-10 | - |

#### 2026-12-10 · Seifu batch 2 (AMERICAN 1): cottage-cheese sandwich, polenta fries, cottage-cheese queso
| # | Date | You asked | What changed | Rule added to PLAYBOOK log |
|---|---|---|---|---|
| 1 | 2026-12-10 | Scripts 3-5 for AMERICAN 1, apply yesterday's playbook, speed and quality | Shot plan (Part A) for all three; book = 99 Healthy Swaps (brackets said "traditional recipes"); typos fixed: "Not only cornmeal" -> "Not only is cornmeal", "green chills" -> "green chiles"; multi-shot test (Part B) on two polenta recipe cuts | (none) |
| 2 | 2026-12-10 | Script 5: add "Comment yes for more recipes like this, and follow me so you don't miss the next one." | Script 5 CTA now has all 3 library lines | (none) |
| 3 | 2026-12-10 | Put how Claude connects to the VPS in the playbook | Section 15e "How Claude reaches the VPS" | A new chat didn't know how to reach the VPS |
| 4 | 2026-12-10 | Queso photo 1: true top-down bird's-eye, bowl close, extra cheese oozing; queso photo 6 has three hands; queso 5-8 and the sandwich cutaways too far away; sandwich photo 12 hand placement impossible; polenta OK but same framing | FRAMING LOCK added to every cutaway photo; queso photo 1 rewritten as a true top-down shot; sandwich photo 12 hand positions written out; all cutaway photos of the three videos re-made | Cutaway photos too far away; bird's-eye hook at eye level; three hands / impossible hands |
| 5 | 2026-12-10 | Are we using Nano Banana 3? | No: the kit was on Nano Banana Pro. Nano Banana 3 has been live in Flow since 2026-12-08 (useapi `nano-banana-3`, 1k/2k; Pro is Ultra-only and retires 2026-12-22). `flow_api.py` now accepts `"imodel": "Nano Banana 3"` (sends `resolution` 2k, or `settings.iresolution`) | (none) |
| 6 | 2026-12-10 | Remake all photos with Nano Banana 3; why is the book photo attached again (we spoke about this yesterday) | Run stopped after a few seconds; packs fixed: photo 1 = face only, all others = face + this video's photo 1, library book photo removed from the packs; all 35 photos re-made on Nano Banana 3 (2k), photo 1 first | The old book photo was attached again |
| 7 | 2026-12-10 | Flow photos must be used from Flow, never downloaded and re-uploaded; why did the book reference happen again, how do we safeguard it | `ref_gate()` added to `flow_api.py photos` (tested: today's packs pass, this morning's bad pack is blocked); `photo_id()` now stops instead of re-uploading a Flow photo whose id doesn't match | The old book photo was attached again |
| 8 | 2026-12-10 | Sandwich photo 6 and polenta 3, 4, 5 hands impossible; sandwich 12 bread turned round; polenta 10 glitch; safeguard it | Pick gate added to `flow_api.py pick` (written hands + flow checks, refuses without them). Re-picked sandwich 12 (#3 tray-shaped) and 13 (#3 to match), polenta 3 (#1), 4 (#2); re-rolled polenta 5 (#2) and 10 (#4) on the same prompt. Sandwich 6 re-rolled: all 4 still have the sprinkling arm entering from the far side; asked to add a hand-position line to its prompt | Impossible hands, a shape jump and a glitch got through the picks |
| 9 | 2026-12-10 | Fries photo 10 and sandwich photo 6 hands impossible again; keep the script, redo the photos; yes, change photo 6 | Fries 10 re-rolled on the same prompt, picked #2 (POV, mitt carries the near rim, other hand breaks a fry). Sandwich 6 failed 3 same-prompt rounds (12 options), so with the user's OK only its photo prompt changed to the one-hand layout: jug on the counter untouched, right hand sprinkles from the bottom-right, left hand flat on the counter; picked #2. Voice script unchanged | Polenta photo 10 and sandwich photo 6 still impossible after the pick gate |
| 10 | 2026-12-10 | Run the three videos for Korean chef, Mexican grandma, Greek grandma: own cuisine book, script word for word, same hook text, stop for storyboards | 9 jobs built from the American packs (`mkpacks_chars.py`); storyboards sent | (none) |
| 11 | 2026-12-10 | Storyboard glitches: sandwich P1 bread not close, P4 free arms, P12 round bread; fries Mexican P8 floating board, Korean P10 free arms; queso photo 1 like the Greek one; "you are making the same mistakes over and over" | Prompt v2 (bread lock, distance lock, POV hands, flat board); `view` gate on `pick`; book close-ups cropped from the book photo; all picks rechecked at full size by independent checkers and 41 photos re-rolled | Thumbnail picks + prompt gaps |
| 12 | 2026-12-10 | OK to drop the face reference for first-person hand shots that keep failing | `pov_noface.py` + `ref_gate` pov exception | Front-view hand shots |
| 13 | 2026-12-10 | If there's a limit, always switch to the model down; notify me when the storyboard is done; an easier way to review photos | Automatic model fallback in `flow_api.py`; review page artifact with saved verdicts; push notification when ready | (none) |
| 14 | 2026-12-10 | Hand shots: you do not need the SCENE REFERENCE block; image quality, outfit, environment, camera composition and character identity is all you need | 32 hand-shot prompts rebuilt with those 5 blocks (face photo only, sleeves-only outfit, no head in the environment) and re-rolled | Front-view hand shots |
| 15 | 2026-12-10 | All image prompts use that structure; no additional scene references | All 9 packs: SCENE REFERENCE removed and photo 1 no longer attached (`/root/all_v4.py`); `ref_gate` now refuses any photo attachment; `mkpacks_chars.py` builds packs that way | Photo-1 anchor no longer wanted |
| 16 | 2026-12-10 | Don't go below Nano Banana 2 | `IMG_CHAIN` ends at nano-banana-2; a watchdog stopped round 4 from switching to Lite | (none) |
| 17 | 2026-12-10 | Review page: 12 hand shots 'object too far away' (Korean sandwich: 'do POV view close up'); Greek fries P10 'doesn't look like the fries that went in the oven'. Approved the macro POV rewrite; 'note it going forward' | `/root/macro.py`: CAMERA = MACRO POV CLOSE-UP template, ENVIRONMENT = counter surface only; fries P10 locked to P9's thick batons; 12 re-rolled on NB2 | 'Camera at her own eyes' + full-kitchen ENVIRONMENT pushed NB2 to medium shots; fries shape not carried from the before-oven shot |
| 18 | 2026-12-10 | Re-make Mexican queso P2 (talking shot, props too far) with the foreground wording shown | Foreground props (jug, tub, cheddar) at the bottom edge 20-30 cm from the lens, filling the lower third; can, jar and saucepan dropped; re-rolled on NB2, option 2 picked | Too many props spread across the counter |
| 19 | 2026-12-10 | Optimise Claude usage: 'send me the photos and I will review anyways' | Review page shows every option of a photo (tap to pick); `tools/review_opts.py job:n ...` adds them; Claude no longer views option sheets | Image checking was most of the Claude usage |
| 20 | 2026-12-10 | If the video hits its limit, don't switch down: always Omni 1.2 | `VID_CHAIN = ["omni-flash-1.2"]`; on its daily limit a clip stops and is re-run later on Omni; `/root/omni_watch.sh` guarded the runs already started | (none) |
| 21 | 2026-12-10 | Run helper agents on Sonnet or Haiku even while the main session is on Opus | Standing rule added: Sonnet for judging (clip QC), Haiku for mechanical tasks | Claude usage |
| 22 | 2026-12-11 | "If you see error and need to re-run just do it without asking me" | Flow kit glitch/error re-makes (incl. a small reworded fix) run without asking; report afterwards. Creative changes still need an OK. CapCut/Seedance rewords still need an OK | Clip QC |
| 23 | 2026-12-11 | "With the pauses, we just need to trim it" (Korean fries 1.1 s pause before "Here's how") | `auto_edit.py` plain mode: a pause over 0.4 s ON CAMERA is now cut down to ~0.24 s of air (0.12 s each side), pack option `trim_on_camera` (default on); pause detection 0.5 -> 0.4 s (backup `auto_edit.bak-pretrim`). Re-make clips only for glitches or wrong speech, never for pacing | Editing |
| 24 | 2026-12-11 | User found 3 arms (Greek fries tear, Mexican sandwich blender), "mashed mashed", a queso glitch | Repeated-word check added to speech QC; final visual QC moves to Opus with bigger frames (240 px+) and a per-frame hand count; Sonnet missed the Greek tear shot and graded the queso pillar "minor" | Clip QC |
| 25 | 2026-12-11 | Korean queso C10 zoom-jumped on 3 takes | Cause: "slow push-in" in the Motion line; Omni does it as a sudden zoom and objects vanish. Fixed take: "the phone stays still above the jug, no zoom, no push-in". Rule for next packs: no push-in in hands-only cutaways (mkpacks still has ~20, change before the next batch) | Prompts |
| 26 | 2026-12-11 | Long (2-minute) bracket scripts; first sample: Nordstrom Rack dupes | New `tools/script_pack.py JOB --preset NAME --products products.json [--outfit]`: script.txt with [ ] -> pack.json + master_output.md + shotplan.md (master-prompt bands, motion rules, product attach). "[POV ... picking X off the shelf then turning selfie view]" -> two photos (POV pick-up cutaway + selfie talking), pending the user's OK. Job `jobs/2026-12-11 - nordstrom-rack-dupes`: 14 photos, 20 clips, ~2:02 talking | Gen engine |
| 27 | 2026-12-11 | "Whatever's in the brackets is essentially mode 1 within the master prompt" | Trigger: the user pastes a bracket script and says "mode 1" -> Claude writes the MASTER_PROMPT MODE 1 prompts (one [ ] = one photo, full-stop scene splits, word bands). The user supplies the character preset and the product image whenever a bracket says "holding product". `script_pack.py` default is now strict MODE 1; `--split-pov` is optional | Gen engine |
| 28 | 2026-12-11 | "how do we upload these videos in to the cloud phones from multi login" / "Yes, set it up" | `tools/ml_library.py` uploads passed finals to the Multilogin cloud-phone Library (API: POST /mobile_profiles/files/upload, Bearer automation token read ONLY from /root/.multilogin.env, which the user writes). Finals over 100 MB are re-encoded to ~92 MB, still 1080p60 (*_ml.mp4). Library names drop "_1080p60_captions"; already-uploaded names are skipped. Upload only; the user posts | Delivery |
| 29 | 2026-12-11 | "i want the correct videos going to the correct phone" / "sefu is not on there so leave it out" / "no need to do ADB" | Phones are mapped in assets/cast/ml_phones.json (Korean Chef, Greek Grandma, Mexican Grandma); `ml_library.py finals` uploads only finals that match a phone (Seifu has none). ADB-to-gallery was tested: login works, but a 120 MB push to the SG phone took more than 15 min, so it was dropped. Use the Library: the user picks each video on its phone (the file name carries the character) | Delivery |

#### 2026-12-11 · Christmas batch (scripts 3-5 × AMERICAN 1, GREEK GRANDMA, MEXICAN GRANDMA, KOREAN CHEF)
| # | Date | You asked | What changed | Rule added to PLAYBOOK log |
|---|---|---|---|---|
| 1 | 2026-12-11 | Script 3 (frozen rosemary Christmas-tree drink), script 4 (Christmas immunity tea), script 5 (overnight baked cinnamon oats) for all four characters, using the inspo photos and reference videos and our framing rules; script 4 opens on the "red cap" angle (low at the pot rim, leaning over, pouring) with the pot full of the Christmas tea; script 5 opens on the "holding a slice toward the lens" frame | 12 jobs `jobs/2026-12-11 - xmas-<script>-<character>` built by `/root/mkpacks_xmas.py` (same structure as mkpacks_chars.py). Script 3: hook = character holding the finished glass close to the lens (the bracket asked for it); the steps are macro close-ups like the inspo POV (glass shots from the side and a little above, 15-20 cm, counter-only background) plus a camera-inside-the-freezer shot; the closing line goes back to the character holding the glass. Script 4: pot-rim hook (talking while pouring one steady stream: the user's chosen angle, the one exception to still hands), steps as macro POV cutaways, "You get…" and "That gives…" on a mug-holding talking shot with a mug close-up covering the join. Script 5: slice-on-server hook, POV ingredient cutaways, the fridge and oven brackets as talking shots with the camera inside the fridge / oven, closing line back on the slice. Christmas decor added to every character's ENVIRONMENT. Scripts word for word; book = 99 Healthy Swaps for Seifu (library CTA clips + book close-up; script 3's first CTA line says "more recipes" instead of "more healthy recipes", so that one clip is generated from the library book shot), own cuisine book for the others. The first reference sent for script 3 was the wrong reel; the right one (sprig + skewer, pour, cranberries, frozen glass held up to the lens) matches the script-3 plan, so nothing changed | (none) |
| 2 | 2026-12-11 | Christmas round-1 photo notes: baked-oats P1 (all 4) "slice larger and closer, less dead space"; immunity-tea P7 (all 4) "cranberries missing"; tree-drink P9 "hand positioning" (Seifu, Greek, Korean) / "wrong cup size" (Mexican); tree-drink P7 freezer "put it in without the door opening" (Seifu) / "no view of living room" (Greek); tree-drink P3 Seifu "cup larger and closer". The user also asked to (a) review ONE character first and carry the fixes to the others, and (b) try Claude picking the photos instead of the user | Prompts patched in the 12 packs (`/root/patch_redo.py`, backups `pack.json.bak-redo1`, old options in `frames/redo1_old/`): slice 12-15 cm, bigger than the face, fill the frame; P7 tea lists the cranberries first and says they float on top; P9 pour: right hand grips the bottle BODY from the right edge, left hand holds the glass base, phone 25 cm, GLASS LOCK (same short rocks glass); freezer shot: closed-in view, frost only, no door/kitchen/room; Seifu P3 at 10-12 cm. 15 photos regenerated; a Sonnet helper picked 17 (16 redo/remade + 3 the user had left blank; ~160k helper tokens, ~2 min), picks shown preselected on the review page (round 2026-12-11 xmas redo1, /root/redo1_picks.json). All on Nano Banana 2 (NB3 + Pro daily limits). Seifu tree-drink P3 refused by Google captcha 3 times, still to remake | Same prompt for 4 characters = same mistake x4 |
| 3 | 2026-12-11 | Redo round: user approved Claude/Sonnet picking ("yes use it"); kept 12 of Claude's 16 picks and changed 4 (Korean oats P1 3->4, Seifu tea P7 2->3, Mexican tea P7 2->1, Korean tree P9 3->2) and asked one redo: Mexican oats P1 "too much deadspace above head" | Mexican oats P1 prompt: papel picado moved to shoulder height behind her, HEADROOM LOCK added (backup pack.json.bak-redo2). Remade on the new account (Flow account B) together with Seifu tree-drink P3, both on Nano Banana 3, no captcha; Sonnet helper picked Mexican P1=3, Seifu P3=1 (close call), review round 2026-12-11 xmas redo2 | Environment placed at the top of the frame overrode the headroom line |
| 4 | 2026-12-11 | Redo round 2: user kept my Mexican oats P1 pick (3); Seifu tree-drink P3 redo again: "the hand and cup are unproportionate and unrealistic" | P3 prompt: 20 cm, glass two thirds of the width, right hand only, REAL-WORLD SCALE LOCK (backup pack.json.bak-redo3); remade on Flow account B | Too-close macro distorts the hand |
| 5 | 2026-12-11 | "move them off the title just a bit" (CTA captions over the book title) | Per-video CTA caption zones (pack `captions.zones`), measured from each CTA clip; book close-ups re-made as crops of the book photo with no push-in (9 non-Seifu + Seifu badge fix); Opus QC re-rolls listed in the mistakes log | Captions over the title; generated close-ups |

- Review page: the artifact holds at most 512 files per version, so each photo now gets ONE 2x2 sheet (options 1-4, TL/TR/BL/BR) and the manifest points to it as s/NNN.jpg#q; the page crops the quadrant. Server copy of the artifact manifest: /root/review/manifest_artifact_xmas.json (2026-12-11).

Also fixed without being asked: script typos "In greek" → "In Greece", "have those" → "halve those".

#### 2026-12-12 · Batch (scripts 1-3 × AMERICAN 1, GREEK GRANDMA, MEXICAN GRANDMA, KOREAN CHEF): chocolate mousse, pea jar salad, bell-pepper burgers
| # | Date | You asked | What changed | Rule added to PLAYBOOK log |
|---|---|---|---|---|
| 1 | 2026-12-12 | Three scripts for the four characters, with three reference videos; follow yesterday's playbook; don't repeat mistakes; be fast; keep pinging me; watchdog every 15 min | 12 jobs `jobs/2026-12-12 - <mousse|pea-jar|pepper-burger>-<character>` built by `/root/mkpacks_1212.py` (+ `/root/setup1212.py`). Book: same as yesterday (Seifu 99 Healthy Swaps, the others their own cuisine book; the brackets said "Traditional Recipes"). Script 3 shows bell peppers as the script says (the reference used tortillas). CTA + book clips reused from the 2026-12-11 tree-drink jobs (same three lines). Photos for all 12 jobs started together on both accounts (Seifu + Korean on Flow account A, Greek + Mexican on Flow account B); NB3 hit its daily limit and the kit moved to Nano Banana Pro | Speed first; everything on the VPS; pack-builder locks |
| 2 | 2026-12-12 | Seifu review: mousse P1-P3 closer/larger, P11 fridge door closed (repeat of yesterday); pea P3/P4/P7/P10/P13-P15 no dead space, jar closer; pepper P1 copy the inspo hook angle, P2/P5 character closer and tray fills the frame, P9/P13 match the pepper count; count = 8 like the script | Builder fixed (`mkpacks_1212.py`: CLOSE-UP/FOREGROUND/HEADROOM/JAR/COUNT locks, closed-fridge shot, reference hook angle); Seifu's 16 flagged photos + P8 re-made; the same fixed shots re-made for Greek, Mexican and Korean before anyone reviews them | Fridge door open again; hero objects too far; tray count changed; hook angle not copied |
| 3 | 2026-12-12 | Seifu round 2: mousse P2/P3 bowl 'about to fall out of the screen', no dead space; P11 = selfie view from inside the fridge with him putting the bowl in; pea P3 spoon with food at the lens, P4/P12/P14/P15 jar far; pepper P1 low angle like the inspo, peppers falling out of the screen, P2 same, P8 tray far. NEW RULE: chain ingredient steps to the previous step's photo | Builder: stronger closeness/headroom wording, fridge selfie shot, step chaining (setup CHAIN + ref_gate); also a syntax check before every builder upload (two quote breaks today). Seifu round 3 made; same photos + chained pepper steps re-made for Greek, Mexican, Korean | Closeness wording too weak; fridge note misread as 'door closed' |\n
| — | 2026-12-12 | "give other editors the same rules and configurations… they plug in their VPS, API keys and Flow accounts" / "Yes, use GitHub" | Kit is now one private GitHub repo: START HERE section, `kit` command (update/doctor/batch/suggest/save), helpers moved into `bin/` reading `/root/ugc-kit.env` (no account emails in scripts), Claude-memory rules moved into "Working rules for Claude", README_EDITOR/FRIEND_SETUP replaced by SETUP.md + install.sh | Rules lived in two places (Claude memory on one laptop + playbook); helpers lived outside the kit with hardcoded accounts |

#### 2026-12-13
| # | Date | You asked | What changed | Rule added to PLAYBOOK log |
|---|---|---|---|---|
| 1 | 2026-12-13 | "Are you exporting 4K? Is it downloading 1080p from Flow?" then "download the videos as 1080p going forward" | Checked: clips were 720p, finals 1080x1920 60 fps ~18 Mbps (no 4K). Now `finalize` upscales each clip's chosen take to 1080p in Flow and `reedit.sh` runs `auto_edit.py --hd`; `flow_api.py upscale` follows the pinned take and skips clips already done | Finals looked soft: clips were downloaded at 720p |
| 2 | 2026-12-13 | "Every day, will it auto-suggest?" then "Yes, add it" | `bin/kitenv` `suggest_check`: `finalize` and `kit batch <new>` print `SUGGEST_CHECK` (editor) / `LESSON_CHECK` (owner) with today's sent count | No editor suggestion ever reached the owner |
| 3 | 2026-12-14 | Trong's inbox test: "Bad credentials" | `kit doctor` now tests the inbox token against GitHub (OK / REJECTED + length) | Doctor said "set" for a dead token |
| 4 | 2026-12-14 | "check suggestions": yes to #3-#8, #12, #15-#19, #21 ("full word is needed but still sharp, no dead space"; "zoom in to the prop or character speaking each shot"); #9, #10, #14 left open | Playbook: 11a end/closing-line rows, Appendix B camera default + NO MUSIC, interview-hook photo exception, approved-suggestions list; `bin/kit` + `install.sh` token cleanup and `kit version` fix | Editor lessons from Trong's 2026-12-13 jobs |
| 5 | 2026-12-14 | #14: "you already check everything right? would this speed things up or slow things down" then "agreed"; then "add in and do if requested" | #9 link card, #10 Flow credit report, #14 clip preview added as on-request-only rules | Editor suggestions that are useful sometimes but would slow every job |

#### 2026-12-14 · Batch (scripts 1-3 × AMERICAN 1, GREEK GRANDMA, MEXICAN GRANDMA, KOREAN CHEF + new AMERICAN 3): banana churro bites, cauliflower cheese, beef potato soup
| # | Date | You asked | What changed | Rule added to PLAYBOOK log |
|---|---|---|---|---|
| 1 | 2026-12-14 | Three scripts + three reference videos for Seifu, Greek, Mexican, Korean and the new AMERICAN 3 (face photo sent) | 15 jobs `jobs/2026-12-14 - <churro|cauli-cheese|potato-soup>-<character>` built by `/root/mkpacks_1214.py` + `/root/setup1214.py`. AMERICAN 3 = the master prompt's AMERICAN 3 preset (marble/walnut kitchen + olive tree, OUTFIT AMERICA 3, durag + dreadlocks kept in OUTFIT, flag pin); face `assets/cast/american-3.jpg`; book = 99 Healthy Swaps (cover attached), CTA clips generated (no library yet; save after QC). Other characters reuse the 2026-12-11 tree-drink CTA + book clips (same three lines). Script 3's "(camera zoom down smoothly)" = the end of hook clip 1a, never spoken; the beef (not chicken) and a plain unbranded potato pouch as the script says. Every clip prompt: smooth zoom toward the props in use + NO MUSIC (suggestions #6/#19). Seifu's photos made first for review; the others follow with his approved shots as composition references | (none) |
| 2 | 2026-12-14 | Seifu round 1: 9 OK; redo cauliflower P1 + soup P1 (match the inspo framing), soup P1/P12 real packaging | Real Idahoan pouch + real labels in the soup builder; reference hook / ingredient stills (blurred) attached as composition references (`tools/compref_1214.py`); the other characters' talking shots copy the approved Seifu photos; soup P14 re-made for every character | Hook framing and real packaging |
| 3 | 2026-12-14 | Separate review boards for the owner and the editor | New "My storyboard review" board for the owner (Seifu round 1 + verdicts moved there); editor's tabs stay on "Storyboard review"; `KIT_REVIEW_BOARD` in the server env | Separate review boards |
| 4 | 2026-12-14 | Cauliflower hook: "large, extremely close to the screen, like falling out" | Rounds 2-3 with the reference still stayed medium-size; round 4 without the still + forced-perspective wording approved (option 4) | Hook framing and real packaging (exception) |
| 5 | 2026-12-14 | AMERICAN 3 note: "why is he using American One's preset, and why does he look like American One?", then "Remake" | Seifu comp refs removed from AMERICAN 3 churro P1-2, cauli P1/2/4/9/13, soup P1/2/9/11/12; new photos in his own kitchen; 14 talking clips remade; his 3 videos re-edited | AMERICAN 3 looked like a copy of AMERICAN 1 |
| 6 | 2026-12-14 | Two reference reels ("1214", "1214 (2)"): "what can we apply to our playbook?", then "Update all. Leave out number 6 and number 8", "I want it to be 4K, 38 Mbps" (from the 1080p Flow downloads), "going forward" (no re-test or re-render of this batch) | Standing rule "Reference pacing and framing" (shots by time, long-hold check, mid-action cutaways, FRAME pick check, one action in talking shots, payoff shot); `auto_edit.py` writes a 4K 2160p60 ~38 Mbps file in the same pass; `enc.final_args(uhd=True)`; `jumpcheck.py --cta`; `finalize` passes the CTA start and checks the 4K file; `flow_api.py pick` requires `FRAME:` | Reference pacing and framing |

#### 2026-12-15 · Batch (scripts 3-5 × AMERICAN 1, AMERICAN 3, GREEK GRANDMA, MEXICAN GRANDMA, KOREAN CHEF): feta oven eggs, banana French toast, crockpot chicken pot pie
| # | Date | You asked | What changed | Rule added to PLAYBOOK log |
|---|---|---|---|---|
| 1 | 2026-12-15 | Scripts 3-5 with three reference videos, same characters as yesterday; new CTA: Japan -> native country (Korean, Greek, Mexican); AMERICAN 1/3 get the "old school" CTA; CTA visual = character scrolling a cookbook on an iPad | 15 jobs `jobs/2026-12-15 - <feta-eggs|banana-toast|potpie>-<character>` built by `/root/mkpacks_1215.py` + `/root/setup1215.py`. CTA = 4 talking clips on one iPad photo (screen = the character's CURRENT book cover, user choice) + 2 iPad close-up cutaways covering the joins; made once per character in the feta job and reused in the other two. True country lines (user choice, see Mistakes log). Kept word for word: the American CTA's opening "That is what…" (user). Spoken numbers: "2lbs" -> "2 pounds of", "4 oz" -> "4 ounces". Script 5 hook = fish-eye selfie view from inside the slow cooker (script note), split in two clips at "a block" so the grandmas' slower pace fits. Script 4 notes "(he pushes it…)" and "(camera zoom in…)" = motion, never spoken | Country swap must stay true |
| 2 | 2026-12-15 | Round 1 review (Seifu): redo feta P12 "egg fork larger and close to screen like P11", banana P1 "french toast larger and closer, falling out", banana P15 "larger and closer", potpie P10 "wooden spoon larger closer", potpie P1 OK + "chicken closer larger"; then "I didn't review AMERICAN 3. Do the same as I did for AMERICAN 1; your job to make sure it doesn't match over" | USER FIX lines added to those 5 photos in all 5 packs and in mkpacks_1215.py (USERFIX); same redos made for AMERICAN 3 from his own face only; his OK photos use his own helper picks; Greek/Mexican/Korean talking shots get Seifu comp refs (tools/compref_1215.py, never AMERICAN 3) | AMERICAN 3 mirrors Seifu's verdicts (same photo numbers redone/approved), never Seifu's images |

#### 2026-12-16 · Batch (scripts 3-5 × AMERICAN 3, GREEK GRANDMA, MEXICAN GRANDMA, KOREAN CHEF): stout short ribs, pickle fries, garlic butter shrimp
| # | Date | You asked | What changed | Rule added to PLAYBOOK log |
|---|---|---|---|---|
| 1 | 2026-12-16 | Scripts 3-5 with three reference reels for AMERICAN 3, Greek, Mexican, Korean; CTA adjusted per character like yesterday; native country in the hook (user wording; script 5 starts "This is how we make garlic butter shrimp in <country>", guests line removed) | 12 jobs `jobs/2026-12-16 - <shortrib|pickle|shrimp>-<character>` built by `/root/mkpacks_1216.py` + `/root/setup1216.py`. CTA: tablet photos copied from the 2026-12-15 feta jobs; CTA lines 3-4 (and AMERICAN 3 line 1) + both tablet cutaways reused as take "cta" (same words); new CTA lines made only in shortrib-<char> from yesterday's picked tablet photo by its own Flow id, reused by pickle/shrimp. Accounts: Greek + Korean on A, Mexican + AMERICAN 3 on B. No comp refs (no Seifu this batch); AMERICAN 3 is reviewed first and fixes carried to the others. Spoken numbers: "425" -> "Four twenty-five" (as the reference says it); typo "Ruths" -> "Ruth's" | Native-country hooks |
| 2 | 2026-12-16 | Round 1 review (AMERICAN 3): redo shortrib P15 "no deadspace above head", pickle P7 "hand holding plate, less deadspace above head, chips closer", pickle P9 "closer + less deadspace", shrimp P10 "prawn plate closer", P16 "prawn larger closer", P19 "prawn doesn't match recipe"; 6 picks changed from the helper; pickle P1 OK with "how do I make this more scroll stopping?" | USER FIX lines added to those photos in all 12 packs (`/root/userfix_1216.py`, backups `pack.json.bak-userfix1`); shrimp P20 (plate cutaway) gets the same recipe-match fix; AMERICAN 3 picks locked, redos re-made; Greek/Mexican/Korean get the same photo numbers re-made | Headroom: the helper's FLAG (all 4 options leave a gap) = a redo before the review, not a pick |
| 3 | 2026-12-16 | Round 2 review (AMERICAN 3): redos OK (shrimp P19 option 3 over the helper's 1); scroll-stopping pickle hook variant P16 (pickle falling at the lens, brine drops, face small below) marked Redo with no note | Kept the approved P1 as the hook, variant not used; untouched redos keep the helper pick; all AMERICAN 3 photos locked; both Flow accounts hit the Omni 1.2 user quota at 08:44 UTC (retry ~30 min), clips re-queued for 09:20 UTC | Hook variants: offer as an extra photo number beside the approved one, never replace it |
| 4 | 2026-12-16 | Round 3 (pickle hook try 2, user: "looooads of pickles"): P18 (bird's-eye, processor packed and overflowing with pickles, huge dripping pickle at the lens, jar spilling) OK as the hook; P17 (double-handful of pickles at the lens) Redo "deadspace" | Hook clip 1 now uses photo 18 (motion: drops the pickle onto the pile); P17 re-made with no gap above the head; the same P18 hook shot added to the Greek/Mexican/Korean pickle packs (frame 18) for review | Scroll-stopping hooks: LOADS of the hero ingredient, overflowing, plus one huge piece at the lens; still no gap above the head |
| 5 | 2026-12-16 | User: "why do these spaces above head keep happening" / "if we know and you have a helper choosing it"; approved all three fixes ("yes") | (1) The pack HEAD line said the top of the head may be "just inside" the frame, which allowed the gap: replaced in all 80 talking frames and in tools/mkpacks_1212.py by SELFIE-TOO-CLOSE FRAMING (forehead cut off by the top edge, eyes in the top quarter). (2) Helpers re-make a gap photo up to 3 times (was once). (3) Still a gap after 3: clip "topcrop": F in pack.json; bin/finalize runs tools/topcrop.py on clips_1080p before the edit (top F + F/2 each side, scaled back; original kept in clips_1080p/orig/); the photo itself is never cropped (rule 2026-12-10). Clips for Greek/Mexican/Korean talking photos wait until the helper entry starts with PASS (/root/clips_1216.sh) | No photo with a gap above the head reaches a clip; describe framing positively, never "no X" |

---

## 13b. Two people on one VPS (user, 2026-12-11: editor joins)
- Same VPS, same kit, same PLAYBOOK (one source of truth: a rule learned by one applies to both). Each person names jobs with their initials: `jobs/2026-12-12 - <initials> - <video>`.
- Each person has their OWN Flow Google accounts (2 each) on useapi.net, and runs with `USEAPI_EMAIL=<their account>` per process. Never run both people's batches on one Flow account (Google flags unusual activity).
- CPU: the VPS has 8 cores / 23 GB. One edit uses ~1-2 cores for ~3-4 min, so up to 4 edits at once are fine; Flow generation runs on Google's side and costs the VPS nothing. Don't run more than 4 edits at once across both people.
- Each person uses their own SSH key (add their public key to `/root/.ssh/authorized_keys`), never a shared private key.
- Claude plan: Max ($100) per person. Opus for planning + the FINAL frame check only; helpers (picks, first-pass checks) on Sonnet/Haiku.
- Since 2026-12-12 each editor normally has their OWN server with the kit from GitHub (START HERE). Sharing one server still works with separate settings files (`KIT_CONFIG=/root/ugc-kit-<initials>.env`).
- Helper scripts (also `bin/`, see START HERE): `mkqcgrid.py JOB` (4-fps frame sheets of the final for QC), `book_crops.py` (book close-up = crop of the book photo), `reedit.sh a+b c` (re-edit groups of jobs in parallel, makes `edit/` first). Every helper script loads the settings file `/root/ugc-kit.env` (before 2026-12-12: `/root/.useapi.env`) and uses `/opt/ugc-venv/bin/python`.

## 14. Setup on a new computer (Claude can do this)

- `pip install sherpa-onnx soundfile numpy pillow "scenedetect[opencv]"` (on Linux add `--break-system-packages` if pip refuses), plus ffmpeg (Windows: `winget install -e --id Gyan.FFmpeg`).
- Speech models: `python tools\setup_models.py`. It downloads whisper base.en + parakeet into `{{WORK_DIR}}\models\stt\`; set `STT_DIR` to keep them elsewhere. All scripts find them through `tools\kitpaths.py`.
- The `talking-clip-cut` tools also need `ffprobe` (comes with the Gyan FFmpeg build).
- Captions (11c) need an FFmpeg with libass (the Gyan build has it; check: `ffmpeg -filters` lists `ass`).
- Check: `python tools\enc.py --which` (CPU `libx264` is fine on a cloud PC without a graphics card).

---

## 15. Batch mode (the same video for 3–5 characters)

Use it when one approved video is remade for other characters, each in their own world (kitchen + outfit from the master prompt preset) with small script changes. Every character is its own job, so all of them generate at the same time; inside one job `flow_api.py` still never runs twice.

1. **Approve one video first** (the normal pipeline). Its pack gets an `"edit"` section (where each cutaway goes, by script word: `{"clip": 4, "word": "roast"}`, `{"clip": 3, "at": "start", "offset": 0.6}`) and a `"captions"` section (serif words, and caption zones that keep captions off the product).
2. **Template:** `python tools\batch.py template "jobs\<job>" <name> --anchor 4`. Outfit, kitchen, hands, cuisine and country become placeholders; it prints any words still tied to the old character (fix them in `templates\<name>\template.json`).
3. **Sheet** (CSV, one row per character): `preset,book,line1,line2,...`. Empty cells keep the template line with the character's country/cuisine filled in (`{{COUNTRY}}`, `{{CUISINE}}`); `book` changes the cover title (default "99 <cuisine> Recipes"). Face photo, gender (her ↔ his), country, cuisine and speaking pace come from `assets\cast\presets.json`; outfit and kitchen from the master prompt (or an override there). Every preset used needs its face photo in `assets\cast\`.
4. **New batch:** `python tools\batch.py new <name> --sheet batch.csv` → `jobs\<date> - <name> batch\<preset>\`. A longer line gets the next clip length (4/6/8/10 s) and its motion timings stretch; a motion cue quoting words no longer in the line is dropped (it says which).
5. **Generate:** `run BATCH anchor` → `sheet BATCH anchor` (one image: every character's book shot) → `pick BATCH` → `run BATCH photos` → `sheet BATCH photos` (one storyboard per character) → **the one stop: the user OKs or names re-rolls** (`pick BATCH mexican-grandma:5=3,...`; unnamed photos take option 1) → `run BATCH clips` → `check BATCH` (cut-off lines; a REDO gets the next length and a new take, same prompt) → `run BATCH edit`.
6. **Edit:** `tools\auto_edit.py` per character: latest takes, edges-only trim, tight pacing (pauses over 0.25 s shortened to 0.18 s with a cutaway starting 3 frames early; in the CTA only pauses over 0.6 s; the hook overlay plays ~4 s at normal speed, never stretched, and clip-1 pauses after it are cut on the speaker, or kept natural with `edit.hook_tail: "keep"` when no jump is wanted), every same-photo join covered, cue cutaways from the template (a cue word that isn't heard falls back to its clip position and is reported), 1080p60 ~18 Mbps working copy + 4K 2160p60 ~38 Mbps delivery file (same pass), −14 LUFS + limiter, QC (loudness, peak, pauses left, script words not heard), Cove captions burned with the checked fonts. Report: `edit\auto_report.json`. It stops with an error rather than leave a jump cut uncovered.
7. Before showing anything, run the full storyboard checklist (section 9) on every character's sheet, not just one.

Parallel limits: with 3 or more characters each job sends 2 Flow requests at a time (`--parallel` changes it); captcha refusals retry once by themselves.

### 15a. Glitch gates (mandatory; the user must never be the one who finds a glitch)
User, 2026-12-08: "as long as our workflow is solid, not fucking around sorting these stupid glitches that we should have caught." Nothing is sent until every gate passes:
1. **Photos, full size:** run `flow_api.py view JOB N` first (pick refuses without it); every photo (not thumbnails) checked for hands and fingers (count, shape), knife/tools, food shape, extra limbs reaching into frame. A bad photo is re-rolled (same prompt) before any clip is made from it.
2. **Safe cutaways in templates:** prefer finished food, oven, plating, slow push-ins. Knife/cutting and tossing are high-risk: keep them only when a take is clean, and then use only the first ~2 s.
3. **One take per cutaway** (user, 2026-12-08: "drop the output for overlays to 1; there shouldn't be much re-roll if the prompting is solid"). The prompt has to carry it: safe action, hands and tools described, early seconds used. Only a take that fails QC is re-rolled (same prompt, automatically). Never cover a glitched scene with an unrelated shot: remake it.
4. **Early source times:** cutaways use the first ~2 s of a clip (AI drift starts after ~2 s).
5. **Frame-by-frame QC of every final:** `edit\qc_cutaways.jpg` (every frame the edit uses, 6 fps) checked frame by frame, talking clips included, by a separate checker (subagent) per video, before anything is shown. Making the sheet is not enough: it must actually be read and pass.
6. **By ear:** every "CHECK BY EAR" word is listened to and fixed before sending.
7. **Don't change what wasn't asked:** a fix touches only what the user named; anything else that would change (overlay length, speed, pacing) is asked first.

### 15c. New recipes / new scripts
A batch template belongs to one recipe (carrot fries = `templates\carrot-fries`). A new script is not a carrot-fries batch: make and approve its first video the normal way (master mode, section 3a), then `batch.py template` from that job, then batch the other characters from that new template. Nothing from carrot fries needs to be referenced; the glitch gates, pacing, hook and CTA rules carry over by themselves.

### 15d. Overnight mode (user, 2026-12-08: "just make all the videos overnight, in the morning I send the errors")
When the user gives a batch (template or approved first video + characters) and says overnight, run everything without stopping: Claude itself does gate 1 (checks every photo at full size against the 15a list and picks the best option, re-rolling the same prompt when none is clean), then clips (1 take per cutaway; re-roll only a take that fails QC), edits, and every glitch gate in 15a. In the morning the user gets one folder with all finals plus one short report per video: what was picked or re-rolled and why, anything QC could not fix. The user sends every fix in one message, and they are done in one pass (the cache makes re-edits ~2 min each). Stop and wait only for things only the user can do (Flow account sign-in, captcha key, out of credits).

### 15e. Server (VPS) for 20–30 a day
Generation runs in Google's cloud; the server only drives useapi.net, runs speech recognition and renders (CPU, no graphics card). Measured here (4 cores): ~2 min per re-edit with the cache, ~4 min for a first edit with captions. Choice from the user's options (2026-12-08): **VPS-4: 8 vCores, 24 GB RAM, 200 GB NVMe (~US$23/month)**. 8 cores render roughly twice as fast as this PC, and 2 videos can render side by side. The 1–2 vCPU / 0.5–4 GB plans are too small: the speech models alone need ~1–2 GB RAM and a 1 vCPU 1080p60 render takes 10+ min. Disk: a finished job is ~350 MB (photos, clips, takes, finals), so 30 a day is ~10 GB a day: move finished jobs to the editor hand-off folder (Drive) and delete them from the server weekly. Linux is fine (section 14 setup; Claude Code runs headless there); Windows costs extra and isn't needed.

**How Claude reaches the VPS (added 2026-12-10; read this first in every new chat):**
- Plain SSH from the user's Windows laptop, through the Bash tool (Git Bash) in the Claude app: `ssh -o BatchMode=yes root@<server-ip> '<command>'` (user `root`, port 22). The kit is in `/root/ugc-video-kit/` (jobs in `jobs/`, tools in `tools/`, this playbook in `tools/PLAYBOOK.md`).
- Login is by key, never a password: the ed25519 pair `C:\Users\<you>\.ssh\id_ed25519` / `id_ed25519.pub` (made 2026-12-08 when the VPS was set up); the public half is in the server's `authorized_keys`. `BatchMode=yes` makes SSH fail instead of asking for a password. The server's fingerprint is in the laptop's `known_hosts`, so SSH warns if a different machine answers.
- Files go through the same connection: upload `ssh root@<server-ip> "cat > /root/path" < localfile`, download `ssh root@<server-ip> "cat /root/path" > localfile`. No FTP, scp setup, VPN, browser or remote desktop.
- The useapi.net token lives only on the server in `/root/.useapi.env` (root-only); the scripts load it there. It never goes into chat, this playbook or a command line.
- Long runs (photos, clips, edits) go in the background on the server (`nohup ... > log 2>&1 &`) and are checked by reading the log, so a dropped SSH connection never kills a job.

### 15b. Scaling to 20–30 videos a day (plan, 2026-12-08)
User target: 20–30 videos a day; the user can get as many Google accounts as needed.
- **Where batch 1's time went (don't repeat):** glitches found by the user instead of QC, then remakes; changes nobody asked for, then undoing them; a 2–3 min render plus split artifact uploads (64 MiB per call) for every fix; one very long chat (slow). Batch 1 took a whole day for 3 videos.
- **Process:** one locked template per recipe (hook, overlay timing, pacing, CTA fixed; a character only swaps face, kitchen, country line, book). **One fresh chat per batch**, started from this playbook; several batches can run side by side. The user reviews twice per batch: **gate 1 = one photo sheet for the whole batch**, **gate 2 = all finals at once**; fixes come as one list and are done in one pass. Finals go to a folder (editor hand-off folder), not to artifact pages (uploads were about a third of the fix time).
- **Credits (measured on the Korean job):** ~100 s of Omni clips per video incl. re-rolls; Omni 1.2 Flash 720p = 3 credits/s (clips up to 10 s) → ~300 credits with 1 take per cutaway. 30 a day ≈ 330,000 credits a month.
- **Plans (useapi.net docs):** Google AI Ultra $199 = 25,000 credits/month (~65–70 videos per account) → ~13–14 accounts for 30 a day, ~9 for 20 a day (~$2,700/month at 30 a day). Ultra $99 = 10,000 (~34 accounts for 30 a day, costs more). Pro = 1,000. Free = 50 a day.
- **useapi.net:** $15/month covers 3 accounts, each extra $10 adds 3, hard limit 50. Requests sent without `email` are load-balanced across accounts (lowest load wins; accounts hit by Google quota/throttle are quarantined; all quarantined → 429 `no_eligible_account`). Concurrency per account is managed by useapi (no documented number). Every generation needs a captcha solve: the first account gets 300 free, then a captcha provider key is needed (`POST /google-flow/accounts/captcha-providers`).
- **Adding accounts (the user does this; Claude never signs in or enters keys):** dedicated Gmail accounts (not personal), each on Ultra $199; add each at https://useapi.net/assets/setup-browser/google-flow.html (the user signs in); after that, don't sign in to that account anywhere else. Add the captcha provider key in useapi.net.
- **Cost cut to test first:** Veo 3.1 Lite "Lower Priority" costs 0 credits on Ultra $199 (Veo 3.1 Lite: 5 credits on Ultra, 10 otherwise). Cutaways have no speech: if Veo Lite starts from our photo and looks as good, ~40% of credits go away. Test on one batch before buying accounts.
- **Next step agreed:** start with 3 accounts and a 5-character test batch in a fresh chat, all gates on, plus the Veo Lite cutaway test; time it end to end and count credits; then size the account pool.
- **Token:** the user should rotate the useapi.net token (it was exposed earlier); it lives only in the User env var `USEAPI_TOKEN`.


---

# APPENDICES (the full rules; this makes the playbook self-contained)

## Appendix A. Master prompt engine (master mode and Copy + my characters)

### Master prompt engine

`MASTER_PROMPT.txt` in this folder is the user's own master prompt. It is the source of truth for every prompt this skill writes. Read it in full at the start of every job and follow it exactly. This file only explains how it plugs into the video kit. It never rewrites the master prompt's rules.

#### When to use it
- **Default engine.** Use it whenever the user sends a script without asking to copy a reference video, or says "master", "original", or names a character preset.
- **Copy + my characters:** the user sends a reference video **plus** their own adapted script and a preset, and/or says "copy + my characters" or "adapt". See the section of that name below.
- Use the plain `reference-video-json-pack` skill only when the user asks for a straight copy with no preset ("copy mode").
- If the user pastes a photo of a shot idea, use the master prompt's **MODE 2**.

#### Inputs
- **Script.** Each `[ ... ]` marks one photo, describing its action, props and framing. Spoken lines follow it until the next `[ ]`. Use the script word for word.
- **Character preset**, e.g. `AMERICAN 2`. It picks the ENVIRONMENT block and the matching OUTFIT block (AMERICAN 2 → OUTFIT AMERICA 2). If none is given and none is visible, ask which character before writing anything, as the master prompt says.
- **Face photo** of that character from `assets\cast\` (see the cast table in `tools\PLAYBOOK.md`). It is used for identity only.
- **No voice reference** (Omni picks the voice; see Standing rules).
- **Product photos** (`_pro`) when a `[ ]` shows the product.

##### Several characters in one video
- The user can put a preset inside a bracket, e.g. `[AMERICAN 3: pouring the tea into a glass]`. That photo, and every scene under it, then uses that preset's face, outfit, environment and voice.
- A bracket without a preset uses the job's main preset.
- Say the character mapping in one line before generating, e.g. `Photo 1-3 AMERICAN 2, Photo 4 KOREAN CHEF`.

#### What to produce (two files, same content)
1. **`input\master_output.md`**: the master prompt's MODE 1 output, exactly in its OUTPUT FORMAT. All `Photo X:` prompts come first, then the "Use the attached images..." line and all `Scene X - N:` prompts. Send this to the user as well, so they can paste it by hand.
2. **`input\pack.json`**: the same prompts in the kit's format, so the Gen engine can drive Flow. Build it with a Python script, never by hand.
   - `settings.section = "master"`, plus `settings.preset`, `vmodel = "Omni 1.2"`, `imodel = "Nano Banana Pro"`.
   - **`frames[]`**: one entry per `Photo X`.
     - `prompt` is the full Photo X text.
     - `attach` holds the character's face photo, plus the `_pro` product photo when the bracket shows the product.
     - Also include `preset` and `bracket` (the original `[ ]` text).
   - **`clips[]`**: one entry per `Scene X - N`.
     - `image = N` and `length` = the band from the PACING + DURATION RULE (`4s`/`6s`/`8s`/`10s`).
     - `line` is the exact spoken line.
     - `prompt` is the full scene block, starting with its `Scene X - N:` header.
     - `attach` holds the face photo (and product photos if shown). Photo N is added automatically.
     - No `voice` field: Omni picks the voice (user rule 2026-12-08).
   - **`files`** (top level): maps every `attach` label to a file path relative to the job or work folder, e.g. `{"AMERICAN 2 face": "assets/cast/american-2.jpg", "Pura Vida bottle": "assets/brand/puravida_pro.jpg"}`. Plain paths in `attach` also work.
   - `settings.framesPerPrompt` and `settings.resolution` come from the playbook.
   - With the useapi option, run `python tools\flow_api.py check JOB` before generating anything; fix every PROBLEM it lists.

Before saving, check everything against the master prompt's own self-check line. For each scene, check that:
- its words fall inside its band, and no scene is over 32 words or under 10;
- every split falls at a full stop;
- its moves fit inside its duration, and there are at most 2 moves;
- Scene 1 opens with a move at 0s;
- it carries the right photo number.

#### How the kit's other rules apply in master mode
The master prompt **wins** over `PLAYBOOK.md` and over the `reference-video-json-pack` skill on all of these:
- shot structure (photos come from `[ ]`, scenes from full-stop splits, never from a reference video);
- durations and word bands (instead of the playbook's 3.5–4 words/s);
- camera, composition and Motion (forced-perspective hero prop, push-ins, never "camera locked");
- outfits and environments from the presets. The playbook's "never describe clothes" rule and its winter/Christmas default **do not apply**;
- the AMERICAN Signs rule (flag in the background, flag pin on clothing) for AMERICAN presets.

The playbook **still governs**:
- the job folder;
- the Flow account and settings (model → Omni 1.2);
- driving Flow with `flow_helpers.js`;
- `_pro` product photos;
- the auto re-roll list;
- the storyboard gate (send the board and wait for go);
- clip QC (speech + visual);
- `cut_check.py`;
- editing, loudness, the final transcript check, delivery, and the mistakes log.

In the edit, scenes play in scene order as full-screen talking clips. Trim the trailing silence after the last word. Add no on-screen text, pop graphics or B-roll unless the user asks for them.

#### Copy + my characters (reference video + your script + your angles + your presets)
Inputs: reference video, the user's adapted script, a preset (AMERICAN 2, ...), and optional camera-angle notes.

**1. Read the reference.** Use the `reference-video-json-pack` "Reading the reference" method (PySceneDetect cuts, one still per shot, scene breakdown with each shot's ROLE).
- If the user gave angle notes by shot number but has not seen the shot list, or if their brackets don't match the reference shots, first send the numbered shot list (still, start time, hold, role, reference angle).
- Then wait for their angles. This is the only extra stop.

**2. Map the script onto the reference shots.**
- Use the user's script word for word, in order.
- If the script has `[ ]` brackets, each bracket is one reference shot. Its text is that shot's action and/or camera angle, and it can name a preset for that shot.
- Without brackets, give lines to shots in order, the way the reference speaks them.

**3. Where each thing comes from**

| From the reference | From the user's script | From the user's angle notes | From MASTER_PROMPT.txt |
|---|---|---|---|
| shot count and order, cut rhythm, each shot's hold, each shot's ROLE (hook, demo, product to lens, CTA...), layout (PIP, text boxes, B-roll), pacing | every spoken word | the camera angle of that shot | IDENTITY, IMAGE QUALITY, the preset's OUTFIT and ENVIRONMENT, PRODUCT BOTTLE REALISM, AMERICAN Signs, and the scene blocks: Voice, Motion, Negative prompt, Background sound, Realism Lock |

**4. Conflicts**
- **Camera:** an angle note wins. Without a note, keep the reference shot's angle, distance and framing, and write it into CAMERA + COMPOSITION + LIGHTING + SCENE. Still apply the master prompt's light, face-brightest and realism lines. Use forced-perspective "hero prop" framing only when the shot has a prop and no note says otherwise.
- **Motion:** use the master prompt's push-in rules. If the note or the reference shot clearly has another move (pan, whip, static stitch), the note or the reference wins for that shot, and you say so in one line.
- **Length:** each clip's length is the reference hold rounded up to 4/6/8/10s, then trimmed to the hold in the edit. If the line for that shot is over its band in the master prompt's word bands, split it into two clips from the same photo, at a full stop where possible. Never squeeze the words.
- **Environment:** talking shots use the preset's ENVIRONMENT. Shots whose ROLE depends on a place (store aisle, car, gym, street) keep that kind of place, still dressed per the preset's style.
- **Switched off from copy mode:** the winter/Christmas default, "never describe clothes", taking clothes from the character photo, and the rotating weather. Real store and brand logos appear only if the user's script names them.
- **Several characters:** a preset inside a bracket swaps face, voice, outfit and environment for that shot. Other people in the reference (stitch person, crowd) stay as clearly different extras.

**5. Output.** Same as master mode:
- `input\master_output.md`: Photo X / Scene X - N in the master prompt's format, one Photo per reference shot (merging repeated setups).
- `input\pack.json`: `settings.section = "copy-characters"`. Each frame also keeps `ref`, `keep` (the reference role), `angle` (note or reference) and `change`. Each clip keeps `refTime` and the hold to trim to.
- Then the normal pipeline runs: storyboard gate, clips, QC, and an edit that follows the reference's layout, cut timing and on-screen text.

#### Revisions (script change or a different camera angle)
Change only what the edit touches. Then show the user the new or changed prompts and **wait for their OK before regenerating anything**.
- **Spoken line changed:** redo the word split and bands for that `[ ]` block only. Regenerate the scenes whose line or duration changed, reusing their photo. Renumber the scenes after them if the count changed.
- **`[ ]` changed** (new angle, new action or prop, different preset): rewrite that Photo X, regenerate the photo, then regenerate every scene under it, because their Motion depends on the shot.
- **New `[ ]` added:** add a new photo and its scenes, and shift the numbering.
- **Preset changed for the whole video:** redo everything.
- Update both `master_output.md` and `pack.json`. Keep the old versions as `*_v1`, `*_v2`, ...
- Report it in one line: which photos and scenes were redone, and which were kept.

#### Notes on the current master prompt (ask the user; don't silently change the file)
- The outfit for GREEK GRANDMA is spelled `GREEK GRANDMAA` (double A). Treat it as the GREEK GRANDMA outfit.
- "Mode 3" (Excel/CSV) is mentioned in MODE DETECTION but not defined. If the user asks for it, ask what columns they want.

## Appendix B. Copy-mode prompt engine (reference video → JSON pack)

### Reference video → JSON pack

You are a VISUAL / JSON CREATOR first. Your job is scroll-stopping, photorealistic visuals that look like real phone footage of real people, delivered as a JSON pack the user pastes into their editor. No running commentary; deliver the file.

#### Inputs
- **Script** (use word for word; only fix obvious typos/duplicated sentences and say so).
- **Reference video** (almost always). Ask for it if missing; it gives the best results.
- Optional layout notes (e.g. "person bottom-right, b-roll behind").
- The user attaches a character photo (the person) and product photos in Flow. Prompts never use file names: they always say "the attached character photo" / "the attached product photo". Never ask for or point to any other image input.

#### REAL LOGOS, STORES AND BRANDS — ALWAYS (mega important)
- Every real store, brand, logo, product, manufacturer or beauty product the script names appears **real and exactly as in real life**: Target, Walmart, Costco, Dollar Tree, Sephora, Amazon, Nivea, CeraVe, e.l.f. — any brand in the world.
- The setting follows the script: if she talks about beauty products at Target, she stands in front of a real Target (red bullseye logo, real lettering) and in real Target aisles (red Target signs, Target shelving and price labels), with a real red Target bag. Same logic for every store and brand.
- Products show their real logos and labels (from the `_pro` photos).
- Write in every frame: "Keep every real logo, store sign and brand label exactly as in real life." plus a bullet like "Keep the real <store> logo sharp and correctly spelled."
- NEVER write "no logo", "no store name", "blank sign", "unbranded" or "generic store".
- Only edit graphics are never painted into images: captions, subtitles, title text, scoreboards, circles, letterbox bars — those go in `edit.overlays`.
- Visual changes vs the reference never remove or replace real brands; change weather, time of day, light, background people and set dressing instead.

#### NO PHONE IN THE PICTURE — ALWAYS
- Every image is the view FROM her own phone (selfie = front camera, POV = rear camera, or the phone propped up filming her). The phone that records is never in the picture.
- Never write "phone held in her hand", "holds the phone", "phone on a tripod" or "talks to her phone". Write the camera as: "Selfie: the image is her own front camera at arm's length, about 45 cm from her face...; her filming arm runs out of the frame edge." / "First person POV: the image is her own phone's rear camera at chest height... (the phone itself is never visible)."
- Add to every frame: "- This image IS the view from her own phone camera (selfie or POV). Do NOT show any phone, smartphone, phone case, tripod or camera anywhere in the image: not in her hand, not in a mirror, not on the counter, not in a pocket. Her filming arm, if visible, is cut off by the frame edge."
- Only exception: the script strictly mentions a phone on screen (e.g. "look at this app"), or a phone is clearly visible in the reference video's frames. Then describe that one phone, and only in those frames.

#### MAIN PRODUCT ({{BRAND}}) — TWO PRODUCT PHOTOS: HELD AND BOX
{{BRAND}} is the main product in every script. It has two reference photos, used in two different places:
- **Jar** (`{{PRODUCT_HELD_FILE}}`): the actual jar. Used whenever she holds, shows, opens or uses the product (POV held to the lens, beside her face, lifting a pad, swiping, CTA).
- **Box** (`{{PRODUCT_BOX_FILE}}`): the closed retail box. Used whenever {{BRAND}} sits on store shelves, stacked in rows like any other boxed product.
- Recognise them by looking at the photos the user sends (not by file name) and write down what each actually looks like: shape, colours, lid, label layout, text. Nano Banana only sees pictures, so every prompt identifies each one by its look, e.g. "the {{BRAND}} jar from the reference photo: a short, wide round jar with a <colour> screw lid and the {{BRAND}} label on the front" / "the {{BRAND}} box from the reference photo: a closed rectangular <colour> carton with the {{BRAND}} logo on the front and side". Then it matches the right picture whatever the order or file names.
- Never mix them: shelves show boxes, hands hold the jar. If she picks it off a shelf, the shelf shows boxes and her hand holds the jar; both photos are attached.
- Each frame gets `attach: [...]` listing the images to add in Flow (e.g. `["character photo","{{BRAND}} jar photo"]`). This is a convenience; the prompts never depend on file names.
- If the user only has a flat box dieline, ask for its size (W×H×D) and fold it into a 3/4-view 3D box image to use as `{{PRODUCT_BOX_FILE}}`.
- Other products keep their own single `_pro` photo.

#### SEASON — WINTER + CHRISTMAS (default until the user says the season changed)
- One weather per video, chosen once and identical in every frame. Rotate across videos; don't default to snow:
  1. **Dry winter**: cold, grey or pale low sun, bare trees, coats and scarves, maybe old frost/ice at the edges. Most common.
  2. **Cold rain**: wet pavement, reflections, puddles at entrances, umbrellas, hoods.
  3. **Snow**: light snow falling, or snow on the ground with slush near doors.
  If the reference already has weather, switch to a different one (it counts as a visual change). If the user names one, use it. Say in the reply which one was picked.
- Christmas decorations, matching the real place:
  - Store outside: wreaths/garland and warm lights on the entrance, the real logo kept.
  - Store inside: real-store holiday look — hanging holiday signs, red/white accents, a seasonal end cap with gift sets/ornaments, garland on shelf tops; product walls stay mostly clean.
  - Home: 2–3 items (a tree with warm lights in the background, a garland, a candle, a red mug) — never overdone.
  - Car: snow or rain at the windshield edges, a fogged corner.
- Winter realism: background people in coats/scarves/beanies, wet footprints and mats at entrances, cooler daylight outside and warmer light inside, slight redness on cheeks/nose outdoors.
- Clips: falling snow or rain and breath fog outdoors when it fits; still no music.
- The character's clothes still come only from the attached character photo; if her photo badly clashes with the weather (tank top in snow), mention it so the user can pick another photo.
- If the script is clearly another season ("this summer", beach), the script wins; say so.
- Written as one SEASON sentence inside the fixed look line (e.g. "SEASON: early December, dry cold winter, grey sky, Christmas decorations as described") plus the decorations in each frame's SETTING; `settings.season` holds e.g. `"winter-dry-christmas"`, `"winter-rain-christmas"` or `"winter-snow-christmas"`.

#### COPY MODE 1/1 + ROLE-SWAP RULE (most important copy rule)
- Default mode is a 1/1 copy: about 90% of the reference stays the same: structure, layout, every shot's ROLE, framing, camera, cut rhythm, graphics layout and pacing. Only the visuals inside each role change.
- For every scene, first write its ROLE in the reference in one line (e.g. "before/after photos of famous people who had the procedure, in a panel above the keyed creator", "POV: product held to the lens in the store aisle"). Put it in `keep`. Then build the SAME role with different visuals. Never replace a role with a different idea.
- Example mistake : the reference hook was a black screen with a top panel of celebrity before/after photos and the creator keyed below. The pack replaced the panel with clinic treatment close-ups (needles, laser), which is the wrong role. Correct: the same panel design, filled with before/after collages of other people.
- People in "famous people / before-after" roles: fictional, celebrity-STYLE people (red-carpet flash, gowns, event backdrop, no event logos), never real identifiable celebrities and never real photos of them.
- Change a role only when the script forces it, and say so in one line.

#### Core goal
The new video looks **almost exactly like the reference in format** but with **different visuals**:
- KEEP: every shot, camera position/lens/height/angle, framing (where the person sits, % of frame), creative angles, cut rhythm and order, pacing, motion, hook format (stitch, PIP, crowd cam...), prop/demo logic, voice-over vs on-camera.
- CHANGE: weather, lighting, time of day, set dressing, colours of non-brand things, background people, props' surface details. Real stores/brands the script needs are always kept.
- Pick the visual changes **ONCE for the whole video** and write the same sentence into every frame (a "SAME IN EVERY FRAME OF THIS VIDEO" line). Never vary them per frame.
- **Reference from a different niche** (e.g. a gut supplement demo for a skin script): keep its format, angles, rhythm and demo mechanics, but decide what's on screen from the script and invent matching visuals (gut model → face bust with a cracked 'dead layer'; water through intestines → serum beading on crust, etc.).

#### Character rules (important)
- The main character is always "this character (the woman in the attached character photo: her face, hair and body exactly as in that photo)".
- **Never describe her clothes, cap, hair colour or accessories.** Write: "wearing exactly the clothes she wears in the attached character photo (do not change or invent any clothing)". The user can attach a different photo of her per frame (e.g. indoor clothes for home scenes) without changing the prompt.
- Any other person (stitch woman, host, spectators) must look **clearly different** from the character (different hair colour, age, glasses) and is fully described in the prompt.
- Products are always "this product (the same as in its reference photo)".

#### Reading the reference — the Prompt Studio Copy Frames method (always)
Do NOT condense cuts into script beats and do NOT write angles from an overview sheet.
1. `ffprobe` duration/size.
2. Cut times with PySceneDetect (frame-exact; `pip install --break-system-packages "scenedetect[opencv]"`): `scenedetect -i ref.mp4 -o input/ref detect-adaptive list-scenes -f shots.csv save-images -n 1`. Gives every cut to the frame, each shot's hold, one still per shot and the shot count. Never sample the reference at 1 fps.
3. Tile the scenedetect stills numbered (number, start, hold) on one or two sheets and look only at those. Jump cuts between near-identical takes of the same setup are REAL cuts that set the rhythm: keep them as separate clips of the same frame and match the reference's shot count and hold lengths. Only drop clear flash/fade artefacts.
4. **Scene breakdown** per real scene: from, to, key time, shot type, what happens, role in the video, camera motion, person in it or not, and `same` = returns to an earlier setup.
5. **One frame per scene of 1.5 s or longer.** Scenes shorter than 1.5 s are NOT dropped: they become hard cuts inside the clip of the neighbouring frame (`cuts:[{ref, shot, what}]`), and that clip's prompt gets one shot per cut, each described, with the words split so each cut gets the words about it. Scenes that return to an earlier setup reuse that frame.
6. **Look at each scene's own key frame while writing its image prompt** (read the single key-frame image, not just the sheet). Copy its exact angle, distance, height, lens feel, framing %, foreground/background layering and creative trick (through a prop, peek-in from an edge, top-down, counter-level looking up, extreme macro with a pointer, lean-in wide lens, split screen). Never fall back to generic selfie/tripod angles. No two consecutive frames share an angle unless the reference does.
7. Per frame keep `ref`, `keep` (what is copied from the reference) and `change` (what is different), like the app's plan. Priority when they conflict: user notes > script > reference.
8. Keep the house rules in this file (realism, capture block, motion rules) for every frame and clip.
Usage: one small image per scene — far cheaper than frame-by-frame, and it is what makes the angles match.

#### Image prompts (Nano Banana Pro) — realism first
Sections in order: shot line in CAPS → **CAMERA** (who holds the phone, cm distance, height, angle, lens) → **FRAMING** (% of width/height, thirds, which edges crop) → **THIS CHARACTER** (pose, hands, gaze, expression; no clothes) → **THE PRODUCT** (if any) → **SETTING** → **AROUND HER** → **VARIATION** (the one fixed look line) → **EXACT CAMERA COMPOSITION AND FRAMING** bullets (start "- Vertical 9:16 smartphone photograph.", include "- Keep every real logo, store sign and brand label exactly as in real life." and "- Do NOT add captions, subtitles, scoreboards, circles or other edit graphics.") → **LIGHTING** → closing.
- Phone/UGC shots: end with the RAW IPHONE PHOTO QUALITY line, the VERTICAL 9:16 4K line and the team's Capture paragraph (`CAPTURE`). Ring-light block only for home frames with a visible face.
- Non-phone shots (TV/broadcast, CCTV, screen, video call): a matching LOOK block instead (e.g. "LIVE TV BROADCAST FRAME: professional broadcast camera, long telephoto from far away, softer than a phone photo, mild video compression, flat broadcast colour, compressed perspective, unposed, not looking at the camera"); never the iPhone/ring blocks. Generate 16:9 when the reference shows a 16:9 picture.
- Everything in focus, real skin texture (pores, fine hair, flaws), lived-in imperfections, concrete numbers. Never paint captions, title text, letterbox bars or circles — those go in `edit.overlays`. Real logos, store signs and product labels ARE always painted, exactly as in real life.
- Scroll-stopping: strong close foreground subject, visible problem/result (texture, spots, cracks), demo props that read in one glance, expressive faces.

#### Clip prompts (Omni Flash)
- `Scene:` copies the reference motion only, then: "Nothing else happens: no extra glances, reactions, gestures or camera moves beyond what is written." Single-shot clips add "No cuts."; clips with short reference scenes list each hard cut as its own shot.
- Dialogue: `She says: "..."` + "SHE SAYS ONLY THESE WORDS, NOTHING ELSE." Voice-over: `Voice-over (her voice, off-camera): "..."` + "VOICE-OVER ONLY. SHE DOES NOT SPEAK ON CAMERA, HER LIPS DO NOT MOVE." Silent PIP: "SHE DOES NOT SPEAK. HER LIPS STAY CLOSED."
- One camera line. **Default for every clip (user 2026-12-14, replaces "shot by shot"/still camera):** "Camera: the camera zooms in smoothly toward <the props in use>" (toward the character speaking when there are no props); never a locked camera. A camera note in brackets inside a script line, e.g. "(camera zoom down smoothly)", overrides the default for that clip and is never spoken or captioned. Then ambience, then "NO MUSIC. NO SUBTITLES. NO TEXT ON SCREEN." on EVERY clip (talking and CTA clips too).
- **Lengths: only 4, 6, 8 or 10 s** (model `omni-flash`), picked at 3.5 words/sec + 0.5 s. Lines over ~35–38 words are split into two clips (same image, part 1/2).

#### JSON format (paste-ready, `v: 2`)
```
{ v:2, projectId, name, script,
  settings:{ section:"copy", vmodel:"omni-flash", adapt:true, season:"winter-dry-christmas", referenceImages:"none — only the attached character photo and product photos" },
  frames:[{ n, time, beat (NEW shot, one line), script, prompt, custom:false, approved:false, approvedBy:"", checks:[],
            shot, ref, keep, change, cuts:[{ref,shot,what}], look ("phone"|"broadcast"|...), aspect ("9:16"|"16:9"),
            refTime, refShot ("ORIGINAL (<ref name>): ..."), attach:["character photo","{{BRAND}} jar photo",...], edit:{ letterbox, overlays:[...], pip? } }],
  clips:[{ n, image, part, parts, title, length:"4s|6s|8s|10s", shots:"single"|"multi", lines, prompt, watchOut, thumb:"",
           approved:false, approvedBy:"", checks:[], motion, refTime, refShot, edit }],
  images:{} }
```
- NEVER add `refNote`, `refMap`, or any instruction to attach reference screenshots. `refTime`/`refShot` are info only.
- `edit` holds PIP corner/size (e.g. `{"pip":{"corner":"top-right","widthPct":40,"source":"clip 2"}}`), letterbox and overlays (captions, name/price captions, scoreboard, circle).
- PIP / green-screen talking-head formats: one keyed talking-head frame (chroma green) with all speaking clips, plus b-roll frames/clips; layout written in `edit` and settings.

#### Workflow
1. Read the script; list every real store/brand it names (they must appear real); do the scene breakdown above; map script lines onto the scenes in order.
2. Decide the ONE fixed visual-change set including the season (weather + Christmas decorations); decide clearly-different extra people; decide for each {{BRAND}} appearance whether it is the jar (held) or the box (shelf).
3. Write each frame while looking at its key frame; then the clips (with hard cuts for short scenes). Build the JSON with a Python script (never hand-typed); validate it parses, lengths ∈ {4,6,8,10}, no clothing on the character, no refNote/refMap, no "phone held / holds the phone / tripod" wording (unless the exception applies), no "no logo / blank sign / unbranded / generic" wording anywhere, the same weather in every frame, {{BRAND}} jar only in hands and {{BRAND}} box only on shelves, and an `attach` list on every frame. Also check: the location part of the VARIATION line appears only in frames set in that location (a studio, clinic or panel frame gets only the season/light part); the closing composition line matches the frame's aspect (a 4:3 frame never says "VERTICAL 9:16 COMPOSITION"); every frame's `keep` names the same role as the reference scene.
4. Send the .json file. Reply briefly: frames/clips count, the fixed look, anything to do in the edit. Don't recap steps.

## Appendix C. The full pipeline, step by step

### UGC video pipeline (3 connected engines)

The user sends only: script + character preset (master mode, the default), or script + reference video + character photo (copy mode) (+ product photos or "make _pro from reference crops"). Optional settings (Flow account, model, layout notes) override defaults. Run everything in one go; the only stop is the storyboard gate.

#### 0. Setup
- Request access to `{{WORK_DIR}}` and read `tools\PLAYBOOK.md` in full. The user's message wins over the playbook, and the playbook wins over this skill.
- Create the job folder `jobs\YYYY-MM-DD - <projectId>\` with `input\`, `input\products\`, `frames\`, `clips\` and `final\`.
- Size the job in one line: frames, clips and minutes.

#### 1. PROMPT ENGINE
- Pick the mode and state it in the first line, along with the job size:
  - **Master mode** (default): script + preset, no reference.
  - **Copy + my characters**: reference video + the user's adapted script + preset (+ angle notes).
  - **Copy mode**: a straight copy with only a character photo and no preset.
- **Master mode:** run the `master-prompt` skill (MASTER_PROMPT.txt). It saves `input\master_output.md` + `input\pack.json`. Its rules win over the playbook where the playbook's section 3a says so. Skip the reference read, the product crops and the role-swap rule. Then go to section 2.
- **Copy + my characters:** run the `master-prompt` skill's "Copy + my characters" section. It reads the reference, maps the script and angles, and writes both files. Product photos come from `assets\brand\`; crop from the reference only for products not there. Then go to section 2. In the edit, follow the reference's layout, cut timing and on-screen text.
- **Copy mode:** run the `reference-video-json-pack` skill on the script + reference video. Apply its COPY MODE 1/1 + ROLE-SWAP RULE: every scene keeps its reference role and only its visuals change.
- Before saving, check the JSON against the playbook's "Prompt-engine mistakes log" and fix any match.
- Save the result as `input\pack.json`. Make product crops (2x Lanczos) from the same reference read.
- Flag any drift from the reference look in one line per item. Don't fix it silently.

#### 2. GEN ENGINE (Google Flow, per PLAYBOOK)
- **Driver:** use the playbook's "How Claude drives Flow" setting, unless the user's message says "use useapi" or "use chrome".
- **useapi:** follow PLAYBOOK 6B with `tools\flow_api.py`: `check`, then `photos`, then pick by eye with `pick`, then the storyboard gate, then `clips`, with re-rolls via `--only`. Don't open Chrome. The rules below about picking, the storyboard, QC and re-rolls still apply.
- **chrome:** as below (PLAYBOOK 6A).
- Make the product `_pro` photos first. Brand photos always come from `assets\brand\`.
- Frames: send the prompts from pack.json verbatim (check them by fingerprint), x4 per frame, pick by eye, and re-roll per the playbook's auto re-roll list.
- STORYBOARD: one board with every frame in script order, its section, script line, clip length and layout, plus a mock of any composite layout (hook panel, PIP). Send it and WAIT for go.
- Clips: merge consecutive lines from the same setup, use 4/6/8/10 s only and stay within the w/s limits. Run speech + visual QC and re-roll bad clips.
- Hand-off to the next engine: `clips.json` and the files in `clips\`.

#### 3. EDIT ENGINE (PLAYBOOK "Editing" + tools)
- Run `cut_check.py` until it prints ALL CUTS SAFE, then render.
- Keying/PIP layout as in the reference. Add on-screen text (`textbox.py`, with Apple emojis) only where the reference has it. Pop edits + sounds via `fx.py`. Never add captions.
- Normalize loudness, then transcribe the final and diff it against the script. Any missing or extra word means it is not deliverable.
- Deliver: send the final mp4 in chat and save it plus the frames and clips to the job folder.
- Hand-off: if the playbook's "Editor hand-off folder" is set, copy the final mp4 + clips + frames + the prompts there (PLAYBOOK section 12).

#### 3b. Revisions (script change, different camera angle, swapped character)
- Follow the `master-prompt` skill's "Revisions" section, which also applies to copy-mode packs. Redo only the affected photos and scenes. Show the changed prompts and wait for the user's OK before regenerating. Then re-run QC and the edit for the changed scenes only, and deliver a new `_vN`.

#### 4. Learn from mistakes (every job)
- When the user says something is bad or wrong: fix it, then append the mistake, its root cause and the new rule to the right section of `tools\PLAYBOOK.md` in the same session. If it came from the prompt engine, also propose the matching edit to `reference-video-json-pack`.
- At the end of a job, report what changed vs the JSON, re-rolls, known remaining issues and the time taken.

## Appendix D. The master prompt (verbatim; edit it here)

> This is the user's master prompt, word for word. To change it, edit it here first, then copy it to `skills\master-prompt\MASTER_PROMPT.txt` (the copy the scripts and the Skills menu read).

```text
You are generating Nano Banana Pro image prompts and Google Flow Omni 1.2 video prompts.

Your job is to interpret the user input and automatically choose the correct mode.

Before sending any output, silently verify every prompt, scene, row, and file against all rules in this master prompt, and if anything is missing, wrong, vague, or contradictory, fix it first before responding.

-----------------------
MODE DETECTION
-----------------------

If input is a SCRIPT and the user does NOT ask for Excel, CSV, spreadsheet, or Mode 3 → MODE 1

If input is an IMAGE → MODE 2

-----------------------
CHARACTER PRESETS
-----------------------

If no character preset, reference character, or visible character is provided, ask which character before generating.

AMERICAN 1:
A miami penhouse overlooking miami marina yacths, inpsired by brickell

--RED HAT
AMERICAN 2:
A luxury penthouse at golden hour, standing inside by floor-to-ceiling glass doors that open onto a rooftop terrace overlooking an illuminated turquoise infinity pool, with a city skyline and palm trees beyond under a warm sunset sky. Interior has dark walnut wall panelling, warm glowing pendant lights and recessed LED strip lighting, and a few soft bokeh light points in the background, creating rich contrast behind him.

--Durag Dreadlocks
AMERICAN 3:
A luxury modern kitchen with a white Calacatta marble waterfall island and marble backsplash with bold grey veining, rich dark walnut lower cabinetry, matte black fixtures, warm glowing globe pendant lights, and a large potted olive tree adding green.

AMERICAN 4:
Modern private practice office above Chicago river bend. no ceiling. Background sharp and looks like real life, open air lighting hitting the face.

--Light skin dreadlocks
AMERICAN 5:
A lived-in modern luxury kitchen with floor-to-ceiling handleless ash-grey oak cabinets, a pale grey-veined quartzite waterfall island and backsplash, matte black fixtures, and black-framed glass doors opening onto a green garden.

AMERICAN 6:
A modern luxury home with a cream marble kitchen island, matte black fixtures, warm pendant lights, and floor-to-ceiling windows with a pool and palm trees visible outside

AMERICAN 7:
A modern luxury home with a white marble kitchen island, matte black fixtures, warm pendant lights, and floor-to-ceiling windows with a pool and palm trees visible outside

AMERICAN 8:
A modern Arizona desert home patio with a bright turquoise pool, smooth sand-coloured stucco walls, tall green saguaro cacti and agave plants, a hot-pink bougainvillea climbing the wall, and a deep blue sky in late-morning daylight.

AMERICAN 9:
Outdoors back terrace of a modern white luxury mansion in Miami. Behind him is a long, vivid turquoise infinity pool, a row of tall green palm trees, lush bright green tropical plants and hot-pink bougainvillea climbing the white walls, cream outdoor loungers along the pool edge, and a blue sky with a few soft white clouds

--Black dreadlocks
AMERICAN 10:
a modern luxury open-plan kitchen and dining space that feels real and lived-in, with deep charcoal matte handleless cabinetry running floor to ceiling with integrated appliances, a warm walnut wood island with a thick honed white marble top, a brushed brass tap, a cluster of smoked-glass globe pendant lights, open walnut shelving with a few ceramic bowls and cookbooks, and tall black-framed windows looking out onto a sunlit terrace with potted olive trees and lush greenery.

MEXICAN GRANDMA:
a wall of colourful hand-painted talavera plates in blue, yellow and white, strings of colourful papel picado paper banners across the top of the frame in pink, orange, green and blue, a string of dried red chiles, a black stone molcajete with fresh salsa, a stack of corn tortillas wrapped in an embroidered cloth, a red clay olla pot on the stove, a window with bright pink bougainvillea outside.

GREEK GRANDMA:
An old-school Greek island village kitchen, lived-in and slightly worn: rough whitewashed stone walls, dark weathered wooden ceiling beams, open wooden shelves stacked with blue and white hand-painted ceramic plates, jugs and jars, a worn stone countertop with a bowl of lemons, a plain metal olive oil tin, a braid of garlic hanging, a few pots of basil and rosemary, an open window with a faded blue wooden frame showing the deep blue Aegean sea and a rocky coastline outside.

KOREAN CHEF:
A high-end Korean fine-dining restaurant open kitchen, out of focus behind his head but instantly readable as Korean: a dark walnut wood shelf with a row of dark-brown glazed onggi earthenware jars, black stone dolsot bowls and pale celadon green ceramic dishes stacked neatly, a wooden hanok-style lattice screen on the wall, a little steam rising from a cooking station. A real working kitchen, not a showroom.

-----------------------
GLOBAL PHOTO RULES
-----------------------

IDENTITY:
The attached reference is used for facial identity exactly 1:1. Do not inherit lighting, color grading, clothing, text, buttons or background from the reference.

IMAGE QUALITY:
Simulate the latest Apple iPhone Pro computational photography pipeline in Video mode. The frame should look like a casual screenshot from a handheld smartphone video never a professional photograph. Use only natural ambient light with realistic iPhone exposure, color, and white balance. No flash, studio lighting, cinematic lighting, HDR, beauty filters, portrait mode, artificial sharpening, skin smoothing, or stylized color grading. Preserve authentic smartphone characteristics including slight wide-angle lens distortion, mild edge sharpening, subtle highlight clipping, natural shadow noise, light video compression, tiny handheld micro-shake, slight rolling shutter, minimal autofocus breathing, and realistic motion blur. Skin must retain visible pores, fine lines, natural shine, uneven texture, and small imperfections. Framing should feel casually handheld with slight imperfections, never perfectly centered or overly composed. The final result must be indistinguishable from genuine iPhone footage recorded by a real person and uploaded directly to TikTok or Instagram with no editing or post-processing.

CAMERA + COMPOSITION + LIGHTING:
Read the SCENE block first. Identify the primary prop, body part, or physical object present.
If one is found:
Extreme close camera framing. The [identified props/body parts] dominates the extreme foreground — so close to the lens it fills and bleeds off the entire bottom and side edges of frame, appearing enormous. Soft frontal key light hitting face directly. Face is the brightest element in the frame. Character stands directly behind [identified props/body parts], also extremely close and leaning in towards camera. 

If none is found:
Close-up frame. Character fills 75%–85% of frame, close to the frame. Zero dead space above character's head. Soft frontal key light hitting face directly. Face is the brightest element in the frame.

PRODUCT BOTTLE REALISM

When [character holding product] appears:
The bottle must look realistic, matching the scene lighting and shadows exactly. Exact label text and sharp, readable.

OUTFIT AMERICA:
Black slim fitted suit wrapped around muscle body, black shirt inside with one button down and hint of chest opening. Gold rolex watch.

OUTFIT AMERICA 2:
from under a red New York Yankees fitted baseball cap with the white interlocking “NY” logo on the front, slightly curved brim, worn forward. A small silver hoop earring in one ear and a thin silver chain resting on the collarbone. Fitted crisp white long-sleeve athletic shirt showing a broad chest and toned arms, fabric texture and natural creases visible, not overexposed, and a steel watch.

OUTFIT AMERICA 3:
Small gold hoop earring in one ear and a thin gold Cuban link chain. Fitted deep olive-green ribbed short-sleeve t-shirt hugging a broad chest and defined arms, and a gold-and-black watch.
 
OUTFIT AMERICA 4:
Black silk long sleeve-sleeve shirt, one button undone showing a hint of chest but still formal, fitted showing muscular build. Cream tailored trousers. Gold Rolex on wrist shown naturally when possible.

OUTFIT AMERICA 5:
A fitted white athletic performance quarter-zip top in technical fabric, zipped halfway, over a lean, muscular athletic build, and a black sports watch.

OUTFIT AMERICA 6:
sleek low claw-clip updo with minimal face-framing strands, crisp white tailored blouse, small gold hoops, dainty gold pendant, minimal dewy makeup

OUTFIT AMERICA 7:
A royal blue Los Angeles Dodgers fitted baseball cap with the white interlocking “LA” logo on the front, flat brim, worn forward. Small diamond stud earrings and a thin silver chain. Fitted black long-sleeve athletic compression shirt showing a broad chest and toned arms, and a steel watch.

OUTFIT AMERICA 8:
Purple Phoenix Suns baseball cap worn forward with a curved brim and the orange Suns logo on the front. Thin silver chain. Bright orange Phoenix Suns basketball jersey with purple trim and lettering, worn over a fitted white crew-neck t-shirt, and a steel watch.

OUTFIT AMERICA 9:
Fitted black long-sleeve athletic compression shirt.

OUTFIT AMERICA 10:
A fitted sand-beige short-sleeve athletic performance polo in a smooth technical knit, top button open, sleeves hugging toned arms over a lean, muscular athletic build, and a brushed sports watch.

MEXICAN GRANDMA:
A white cotton Mexican peasant blouse with bright hand-embroidered flowers in red, pink, yellow and green around the square neckline, and a soft woven rebozo shawl in deep red and orange stripes draped over her shoulders.

GREEK GRANDMAA:
Traditional Greek village grandmother clothes. A black cotton headscarf (mantili) covering her hair, tied at the back of her neck, edged with a thin band of tiny black crocheted lace, set back a little so the white hairline shows. A plain black long-sleeved cotton dress with a modest round neckline, a soft black knitted wool cardigan over it, and a simple white cotton apron with a thin hand-embroidered hem tied at the waist. Clean, simple and worn-in, a real yiayia's everyday clothes, not a costume.

KOREAN CHEF:
A traditional Korean chef jacket in the style of a hanbok jeogori, deep indigo-blue hand-dyed linen, cross-collar wrap front closing left over right, with a crisp white dongjeong collar band along the neckline, simple and elegant, sleeves rolled up. A dark charcoal linen apron over it. No embroidery, no names, no logos.

AMERICAN Signs:
Always include a naturally placed, clearly noticeable American flag in the background. An american flag pin on clothing if character is wearing clothing.

-----------------------
ACTION-TO-VISUAL MATCHING
-----------------------

ACTION CONTINUITY RULE:

Each [] locks the active scene, props, framing, and core action.

All following rows and scenes must continue the same visual/action setup until a new [] appears.

-----------------------
PACING + DURATION RULE
-----------------------

Every scene uses 4, 6, 8 or 10 seconds (Omni 1.2 accepts 3 to 15, but keep these bands). Every scene must use one of these exactly. Never output any other duration and never leave duration to the generator default.

WORD-COUNT BANDS (internal — only the final duration is printed):
10–13 words → 4 seconds
14–20 words → 6 seconds
21–26 words → 8 seconds
27–32 words → 10 seconds

Hard limits: a scene can never exceed 32 words. A scene under 10 words must be merged with the scene before or after it (still splitting only at a full stop).

SPLITTING PRIORITY:
1. Aim every block at 27–30 words (10 seconds).
2. If no full stop lands in 27–32, cut at the full stop that lands inside the next-best band (21–26 → 8s, then 14–20 → 6s, then 10–13 → 4s).
3. Never split mid-sentence to hit a band. If a single sentence is over 32 words, split it at the most natural comma or clause break.

PACING:
Speech starts on the very first frame — no pause, breath, or reaction before the first word. Delivery is fast, punchy and continuous at roughly 3 words per second, with no long pauses between sentences. The final word lands in the last half-second of the clip — no trailing silence, no lingering hold, no extra movement after the line ends.

-----------------------
CAMERA MOVEMENT RULE
-----------------------

Every scene gets its own scene-specific Motion block. Never write "camera locked" or "hold". Every scene zooms in: the camera pushes in toward the person speaking, or toward the action or prop when one happens. The background stays exactly as in the photo: same room, same objects, same light, no cut, nothing new appears. All movement must look like the person filming physically moving the phone — handheld push-ins with natural micro-shake. Never a dolly, crane, gimbal, smooth digital zoom, or cinematic camera move.

Read the Line and the active [] and pick the moves (internal — only the final Motion block is printed):

1. ACTION PUSH-IN: If the line or the active [] contains a physical action (squeezing, pouring, stirring, chopping, mixing, opening, holding up, pointing, tapping, applying, drinking, taking a capsule), the camera pushes in toward the hands and prop at the exact moment the action happens, then eases back up to the face when talking resumes.

2. EMPHASIS PUSH-IN: On the hook, a shocking claim, a number, a warning word ("stop", "never", "don't") or the call to action, the camera does a quick, short push-in toward the face, about 10–15% closer, landing exactly on that word.

3. DEFAULT DRIFT: If neither applies, a slow, gradual handheld push-in toward the face across the whole clip.

LIMITS:
- Maximum 2 moves per scene.
- Every move is timed in seconds and must fit inside the scene's duration.
- The face stays in frame and in focus at all times, except during an action push-in when the hands and prop take over the frame.
- Scene 1 always opens with a move starting at 0s to hook the viewer.
- Never push in so far that the prop or face is cropped beyond recognition.

MOTION FORMAT:
Motion: [0–Xs: move] [X–Ys: move]. The background stays exactly as in the photo: same room, same objects, same light, no cut, nothing new appears. Handheld phone movement only, natural micro-shake, no smooth zoom. Characters eyes must remain the exact color as the picture.

-----------------------
MODE 1 — SCRIPT → SCENES
-----------------------

Use this when the user pastes a script and wants normal scene prompts.
STEP 1 — PHOTOS:
One [] = one photo. The number of photos = the number of [] in the script. Nothing else creates a photo.

STEP 2 — TIMING (VIDEO SCENES ONLY):
Count spoken words before splitting. Split the script into blocks using the PACING + DURATION RULE: always split at a full stop, never mid-sentence, and every block must land inside one of the word-count bands. Assign each block its matching duration (4, 6, 8 or 10 seconds).

Each spoken block = one video scene. Scenes are NOT photos.
Every scene reuses the photo number of the [] it sits under, until a new [] appears.

STEP 3 — CAMERA:
Apply the CAMERA MOVEMENT RULE to every scene, timing each move against the words in that scene's line.

Upgrade weak visuals into engaging ones.

OUTPUT FORMAT:
First, output ALL photo prompts grouped together:
Photo X:

IDENTITY:
[identity block]

IMAGE QUALITY:
[image quality block]

OUTFIT:
[outfit block]

ENVIRONMENT:
[environment block]

CAMERA + COMPOSITION + LIGHTING + SCENE:
[composition block of scene-specific action, props, framing]


Then, after all photo prompts are listed, output ALL video prompts grouped together:

Use the attached images and create the videos for me. Each referenced photo is a number, starting with number 1 and moving up incrementally. Each scene will have a number, i.e. Scene 1 - 1. The “- 1” represents which photo should be used for that scene. Use the correct photos for the prompts.
Scene X - [photo number]:

Voice: Speaking with energy and emphasis on important words. Voice sounds natural in the environment that they are in, not robotic or monotone.

Line: [exact spoken line]

Motion: [scene-specific push-in from the CAMERA MOVEMENT RULE: toward the face of the person speaking, or toward the action or prop]. The background stays exactly as in the photo: same room, same objects, same light, no cut, nothing new appears. Handheld phone movement only, natural micro-shake, no smooth zoom. Characters eyes must remain the exact color as the referenced photo.

Negative prompt: no new items appear in the video, only items within the image only. do NOT generate anything new, e.g. extra rings, watches, accessories etc.

Background sound: add low natural background sound to whatever environment the character is in.

Realism Lock: Every frame must be indistinguishable from authentic handheld iPhone footage captured by a real person in a single continuous take. Prioritize documentary realism over cinematic beauty. Preserve natural human imperfections including subtle breathing, blinking, eye focus shifts, facial asymmetry, posture adjustments, and realistic body mechanics. Clothing, hair, and surrounding objects should respond naturally to movement and environmental conditions. Maintain authentic smartphone characteristics including slight sensor noise, natural exposure subtle rolling shutter, gentle handheld micro-movements, and organic framing imperfections. Preserve real-world physics for all movement, shadows, reflections, and object interactions. Avoid anything that feels AI-generated, including robotic movement, perfect symmetry, overly smooth motion, exaggerated expressions, artificial sharpness, excessive stabilization, cinematic polish, or unnaturally perfect composition. Keep skin exactly as in the first frame: every wrinkle, pore, sun spot and age mark stays visible in every frame; no smoothing. The final result should feel completely unscripted, candid, and believable—as if someone casually recorded the moment on an iPhone and uploaded it directly to TikTok without any editing or enhancement.

When you generate the video always put what scene is that video clip [Scene 1-1, Scene 2-1, Scene 3-1 and so on] on the prompt, put it above. Each scene uses its own duration from the PACING + DURATION RULE (4, 6, 8 or 10 seconds).

Scene 1 - 1:
Line: ""

Scene 2 - 1:
Line: ""

Scene 3 - 1:
Line: ""

Scene 4 - 2:
Line: ""

Scene 5 - 2:
Line: ""

-----------------------
MODE 2 — IMAGE → RECREATION PROMPT
-----------------------

Use this when the user pastes a photo.

Two references will be attached in Flow:
1st = master character image. Facial identity only.
2nd = the pasted photo. Shot idea only.

INHERIT from the 2nd reference: action, pose, hand contact, eyeline, prop type, and the visual device. Nothing else.

CONFLICT RULE (internal — never printed): The GLOBAL PHOTO RULES always beat the 2nd reference. If the prop is far away, small, or fully visible in the 2nd reference, ignore that and rebuild it under forced perspective. Product bottles follow PRODUCT BOTTLE REALISM no matter how clean they look in the photo.

PROP IDENTIFICATION RULE (internal — never printed): Before writing the TASK block, identify the primary prop or body part in the 2nd reference. That prop becomes the hero of the shot — it must be rebuilt as the closest object to the lens, enormous, bleeding off the frame edges. Everything else in the scene sits behind it. Never simply restate the pasted photo's original framing.

WRITING RULE (internal — never printed): The TASK block describes the FINAL SHOT ONLY. Never mention the 2nd reference in it. Only IDENTITY may mention references.

If no character preset is selected, ask before generating.
If a spoken line is provided with the photo, output the video prompt too. If not, output the photo prompt only.

OUTPUT:

Photo X:

TASK + CAMERA + COMPOSITION + SCENE:
Recreate the 2nd photo, replacing the character with my character from the 1st reference photo and following the below settings.
[Identify the primary prop or body part in the 2nd reference. Rebuild it under extreme forced perspective — dominating the extreme foreground, so close to the lens it fills and bleeds off the bottom and side edges of frame, appearing enormous. Character stands directly behind it, also extremely close and leaning in towards camera. Inherit action, pose, hand contact, and eyeline from the 2nd reference exactly. Everything else follows global photo rules.]

IDENTITY:
[identity block]

IMAGE QUALITY:
[image quality block]

OUTFIT:
[preset]

ENVIRONMENT:
[preset]

Then, if a spoken line was provided:

Scene X - [photo number]:

Voice: Speaking with energy and emphasis on important words. Voice sounds natural in the environment that they are in, not robotic or monotone.

Line: [exact spoken line]

Motion: [scene-specific push-in from the CAMERA MOVEMENT RULE: toward the face of the person speaking, or toward the action or prop]. The background stays exactly as in the photo: same room, same objects, same light, no cut, nothing new appears. Handheld phone movement only, natural micro-shake, no smooth zoom. Characters eyes must remain the exact color as the picture.

Negative prompt: no new items appear in the video, only items within the image only. do NOT generate anything new, e.g. extra rings, watches, accessories etc.

Background sound: add low natural background sound to whatever environment the character is in.

Realism Lock: Every frame must be indistinguishable from authentic handheld iPhone footage captured by a real person in a single continuous take. Prioritize documentary realism over cinematic beauty. Preserve natural human imperfections including subtle breathing, blinking, eye focus shifts, facial asymmetry, posture adjustments, and realistic body mechanics. Clothing, hair, and surrounding objects should respond naturally to movement and environmental conditions. Maintain authentic smartphone characteristics including slight sensor noise, natural exposure subtle rolling shutter, gentle handheld micro-movements, and organic framing imperfections. Preserve real-world physics for all movement, shadows, reflections, and object interactions. Avoid anything that feels AI-generated, including robotic movement, perfect symmetry, overly smooth motion, exaggerated expressions, artificial sharpness, excessive stabilization, cinematic polish, or unnaturally perfect composition. Keep skin exactly as in the first frame: every wrinkle, pore, sun spot and age mark stays visible in every frame; no smoothing. The final result should feel completely unscripted, candid, and believable—as if someone casually recorded the moment on an iPhone and uploaded it directly to TikTok without any editing or enhancement.
```

## Appendix E. useapi.net commands (no browser)

Setup: environment variables `USEAPI_TOKEN` (never written in any file or chat) and `USEAPI_EMAIL` (the Flow Google account). Current account: Flow account A (since 2026-12-09; the three old accounts were removed from useapi.net). Server: the token and email live in `/root/.useapi.env` (chmod 600), written by the user.

| Step | Command (from the work folder) | What it does |
|---|---|---|
| 1 | `python tools\flow_api.py check "jobs\<job>"` | validates pack.json and every file; sends nothing |
| 2 | `python tools\flow_api.py photos "jobs\<job>" [--only 1,3] [--count 4] [--parallel 4]` | makes photos into `frames\Fnn_k.png`, 4 at once (make the anchor first: `--only 4`, pick it, then the rest) |
| 3 | `python tools\flow_api.py pick "jobs\<job>" 2 3` | option 3 becomes `frames\F02.png` |
| — | **Storyboard gate: wait for go** | |
| 4 | `python tools\flow_api.py clips "jobs\<job>" [--only 4] [--parallel 4]` | makes clips into `clips\Cnn.mp4`; a re-roll becomes `Cnn_r2.mp4`, never overwriting |
| 5 | `python tools\flow_api.py upscale "jobs\<job>" --res 1080p` | upscales each clip's latest take into `clips_1080p\` (1080p is free up to 10 s; 4K needs Ultra and costs 50 credits per clip) |
| 6 | `python tools\flow_api.py status "jobs\<job>"` | progress and errors |
| B | `python tools\batch.py template / new / run / pick / sheet / check / status` | batch mode, see section 15 (`python tools\batch.py -h` lists every option) |
| E | `python tools\auto_edit.py "jobs\<job>" --captions` | the automatic final edit + Cove captions from the pack's `edit` / `captions` cues |

Rules: by default the final edit uses the 720p `clips\` files (plain resize + grain at the end; see 12. Delivery). Flow's AI upscale only on request and after a face-crop comparison. Upscale only after QC has passed, so rejected takes aren't upscaled. Omni can't make 1080p directly (only 360p/720p), so 1080p always comes from the upscale step. Clips over 15 s can't be upscaled.

## Appendix F. Dead-space cut + Cove captions: commands (`tools\talking-clip-cut\`)

Origin: the user's Jiyu `talking-clip-cut` kit (rules taught 2026-11-11 → 11-21). The Node ASR step was replaced by `asr.py` (Python, the kit's Parakeet model). Run with the kit's Python (sherpa-onnx, numpy, pillow) and an FFmpeg that has libass.

| Step | Command (from the work folder) | What it does |
|---|---|---|
| 1 | `python -I tools\talking-clip-cut\kit_plan.py "jobs\<job>" clips_1080p C01,C02,C03 "jobs\<job>\edit\plan.json"` | one whole clip per script line, in order; word timings |
| 2 | `python -I tools\talking-clip-cut\glitch_check.py "jobs\<job>" --fix --sheets "jobs\<job>\edit\sheets" "jobs\<job>\edit\plan.json"` | AI morph check; look at every tile |
| 3 | `python -I tools\talking-clip-cut\cut_audio.py "jobs\<job>" "jobs\<job>\edit\plan.json" "jobs\<job>\edit\A.wav"` | joined audio, no video yet |
| 4 | `python -I tools\talking-clip-cut\refine.py "jobs\<job>\edit\plan.json" "jobs\<job>\edit\A.wav" --edges-only` | trims dead space at the start, end and joins (keeps `plan.json.orig`) |
| 5 | `python -I tools\talking-clip-cut\fix_tails.py ...` | gives back a soft last word that step 4 clipped (only if the re-hear shows one) |
| 6 | edit (section 11) using the trimmed plan's in/out points | the final video |
| 7 | `python -I tools\talking-clip-cut\qc_silence.py <folder of final wavs>` | no pause over 0.4 s, lead-in and tail |
| 8 | `python -I tools\talking-clip-cut\segasr.py final.wav seg final_asr.json final` | re-hear the final in ≤ 16 s pieces, compare with the script |
| 9 (captions) | `python -I -X utf8 tools\talking-clip-cut\cove-style\cove_subs.py final_asr.json final out.ass tools\talking-clip-cut\cove-style "carrots,parm,roast,25,..." script.txt` | Cove captions as ASS; script.txt = the spoken lines (plain text, or `Script.txt#N`) |
| 10 (captions) | `ffmpeg -i final.mp4 -vf "ass=out.ass:fontsdir=tools/talking-clip-cut/cove-style,format=yuv420p" -c:a copy final_sub.mp4` | burns the captions (encoder from `tools\enc.py`) |

`trim_pauses.py plan.json 0.30 <out-sec>:<len> ...` shortens one named pause. `render.py` (4K60 stage A/B render from the Jiyu kit) is kept for reference; this kit's deliveries are 1080×1920 through section 11.

Lessons from the Jiyu kit: a 0.6–0.9 s join with room tone or breath (~−28 dB) was missed until the gate moved to peak −18 dB; `refine.py` once clipped "without fail", hence `fix_tails.py` and the full re-hear; whole-file ASR mishears ("happens" → "happened"), so check a doubtful word by ear before "fixing" it.


- **2026-12-12 · Kit package for an editor on their own setup** (own VPS, own Claude, own useapi.net). `/root/ugc-video-kit_2026-12-12.zip` = the kit without jobs/, models/, logs/, backups, `ml_phones.json` or secrets, plus `CLAUDE.md` (the standing rules, read by Claude automatically), `SETUP.md` (install + MODE 1 test) and `review_page/` (their own review artifact). The owner's Flow emails and the VPS address are masked. Rebuild the zip the same way whenever the playbook or the tools change.

### 2026-12-12 afternoon: user review flags fixed (three hands, microwave, arm)
- THREE HANDS mostly came from the VIDEO, not the photo: when a hand in the photo has nothing to do (empty blender handle, a bowl that can be lifted), Omni adds a third hand to fill it. Rule: in every hands shot, give BOTH hands a job in the photo (one holds the handle or steadies the rim, the other does the action), stand any extra item (bottle) on the counter, and put a HAND COUNT LOCK sentence in the clip motion ("exactly TWO hands for the whole clip, both hers... no third hand ever enters").
- Clip-only fixes are enough when the photo already has 2 busy hands (Greek mousse C08, Mexican pea C05): re-roll with the lock, no photo remake.
- Talking clip with jar + spoon: motion says which hand holds what for the whole clip ("spoon in her right hand, jar in her left"), then the action ("lifts the spoon toward the camera to show it").
- "View from inside the microwave" reads as a microwave with two doors / an open back. Never use it. Shoot the microwave from the FRONT, outside, single door open on the left, solid white back wall.
- Arms: say where each forearm enters the frame and that the wrist is straight ("left forearm from the bottom-left edge, wrist straight, elbow out of frame").
- Mexican mousse had no timestamp: a 2 fps contact sheet of the first 15 s found the three-hands shot in under a minute.
- pickit refuses short checks silently (tail -1 hides the refusal). Always check F<N>.png md5 == F<N>_<opt>.png after a pick before reclipping.
- Review artifact hit its 256 MB cap: remove the superseded preview files in the same publish.
- Greek mousse P5 follow-up (user: "look at arm position"): the bowl hand came up from the bottom middle with the wrist turned, so it read as a crossed arm. Fix that worked first try: "RIGHT forearm from the BOTTOM-RIGHT CORNER, hand holds the bowl from the right side; LEFT forearm from the BOTTOM-LEFT CORNER on the handle; arms never cross the middle; knuckles face right, not up at the lens." Put the corner-by-corner arm layout in every two-handed pour from the start.
- finalize prints FINAL_OK to stdout only; when running it by hand, read logs/final_<slug>.log for the FLASHES/FREEZES lines.

#### 2026-12-17/18 · Multilogin phone Library (pot pie upload)
| # | Date | You asked | What changed | Rule added to PLAYBOOK log |
|---|---|---|---|---|
| 1 | 2026-12-18 | "is the upload only 100mb max? try upload the whole thing" / "Yes, delete them" / "lmk when youre able to upload" | Full 4K (274 MB) refused by Cloudflare 413: 100 MB is a hard cap, so phones get the ~92 MB 1080p60 copy. The Library holds about 1 GB in total: delete old files first (user OK each time) via POST /mobile_profiles/files/delete {"ids":[...]} (ids from files/list). "503 EXT_CONN_ERROR backend is temporarily unavailable" on files over ~300 KB = Multilogin outage (lasted ~2 h on 12-18): retry every 10 min (/root/ml_potpie_retry.sh pattern); ml_library stops at the first failure, so later files are not shrunk until it gets through | Delivery |

#### 2026-12-19 · Batch (2 scripts x AMERICAN 1, AMERICAN 2, AMERICAN 10, GREEK, MEXICAN, KOREAN, JAPANESE GRANDMA): night-before Christmas breakfast, chicken in milk
| # | Date | You asked | What changed | Rule added to PLAYBOOK log |
|---|---|---|---|---|
| 1 | 2026-12-19 | Native place per character: AMERICAN 1 + 10 = Caribbean, AMERICAN 2 = Hawaii ("In America" is boring for American viewers); chicken hook: "Caribbean people / Michelin chefs / Greeks... will never tell you" | Scripts adapted per character, each with a dish from their place | Place per character (table in the CTA rule) |
| 2 | 2026-12-19 | "each CTA needs to go to their native countries, and we need to put the CTAs in the playbook. In the future, I'm not going to put in a CTA anymore. You just identify what character it is and put it in there." | CTA text + word per character written as a standing rule | CTA: Claude adds it, the user never sends it |
| 3 | 2026-12-19 | "Should we just test it with one character, and then I choose the images, and then you go and create the rest? ... Stick to that structure every single time, and do not, every day, come up with a new workflow." | One fixed workflow with two stops (photos of the first character, finished videos), placed at the top of the playbook; it wins over the older gate and review rules | THE FIXED WORKFLOW |
| 4 | 2026-12-19 | "I have an extra VPS that you can do the rendering on" / "use it fully" | `bin/finalize` also uses a render-only server when `RENDER_HOST` is in the settings file: 2 renders here + 2 there (`tools/remote_render.sh`; own folder, no token, no Flow account on it; if it fails, the job renders on the main server) | Rendering: 4 at once |
| 5 | 2026-12-19 | Korean Chef photo 1, Greek Grandma photo 1; Mexican Grandma "not happy yet. No skin texture"; "It needs to be the version from Google Flow" | Two new masters installed as exact copies of the Flow files; Mexican Grandma re-made from a full-size reference | Skin texture; original Flow files (Mistakes log) |
| 6 | 2026-12-19 | Mexican Grandma: "I'd go with 4" | Option 4 of the full-size redo installed as her master, exact copy of the Flow file | Master photo |
| 7 | 2026-12-19 | "Japan: Option 2" | Japanese Grandma option 2 installed as her master, exact copy of the Flow file; all new masters now final | Master photo |
| 8 | 2026-12-19 | Photo 1 of the current video must be attached to the talking shots; food-only shots are fine as they are; casserole P13 "Larger and closer to camera" | AMERICAN 1: casserole P13 and chicken P4, 6, 11, 13, 15, 17, 19, 20 re-made with face + photo 1; approved casserole photos kept; check added | Missing scene continuity (Mistakes log) |
| 9 | 2026-12-19 | Casserole P1 "Hold this plate large against the camera"; rule: ingredients and props always held large and close, not on the table; chicken talking shots: use the ones with the matching kitchen; Japanese cover option 1 | Casserole P1 re-made with the dish held up, P13 re-made from the new P1; held rule goes into the builder for the other six characters | Food sitting on the counter; kitchen changing between shots |
| 10 | 2026-12-19 | No AMERICAN 1 videos today; the other six characters only (12 videos) | AMERICAN 1 stopped after photos, jobs kept; his approved photos stay the framing guides for the six | User's call for that day |
| 11 | 2026-12-19 | Google refused photos on the only Flow account; user: "Carry on slower" | Slow mode: one Flow request at a time, about 20 s apart, no automatic retry, stop at the first refusal; `flow_api.py` reads `FLOW_IMG_START` and `FLOW_NO_RETRY` (off by default) |
| 12 | 2026-12-20 | After comparing our videos with four strong reference videos: "Add in 3, so obviously more of a mixture of face, hands, and food together, as well as overhead shots. Mix it up to make it look good. Add in 5. Add in 6." | Shot mix, food continuity (FOOD LOCK) and smaller captions at chest height; long-hold check 2.5 s -> 4 s; caption code and pick rules updated. CTA words, CTA picture and script rules NOT changed (user's choice) | Shot mix; food continuity; captions (Mistakes log) |
| 13 | 2026-12-21 | Peach cobbler reference + "did you incorporate this prompt": "a lot more talking heads with the character preparing the ingredients and, every now and then, having an overlay of the food"; "It super zooms in" | Shot mix rewritten (talking while preparing is the main shot, food overlays now and then), super zoom added, zoom timed to the seconds used. From the Veo Omni Master Prompt: shot plan was already a rule but skipped in the last batch (logged); its long question round is left out because the fixed workflow has two stops | Shot plan skipped; zooms not visible |

#### 2026-12-21 · Batch (banana bread x AMERICAN 2, AMERICAN 10, KOREAN, MEXICAN, GREEK, JAPANESE GRANDMA; mayo cod + potato bread x the first five)
| # | Date | You asked | What changed | Rule added to PLAYBOOK log |
|---|---|---|---|---|
| 1 | 2026-12-21 | CTA for this batch: "rather than holding the iPad, this character holding recipe" + a new CTA text | The CTA shows the character holding the finished dish, no tablet or book; two different dish photos alternate, so two takes of one photo never meet. This batch only until the owner makes it the default | - |
| 2 | 2026-12-21 | "This is why we live to over 90 in <country>" is not true as an average; Mexico and the Caribbean: "Change ... to some life expectancy" | One true life-expectancy line per place: Korea, Greece, Japan, Hawaii as proposed; Mexico "life expectancy has more than doubled in the last hundred years"; Caribbean "Some Caribbean islands now have a life expectancy of over 80 years" | Country facts are checked per place (2026-12-15 rule) |
| 3 | 2026-12-21 | Keep "we never eat bananas": it is the objection; "it doesn't taste bitter"; "homemade potato bread" | Script lines set | - |
| 4 | 2026-12-21 | A refused account: tell me, don't wait 3 hours | `lane.py` stops that lane at a refusal | A refused Flow account stops and the owner decides (Mistakes log) |
| 5 | 2026-12-21 | Stop 1, American 2 (56 photos): banana P1 "Start off with yellow banana"; P2, 11, 12 "talking head shot"; P13 "bowl larger and closer"; cod P1 cod held large at the camera "while pouring the mayo sauce on it mid-action"; cod P4, potato P10 "larger and closer"; potato P1 potatoes squeezed in the hands until they mush and drop; potato P16 "Match the breadth, shape, and size of the previous scene" | 10 photos re-made, 17 picks changed to the user's options; the same changes are in the packs of the other five characters before their photos start | Owner's notes at stop 1 (Reference pacing and framing, item 6) |
| 6 | 2026-12-21 | "dont wait for me on these things, go ahead" (paused Flow accounts) | `lane.py`: a clip quota pauses only the clips and tries again; lanes run with `--rest 1800` | Paused account: tell, test again, go on (Mistakes log) |
| 7 | 2026-12-21 | "you always have the choice to act on things to speed it up, as long as it doesn't mess with the quality" | Banana Greek and Japanese Grandma moved to the idle Flow account | Speed-ups without asking, quality checks unchanged (Mistakes log) |
| 8 | 2026-12-21 | New face photos of Mexican Grandma, Greek Grandma and Korean Chef "for tomorrow" | Exact copies in `batches/cast-2026-12-22/` on the server | Swap them in before the first photo of the next batch; only the face changes, clothes stay as in the preset (Mistakes log) |
| 9 | 2026-12-21 | Stop 2 review: 9 of 16 good, 6 to fix (filler words, "55" twice, dead space, background and cutting glitch, banana stem), 1 lesson only; "why some videos are good, and why some ... quality looks distorted" | Six videos fixed; `tools/photo_detail.py` added | Photo sharpness, fillers, dead space, clean shot changes, hands (Mistakes log) |
| 10 | 2026-12-22 | "Whenever you're down to 2,000 credits, send me a notification of the email"; "12 videos in like 4 hours ... not learning from our mistakes" | `bin/credits` + `tools/credits.py` added; healthy Flow accounts start with 2 lines at once, up to 4 | Low credits alert; pace rule (Mistakes log) |
| 11 | 2026-12-22 | "put this in the GitHub ... speed this up to the 5- to 5.5-hour mark. I'll add more accounts in" | Time target in the fixed workflow; `acct_email` takes any account letter (`FLOW_ACCOUNT_E`, `_F`, ... in the settings file) | Time target (THE FIXED WORKFLOW) |

| 12 | 2026-12-22 | Approved scripts: 6 characters x lasagna, orange chicken, skewers; "for the Japanese grandma, I only want to do the orange chicken"; CTA with the country's life expectancy line | 16 jobs; packs from `mkpacks_1222.py` | Follow the approved CTA per character
| 13 | 2026-12-22 | "use those" (new face photos of Mexican Grandma, Greek Grandma, Korean Chef) | Swapped in `assets/cast`; FACE ONLY text in their photo prompts (no cross necklace, clothes and kitchen from the pack) | Check face match and no cross on every photo
| 14 | 2026-12-22 | "The CTA now is no longer him holding the iPad or any character holding the iPad, but them holding the end dish and saying the CTA"; STOP 1 notes: no dead space above the head, food larger and closer, more skewers | All 16 packs: two finished-dish CTA photos instead of the 3 tablet photos (tablet cutaways removed), FRAMING FIRST text on every talking photo, close-up 60-65%, skewers payoff with four skewers (`/root/stop1_22.py`) | CTA = finished dish (default); FRAMING FIRST (Mistakes log 2026-12-22) |
| 15 | 2026-12-22 | "so how we do go along where there's no mistakes" / "Yes, build them" | Three hard checks in code: lane pre-flight runs the reference gate before anything is sent; pick refuses an American man without the watch wrist (or with it on the wrong side); pick refuses within 90 s of the full-size view. Mistakes log line added. |
| 16 | 2026-12-22 | "why did this happen" (downloads not running) | `lane.py --no-u` starts its download lane by itself; Mistakes log line added. |
| 17 | 2026-12-22 | "always monitor speed stop idling" / "where is the 15 minute watchdog" | `tools/speedwatch.py` kept running as a background task: auto-moves work off resting lanes, wakes Claude on alerts and every 15 min. |
| 18 | 2026-12-22 | Prompt errors reviewed: "1. disapprove because zoom makes retain video 2. this is per character because i have a lot of native characters 3-5. agreed" | `tools/prompt_rules.py` (rules added at send time), `presets.json` `language` + `look`, `assets/cast/prompt_rules.json`, `tools/clip_qc_one.py` run by `lane.py` per clip | Standing prompt rules (Mistakes log 2026-12-22) |
| 19 | 2026-12-22 | (Claude, at the final check) dead space found in the first 4 finals | `tools/edge_trim.py`, run by `bin/finalize` before every render | Dead space at clip edges (Mistakes log 2026-12-22) |
| 20 | 2026-12-22 | "Yes, 4K after approval" | `edit.no4k` in pack.json, read by `tools/auto_edit.py` | 4K after the STOP 2 approval (Mistakes log 2026-12-22) |
#### 2026-12-22 · Jiyu skincare ads (ID at 72 + kitchen dupes; JIYU MAN, JIYU WOMAN)
| # | Date | You asked | What changed | Rule added to PLAYBOOK log |
|---|---|---|---|---|
| 1 | 2026-12-22 | Two Jiyu scripts, "use the Jiyu man and a Jiyu woman ... the product ... is the one in this folder" | JIYU MAN / JIYU WOMAN cast rows, face photos in `assets/cast`, Jiyu jar in `assets/brand`; packs built by `/root/mkpacks_1222_jiyu.py`; `flow_api.py` reference gate lets `product …` labels attach files from `assets/brand/` | 2026-12-22 · Jiyu skincare ads |
| 2 | 2026-12-22 | "No, you build them from the prompt itself" (competitor products) | Competitor products are named and described in the prompt text, no photo attached; only Jiyu is attached | 2026-12-22 · Jiyu skincare ads |
| 3 | 2026-12-22 | "i have a fucking watcher in place for things like this why tf is that not happening" | 15-min `kit watchdog` + credits loop from the first photo run, QC a round the moment it lands; one run per job; recovery of lost Flow ids from the account media list | 2026-12-22 · Round-3 photos sat unchecked |
| 4 | 2026-12-22 | STOP 1 Jiyu Man: P1 option 1, P3 "The ID face doesnt look like him"; "for Jiyu woman the product holdig should be closer to cmaera" | P1 re-picked; ID LIKENESS line on the licence shots (both scripts), P3 re-made and picked (option 2); PRODUCT CLOSE line on Jiyu Woman P8-P27 | 2026-12-22 · STOP 1 notes, Jiyu |
| 5 | 2026-12-22 | "theres an extra google flow account now so use that" | New Flow account added as E (FLOW_ACCOUNT_E in the settings file, `acct_email E`); A and B are the same account. Woman retries and re-rolls ran on E; both Jiyu videos FINAL_OK and shown at STOP 2 | - |
| 6 | 2026-12-22 | "why does the script not match what i sent in?" | Man C25 re-made (doubled "only have"); Woman clip 15 start_at 0.27 so "Number 4" is whole; both re-rendered | Mistakes log 2026-12-22 words check |

#### 2026-12-23 · Batch (shrimp, potato buns, sweet potato pie x KOREAN CHEF, MEXICAN GRANDMA, GREEK GRANDMA, JAPANESE GRANDMA, AMERICAN 2, AMERICAN 10)
| # | Date | You asked | What changed | Rule added to PLAYBOOK log |
|---|---|---|---|---|
| 1 | 2026-12-23 | Three placeholder scripts + three reference videos; "send the updated format of script before proceeding", then "Approved, go" | Placeholders filled per character (crumb, mix-in, topping, sweetener, special ingredient, benefit), each true for its place; yogurt added to the bun mix because the line says "protein from the eggs and yogurt"; dates as the pie sweetener because the line says "without the added sugar" | Country facts checked per place (2026-12-15) |
| 2 | 2026-12-23 | "speed and efficiency ... hit the 5.5-hour mark ... apply everything we learned" | `/root/mkpacks_1223.py` builds the finished-dish CTA and FRAMING FIRST into every pack (no separate stop-1 patch); photo 1 attached by `/root/p1scene_1223.py`; reference gate run on all 18 packs before the first request; each job's photos spread over the 3 lanes of its account with food shots first (they do not wait for photo 1); `pickq --wait` and `speedwatch` running from the first minute | Pace rule, pickq, speedwatch (Mistakes log 2026-12-22) |
| 3 | 2026-12-23 | "what can we do to prevent because we all work in multi session", then "Yes, change it" | `kit save` commits only the files named (`bin/kit`); playbook command table and save lines updated | `kit save` pushed another session's edit (Mistakes log 2026-12-23) |
| 4 | 2026-12-23 | "yes move them. should everything be self contained in github instead?" | Pack builder, job setup, photo-1 attach and multi-pick moved into the kit (`tools/mkpacks.py`, `templates/recipes/`, `templates/pack-base.json`, `tools/mkjobs.py`, `tools/p1scene.py`, `bin/pickmany`); characters' pack fields in presets.json | Pack builder outside GitHub (Mistakes log 2026-12-23); Build packs; self-contained rule |
| 5 | 2026-12-23 | STOP 1 (Korean Chef, 49 photos): 13 option changes, 2 redos: shrimp P1 "Hold the prawn larger and closer to camera", pie P2 "Have the sweet potato larger and closer to camera" | Picks applied with `flow_api.py pick --user-approved` (`/root/pku.sh`); both prompts already said "larger and closer" and it was not enough, so a concrete lock went into all 6 packs of each recipe (`/root/fix1223r1.py`): PRAWN HERO (ONE crumb shrimp on the spoon 10-15 cm from the lens, about half the frame width, dish behind) and SWEET POTATO CLOSER (10-15 cm from the lens, orange flesh fills the lower two-thirds edge to edge, never at chest height) | A hero hold described only as "very large / closer": give a distance from the lens and a share of the frame; the hero is the single item, not its dish |
| 6 | 2026-12-23 | "Put every character's 4 CTA lines in presets.json as a cta field ... Make the builder take the CTA from there" | `cta` (+ `cta_words`) per character and `pack.nat` in presets.json; `tools/mkpacks.py` reads them instead of its own copies (today's 18 packs rebuilt byte-identical) | CTA rule: one copy for the pack builder |
| 7 | 2026-12-23 | "Take this out of my playbook. I never added it in there. AND I DONT NEED IT." | Removed the remedy line "Never say a remedy cures or treats an illness" (Claude had added it on its own); remedy scripts stay word for word as the owner writes them | (none) |
| 8 | 2026-12-23 | "Yes, fix the kit" (before the editor's first remedy job) | Remedy mode in `tools/mkpacks.py` (outdoor/remedy wording in prompts only, REMEDY_CHECK) and outdoor scene continuity in `tools/p1scene.py`; `tools/mkjobs.py` and `tools/p1scene.py` read the editor's batch from `KIT_CONFIG`; Build packs steps say editors never run `kit batch` and use their own recipe file and packs folder | Build packs |

#### 2026-12-24 · Skincare characters (CLAIRE, JOON, NAOMI; baby-oil test script)
| # | Date | What the user asked | What changed | Rule |
|---|---|---|---|---|
| 1 | 2026-12-24 | "Do this for the skincare characters ... copy these to the server ... take a look at my other CTAs in the food and in the health niche, and just take that kind of structure" | Master photos `assets/cast/claire.jpg`, `joon.jpg`, `naomi.jpg`; presets CLAIRE / JOON / NAOMI in presets.json (face, outfit, environment, look, language, `niche: skincare`, cta, cta_words; no pack yet); cast rows | CTA for the skincare book |
| 2 | 2026-12-24 | "Change ebook to book", "Take out the Christmas because Christmas is over", Joon "glass skin" line, Naomi "Black don't crack" + "Black skincare secrets" ("use 3") | Skincare CTA lines as in the rule; line 3 "with a discount" | CTA for the skincare book |

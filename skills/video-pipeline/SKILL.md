---
name: "video-pipeline"
description: "Use when the user sends a script for a new UGC video, either with a character preset (master mode, the default) or with a reference video to copy (copy mode): runs the Prompt, Generation and Editing engines end to end, and handles revisions."
---

> **Copy of `tools\PLAYBOOK.md` Appendix C.** The playbook is the single source of truth; if this file differs from it, follow the playbook and update this copy.


# UGC video pipeline (3 connected engines)

The user sends only: script + character preset (master mode, the default), or script + reference video + character photo (copy mode) (+ product photos or "make _pro from reference crops"). Optional settings (Flow account, model, layout notes) override defaults. Run everything in one go; the only stop is the storyboard gate.

## 0. Setup
- Request access to `{{WORK_DIR}}` and read `tools\PLAYBOOK.md` in full. The user's message wins over the playbook, and the playbook wins over this skill.
- Create the job folder `jobs\YYYY-MM-DD - <projectId>\` with `input\`, `input\products\`, `frames\`, `clips\` and `final\`.
- Size the job in one line: frames, clips and minutes.

## 1. PROMPT ENGINE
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

## 2. GEN ENGINE (Google Flow, per PLAYBOOK)
- **Driver:** use the playbook's "How Claude drives Flow" setting, unless the user's message says "use useapi" or "use chrome".
- **useapi:** follow PLAYBOOK 6B with `tools\flow_api.py`: `check`, then `photos`, then pick by eye with `pick`, then the storyboard gate, then `clips`, with re-rolls via `--only`. Don't open Chrome. The rules below about picking, the storyboard, QC and re-rolls still apply.
- **chrome:** as below (PLAYBOOK 6A).
- Make the product `_pro` photos first. Brand photos always come from `assets\brand\`.
- Frames: send the prompts from pack.json verbatim (check them by fingerprint), x4 per frame, pick by eye, and re-roll per the playbook's auto re-roll list.
- STORYBOARD: one board with every frame in script order, its section, script line, clip length and layout, plus a mock of any composite layout (hook panel, PIP). Send it and WAIT for go.
- Clips: merge consecutive lines from the same setup, use 4/6/8/10 s only and stay within the w/s limits. Run speech + visual QC and re-roll bad clips.
- Hand-off to the next engine: `clips.json` and the files in `clips\`.

## 3. EDIT ENGINE (PLAYBOOK "Editing" + tools)
- Run `cut_check.py` until it prints ALL CUTS SAFE, then render.
- Keying/PIP layout as in the reference. Add on-screen text (`textbox.py`, with Apple emojis) only where the reference has it. Pop edits + sounds via `fx.py`. Never add captions.
- Normalize loudness, then transcribe the final and diff it against the script. Any missing or extra word means it is not deliverable.
- Deliver: send the final mp4 in chat and save it plus the frames and clips to the job folder.
- Hand-off: if the playbook's "Editor hand-off folder" is set, copy the final mp4 + clips + frames + the prompts there (PLAYBOOK section 12).

## 3b. Revisions (script change, different camera angle, swapped character)
- Follow the `master-prompt` skill's "Revisions" section, which also applies to copy-mode packs. Redo only the affected photos and scenes. Show the changed prompts and wait for the user's OK before regenerating. Then re-run QC and the edit for the changed scenes only, and deliver a new `_vN`.

## 4. Learn from mistakes (every job)
- When the user says something is bad or wrong: fix it, then append the mistake, its root cause and the new rule to the right section of `tools\PLAYBOOK.md` in the same session. If it came from the prompt engine, also propose the matching edit to `reference-video-json-pack`.
- At the end of a job, report what changed vs the JSON, re-rolls, known remaining issues and the time taken.
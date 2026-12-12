---
name: "master-prompt"
description: "Prompt engine for ORIGINAL videos and for COPY + MY CHARACTERS (a reference video copied with the user\'s own presets, script and camera angles): turns a script with [] shot markers + a character preset (AMERICAN, AMERICAN 2-10, MEXICAN GRANDMA, GREEK GRANDMA, KOREAN CHEF...) into Nano Banana Pro photo prompts and Google Flow Omni 1.2 scene prompts using the user's MASTER_PROMPT.txt. Also recreates a pasted shot photo (Mode 2) and revises a finished pack after a script or camera-angle change."
---

> **Copy of `tools\PLAYBOOK.md` Appendix A.** The playbook is the single source of truth; if this file differs from it, follow the playbook and update this copy.


# Master prompt engine

`MASTER_PROMPT.txt` in this folder is the user's own master prompt. It is the source of truth for every prompt this skill writes. Read it in full at the start of every job and follow it exactly. This file only explains how it plugs into the video kit. It never rewrites the master prompt's rules.

## When to use it
- **Default engine.** Use it whenever the user sends a script without asking to copy a reference video, or says "master", "original", or names a character preset.
- **Copy + my characters:** the user sends a reference video **plus** their own adapted script and a preset, and/or says "copy + my characters" or "adapt". See the section of that name below.
- Use the plain `reference-video-json-pack` skill only when the user asks for a straight copy with no preset ("copy mode").
- If the user pastes a photo of a shot idea, use the master prompt's **MODE 2**.

## Inputs
- **Script.** Each `[ ... ]` marks one photo, describing its action, props and framing. Spoken lines follow it until the next `[ ]`. Use the script word for word.
- **Character preset**, e.g. `AMERICAN 2`. It picks the ENVIRONMENT block and the matching OUTFIT block (AMERICAN 2 → OUTFIT AMERICA 2). If none is given and none is visible, ask which character before writing anything, as the master prompt says.
- **Face photo** of that character from `assets\cast\` (see the cast table in `tools\PLAYBOOK.md`). It is used for identity only.
- **Voice reference** of that character from the cast table, if one is set.
- **Product photos** (`_pro`) when a `[ ]` shows the product.

### Several characters in one video
- The user can put a preset inside a bracket, e.g. `[AMERICAN 3: pouring the tea into a glass]`. That photo, and every scene under it, then uses that preset's face, outfit, environment and voice.
- A bracket without a preset uses the job's main preset.
- Say the character mapping in one line before generating, e.g. `Photo 1-3 AMERICAN 2, Photo 4 KOREAN CHEF`.

## What to produce (two files, same content)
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
     - `voice` = that character's voice from the cast table, if set. Attaching the voice to every clip keeps the accent from changing.
   - **`files`** (top level): maps every `attach` label to a file path relative to the job or work folder, e.g. `{"AMERICAN 2 face": "assets/cast/american-2.jpg", "Pura Vida bottle": "assets/brand/puravida_pro.jpg"}`. Plain paths in `attach` also work.
   - `settings.framesPerPrompt` and `settings.resolution` come from the playbook.
   - With the useapi option, run `python tools\flow_api.py check JOB` before generating anything; fix every PROBLEM it lists.

Before saving, check everything against the master prompt's own self-check line. For each scene, check that:
- its words fall inside its band, and no scene is over 32 words or under 10;
- every split falls at a full stop;
- its moves fit inside its duration, and there are at most 2 moves;
- Scene 1 opens with a move at 0s;
- it carries the right photo number.

## How the kit's other rules apply in master mode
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

## Copy + my characters (reference video + your script + your angles + your presets)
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

## Revisions (script change or a different camera angle)
Change only what the edit touches. Then show the user the new or changed prompts and **wait for their OK before regenerating anything**.
- **Spoken line changed:** redo the word split and bands for that `[ ]` block only. Regenerate the scenes whose line or duration changed, reusing their photo. Renumber the scenes after them if the count changed.
- **`[ ]` changed** (new angle, new action or prop, different preset): rewrite that Photo X, regenerate the photo, then regenerate every scene under it, because their Motion depends on the shot.
- **New `[ ]` added:** add a new photo and its scenes, and shift the numbering.
- **Preset changed for the whole video:** redo everything.
- Update both `master_output.md` and `pack.json`. Keep the old versions as `*_v1`, `*_v2`, ...
- Report it in one line: which photos and scenes were redone, and which were kept.

## Notes on the current master prompt (ask the user; don't silently change the file)
- The outfit for GREEK GRANDMA is spelled `GREEK GRANDMAA` (double A). Treat it as the GREEK GRANDMA outfit.
- "Mode 3" (Excel/CSV) is mentioned in MODE DETECTION but not defined. If the user asks for it, ask what columns they want.

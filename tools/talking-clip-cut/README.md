> **Copy of the rules in `toolsPLAYBOOK.md` sections 11a–11c and Appendix F.** The playbook is the single source of truth; this kit runs `refine.py --edges-only` and uses `asr.py` instead of `asr_batch.cjs`.

# talking-clip-cut — pipeline (updated 2026-11-14)

Run everything from a `_work` folder inside the job folder. The `VIDEOS` list in `plan_cuts.py` is job-specific.

**Approval rule:** do not render before the user approves. First report the script check and the glitch check,
then wait for approval, corrections or extra clips.

## 1. Check (no render)
1. `node asr_batch.cjs wav asr.json` — transcribe the raw clips (Parakeet).
2. `python -I plan_cuts.py .. asr.json plans` — script alignment and cut plan.
   - Prints missing, extra and different lines.
   - Duplicates: the first copy is kept.
   - Speeds up a clip to 1.1x only below 2.5 words/s.
   - If the job folder has no `Script.txt`, it falls back to `_work/Script.txt`.
3. `python -I glitch_check.py .. --fix --sheets sheets plans/*.json` (before the audio steps):
   - **HEAD:** if the AI warm-up morph ends before the first word, or at most 0.15 s into it, the clip start is moved past the morph and the plan is rewritten.
     - Example, Ame7-Sc2/1: start 0.41 s, past the "blueberries in hand turn into a bowl" frames. "Never" stays intact.
     - Otherwise the morph is reported as an input error.
   - **Sheets:** one contact sheet per clip, all kept parts, 4 fps, each frame labelled with its src and out time. **Look at every tile**: morphs are not only at the clip head, they can happen anywhere, also while the character talks.
     - Example: Ame9-Sc3/4, src 9.0→9.4 s, the glass grows a handle mid-sentence.
     - Frame diff cannot catch these (the morph moves the picture no more than a normal gesture), so the eye check is the detector.
     - Look for objects, hands, fingers, faces or text that change shape, appear or vanish.
     - Report each to the user as an INPUT error (from the AI generation, not the edit) with clip, src time and out time.
       - If it falls in a pause or between sentences, say it can be cut around.
       - If it is mid-word, say the clip needs regenerating.
4. `python -I cut_audio.py .. plans/<v>.json tmp/<v>_A.wav` — builds the stage-A audio only.
5. `python -I refine.py plans/<v>.json tmp/<v>_A.wav` — tightens pauses (keeps `plans/<v>.json.orig`):
   - **Gate:** a frame counts as sound above peak −18 dB, so a low reverb tail counts as silence.
   - **Noise:** sound blobs with no pitch, isolated by ≥0.15 s on both sides, are cut. This covers breaths, lip smacks, clicks and "hm".
   - **Protection:** each ASR word claims the most pitched blob near its token, so weak words like "A" and fricative tails like "crumb|s" are kept.
   - **Pause targets:** 0.24 s inside a sentence, 0.30 s after `. ? !`.
   - **Edges:** lead-in 0.08 s; the video ends 0.18 s after the last word.
6. `python -I glitch_check.py .. plans/*.json` — glitch report on the refined plan:
   - **HEAD:** an AI warm-up morph in the first 0.6 s of a clip.
   - **JUMP:** a pause cut inside one shot makes the picture jump.
   - **SCENE:** a cut gap spans an AI internal scene switch.
   - **INFO:** a scene switch inside a kept part.
7. Report steps 2, 3 (input errors) and 6 to the user. **Wait.**

## 2. Render (after approval)
`python -I render.py .. plans/<v>.json ../_output/<v>.mp4` (4K60, −14 LUFS), then run these on the output audio:
- `qc_silence.py` (same gate as `refine.py`)
- re-ASR, in ~6 s chunks: whole-file Parakeet sometimes drops words such as "Fahrenheit"

To re-run `refine.py` after a fresh `plan_cuts.py`, just run it. The `refined` flag decides whether it reuses `.orig`.

Old versions from before 2026-11-14: `*.bak_20261114`.

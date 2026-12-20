# Cove caption style (captions.ai "Cove") — reference for talking-clip videos

Learned 2026-11-12 from the user's finished videos: `Desktop/11.11.2026/Final/*.mp4` and `Desktop/12.11.2026/_output/Ame7-1..ame9-3.mp4`.
All of them are 1080×1920 at 60 fps; this is the resolution the user delivers once captions are on.
Reference frames are in this folder.
**Default = NO captions. Use this style only when the user asks for subtitles.**

## Look
- **Two fonts mixed in one line:**
  - Body font: a tight, modern grotesk sans, SemiBold, white, with very tight tracking (about −3…−5 %). Inter Tight SemiBold or Inter Display SemiBold is the closest free match.
  - Accent font: a light, condensed, high-contrast **serif italic**, white. Instrument Serif Italic is the closest match; Playfair Display Italic is a fallback but too wide.
- **Size at 1080 wide:**
  - Sans line-1 font size is about 95 px (cap height about 70 px).
  - Serif accent words have about the same cap height, so they look larger and lighter.
  - Line 2 is often smaller (about 70 % of line 1, for example "you" / "then dust it with" / "the one at an Italian"). Sometimes it is the same size ("three ingredients").
- **Colour and effects:**
  - Pure white.
  - Only a soft, subtle drop shadow: no outline, no box, no colour highlight.
  - Sentence case, exactly as spoken. Keep the punctuation (`sugar.`, `dough,`, `syrup,`).
- **Line spacing:** tight, about 1.1 em between baselines. At most 2 lines and about 3–4 words per line. The block is at most about 55 % of the frame width.
- **Alignment:**
  - Lines are **left-aligned inside a block**.
  - The block sits horizontally near centre, with its left edge at about x 250 of 1080.
  - Short single lines look centred.
- **Position:** vertically about 62–70 % of frame height, below the face and over the hands, food or bowl. It never covers the face. The block can move up a little when the action is low in frame.

## Which words get the serif italic
- The concrete/sensory keyword of the phrase. Examples:
  - Ingredients and objects: cup, peanut butter, applesauce, maple, syrup, crackers, glass, cocoa, coffee.
  - Action verbs that start a step: Mix, pour, drizzle, blend, spoon, chill.
  - Payoff words: sugar., creamy.
- Roughly 1 serif word or phrase per caption, sometimes 0. A whole caption can be serif when it is a single keyword ("applesauce.", "glass,", "syrup, blend").
- Never put stop-words in serif (the, a, of, with, and, it).

## Animation / timing
- **Word-by-word build:** each word appears at the moment it is spoken and stays. The caption grows "These" → "These taste exactly" → "These taste exactly / like a".
- A new word **fades in** over about 0.15–0.2 s; while appearing it shows as a dim, about 40 % white ghost (for example "exactly", "ingredients", "coffee" in the reference frames).
- **Page break** (the caption clears and a new one starts) at sentence end or comma, or when 2 lines are full. Do not carry a word across pages.
- No pop, scale or bounce, and no per-word colour karaoke. The motion is only the opacity fade.

## Working implementation (tested 2026-11-12 on Ame9-Sc1)
The tool is `cove_subs.py`, kept in this folder together with the fonts InterTight-SemiBold.ttf and InstrumentSerif-Italic.ttf.

1. Re-run Parakeet ASR on the finished video's audio: `node asr_batch.cjs <dir> asr.json`.
2. Generate the captions:
   ```
   python -I -X utf8 cove_subs.py asr.json <key>.wav out.ass <fontsdir> "serif,keywords,..."
   ```
   Pick the serif keywords by hand for each video (ingredients, step verbs, payoff words, numbers).
3. Render:
   ```
   ffmpeg -i in.mp4 -vf "scale=1080:1920:flags=lanczos,ass=out.ass:fontsdir=fonts,format=yuv420p" -c:v h264_nvenc -cq 17 -c:a copy out.mp4
   ```

Calibrated values (matched side by side against the user's Cove render `12.11.2026/_output/ame9-1.mp4`):

| Setting | Value |
|---|---|
| Font size (sans line 1 / sans line 2 / serif) | 56 / 54 / 70 px (2026-12-20; the original Cove render was 96 / 92 / 120) |
| Tracking (sans) | −0.045 em |
| Max line width | 560 px; wider lines shrink, never below 72 % |
| Line 1 baseline | y 1040, chest height (was 1320) |
| Line gap | 60 px, +13 px when line 2 has a serif word |
| Line 1 limit | 3 words, or 4 words when ≤15 characters; ≤19 characters |
| Line 2 limit | 4 words, ≤20 characters |
| Phrase-closing word (`,` `.`) | may stretch a line to 21 characters |
| Word appears | 0.06 s after the ASR token start; Cove does not lead the voice (measured frame by frame) |
| Fade-in per word | 80 ms |
| Shadow | black copy with blur 6, 2 px spread, offset (2, 4), about 81 % opacity |

Block placement: centred on the page's FINAL width and fixed from the first word; lines are left-aligned inside it. Measured: "Reese's" alone already sits at x≈306, the left edge of the final "Reese's with / three ingredients".

**Paging** (round 2, 2026-11-12). Each sentence is split by a DP:
- Each page costs +1.2, plus 0.4 × (words − 5.5)², so pages hold about 5–6 words.
- Line 1 is filled first.
- Adjustments:

  | Situation | Cost |
  |---|---|
  | Page ends at a comma | −1.5 |
  | Comma in the middle of a line | +3 |
  | Lone word on line 2 that does not close a phrase | +1.6 |
  | Page starts with a/an/the | +2 |
  | Page break between two serif keywords ("peanut \| butter") | +2 |
  | Lone word page | +6, unless it is a serif sentence-closer ("applesauce."), which is free |

- Punctuation, spelling and case come from Script.txt (`Script.txt#N` argument), because ASR drops commas.

Result: pages 1–9 of Ame9-Sc1 are identical to the user's Cove render. Later pages still differ where Cove's own ASR added commas the script does not have ("ingredients,").

## Round 3 (2026-11-12): checked against all 12 reference videos
`cmp_refs.sh` builds ref|mine frame sheets for every reference video. It runs Parakeet on the reference audio and puts my captions on a grey canvas.

Changes in this round:
- **Font size** (sans line 1 / sans line 2 / serif): 96 / 92 / 120 px. The 12.11 references draw line 2 almost as large as line 1.
- **Line 2 limits:** 4 words, ≤22 characters.
- **Line 2 alignment:** centred when it closes a phrase or is at least 85 % as wide as line 1; otherwise left-aligned. Cove mixes both, and this rule is a heuristic.
- **Lone pages:** a phrase-closing word may stand alone on a page, as in Cove ("chunks.", "soft.", "glossy,", "Lastly,"). This is free for a serif word and costs 1 for a sans word.
- **Commas:** a comma in the middle of a line costs 6.
- **Missing words:** a script word that the ASR missed is inserted with an interpolated time.
- **`auto` keyword mode:** a lexicon learned from the references (step verbs, food/ingredient nouns, health words, numbers). "take", "press", "top", "rich", "soft", "dough" and "two" are excluded, because Cove mostly keeps them sans.

Known limits:
- Cove's own AI chooses the serif words, and it is not consistent: "two" is serif in "Take two sweet" but sans in "Grate two apples". The auto list therefore matches about 2/3 of the choices. Hand-pick the keywords when it matters.
- Cove's ASR adds commas the script does not have ("ingredients,"), which changes its paging. Captions follow Script.txt.
- Cove moves the caption block vertically per page (baseline at about y 1275–1350). Here it is fixed at 1040 (chest height, user 2026-12-20).

## Implementation notes for later
- libass (ASS) can do it:
  - Use one Dialogue event per growth step, or `\alpha` + `\t()` per word for the fade-in.
  - Use `\fn` switches for the serif words.
  - Set `\an7` with a fixed `\pos(250, y)` for left-aligned blocks.
- The fonts need to be installed or passed to libass with `fontsdir`.
- Word timings come from Parakeet on the FINAL cut audio (re-run ASR on the render so the timing matches after cuts).
- The first attempt on 2026-11-11 (render.py, Segoe UI Semibold + Playfair italic, centered, 2 lines, `\fad`) was rejected before it was finished. Use this spec instead.

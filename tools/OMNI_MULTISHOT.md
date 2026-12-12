# Shot plan + Omni multi-shot prompts (added 2026-12-09, to test 2026-12-10)

Source: the user's "Veo Omni Master Prompt" (Multi-Action Videos, Rapid Sudden Cuts,
Dialogue-Synchronized Actions), adapted to this kit. Two parts:

- **Part A, the shot plan.** Mandatory from now on, for every video.
- **Part B, multi-shot Omni prompts.** On test: one generation per script cut, with hard cuts inside the clip.

Kit rules that still win over anything below:

- **Photo is the first frame.** Flow clips are image-to-video from one photo, with no ingredients.
- **Voice:** never attach or prompt a voice in Flow Omni.
- **Script:** never reword it. Use the exact dialogue, word for word. Never change the user's script cuts.
- **Captions:** no captions or text from Omni. Captions are added in the edit.
- **Book:** always the 99 Healthy Swaps book.
- **Prompts:** never resubmit a reworded prompt without the user's OK. Same-prompt re-rolls are fine.

---

## PART A: the SHOT PLAN (before any photo or clip is made)

Read the script line by line. Every spoken line gets one row. The plan is written into the pack as
`shotplan[]` and shown to the user only where something is truly ambiguous.

For each line:

| Field | What to fill in | Example |
|---|---|---|
| line | the exact words, from the script | "Then a cup of milk and let it bubble away." |
| trigger | the word the action lands on | "milk" |
| action | the one physical action shown | his left hand pours a full Pyrex measuring cup of whole milk into the beef |
| object state | whole, cut, raw, cooked, measured, cracked or separated; already in the container or about to go in | milk already measured, 1 cup, in a clear Pyrex jug |
| container | type, colour and material, plus exactly what is in it | clear glass Pyrex measuring jug, milk only |
| hand | left, right or both, kept the same through the action | left |
| camera | extreme or medium close-up; hands only or face; top-down or eye level; a short push-in on the key action | extreme close-up, top-down 3/4, hands only, short push-in as the milk hits |
| before | what is visible when the shot starts | browned beef with onion and garlic in the stainless pan |
| after | the finished state | milk pooled white over the beef, starting to bubble |
| length | the clip length, from the line's spoken time, rounded up | 4 s |
| hard locks | what must NOT appear | no second jug, no cream, no milk carton, the pan never changes |

Checks before generating:

1. **Every ingredient and object** the script names has a row with a matching action. This prevents a repeat of the missing salt or vanilla shot.
2. **Order.** The actions run in recipe order, and each one's "before" equals the previous one's "after".
3. **Length.** Each clip is at least as long as the words it covers, so the edit never holds or freezes a frame.
4. **Defaults.**
   - Standing defaults per character and recipe type apply unless the user said otherwise. AMERICAN 1: stainless sauté pan, clear food processor, clear Pyrex jug, white bowls, Miami penthouse kitchen.
   - Ask the user only about true ambiguities, in one message, all together.

The hard locks go word for word into the clip prompt's "INGREDIENT / OBJECT HARD LOCKS".

---

## PART B: Omni MULTI-SHOT prompt (test)

### The idea

One Omni generation covers one script cut. He speaks the line while the clip itself hard-cuts to the
action close-ups on the trigger words. Speech continues across the cuts. The editor then places far
fewer overlays.

### Test plan for 2026-12-10

1. Pick one video and generate 2–3 of its script cuts as multi-shot clips, using 6 or 8 s lengths.
2. Run the same lines the current way (talking clip plus separate cutaways) for comparison.
3. Compare the following:
   - Does Omni really hard-cut inside the clip?
   - Does the action land on the right words?
   - Is the lip sync and voice consistency OK without a voice attached?
   - Do the objects stay consistent across its cuts?
   - Glitches: run the 15a checkers on both versions.
4. Keep whichever wins. Record the result in PLAYBOOK.md.

### Prompt template (English, copy-paste, one block per script cut)

```
SCENE [n] | CUT [n] — [title]

FORMAT AND DURATION
Vertical 9:16, [6|8] seconds, realistic iPhone video.

REFERENCE IMAGE LOCK
The attached image is the exact first frame. Keep his face, skin, outfit (black suit, black shirt,
gold watch, American flag pin), pose, hand positions, every object on the counter, the room, the
camera angle and the light exactly as in it. The first action starts naturally from this frame.
Nothing that appears later in the script is visible before it is used.

CHARACTER IDENTITY
[preset identity lines]

VOICE AND PERFORMANCE
Energetic, natural American social-media delivery, fast but clear, speaking from the first frame.
His voice continues without a break across every hard cut, including close-ups where his mouth is
not visible.

EXACT DIALOGUE
"[the exact words of this script cut]"

ACTION-BY-ACTION SHOT SEQUENCE
Shot 1 — on "[words]": [what is visible] → [hand] [action] → camera [framing + short push-in] →
  ends with [after state]. SUDDEN HARD CUT on "[next trigger word]".
Shot 2 — on "[words]": ...
(one shot per distinct action; the last shot returns to his face if the line ends on him)

CAMERA MOVEMENT HARD LOCKS
Hand-held iPhone by a real person. Each action shot starts already close. Only short, purposeful
push-ins. No orbiting, no random reframing, no artificial zoom, no slow motion, no dissolves or
crossfades: only sudden hard cuts, on the words above.

INGREDIENT / OBJECT HARD LOCKS
[from the shot plan, e.g. "Exactly one clear Pyrex jug holding only whole milk. No carton, no second
jug, no cream. The stainless sauté pan with browned beef, onion and garlic stays the same pan in
every shot."]

CONTINUITY RULES
Each shot begins in the state the previous one ended in. Same pan, same counter, same props in the
same places. A hard cut may skip waiting time (simmering, baking), never a visible step.

ENVIRONMENT
[preset kitchen lines]

REALISM AND AUDIO RULES
Natural daylight, real skin texture, believable gravity and liquid, correct anatomy, no extra
fingers, no floating or morphing objects. Low natural kitchen sound under the voice. No music, no
subtitles, no captions, no on-screen text.

FINAL EXECUTION PRIORITY
1 exact dialogue, 2 each action lands on its words, 3 objects stay exactly as locked,
4 first frame matches the photo, 5 realism.
```

### Internal QC before sending (Phase 11, short form)

Before sending, check that:

- every word is present and the cut structure is unchanged;
- each action falls on its trigger word;
- quantities and containers match the shot plan;
- each "before" equals the previous "after";
- nothing contradicts the photo;
- the clip is long enough for the words.

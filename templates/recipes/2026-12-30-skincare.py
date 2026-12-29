# Recipe file for tools/mkpacks.py: 2026-12-30 skincare (NAOMI, JOON, CLAIRE): acne face map, every day/week/month, strawberry skin.
# Owner 2026-12-29: "follow the scripts exactly as provided", inspo videos "as inspiration". Lines word for word as sent, spelling slips included ("Chig Acne", "Axis Sebum", "Cellimax"). CTA = presets.json cta.
# Inspo cut lists. FACE MAP (12.6 s): a new shot on every phrase, about 0.8 s each; label at the top: zone in yellow, cause in white under it. DAY/WEEK/MONTH (11.2 s): one selfie per topic, both flat hands go down
# top -> middle -> bottom; script title + white pill per level + product cut-outs with small labels (3, 2, 1). STRAWBERRY SKIN: skin close-up cards at 0.5, 2 and 6 s, hair follicle diagram 7-11 s, step 1/2/3 shown on fingers.
SKN = "real skin at his age, pores and fine lines visible, no makeup, never smoothed"
def V(n, comp, look="Looking straight into the lens, speaking.", held=False):
    D = ("FRAMING FIRST (owner: NO dead space above the head): the phone is held much too close, about 20 cm from his face. The top edge of the frame cuts across the top of his forehead at the hairline, so the top of his head and most of his hair are completely outside the picture; "
         "there is no wall, mirror, shelf or ceiling above him. His eyes are in the top fifth of the frame" + (" and his chin is above the middle. The held item is even closer to the lens than his face: it covers his chest and fills the bottom half of the frame. " if held else ", his face from hairline to chin fills more than half of the picture height, his cheeks nearly reach the side edges and the picture ends at his collarbones. "))
    f = photo(n, D + f"{comp} {look} {SKN}. The bathroom beside the face is in focus and shows several everyday things of this home on both sides. Exactly two hands at most, five normal fingers each, short natural nails, no rings. Vertical 9:16.", "talking")
    f["framing"] = "inspo"
    f["prompt"] += "\n\nFINAL FRAMING CHECK: the top edge of the picture cuts across the hairline; the top of the head is NOT in the picture and nothing of the room is visible above it."
    return f
def W_(n, comp, look="Looking straight into the lens, speaking."):   # a little wider: the hairline, or the hands above the head, must be in the picture
    f = photo(n, "SELFIE FRAMING, VERY CLOSE (owner: NO dead space above the head): the phone is only 25 cm from the face. The top edge of the picture cuts through the hair, so the top of the hair is outside the picture and NO wall, lamp, mirror or ceiling is visible above the head; the hairline and forehead are fully visible just under the top edge. The face from chin to hairline is about 45 percent of the picture height, the eyes are in the top third, the shoulders are cut off by both side edges and the picture ends at the upper chest. Never a waist-up view. " + f"{comp} {look} {SKN}. No arm holding a phone is visible. Exactly two hands at most, five normal fingers each, short natural nails, no rings. Vertical 9:16.", "talking")
    f["framing"] = "inspo"; return f
def SC(n, comp, env=None):   # a cause scene of the face map: the same person, filmed by a phone standing nearby
    f = photo(n, "UGC PHONE SHOT, the phone stands close by, vertical, the person fills most of the picture, no empty space above the head: " + f"{comp} {SKN}. Exactly two hands at most, five normal fingers each, short natural nails, no rings. No text anywhere. Vertical 9:16.", "talking", env=env)
    f["framing"] = "inspo"; return f
def CU(n, comp):
    f = noperson(n, comp, "A plain, softly lit background as described."); f["ref_only"] = 1; return f
def SKINCU(n, who, comp):   # owner 2026-12-29: "Don't use the character's own skin as the overlay": always another, invented person, chosen to match the line or the inspo
    f = photo(n, "MACRO CLOSE-UP, the phone only 10-15 cm away, the skin fills the whole picture edge to edge: " + comp + " NO eyes, no whole face, no hair of the head, no clothes and no room in the picture. Soft natural window light, real unretouched skin. No text. Vertical 9:16.", "cutaway", outfit="No clothes visible, only the skin described.", env="Only a plain, blurred light grey background, if any shows."); f["ref_only"] = 1
    a, b = f["prompt"].split("\n\nIMAGE QUALITY:", 1)
    f["prompt"] = f"Photo {n}:\n\nIDENTITY:\nThe skin in this picture does NOT belong to the person in the attached photo. Ignore the attached photo completely: do not copy its skin tone, freckles, face, hair, age, clothes or room. It is the skin of a completely different, invented person: {who}.\n\nIMAGE QUALITY:" + b
    return f
ZF = lambda L: f"[0-{L}s: the phone is held by hand and stays close, natural micro-shake]."
def rows_(shots, lines):
    talk = {}
    for l in lines: talk.setdefault(l[1], []).append(l[2])
    return [(f["n"], "talking" if f["n"] in talk else "overlay", " / ".join(talk.get(f["n"], [])) or "overlay card in the edit", G(a), "as in the photo", "as in the photo", "as in the photo", "as in the action") for f, a in shots]
NOW = " He says the line at once, clearly, in a calm, normal low voice, right at the start of the clip."

# ---------------- SCRIPT 1: ACNE FACE MAP ----------------
def P(where): return f"PIMPLE LOCK (the point of this picture, it must be seen at once on a small phone screen): exactly ONE raised, round, inflamed red pimple about 7 mm wide with a soft pink-red ring around it {where}, clearly different in colour from the skin around it, not hidden by the finger, hair or shine; it is NOT in photo 1, add it; the rest of his skin is his own normal skin, no other pimple, no blood, no pus."
BED = "His own bedroom at home: an unmade bed with plain light grey pillows and duvet, softly blurred behind."
s = [(V(1, f"One index finger is raised beside his chin as a friendly reminder. Clear, normal skin."), "finger up: remember"),
 (V(2, f"One index finger points at the pimple on his cheek, almost touching it. {P('in the middle of one cheek')}"), "points at the cheek pimple"),
 (SC(3, "He lies on his side in bed with one cheek pressed into a plain light grey pillowcase, his face large in the picture, eyes open, looking into the lens, speaking.", BED), "cheek pressed into the pillowcase"),
 (V(4, f"His head is turned a little to the side so one temple faces the camera; one index finger points at the pimple on it. {P('on that temple')}", "Eyes on the lens, speaking."), "points at the temple pimple"),
 # Naomi: pizza, never fried chicken (racist stereotype; Flow refused the clip as HATE_SPEECH)
 (V(5, "Each hand holds one slice of greasy pepperoni pizza by its crust, right up at the lens, the tip pointing up and in, melted cheese and pepperoni with shiny orange oil clearly visible. Exactly two slices.", held=True), "holds two slices of pizza") if K == "naomi" else
 (V(5, "Each hand holds one piece of golden, greasy fried chicken right up at the lens. Exactly two pieces.", held=True), "holds two pieces of fried chicken"),
 (W_(6, f"One index finger points at the pimple on his forehead; the whole forehead is visible. {P('in the middle of the forehead')}"), "points at the forehead pimple"),
 (SC(7, "He sits up in bed at night under the duvet, holding a phone in both hands, its back to the camera, the cold blue light of its screen on his tired face; he glances at the camera, speaking.", BED + " Night, one small warm lamp."), "awake in bed with the phone at night"),
 (V(8, f"One index finger points at the pimple beside his lips. {P('just beside one corner of the mouth')}"), "points beside the lips"),
 (V(9, "He holds a clear glass bowl full of fresh red raspberries right up at the lens with one hand. Exactly one bowl.", held=True), "holds a bowl of raspberries (fiber)"),
 (V(10, f"One index finger points at the pimple on the side of his nose. {P('on the fleshy side wing of the NOSE ITSELF, right above the nostril (it sits on the nose, NOT on the cheek, NOT in the fold beside the nose, NOT near the mouth)')}"), "points at the nose pimple"),
 (V(11, "The fingertips of both hands press lightly on both sides of his nose; the skin of the nose is shiny with natural oil. No pimple."), "presses beside the shiny nose"),
 (W_(12, f"Both index fingers point at the pimple at his hairline, the hair held back a little; the whole forehead and hairline are visible. {P('right at the hairline above the forehead')}"), "points at the hairline pimple"),
 (SC(13, "He leans over the bathroom sink fully dressed, both hands working white shampoo foam into his wet hair, a little foam at the hairline, face turned to the camera, speaking."), "washes the hair over the sink"),
 (V(14, f"One index finger points at the pimple on his chin. {P('on the chin')}"), "points at the chin pimple"),
 (V(15, f"The fingertips of both hands rest on his temples, brows a little drawn together, looking stressed. {P('on the chin')}"), "fingers on the temples, stressed")]
txt = ["Remember.", "Chig Acne.", "Pillowcase.", "Temple's Acne.", "Oily Diet.", "Forehead Acne.", "Irregular Sleep.", "Around the Lips.", "Low Fiber.", "Nose Acne.", "Axis Sebum.", "Hairline Acne.", "Hair Products.", "Chin Acne.", "Hormonal Imbalance."]
act = {1: "His finger makes one small tap in the air.", 3: "He lifts his cheek a little off the pillow.", 5: "He moves the two pieces a little toward the lens; he does not eat.", 7: "His thumbs move slowly on the phone.", 9: "He moves the bowl a little toward the lens.",
       11: "The fingertips press gently once.", 13: "Both hands rub the foam slowly.", 15: "The fingertips make one slow circle on the temples."}
lines = [(f"f{i+1}", i + 1, t, ZF, act.get(i + 1, "The finger taps once in the air just beside the pimple; the one pimple stays in the same place and never changes.") + NOW, None) for i, t in enumerate(txt)]
WL = 'exactly three real products standing side by side: a green-and-white CeraVe Foaming Facial Cleanser pump bottle, a white-and-blue CeraVe Moisturizing Cream jar and a white La Roche-Posay Anthelios sunscreen tube, real labels facing the camera, no other text'
finish(f"acnemap-{K}", "What your acne is telling you", [f for f, _ in s], lines, [], [], "Remember,Acne,Pillowcase,Oily,Diet,Forehead,Irregular,Sleep,Lips,Fiber,Nose,Sebum,Hairline,Hair,Chin,Hormonal", rows_(s, lines),
 ("woven tray with three products", "a small round woven tray", f"On the tray: {WL}, nothing else.", "tray"),
 ("jar of cream", "one white-and-blue CeraVe Moisturizing Cream jar", "Exactly one closed jar, its real label facing the camera.", "jar"))

# ---------------- SCRIPT 2: EVERY DAY, EVERY WEEK, EVERY MONTH ----------------
# Topics and products are ours (inspo: clean girl / youthful hands / porcelain skin); chosen to suit every skin tone, no lasers or peels.
def GRID(n, items): return CU(n, "PRODUCT CUT-OUT SHEET: exactly six separate items photographed straight from the front on one flat, pure white background, in two rows of three with wide empty white space around each one, nothing overlapping, no shadows, no labels or captions beside them. " + items)
s = [(W_(1, "Both hands are held flat, palms down, fingertips toward each other, at the height of his forehead, one on each side of his head, not covering the face."), "flat hands at the top"),
 (W_(2, "Both hands are held flat, palms down, one on each side of his head at the height of his eyes, not covering the face. His head is tilted a little."), "flat hands at the top, head tilted"),
 (W_(3, "Both hands are held flat, palms down, one on each side of his face at the height of his cheeks, not covering the face. A small smile."), "flat hands beside the cheeks"),
 (GRID(11, "Top row: an amber glass dropper bottle of vitamin C serum, a white-and-blue jar of moisturizer, a white tube of SPF 50 sunscreen. Bottom row: a clear bottle of exfoliating toner, a folded white sheet face mask packet, a pink LED face mask."), "glowing skin products"),
 (GRID(12, "Top row: a white tube of hand cream, a white-and-yellow tube of hand sunscreen, a small glass bottle of cuticle oil with a brush. Bottom row: a glass jar of sugar hand scrub, a pair of white moisturizing cotton gloves, a small tub of warm paraffin wax."), "youthful hands products"),
 (GRID(13, "Top row: a white pump bottle of body lotion, a bar of soap, a small bottle of body oil. Bottom row: a glass jar of body scrub, a soft white washcloth, a foot peel mask packet."), "soft body products")]
HANDS3 = "Both flat hands start at the top on \"day\", move down to the chin on \"week\" and down to the chest on \"month\", one calm step for each; they never cover the face."
lines = [(f"d{i}", i, "Every day, every week, every month.", ZF, HANDS3 + NOW, None) for i in (1, 2, 3)]
GL = "exactly three products standing side by side: an amber glass dropper bottle of serum, a white jar of moisturizer and a white tube of sunscreen, no readable text"
finish(f"dayweekmonth-{K}", "Every day, every week, every month", [f for f, _ in s], lines, [], [], "day,week,month", rows_(s, lines),
 ("woven tray with three products", "a small round woven tray", f"On the tray: {GL}, nothing else.", "tray"),
 ("bottle of serum", "one amber glass dropper bottle of serum", "Exactly one closed bottle, no readable text.", "bottle"))

# ---------------- SCRIPT 3: STRAWBERRY SKIN ----------------
TUBE = 'one slim, shiny silver-white cosmetic tube with a broad bright neon yellow-green band along one side and a long thin white nozzle tip, the real celimax label printed along it, sharp and spelled exactly, with ONLY these words: "celimax" and "RETINAL SHOT"'
KP = "many tiny rough goosebump-like bumps, each a little pink or darker than the skin around it, spread evenly over the skin, some with a tiny dark dot in the middle; ordinary and harmless, no wounds, no pus, no blood"
LOT = "a plain white pump bottle of body lotion with no text"
s = [(V(1, f"He turns one shoulder to the camera and holds that bare upper arm right up at the lens, the other hand points at it. On the back of the upper arm: {KP}.", "Concerned look straight into the lens, speaking.", held=True), "shows the bumps on the upper arm"),
 (V(2, "Both hands frame his face from the sides at chin height, palms in, as if announcing a name. Nothing in his hands."), "announces the name"),
 (V(3, "Both fists are held close together in front of his chest, one on top of the other, as if showing how something gets blocked. Nothing in his hands."), "shows the blocked follicle with the hands"),
 (V(4, "One hand is held open, palm up, beside his chest, inviting. Nothing in his hands."), "invites to follow"),
 (V(5, "One hand holds up exactly one finger, the index finger, right up at the lens.", "Firm, friendly look straight into the lens, speaking."), "step one, one finger"),
 (V(6, "He holds a rough green exfoliating glove in one hand and a wooden dry body brush in the other, right up at the lens. Exactly one glove and one brush.", "Head tilted, disapproving look straight into the lens, speaking.", held=True), "holds the scrub glove and dry brush"),
 (V(7, "One hand holds up exactly two fingers, index and middle finger, right up at the lens."), "step two, two fingers"),
 (V(8, f"He holds {TUBE} sideways with the fingertips of both hands right up at the lens. Exactly one tube.", held=True), "holds the celimax tube"),
 (V(9, "He turns one shoulder to the camera; the fingertips of the other hand smooth a thin shiny layer of yellowish serum over that bare upper arm, right up at the lens. A few faint tiny bumps on the skin.", held=True), "smooths the serum over the arm"),
 (V(10, "He holds a plain silver razor upright in one hand right up at the lens, the other hand is raised beside it, palm out, saying no. The razor is far from his skin.", "Warning look straight into the lens, speaking.", held=True), "razor in one hand, the other says no"),
 (V(11, "One hand holds up exactly three fingers right up at the lens."), "step three, three fingers"),
 (V(12, f"One hand presses the pump of {LOT}; a small white blob of lotion lies in the open palm of the other hand, right up at the lens. Exactly one bottle.", held=True), "pumps lotion into the palm"),
 (V(13, "He turns one shoulder to the camera; the open hand spreads white body lotion over that bare upper arm, right up at the lens, the skin healthy and dewy.", "Caring look straight into the lens, speaking.", held=True), "spreads lotion over the arm"),
 (SKINCU(20, {"naomi": "a woman of about 25 with medium brown skin", "joon": "a man of about 60 with light, slightly weathered skin", "claire": "a young woman of about 25 with light brown skin"}[K], "one cheek beside the nose, seen from the side, only the cheek, the side of the nose and the corner of the lips: VERY dry skin that is understood at once on a small phone screen: many clearly visible white, peeling flakes of dry skin over the cheek and around the corner of the mouth, tight, rough, matte patches with fine cracked lines and light redness; no shine, no smooth glowing skin; ordinary dry skin, no wounds."), "card: dry skin"),
 (SKINCU(21, {"naomi": "a young adult with light olive skin", "joon": "a young adult with fair, pinkish skin", "claire": "an adult with warm tan skin"}[K], f"the back of one upper arm with {KP}."), "card: bumps on the arm"),
 (SKINCU(22, {"naomi": "an adult with golden brown skin", "joon": "an adult with deep brown skin", "claire": "an adult with medium brown skin"}[K], f"the front of one lower leg between knee and ankle, nothing above the knee, with {KP}."), "card: bumps on the lower leg"),
 (CU(23, 'A clean, simple medical illustration on a white card, two panels side by side divided by a thin line, soft flat colours. LEFT panel, heading "Normal Follicle" with a small green check mark: a cross-section of skin with one hair growing straight out of its follicle through the smooth surface. RIGHT panel, heading "Keratosis Pilaris" with a small red exclamation mark: the same cross-section, a plug of dead skin blocks the opening and makes a small red bump, the tiny hair is curled up and trapped under it. Only these two headings, spelled exactly; no other text. The illustration fills the middle of the picture, plain white above and below.'), "card: follicle diagram")]
lines = [("k1", 1, "If your arms or legs look like this, they're not just pimples.", ZF, "One finger taps in the air beside the bumps; the bumps stay exactly the same.", None),
 ("k2", 2, "They're called keratosis pilaris, also known as strawberry skin.", ZF, "Both hands move a little forward once.", None),
 ("k3", 3, "This happens when dead skin builds up around the hair follicles, trapping tiny hairs under the skin.", ZF, "The upper fist presses down once on the lower one.", None),
 ("k4", 4, "If you want to get rid of them, follow this routine.", ZF, "The open hand makes one small inviting move.", None),
 ("k5", 5, "Step one, stop scrubbing.", ZF, "The one raised finger stays up." + NOW, None),
 ("k6", 6, "They feel like they're helping, but you're just irritating your skin and making it worse.", ZF, "He holds the glove and the brush still and shakes his head a little.", None),
 ("k7", 7, "Step two, shed dead skin using retinol.", ZF, "The two raised fingers stay up.", None),
 ("k8", 8, "I use the Cellimax Retinol Shot.", ZF, "Both hands hold the one tube still; its label stays exactly as in the photo.", None),
 ("k9", 9, "This helps speed up skin cell turnover.", ZF, "The fingertips glide slowly down the arm.", None),
 ("k10", 10, "Use it two to three nights a week, just not right after shaving.", ZF, "The open palm makes one small 'no' wave; the razor stays still and never touches the skin.", None),
 ("k11", 11, "Step three, keratosis pilaris is also linked to dry skin.", ZF, "The three raised fingers stay up.", None),
 ("k12", 12, "So if you don't moisturize enough, those bumps can look worse.", ZF, "One hand presses the pump once; the blob of lotion stays in the palm.", None),
 ("k13", 13, "Look for ingredients like ceramides and panthenol for your skin barrier.", ZF, "The open hand glides slowly down the arm.", None)]
finish(f"strawberryskin-{K}", "Strawberry skin routine", [f for f, _ in s], lines, [], [], "arms,legs,pimples,keratosis,pilaris,strawberry,dead,follicles,trapping,hairs,routine,one,scrubbing,irritating,worse,two,retinol,Cellimax,turnover,three,nights,shaving,dry,moisturize,ceramides,panthenol,barrier", rows_(s, lines),
 ("woven tray with the products", "a small round woven tray", f"On the tray: exactly two products side by side, {TUBE}; and {LOT}, nothing else.", "tray"),
 ("celimax tube", "one tube", f"Exactly one tube: {TUBE}.", "tube"))

# Recipe file for tools/mkpacks.py: 2026-12-31 skincare (CLAIRE, NAOMI, JOON): how to drink water, dark circles massage, retinol or azelaic acid.
# Owner scripts 2026-12-30 word for word; typo fixes approved by the owner: "LE SSERAFIM", "blood flow slows down", "comedones". Only punctuation added. CTA = presets.json cta.
# Inspo cut lists (2 frames a second). WATER (29.3 s): title "How to drink water for your skin" 0-9 s, chugging 0-0.4 s, skull on "shock" 9 s, warm mug from 11 s, formula "Weight (lbs) / 2 = oz OR Weight (kg) x 30 = ml" 21.9-24 s.
# DARK CIRCLES (61 s): cards: bands (7 s, ours is text only), tired people (8-10 s), dark circles (11-13 s), skull with the notch (20-22 s), blood cells (26-29 s), eye socket (30-33 s), red arrows under the eyes (34-36 s), bright eyes (39-41 s), temple (44-46 s).
# RETINOL / AZELAIC (14.7 s): both products float beside the head the whole time, label + skin picture on the chest per topic, red circle drawn round the right product on its name.
SKN = "real skin at his age, pores and fine lines visible, no makeup, never smoothed"
def V(n, comp, look="Looking straight into the lens, speaking.", held=False):
    D = ("FRAMING FIRST (owner: NO dead space above the head): the phone is held much too close, about 20 cm from his face. The top edge of the frame cuts across the top of his forehead at the hairline, so the top of his head and most of his hair are completely outside the picture; "
         "there is no wall, mirror, shelf or ceiling above him. His eyes are in the top fifth of the frame" + (" and his chin is above the middle. The held item is even closer to the lens than his face: it covers his chest and fills the bottom half of the frame. " if held else ", his face from hairline to chin fills more than half of the picture height, his cheeks nearly reach the side edges and the picture ends at his collarbones. "))
    f = photo(n, D + f"{comp} {look} {SKN}. The bathroom beside the face is in focus and shows several everyday things of this home on both sides. Exactly two hands at most, five normal fingers each, short natural nails, no rings. Vertical 9:16.", "talking")
    f["framing"] = "inspo"
    f["prompt"] += "\n\nFINAL FRAMING CHECK: the top edge of the picture cuts across the hairline; the top of the head is NOT in the picture and nothing of the room is visible above it. The very first row of pixels at the top is hair and forehead from side to side; the eyes are in the top quarter of the picture."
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
SAY = {"card: asleep at the desk": "and she said when you're tired or don't sleep well,", "card: could not sleep": "and she said when you're tired or don't sleep well,", "card: dark circles": "that's why the area can look darker or more puffy.", "card: bright eyes": "your eyes will start looking brighter, tighter, and way less tired.", "card: skull with the notch marked": "It's called supra orbital notch.", "card: blood cells": "It helps blood circulate around your upper eyelid.", "card: bone under the eye": "There's bone right there.", "card: temple, blood and lymph": "This area controls both blood and lymph flow.", "cut-out: retinol": "every line that ends in Retinol", "cut-out: azelaic acid": "every line that ends in Azelaic acid", "card: enlarged pores": "Enlarged pores. Retinol.", "card: acne": "Acne. Azelaic acid.", "card: dark spots": "Dark spots. Azelaic acid.", "card: blackheads": "Blackheads. Retinol.", "card: closed comedones": "Closed comedones. Retinol.", "card: redness": "Redness. Azelaic acid.", "card: wrinkles": "Wrinkles. Retinol.", "card: pregnancy": "Pregnancy. Azelaic acid."}   # the spoken line each overlay picture belongs to; the review board shows it
def rows_(shots, lines):
    talk = {}
    for l in lines: talk.setdefault(l[1], []).append(l[2])
    return [(f["n"], "talking" if f["n"] in talk else "overlay", " / ".join(talk.get(f["n"], [])) or SAY.get(G(a), "overlay card in the edit"), G(a), "as in the photo", "as in the photo", "as in the photo", "as in the action") for f, a in shots]
NOW = " He says the line at once, clearly, in a calm, normal low voice, right at the start of the clip."


ZF = lambda L: f"[0-{L}s: the phone is held by hand and stays close, natural micro-shake]."
# ---------------- SCRIPT 1: HOW TO DRINK WATER ----------------
BOT = 'one large clear glass bottle of still water with a blue cap ring and the real evian label facing the camera: red and white with blue mountains and ONE single word on it, "evian", large, sharp and spelled exactly like that; there is no other text on the bottle, no small print and no second line'
MUGW = "one big mug (plain straight-sided brown ceramic, smooth even glaze, no drips, one large round handle that is seen from the side) of clear warm water, light steam rising"
s = [(V(1, f"He holds {BOT} in one hand right up at the lens, so close that the picture shows only its neck and its label: the bottom of the bottle is cut off by the bottom edge of the picture; it is half empty; the other hand is open beside it.", "Eyebrows raised, honest look straight into the lens, speaking.", held=True), "holds the half-empty water bottle"),
 (SC(2, f"TIGHT CLOSE-UP: only the face, neck and shoulders and the bottle are in the picture; the forehead touches the top edge, the hair above it is cut off by the frame, and the shirt ends at the bottom edge. Seen from the front, his head tipped far back, he chugs water straight from {BOT}, the bottle lifted high in one hand and turned almost upside down: the bottom of the bottle is the highest thing in the picture, up at the top edge and cut off by it, the neck points down and its open mouth is sealed on his lips, water running into his mouth, eyes half closed. FINAL FRAMING CHECK: the phone is 25 cm from his face; his face and the bottle fill the picture from the top edge to the bottom edge, the top of his hair is outside the picture, no ceiling and no wall is visible above his head, and nothing below his chest is in the picture."), "chugs water from the bottle"),
 (V(3, f"One hand is spread open beside his face in alarm, the other holds {BOT} low at the bottom of the picture.", "Worried, wide-eyed look straight into the lens, speaking."), "warns, hand spread in alarm"),
 (V(4, f"He holds {MUGW} with both hands right up at the lens. Exactly one mug.", "Calm, warm look straight into the lens, speaking.", held=True), "holds the warm mug with both hands"),
 (V(5, "One hand holds the handle of one big mug (plain straight-sided brown ceramic, smooth even glaze, no drips, one large round handle that is seen from the side) at the edge of the picture; the other hand holds up exactly three fingers right up at the lens."), "three fingers up, mug in the other hand"),
 (V(6, "Both hands are open, palms up, in front of his chest, as if comparing two people. Nothing in his hands."), "open hands: everyone is different"),
 (W_(7, "One index finger points straight up to the empty space beside his head. Nothing in his hands."), "points up to the formula"),
 (V(8, f"One hand pours clear water from {BOT} into one big mug (plain straight-sided brown ceramic, smooth even glaze, no drips, one large round handle that is seen from the side) held in the other hand, right up at the lens. One stream, nothing spills.", held=True), "pours more water into the mug"),
 (V(9, "He holds one big mug (plain straight-sided brown ceramic, smooth even glaze, no drips, one large round handle that is seen from the side) beside his cheek with one hand; his skin is fresh and healthy.", "Happy, relieved smile straight into the lens, speaking."), "happy, mug beside the cheek")]
lines = [("w1", 1, "Chugging water like this doesn't give you better skin, you're just peeing most of it out.", ZF, "He holds the bottle still and shakes his head a little.", None),
 ("w2", 3, "And if you chug too much too fast, your kidney panics, then your brain cells panic, and your body goes in to shock.", ZF, "The open hand shakes a little; the bottle stays low and still.", None),
 ("w3", 4, "So if you want to stay hydrated from within, drink a cup of warm water as soon as you wake up,", ZF, "He holds the one mug still with both hands; he does not drink.", None),
 ("w4", 5, "and drink a cup every two to three hours.", ZF, "The three raised fingers stay up.", None),
 ("w5", 6, "But you also need to know how much to drink each day because everyone is built differently.", ZF, "Both open hands move gently up and down once.", None),
 ("w6", 7, "I'll put how to calculate that here based on your weight,", ZF, "The finger points up and taps once in the air.", None),
 ("w7", 8, "and if you exercise or live in a hot climate you can always drink a little bit more.", ZF, "The water pours slowly in one thin stream; the mug never runs over.", None),
 ("w8", 9, "This has improved my dehydration so much and I feel and look a lot better.", ZF, "He keeps the mug still beside his cheek.", None)]
cs = [("chug", 2, 4, "he keeps chugging from the bottle, his throat moves, the water level sinks, a few drops run down his chin", "One bottle; its label stays exactly as in the photo; he does not speak.")]
cues = [("chug", S("w1", 0.0), W("w1", "like"), 0.3)]
finish(f"drinkwater-{K}", "How to drink water for your skin", [f for f, _ in s], lines, cs, cues, "Chugging,water,better,skin,peeing,too,much,fast,kidney,panics,brain,shock,hydrated,warm,wake,two,three,hours,calculate,weight,exercise,hot,more,dehydration", rows_(s, lines),
 ("mug of warm water", "one big mug (plain straight-sided brown ceramic, smooth even glaze, no drips, one large round handle that is seen from the side)", "In the mug: clear warm water, light steam. Exactly one mug.", "mug"),
 ("woven tray with the mug and bottle", "a small round woven tray", f"On the tray: exactly one big mug (plain straight-sided brown ceramic, smooth even glaze, no drips, one large round handle that is seen from the side) of clear water and {BOT}, nothing else.", "tray"))

# ---------------- SCRIPT 2: DARK CIRCLES ----------------
HND = " Clean short nails. The fingertips press very lightly on the skin; both eyes stay fully visible, natural and healthy."
OTHER = {"naomi": "a woman of about 30 with light olive skin", "joon": "a man of about 35 with medium brown skin", "claire": "a woman of about 30 with golden brown skin"}[K]
def EYES(n, comp):   # an invented person's eyes: never the character's own (owner 2026-12-29)
    f = SKINCU(n, OTHER, comp); f["prompt"] = f["prompt"].replace(" NO eyes, no whole face, no hair of the head, no clothes and no room in the picture.", " Only the eyes and the skin around them, no mouth, no clothes and no room in the picture."); return f
def TIRED(n, comp):   # an invented person, never the character (the attached face came through on 2026-12-30: say it in IDENTITY, not only in the scene)
    f = photo(n, comp + " The face is completely hidden, no eyes, nose or mouth visible. Exactly one person, two hands at most, five normal fingers each. Vertical 9:16.", "cutaway", outfit="A plain grey hooded sweatshirt.", env="Only the ordinary room described in the scene."); f["ref_only"] = 1
    f["prompt"] = f"Photo {n}:\n\nIDENTITY:\nThe person in this picture is NOT the person in the attached photo. Ignore the attached photo completely: do not copy its face, hair, hair colour, age, skin, clothes or room. It is a completely different, invented person: {OTHER}, with short dark hair.\n\nIMAGE QUALITY:" + f["prompt"].split("\n\nIMAGE QUALITY:", 1)[1]
    return f
s = [(V(1, "Both index fingers point at the skin just under his own eyes, not touching it."), "points under both eyes"),
 (V(2, "One hand is held beside his mouth, palm toward his face, as if sharing a secret."), "shares a secret"),
 (V(3, "He rubs one temple lightly with two fingers, a little tired."), "tired, fingers at the temple"),
 (V(4, "One index finger points at the skin under one eye."), "points at the dark area"),
 (V(5, "Both hands are open in front of his chest, inviting."), "here's what to do"),
 (V(6, "The tip of each index finger presses gently into the small dip in the bone just under the inner third of each eyebrow, right above the eye." + HND), "finds the dip under the eyebrow"),
 (V(7, "The tips of both thumbs press gently up into the small dip in the bone just under the inner third of each eyebrow, eyes closed, relaxed." + HND, "Eyes closed, relaxed, speaking."), "holds the spot, eyes closed"),
 (V(8, "Both hands are held open beside his cheeks, just released from the face, relaxed."), "releases"),
 (V(9, "The tip of each index finger lies on the bone just under the inner corner of each eye." + HND), "fingers under the inner corners"),
 (V(10, "The tip of each index finger lies on the bone just under the outer corner of each eye." + HND), "fingers at the outer corners"),
 (V(11, "Two fingertips of each hand rest on each temple."), "fingertips on both temples"),
 (V(12, "Two fingertips of each hand rest on each temple, head tilted a little, a relaxed small smile."), "circles on the temples"),
 (V(13, "One hand rests lightly on his cheek, the skin under the eyes smooth, bright and rested.", "Bright, awake, happy look straight into the lens, speaking."), "bright, rested look"),
 (TIRED(20, "A tired office worker, an invented person, asleep with the head on crossed arms on a desk beside an open laptop, seen from the side, the face hidden in the arms. Real, ordinary phone photo, daylight. No text."), "card: asleep at the desk"),
 (TIRED(21, "A person sits bent forward on the edge of a bed at night with the face buried in both hands, exhausted, one small lamp. Real, ordinary phone photo. No text."), "card: could not sleep"),
 (EYES(22, "both eyes and the upper cheeks. EXTREME DARK CIRCLES (owner 2026-12-30, the most important thing in the picture): under both eyes lie very dark, almost black purple-brown circles, wide half-moons from the inner corner to the outer corner and down onto the cheekbone, deep hollow tear troughs, swollen puffy bags with a hard shadow under them; far darker than the skin of the cheeks, seen at first sight even on a small phone. Red-rimmed, exhausted, half-closed eyes of somebody who has not slept for days, looking into the lens. Hard light from above, no make-up, not a bruise and no injury."), "card: dark circles"),
 (EYES(23, "the wide-open eyes and upper cheeks of a 25-year-old with fair, rosy skin, light skin concealer patted under both eyes: bright, awake, rested eyes looking into the lens, lit evenly from the front by a big window so there is no shadow under the eyes: the skin under the eyes is clear and a little LIGHTER than the cheeks, smooth and even, no brown or purple tint, no puffiness."), "card: bright eyes"),
 (CU(24, "A clean medical illustration on a plain white card: a human skull seen straight from the front, soft realistic beige shading. On the upper rim of each eye socket, a little toward the nose, one small bright red dot marks the small notch. No text at all."), "card: skull with the notch marked"),
 (CU(25, "A microscope-style picture: many round, smooth red blood cells flowing through a blood vessel, deep red background, fills the whole picture. No text."), "card: blood cells"),
 (CU(26, "A clean medical illustration on a plain white card: a close-up of the two eye sockets of a human skull seen straight from the front, soft realistic beige shading, the LOWER rim bone of each eye socket coloured bright red. No text at all."), "card: bone under the eye"),
 (CU(27, "A clean medical illustration on a plain white card: a neutral human head seen from the side, light grey, with thin red blood vessels and thin green lymph vessels running past the temple and down in front of the ear, a soft yellow glow on the temple. No text at all."), "card: temple, blood and lymph")]
lines = [("d1", 1, "This is how you get rid of dark circles at home, no treatment in addition.", ZF, "Both fingers tap once in the air under the eyes.", None),
 ("d2", 2, "I learned this from a facialist who actually treats BLACKPINK and LE SSERAFIM,", ZF, "The hand stays beside the mouth.", None),
 ("d3", 3, "and she said when you're tired or don't sleep well, blood flow slows down around your eyes,", ZF, "The two fingers rub the temple slowly.", None),
 ("d4", 4, "that's why the area can look darker or more puffy.", ZF, "The finger moves slowly along the skin under the eye without touching it.", None),
 ("d5", 5, "So here's what she told me to do.", ZF, "Both open hands move a little forward once.", None),
 ("d6", 6, "First, find this little dip right above your eye. If you press gently, you'll feel a small hollow spot.", ZF, "Both fingertips press very gently once and stay in the same place.", None),
 ("d7", 7, "It's called supra orbital notch. Hold that spot for about 10 seconds and then release.", ZF, "Both thumbs hold still the whole time and let go at the very end.", None),
 ("d8", 8, "It helps blood circulate around your upper eyelid.", ZF, "The open hands move slowly beside the face.", None),
 ("d9", 9, "Next, go under your eyes. There's bone right there. Press lightly and glide your fingers from the inner corner to the outer corner", ZF, "Both fingertips wait at the inner corners, then glide slowly along the bone under the eyes from the inner to the outer corners once, at the end of the line.", None),
 ("d10", 10, "for about five seconds each time. This helps drain fluid and reduce puffiness.", ZF, "Both fingertips lift off the skin slowly.", None),
 ("d11", 11, "And finally, massage your temples. This area controls both blood and lymph flow.", ZF, "The fingertips make small slow circles on both temples.", None),
 ("d12", 12, "These small circular motions for 10 seconds, it instantly makes your eyes feel lighter and more awake.", ZF, "The fingertips keep making small slow circles on both temples.", None),
 ("d13", 13, "She said if you do this every night, your eyes will start looking brighter, tighter, and way less tired.", ZF, "The hand stays on the cheek.", None)]
CRM = 'one small white-and-blue CeraVe eye cream tube, its label facing the camera, sharp and spelled exactly, with ONLY these words in large letters: "CeraVe" and "Eye Repair Cream"; the rest of the tube is plain empty white with no small print, no lines of tiny letters and no other text'
finish(f"darkcircles-{K}", "Dark circles massage at home", [f for f, _ in s], lines, [], [], "dark,circles,home,facialist,BLACKPINK,LE,SSERAFIM,tired,sleep,blood,flow,puffy,dip,hollow,supra,orbital,notch,10,seconds,release,under,bone,glide,inner,outer,five,drain,puffiness,temples,lymph,circular,lighter,awake,brighter,tighter,night", rows_(s, lines),
 ("eye cream tube", "one small tube", f"Exactly one closed tube: {CRM}.", "tube"),
 ("woven tray with the eye cream", "a small round woven tray", f"On the tray: exactly {CRM} and one folded white face cloth, nothing else.", "tray"))

# ---------------- SCRIPT 3: RETINOL OR AZELAIC ACID ----------------
TUBE = 'one slim, shiny silver-white cosmetic tube with a broad bright neon yellow-green band along one side and a long thin white nozzle tip, the real celimax label printed along it, sharp and spelled exactly, with ONLY these words: "celimax" and "RETINAL SHOT", in large letters; the yellow-green band is plain and empty and the rest of the tube is bare metal with no small print, no lines of tiny letters and no other text'
AZE = 'one green glass dropper bottle with a silver-and-white dropper cap, the real Anua label on its front, sharp and spelled exactly, with ONLY these words: "ANUA" and "AZELAIC ACID 10"'
def R(n, comp, look):   # owner at STOP 1, 2026-12-30: "Remove the dead space above the head and move the object closer". Asking for free wall beside the face made the camera back off (4 of 4 options), so the face fills the width and the edit lays the products over the hair at the sides
    f = V(n, f"{comp} The hand is as close to the lens as the face. No product, bottle or tube is in the picture.", look); f["framing"] = "inspo"; return f
LFT, RGT = "One hand is raised close beside his face on the LEFT side of the picture, its index finger pointing straight up next to his cheekbone; the other hand is not in the picture.", "HAND SIDE (most important, the opposite of photo 1): one hand is raised close beside his face on the RIGHT side of the picture, its index finger pointing straight up next to his cheekbone. The LEFT side of the picture has NO hand at all. Exactly one hand is visible."
SK = {"naomi": ("light olive", "fair", "medium brown", "golden brown"), "joon": ("deep brown", "medium brown", "light brown", "fair"), "claire": ("medium brown", "golden brown", "deep brown", "light olive")}[K]
s = [(R(1, LFT, "Calm, serious look straight into the lens, speaking."), "points left: retinol"), (R(2, RGT, "Calm, serious look straight into the lens, speaking."), "points right: azelaic acid"),
 (R(3, RGT, "Head tilted a little, eyebrows raised, looking into the lens, speaking."), "points right: azelaic acid"), (R(4, LFT, "A small knowing smile, looking into the lens, speaking."), "points left: retinol"),
 (CU(18, f"PRODUCT CUT-OUT: {TUBE}, standing upright, photographed straight from the front on a flat, pure white background, the whole tube in the picture with wide empty white space around it, no shadow."), "cut-out: retinol"),
 (CU(19, f"PRODUCT CUT-OUT: {AZE}, standing upright, photographed straight from the front on a flat, pure white background, the whole bottle in the picture with wide empty white space around it, no shadow."), "cut-out: azelaic acid"),
 (SKINCU(20, f"an adult of about 30 with {SK[0]} skin", "one cheek beside the nose: clearly visible enlarged round pores all over the cheek, slightly shiny."), "card: enlarged pores"),
 (SKINCU(21, f"a young adult with {SK[1]} skin", "one cheek with several inflamed red acne pimples of different sizes; ordinary acne, no blood, no open wounds."), "card: acne"),
 (SKINCU(22, f"an adult of about 45 with {SK[2]} skin", "one cheek and temple with many clearly visible flat dark brown spots."), "card: dark spots"),
 (SKINCU(23, f"a young adult with {SK[3]} skin", "the tip and both sides of a nose seen from the front, covered with many clearly visible small black dots, blackheads in the pores."), "card: blackheads"),
 (SKINCU(24, f"a young adult with {SK[0]} skin", "a patch of forehead with many small skin-coloured closed bumps in side light, no redness, no dark dots."), "card: closed comedones"),
 (SKINCU(25, "an adult of about 35 with fair skin", "one cheek beside the nose with clear, blotchy pink-red redness and a few tiny visible veins; no pimples, no wounds."), "card: redness"),
 (SKINCU(26, f"a person of about 65 with {SK[1]} skin", "the skin beside the mouth and lower cheek with clearly visible deep wrinkles and fine lines."), "card: wrinkles"),
 (CU(27, "A simple flat illustration on a plain white card: a pregnant woman seen from the side in a long soft pink dress, dark hair in a bun, both hands on her belly. No text."), "card: pregnancy")]
PAIRS = [("Enlarged pores. Retinol.", 1), ("Acne. Azelaic acid.", 2), ("Dark spots. Azelaic acid.", 3), ("Blackheads. Retinol.", 4), ("Closed comedones. Retinol.", 1), ("Redness. Azelaic acid.", 2), ("Wrinkles. Retinol.", 4), ("Pregnancy. Azelaic acid.", 3)]
lines = [(f"r{i+1}", n, t, ZF, "He says the first words with the finger resting, then the raised finger taps once in the air toward the wall on the second product name. He says the line at once, clearly, in a calm, normal low voice, right at the start of the clip.", None) for i, (t, n) in enumerate(PAIRS)]
finish(f"retinolazelaic-{K}", "Retinol or azelaic acid", [f for f, _ in s], lines, [], [], "Enlarged,pores,Retinol,Acne,Azelaic,acid,Dark,spots,Blackheads,Closed,comedones,Redness,Wrinkles,Pregnancy", rows_(s, lines),
 ("woven tray with both products", "a small round woven tray", f"On the tray: exactly two products side by side, {TUBE}; and {AZE}, nothing else.", "tray"),
 ("bottle of azelaic acid serum", "one green glass dropper bottle", f"Exactly one closed bottle: {AZE}.", "bottle"))

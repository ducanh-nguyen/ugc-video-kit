# Recipe file for tools/mkpacks.py: 2027-01-01 skincare (CLAIRE, JOON, NAOMI): mask week, which acid for what, fine lines.
# Owner scripts 2026-12-31. Typo fixes read off the owner's own inspo captions, approved by the owner 2026-12-31: "can bounce back" -> "can't bounce back", "while after cleansing" -> "right after cleansing", "Copepipetides" -> "copper peptides", "through your skin's loose form" -> "so your skin looks firmer".
# Inspo cut lists (2 frames a second). MASK WEEK (10.3 s): 0-0.5 s handful of products at the lens, then per item two shots: held up to the face (0.5-1 s), then on the face; small white text in the middle: "remember...", "collagen mask / (hourglass) once a week" and so on.
# ACIDS (43 s): per topic a skin card at the top left with a green label, then the product card beside it with a white label on its name; dark circles = one eye card the whole answer.
# FINE LINES (83 s, ours ends at 41 s): white speed lines + "This is why your fine lines keep coming back." 0-2 s with a smile-line card; two cards (eye corner, smile line) 2-5 s; close face on "we need to talk"; title "How to Take Care of Fine Lines" 9-11 s; "Tip 1/3" pill at the top; dry skin card 13-15 s; glass of water 20 s; toner 21-22 s; PDRN bottle at the lens 26 s; skin layer card with thumbs down 27.5-29 s; bottle again 38 s; plump-skin card 40-41.5 s.
# Owner: "Remember, zoom in motions in every scene": ZF is a visible push-in here, not the still selfie of the older skincare recipes.
SKN = "real skin at his age, pores and fine lines visible, no makeup, never smoothed"
def V(n, comp, look="Looking straight into the lens, speaking.", held=False):
    D = ("FRAMING FIRST (owner: NO dead space above the head): the phone is held much too close, about 20 cm from his face. The top edge of the frame cuts across the top of his forehead at the hairline, so the top of his head and most of his hair are completely outside the picture; "
         "there is no wall, mirror, shelf or ceiling above him. His eyes are in the top fifth of the frame" + (" and his chin is above the middle. The held item is even closer to the lens than his face: it covers his chest and fills the bottom half of the frame. " if held else ", his face from hairline to chin fills more than half of the picture height, his cheeks nearly reach the side edges and the picture ends at his collarbones. "))
    f = photo(n, D + f"{comp} {look} {SKN}. The bathroom beside the face is in focus and shows several everyday things of this home on both sides. Exactly two hands at most, five normal fingers each, short natural nails, no rings. Vertical 9:16.", "talking")
    f["framing"] = "inspo"
    f["prompt"] += "\n\nFINAL FRAMING CHECK: the top edge of the picture cuts across the hairline; the top of the head is NOT in the picture and nothing of the room is visible above it. The very first row of pixels at the top is hair and forehead from side to side; the eyes are in the top quarter of the picture."
    return f
def BANDCUT(n, comp, look, held=True):   # photo 1 with the headband: the usual framing text left wall above it (3 rounds), this one worked
    f = V(n, comp, look, held)
    a, b = f["prompt"].index("FRAMING FIRST"), f["prompt"].index(G(comp[:40]))
    f["prompt"] = (f["prompt"][:a] + G("EXTREME CLOSE-UP OF A FACE, cropped on purpose: the picture BEGINS in the middle of his headband. Everything above that is cut off and missing. His eyes are in the top quarter and his face spans almost the full width; only thin strips of the bathroom show at the left and right edges. ") + f["prompt"][b:])
    f["prompt"] = f["prompt"].split("\n\nFINAL FRAMING CHECK:")[0] + G("\n\nFINAL FRAMING CHECK: if the top of the hair or any wall or ceiling can be seen above him, the picture is wrong: move the phone closer. The sachets carry only their two large words, no small print.")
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
SAY = {}
def rows_(shots, lines):
    talk = {}
    for l in lines: talk.setdefault(l[1], []).append(l[2])
    return [(f["n"], "talking" if f["n"] in talk else "overlay", " / ".join(talk.get(f["n"], [])) or SAY.get(G(a), "overlay card in the edit"), G(a), "as in the photo", "as in the photo", "as in the photo", "as in the action") for f, a in shots]
NOW = " He says the line at once, clearly, in a calm, normal low voice, right at the start of the clip."
def ZF(L): return f"[0-{min(L, 3)}s: one clear, steady push-in, the phone travels closer to his face until it is about one and a half times as big as at the start]" + (f" [3-{L}s: the phone keeps creeping closer, slowly]" if L > 3 else "") + ". It never pulls back and never stands still. One unbroken shot, the room stays the same."
def ZH(obj): return lambda L: f"[0-{min(L, 3)}s: one clear, steady push-in toward the {obj}, the phone travels closer until it is about one and a half times as big as at the start]" + (f" [3-{L}s: the phone keeps creeping closer, slowly]" if L > 3 else "") + ". It never pulls back and never stands still. One unbroken shot, the room stays the same."

# ---------------- SCRIPT 1: MASK WEEK ----------------
BAND = " A plain white fluffy towelling headband holds the hair back from the face; the hairline just under it touches the top edge of the picture."
OPEN_ = " Both eyes, the nostrils and the lips stay completely free."
COL = "one thin, see-through, glossy jelly-like hydrogel collagen face mask, faintly pink, with cut-outs for the eyes, nose and mouth"
EYEP = "one pair of silvery-white gel eye patches with a fine dotted pattern"
SHEET = "one thin, wet, white cotton sheet mask with cut-outs for the eyes, nose and mouth"
CLAY = "thick, smooth, matte grey-green clay mask"
PAD = "round white textured cotton toner pads, about 7 cm wide, soaked with toner"
BRAND = {"toner": ("product anua toner", "anua-heartleaf-77-toner"), "pads": ("product anua pads", "anua-heartleaf-77-pads"), "pdrn": ("product medicube serum", "medicube-pdrn-pink-serum"), "copper": ("product the ordinary serum", "ordinary-copper-peptides"), "collagen": ("product biodance mask", "biodance-collagen-mask"), "teatree": ("product mediheal mask", "mediheal-teatree-mask")}
def real(slug, d):   # the real product photos are attached to these photos
    p = out[slug]
    for f in p["frames"]:
        for k in d.get(f["n"], ()):
            p["files"][BRAND[k][0]] = f"assets/brand/{BRAND[k][1]}.png"; f["attach"] = f["attach"] + [BRAND[k][0]]
RL1 = "it is EXACTLY the product in its attached product image: copy shape, colours, logo, layout and every word 1:1, sharp and undistorted, add nothing"
PADS = f'the Anua toner pads (one round white jar with a white lid, a green band and the words "Anua" and "Pore Care Pad"; {RL1})'
BIOD = f'the Biodance mask (one flat pink sachet with "Biodance" and "BIO COLLAGEN -REAL DEEP MASK"; {RL1})'
TEAT = f'the Mediheal mask (one flat white and green sachet with leaves, "MEDIHEAL" and "TEATREE ESSENTIAL MASK"; {RL1})'
JAR = 'one round jar with a mint-green lid, its label facing the camera with ONLY these words, large and sharp: "TONER PADS"'
s = [(BANDCUT(1, f"Both hands hold a whole fan of skincare right up at the lens: {JAR}, one flat white sachet with ONLY the words \"COLLAGEN MASK\" and one flat green sachet with ONLY the words \"SHEET MASK\". No other text.{BAND}", "Friendly 'listen up' look straight into the lens, speaking.", held=True), "holds the masks and pads up at the lens"),
 (V(2, f"Each hand holds one upper corner of {COL} stretched out right in front of his face, just about to lay it on; his eyes look through the holes.{BAND}{OPEN_}"), "holds up the collagen mask"),
 (V(3, f"{COL} lies smoothly on his whole face, shiny like glass; both open palms press it gently onto the cheeks.{BAND}{OPEN_}", "Calm look into the lens, mouth closed."), "collagen mask on the face"),
 (V(4, f"Each hand holds one of {EYEP} right under his eyes, just about to lay it on.{BAND}{OPEN_} Exactly two patches."), "holds the eye patches under the eyes"),
 (V(5, f"{EYEP} lie smoothly under his eyes, one under each eye; one fingertip of each hand presses the outer end down.{BAND}{OPEN_} Exactly two patches.", "Calm look into the lens, mouth closed."), "eye patches on"),
 (V(6, f"Each hand holds one upper corner of {SHEET} stretched out right in front of his face, just about to lay it on; his eyes look through the holes.{BAND}{OPEN_}"), "holds up the sheet mask"),
 (V(7, f"{SHEET} lies smoothly on his whole face, wet and shining; the fingertips of both hands smooth it down along the jaw.{BAND}{OPEN_}", "Head turned a little to one side, eyes on the lens, mouth closed."), "sheet mask on the face"),
 (V(8, f"One hand spreads {CLAY} down his nose with a small soft pink silicone spatula; the forehead already has an even layer. The cheeks are still bare.{BAND}{OPEN_}"), "spreads the clay mask"),
 (V(9, f"An even layer of {CLAY} covers his forehead, nose, cheeks and chin; one open hand fans air beside the cheek.{BAND}{OPEN_}", "Calm look into the lens, mouth closed."), "clay mask on the face"),
 (V(10, f"One hand presses one of the {PAD} onto one cheek; the other hand holds a second pad beside the other cheek. Exactly two pads.{BAND}{OPEN_}"), "presses a toner pad on the cheek"),
 (V(11, f"One of the {PAD} sticks on each cheek and one hand holds a third one on the forehead. Exactly three pads.{BAND}{OPEN_}", "Calm, fresh look into the lens, mouth closed."), "toner pads on cheeks and forehead")]
txt = [("m1", 1, "Remember,", "Both hands push the products a little toward the lens once; every label stays exactly as in the photo."), ("m2", 2, "collagen mask once a week,", "Both hands move the one mask slowly closer to the face; it does not tear or change shape."),
 ("m3", 4, "eye patches twice a week,", "Both hands move the two patches slowly closer to the skin."), ("m4", 6, "sheet mask four times a week,", "Both hands move the one mask slowly closer to the face; it does not tear or change shape."),
 ("m5", 8, "clay mask once a week,", "The spatula glides slowly down the nose once."), ("m6", 10, "toner pads seven times a week.", "The one hand pats the pad gently twice; exactly two pads.")]
lines = [(k, n, t, ZF, h + NOW, None) for k, n, t, h in txt]
ON = [("collagen", 3, "both palms press the mask gently once", "m2", "once", "m3"), ("eyes", 5, "the fingertips press the patches gently once", "m3", "twice", "m4"), ("sheet", 7, "the fingertips smooth the mask down slowly", "m4", "four", "m5"), ("clay", 9, "the hand fans air slowly", "m5", "once", "m6"), ("pads", 11, "the hand pats the pad on the forehead once", "m6", "seven", "cta1")]
cs = [(k, n, 4, f"{m}; the phone travels clearly closer to his face from the first second", "His mouth stays closed, he does not speak; the mask or pads stay exactly as in the photo.") for k, n, m, *_ in ON]
cues = [(k, W(a, w), S(b, 0.0), 0.3, "jf") for k, _, _, a, w, b in ON]
finish(f"maskweek-{K}", "How often to use each mask", [f for f, _ in s], lines, cs, cues, "Remember,collagen,once,eye,patches,twice,sheet,four,clay,toner,pads,seven,week", rows_(s, lines),
 ("woven tray with the masks", "a small round woven tray", f"On the tray: exactly three products side by side, {PADS}; {BIOD}; and {TEAT}, nothing else.", "tray"),
 ("jar of toner pads", "one round jar", f"Exactly one closed jar: {PADS}.", "jar"))
real(f"maskweek-{K}", {12: ("pads", "collagen", "teatree"), 13: ("pads",)})
_m = BANDCUT(14, f"Both hands hold a whole fan of exactly three products right up at the lens, fronts to the camera: in the middle {PADS}; on the left {BIOD}; on the right {TEAT}.{BAND}", "Friendly 'listen up' look straight into the lens, speaking.", held=True)
_m["prompt"] = _m["prompt"].replace(" The sachets carry only their two large words, no small print.", " The products are only those from the product images, never the ones in photo 1.")
addphoto(f"maskweek-{K}", _m, "holds the real masks and pads up at the lens", "Remember,"); startwith(f"maskweek-{K}", 1, 14)   # photo 1 may attach only the face, so the opening with the real products is its own photo
real(f"maskweek-{K}", {14: ("pads", "collagen", "teatree")})
near(f"maskweek-{K}", {12: ("tray with the three products", "wide"), 13: ("jar of toner pads", "tall")})

# ---------------- SCRIPT 2: WHICH ACID FOR WHAT ----------------
def PR(n, what): return CU(n, f"PRODUCT CUT-OUT: {what}, standing upright, photographed straight from the front on a flat, pure white background, the whole product in the picture with wide empty white space around it, no shadow. The label is sharp and spelled exactly; there is no small print, no lines of tiny letters and no other text anywhere.")
def ORD(name): return f'one small frosted white glass dropper bottle with a black rubber dropper cap and a white label with ONLY these words in plain black letters: "The Ordinary." and "{name}"'
SK = {"naomi": ("light olive", "fair", "medium brown", "golden brown"), "joon": ("deep brown", "medium brown", "light brown", "fair"), "claire": ("medium brown", "golden brown", "deep brown", "light olive")}[K]
OTHER = {"naomi": "a woman of about 30 with light olive skin", "joon": "a man of about 35 with medium brown skin", "claire": "a woman of about 30 with golden brown skin"}[K]
XT = " EXTREME (owner 2026-12-30): seen at first sight even on a small phone."
def EYES(n, comp):
    f = SKINCU(n, OTHER, comp); f["prompt"] = f["prompt"].replace(" NO eyes, no whole face, no hair of the head, no clothes and no room in the picture.", " Only the one eye and the skin around it, no mouth, no clothes and no room in the picture."); return f
def ARMP(n):
    f = SKINCU(n, f"an adult woman of about 35 with {SK[0]} skin", "one raised upper arm and its armpit from the side, clean shaved, the skin of the armpit clearly much darker brown than the arm around it. The edge of a plain black T-shirt sleeve is pulled up at the shoulder." + XT); f["prompt"] = f["prompt"].replace("no clothes and no room in the picture", "no chest and no room in the picture").replace("No clothes visible, only the skin described.", "Only the edge of a plain black T-shirt sleeve."); return f
s = [(V(1, "One index finger points at the side of his nose, not touching it. Nothing in his hands."), "points beside the nose"),
 (V(2, "One hand is raised beside his face, two fingers up, relaxed. Nothing in his hands.", "Head tilted a little, honest look straight into the lens, speaking."), "two fingers up"),
 (V(3, "One index finger points at his cheek, not touching it. Nothing in his hands."), "points at the cheek"),
 (V(4, "Both hands are open, palms up, in front of his chest. Nothing in his hands."), "open hands"),
 (V(5, "One index finger points at the skin under one eye, not touching it. Nothing in his hands.", "Serious, honest look straight into the lens, speaking."), "points under the eye"),
 (V(6, "The backs of the fingers of one hand rest lightly on one cheek. Nothing in his hands."), "feels the dry cheek"),
 (V(7, "Both index fingers point at his cheeks, one on each side, not touching them. Nothing in his hands."), "points at both cheeks"),
 (V(8, "One hand is open beside his chin, palm up, a small knowing smile. Nothing in his hands."), "open hand beside the chin"),
 (SKINCU(20, f"an adult of about 30 with {SK[1]} skin", "one cheek beside the nose with many large, open, round pores, slightly shiny." + XT), "card: open pores"),
 (ARMP(21), "card: dark underarm"),
 (SKINCU(22, f"an adult of about 45 with {SK[2]} skin", "one cheek with many flat dark brown spots of different sizes." + XT), "card: dark spots"),
 (SKINCU(23, f"an adult of about 40 with {SK[3]} skin", "one cheek and jaw with clearly uneven, blotchy colour, darker and lighter patches side by side." + XT), "card: uneven skin"),
 (EYES(24, "one open eye: a very dark purple-brown half-moon circle under it from the inner to the outer corner, a hollow tear trough and a puffy bag." + XT), "card: dark circles"),
 (SKINCU(25, f"an adult of about 50 with {SK[1]} skin", "one cheek with very dry, dull, tight skin, white flakes and fine cracked lines." + XT), "card: dry skin"),
 (SKINCU(26, "an adult of about 35 with fair skin", "one cheek beside the nose with strong, blotchy pink-red redness and a few tiny visible veins, no pimples, no wounds." + XT), "card: redness"),
 (SKINCU(27, f"a young adult with {SK[3]} skin", "one cheek with many flat brown and reddish-brown marks left after healed pimples, no raised pimple." + XT), "card: dark spots after acne"),
 (PR(30, ORD("Salicylic Acid 2%")), "product: salicylic acid"), (PR(31, ORD("Mandelic Acid 10%")), "product: mandelic acid"),
 (PR(32, 'one slim white tube with a black cap and a white label with ONLY these words in plain black letters: "The Ordinary." and "Azelaic Acid 10%"'), "product: azelaic acid"),
 (PR(33, 'one orange-red soap bar box standing upright with ONLY these words in large letters: "Kojie San" and "Kojic Acid Soap"'), "product: kojic acid"), (PR(34, ORD("Lactic Acid 10%")), "product: lactic acid"),
 (PR(35, ORD("Hyaluronic Acid 2%")), "product: hyaluronic acid"), (PR(36, 'one white round jar with a blue-and-white label with ONLY these words: "CeraVe" and "Moisturizing Cream"'), "product: ceramides"),
 (PR(37, 'one amber glass dropper bottle with a black dropper cap and a white label with ONLY these words: "TruSkin" and "Vitamin C Serum"'), "product: vitamin C")]
QA = [("Open pores. Salicylic acid.", 1), ("Dark underarms. Mandelic acid.", 2), ("Dark spots. Azelaic acid.", 3), ("Uneven skin. Kojic acid and lactic acid.", 4), ("Dark circles. There's no one cream for that, because the cause is different for everyone.", 5), ("Dry skin. Hyaluronic acid and ceramides.", 6), ("Redness. Azelaic acid.", 7), ("Dark spots after acne. Vitamin C.", 8)]
for (a_, b_), (q_, _) in zip([("card: open pores", "product: salicylic acid"), ("card: dark underarm", "product: mandelic acid"), ("card: dark spots", "product: azelaic acid"), ("card: uneven skin", "product: kojic acid"), ("card: dark circles", None), ("card: dry skin", "product: hyaluronic acid"), ("card: redness", None), ("card: dark spots after acne", "product: vitamin C")], QA):
    SAY[a_] = q_
    if b_: SAY[b_] = q_
SAY["product: lactic acid"] = QA[3][0]; SAY["product: ceramides"] = QA[5][0]
lines = [(f"q{i+1}", n, t, ZF, "The hands stay in their place and move only once, gently, on the second sentence." + NOW, None) for i, (t, n) in enumerate(QA)]
finish(f"acidguide-{K}", "Which acid for which skin problem", [f for f, _ in s], lines, [], [], "Open,pores,Salicylic,underarms,Mandelic,Dark,spots,Azelaic,Uneven,Kojic,lactic,acid,circles,no,cream,cause,different,Dry,Hyaluronic,ceramides,Redness,acne,Vitamin,C", rows_(s, lines),
 ("woven tray with the serums", "a small round woven tray", f"On the tray: exactly two products side by side, {ORD('Salicylic Acid 2%')}; and {ORD('Mandelic Acid 10%')}, nothing else.", "tray"),
 ("bottle of salicylic acid", "one small dropper bottle", f"Exactly one closed bottle: {ORD('Salicylic Acid 2%')}.", "bottle"))

# ---------------- SCRIPT 3: FINE LINES ----------------
RL = "it is EXACTLY the product in its attached product image: copy shape, colours, cap, logo, layout and every word 1:1, sharp and undistorted, add nothing"   # owner 2026-12-31: "Use real labels"
TON = f'the Anua toner (one tall clear bottle with a white cap and a white label with "Anua" and "77+"; {RL})'
PDRN = f'the medicube serum (one pink glass bottle with a white dropper cap and a white label with "medicube" and "PDRN PINK PEPTIDE SERUM"; {RL})'
COPP = f'the The Ordinary serum (one dark amber glass bottle with a white dropper cap and a white label with "The Ordinary." and "Multi-Peptide + Copper Peptides 1% Serum"; {RL})'
GLASS = "one big clear glass of still water, about 8 cm wide and 14 cm tall"
SAY.update({"card: smile lines": "This is why your fine lines keep coming back.", "card: lines beside the eye": "If you're seeing this in your 40s and 50s, honey, we need to talk.", "card: dry skin with lines": "Dehydrated, dry skin can't bounce back, so those lines look deeper and deeper.", "card: collagen slowing down": "From your 30s on, collagen starts slowing down, and that's when fine lines start to show up.", "card: plump skin": "Copper peptides help support your collagen and elastin so your skin looks firmer."})
s = [(V(1, "One index finger points along the fold from the side of his nose to the corner of his mouth, almost touching it. Nothing in his hands.", "Serious, knowing look straight into the lens, speaking."), "points at the smile line"),
 (V(2, "One index finger points at the fine lines beside one eye, almost touching them. Nothing in his hands.", "One eyebrow raised, honest 'we need to talk' look straight into the lens, speaking."), "points at the lines beside the eye"),
 (V(3, "One open hand is held up beside his chin, close to the lens, palm turned to his cheek; his other arm holds the phone and is completely outside the picture, so exactly one hand is visible. His chest is not in the picture. Nothing in his hand.", "Warm, welcoming smile straight into the lens, speaking."), "introduces himself"),
 (V(4, "One hand holds up exactly one finger right up at the lens. Nothing in his hands."), "one finger up: tip 1"),
 (V(5, "The fingertips of both hands lightly press his cheeks a little up. Nothing in his hands."), "presses the cheeks"),
 (V(6, f"He holds {GLASS} right up at the lens with one hand.", held=True), "holds a glass of water at the lens"),
 (V(7, f"One hand holds {TON} right up at the lens, label to the camera; the other hand, wet with toner, pats his cheek.", held=True), "shows the toner, pats it in"),
 (V(8, f"One hand holds {PDRN} right up at the lens, label to the camera; the other hand holds up exactly two fingers.", held=True), "two fingers up, PDRN serum at the lens"),
 (V(9, "Both index fingers point at the smile lines, one on each side of his mouth. Nothing in his hands."), "points at both smile lines"),
 (V(10, f"One hand holds {PDRN} right up at the lens, label to the camera; one fingertip of the other hand spreads one drop of clear serum on the other cheek."), "spreads the PDRN serum"),
 (V(11, f"One hand holds {COPP} right up at the lens, label to the camera; the other hand holds up exactly three fingers.", held=True), "three fingers up, copper peptides at the lens"),
 (V(12, f"One hand holds {COPP} right up at the lens, label to the camera; the open palm of the other hand rests on the other cheek.", "Happy, confident smile straight into the lens, speaking."), "palm on the cheek, serum beside the face"),
 (SKINCU(20, f"an adult of about 50 with {SK[1]} skin", "the skin between the side of the nose and the corner of the lips, with a deep, long smile line and several fine lines beside it; only half of the lips shows." + XT), "card: smile lines"),
 (EYES(21, "one eye seen from the side: many clear, fanned-out fine lines at its outer corner and under it." + XT), "card: lines beside the eye"),
 (SKINCU(22, f"an adult of about 50 with {SK[3]} skin", "one cheek with very dry, dull, crinkled skin like thin paper, many small fine lines and a few white flakes." + XT), "card: dry skin with lines"),
 (CU(23, "A clean medical illustration that fills the whole picture: a cut through human skin, the smooth surface on top with one dip like a wrinkle, below it pink layers with a loose, broken, thin net of white collagen fibres. No text at all."), "card: collagen slowing down"),
 (CU(24, "A clean medical illustration that fills the whole picture: a cut through human skin, a smooth, plump, even surface on top, below it pink layers with a dense, strong, tidy net of white collagen fibres, a few clear light blue drops sinking in from above. No text at all."), "card: plump skin")]
lines = [("t1", 1, "This is why your fine lines keep coming back.", ZF, "The finger moves slowly down along the line once, without touching it.", None),
 ("t2", 2, "If you're seeing this in your 40s and 50s, honey, we need to talk.", ZF, "The finger taps once in the air beside the eye.", None),
 ("t3", 3, "I'm your skincare researcher, and today I'm showing you how to take care of your fine lines on your face.", ZF, "The open hand moves a little toward the lens once.", None),
 ("t4", 4, "Tip 1. Hydrate your skin.", ZF, "The one finger stays up." + NOW, None),
 ("t5", 5, "Dehydrated, dry skin can't bounce back, so those lines look deeper and deeper.", ZF, "The fingertips press the cheeks up once and let go.", None),
 ("t6", 6, "Your skin needs water from the inside too, so drink a lot of water,", ZH("glass of water"), "He holds the glass still; he does not drink while speaking.", None),
 ("t7", 7, "then put on a hydrating toner right after cleansing to lock that water in.", ZH("toner"), "The one hand pats the cheek gently three times; the bottle stays still, its label exactly as in the photo.", None),
 ("t8", 8, "Tip 2. Use PDRN.", ZH("pink serum bottle"), "The two fingers stay up; the bottle stays still, its label exactly as in the photo. He says P, D, R, N as four separate letters." + NOW, None),
 ("t9", 9, "From your 30s on, collagen starts slowing down, and that's when fine lines start to show up.", ZF, "Both fingers move slowly down along the smile lines once.", None),
 ("t10", 10, "PDRN helps support that renewal, kind of like a wake-up call for your skin.", ZF, "The fingertip spreads the one drop in small slow circles; the bottle stays still. He says P, D, R, N as four separate letters.", None),
 ("t11", 11, "Tip 3. Use anti-aging ingredients like copper peptides.", ZH("copper peptide bottle"), "The three fingers stay up; the bottle stays still, its label exactly as in the photo.", None),
 ("t12", 12, "Copper peptides help support your collagen and elastin so your skin looks firmer.", ZF, "The palm rests on the cheek; the bottle stays still.", None)]
finish(f"finelines-{K}", "How to take care of fine lines", [f for f, _ in s], lines, [], [], "fine,lines,40s,50s,honey,talk,researcher,Tip,1,Hydrate,Dehydrated,dry,deeper,water,inside,hydrating,toner,lock,2,PDRN,30s,collagen,slowing,renewal,wake-up,3,anti-aging,copper,peptides,elastin,firmer", rows_(s, lines),
 ("woven tray with the three products", "a small round woven tray", f"On the tray: exactly three products side by side, {TON}; {PDRN}; and {COPP}, nothing else.", "tray"),
 ("pink PDRN serum", "one pink serum bottle", f"Exactly one closed bottle: {PDRN}.", "bottle"))
real(f"finelines-{K}", {7: ("toner",), 8: ("pdrn",), 10: ("pdrn",), 11: ("copper",), 12: ("copper",), 25: ("toner", "pdrn", "copper"), 26: ("pdrn",)})
near(f"finelines-{K}", {**{n: ("serum bottle", "tall") for n in (8, 10, 11, 12, 26)}, 7: ("toner bottle", "tall"), 25: ("tray with the three products", "wide")})

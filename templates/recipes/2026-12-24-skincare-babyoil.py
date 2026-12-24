# Recipe file for tools/mkpacks.py: skincare test 2026-12-24, BABY OIL (CLAIRE, JOON, NAOMI). Script word for word as approved by the owner;
# only [COUNTRY] changes (France / Korea), and NAOMI has her own hook line. Build as babyoil-<key>. CTA = presets.json cta (skincare book).
# Everyday people at home in their own bathroom (owner 2026-12-24: "make it feel home-friendly ... these are everyday people").

HOOK = {"naomi": "Black people will never tell you this is how we use baby oil. It's not just for babies."}.get(K,
        f"In {PLACE}, this is how we use baby oil. It's not just for babies.")
BOTTLE = "one bottle of JOHNSON'S BABY OIL (owner 2026-12-24: the real Johnson's bottle with its logo): a clear plastic bottle about 15 cm tall filled with clear oil, the classic pink flip-top cap, and the pink front label with the red cursive 'Johnson's' logo above the words 'baby oil'; the label faces the camera, sharp and readable, spelled exactly 'Johnson's' and 'baby oil'"
PAD = "one round white cotton pad"
OILY = "one round white cotton pad, glossy and soaked with clear baby oil"
DIRTY = "one round white cotton pad, glossy with baby oil, now with clear soft grey-brown smudges of lifted sweat and grime across it"
# body parts per character: JOON shaves his beard, CLAIRE and NAOMI their arms (both are in the line)
SHAVE = {"joon": ("his jaw and cheek", "the oiled skin of his jaw")}.get(K, ("his forearm", "the oiled skin of his forearm"))
CT = ch["counter"]
ONEB = "Exactly one bottle; nothing else in his hands."
def CU(n, comp):   # macro close-up of hands/skin, face out of the frame (not the food POV block)
    return photo(n, "MACRO CLOSE-UP, the phone only 15-20 cm away: " + comp + " His face is not in the frame. Exactly two hands at most, five normal fingers each; nothing floats. Soft natural window light. Vertical 9:16.", "cutaway")
def TT(n, comp, state, look="Warm, friendly look straight into the lens."):   # talking photo without the CLOSE-UP prop lock (hands at hair, ear, nails)
    p = talkphoto(n, comp + HEADR + " " + look)
    p["prompt"] += G("\n\nPRODUCT STATE: " + state); return p

fr = [T(1, f"He leans in close to the camera and holds {BOTTLE} right up at the lens with his right hand, tilted a little toward it, the clear oil catching the window light. The pink flip-top cap is flipped OPEN, ready to squeeze.",
        "bottle of baby oil", f"In his right hand: {BOTTLE}, almost full. {ONEB}" + SCALE("bottle"), "Knowing, secret-sharing look straight into the lens."),
      T(2, f"He holds {BOTTLE} tilted over his cupped left palm close to the lens, and a small pool of clear oil runs from the bottle into the palm.",
        "cupped palm with baby oil", f"A thin clear stream of baby oil runs from the bottle into his cupped left palm; a small shiny pool in the palm. {ONEB}" + SCALE("bottle")),
      TT(3, "Medium close-up: both of his palms, shiny with oil, smooth down the hair on one side of his head, fingers gliding through the lengths; flyaway strands lie flat and glossy. HANDS ON THE HAIR LOCK: both hands are raised up at the side of the head, palms flat on the hair at ear height, sliding down the lengths; the hands are NOT at the chest, NOT pressed together, NOT rubbing each other.",
         "His palms are shiny with a little baby oil; his hair looks smooth and glossy where his hands have passed. No bottle in his hands."),
      T(4, f"He holds his left forearm up close to the lens, inner side facing the camera, and his right fingertips spread a thin shiny layer of baby oil over the damp skin; {BOTTLE} stands on the {CT} behind him." if K != "joon" else
        f"He leans in close and his right fingertips spread a thin shiny layer of baby oil over his damp jaw and cheek; {BOTTLE} is held in his left hand close to the lens.",
        "oiled forearm" if K != "joon" else "bottle of baby oil", f"The skin of {SHAVE[0]} is damp with tiny water drops and glossy with a thin layer of baby oil. Nothing else in his hands."),
      TT(5, f"He holds a plain white disposable razor close to the lens and glides it slowly along {SHAVE[1]}, one smooth stroke.",
         f"One plain white disposable razor with no logo; {SHAVE[1]} is glossy with oil, smooth where the razor has passed. No shaving foam."),
      T(6, f"He holds {PAD} up close to the lens between the thumb and fingers of his left hand and tips {BOTTLE} over it with his right hand, a few drops of oil soaking into the pad.",
        "cotton pad", f"In his left hand: {PAD}, a few clear drops of baby oil soaking into its centre. In his right hand: {BOTTLE}." + SCALE("cotton pad")),
      TT(7, f"He turns his head slightly and gently wipes behind his right ear with {OILY} held in his right hand, his left hand relaxed. BEHIND-THE-EAR LOCK: the head is turned about 30 degrees so the right ear faces the lens; the pad is pressed against the skin BEHIND the earlobe, half hidden by the ear, not on the cheek; the pad is visibly wet and glossy with oil.",
         f"In his right hand: {OILY}. Nothing else in his hands."),
      TT(8, f"He gently wipes the side of his neck and upper chest with {OILY} held in his right hand.",
         f"In his right hand: {OILY}, starting to show faint grey marks. Nothing else in his hands."),
      T(9, f"He holds {DIRTY} right up at the lens with his right hand, the dirty side facing the camera, pointing at it with his left index finger.",
        "used cotton pad", f"In his right hand: {DIRTY}. The smudges are clearly visible." + SCALE("cotton pad"), "Shocked, wide-eyed look straight into the lens."),
      T(10, f"He holds {DIRTY} up close to the lens with his right hand and raises his left index finger as if to say wait.",
        "used cotton pad", f"In his right hand: {DIRTY}, the same pad as before." + SCALE("cotton pad"), "Playful, knowing look straight into the lens."),
      TT(11, f"He holds his left hand up close to the lens, back of the hand toward the camera, fingers spread, and his right hand rubs the oily used cotton pad gently around the base of his fingernails.",
         f"In his right hand: {DIRTY}, with a few fresh drops of baby oil on its clean side. His left hand: five normal fingers, short natural nails."),
      TT(12, "He holds his left hand up close to the lens, back of the hand toward the camera, fingers gently curled, showing neat glossy cuticles and shiny natural nails.",
         "His left hand: five normal fingers, natural nails clean and shiny, cuticles soft and neat. Nothing in his hands.", "Proud, happy look straight into the lens."),
      CU(13, f"Looking down at his cupped palm held above the {CT}: {BOTTLE} tilted by the other hand, a thin clear stream of baby oil running into the palm and pooling there."),
      CU(14, f"Side view of {SHAVE[1]}, glossy with baby oil and tiny water drops; one plain white disposable razor with no logo glides along it, leaving smooth clean skin. No shaving foam."),
      CU(15, f"Side view of a raised arm, his hand holding {OILY} and gently wiping the underarm; he wears {ch['outfit_short']}. Tasteful, natural, nothing else in view."),
      CU(16, f"The back of one hand, fingers spread, and the other hand rubbing {DIRTY} gently around the base of the fingernails; the cuticles turn glossy and neat.")]

lines = [("b1", 1, HOOK, ZT("bottle of baby oil"), "The pink cap is already flipped open. On 'It's not just for babies' he gives the bottle a playful squeeze toward the lens and a few thin streams of clear oil squirt out of the open cap and glisten in the light (owner 2026-12-24: squeezes it everywhere); the bottle keeps its shape and its Johnson's label, nothing else changes.", None),
         ("b2", 2, "Number one. Apply a little baby oil to your hair.", ZT("cupped palm"), "The thin stream of oil keeps running gently into the palm; nothing spills.", None),
         ("b3", 3, "It helps smooth down flyaways and makes your hair look silky and shiny.", lambda L: f"[0-{L}s: the camera zooms in slowly toward his hair and his face].", "His palms keep smoothing slowly down his hair.", None),
         ("b4", 4, "Number two. Before shaving your beard, arms or legs, apply some baby oil to damp skin.", ZT("oiled skin"), "His fingertips keep spreading the oil slowly; nothing else moves.", None),
         ("b5", 5, "It helps your razor glide more smoothly.", ZT("razor"), "One slow, smooth razor stroke; no foam, no cut.", None),
         ("b6", 6, "Number three. Put some baby oil on a cotton pad.", ZT("cotton pad"), "A few drops fall onto the pad; the pad stays in his fingers.", None),
         ("b7", 7, "Gently wipe your underarms, behind your ears, chest and around your belly button.", lambda L: f"[0-{L}s: the camera zooms in slowly toward his ear and the cotton pad].", "He keeps wiping gently behind his ear with the pad.", None),
         ("b8", 8, "It helps lift sweat, oil and odor.", lambda L: f"[0-{L}s: the camera zooms in slowly toward the cotton pad and his face].", "He keeps wiping his neck gently with the pad.", None),
         ("b9", 9, "Look at this!", ZT("used cotton pad"), "He holds the dirty pad still at the lens; the smudges stay exactly as they are.", None),
         ("b10", 10, "Number four. Don't throw that away just yet.", ZT("used cotton pad"), "He holds the pad still; his left index finger stays raised.", None),
         ("b11", 11, "Add a little more baby oil and gently rub it around your nails.", lambda L: f"[0-{L}s: the camera zooms in slowly toward his hand and nails].", "He keeps rubbing the pad gently around his nails.", None),
         ("b12", 12, "It soothes your cuticles and makes your nails look neat and shiny.", lambda L: f"[0-{L}s: the camera zooms in slowly toward his nails and his face].", "He holds his hand still at the lens; the nails stay shiny.", None)]
cs = [("palm", 13, 4, f"the clear oil keeps running slowly into the palm; {ZOOM('palm')}", "One bottle, one palm; the stream stays thin and clear; nothing spills."),
      ("razor", 14, 4, f"the razor glides slowly along the oiled skin in one smooth stroke; {ZOOM('razor')}", "One razor; no foam, no blood, no cut; nothing else appears."),
      ("underarm", 15, 4, f"the oily cotton pad wipes the underarm gently; {ZOOM('cotton pad')}", "One cotton pad, one hand; nothing else appears."),
      ("nails", 16, 4, f"the cotton pad rubs slowly around the base of the nails; {ZOOM('nails')}", "One cotton pad; five fingers on each hand; nothing else appears.")]
cues = [("palm", W("b2", "baby"), S("b3", 0.0), 0.3, "jf"), ("razor", W("b5", "razor"), S("b6", 0.0), 0.3, "jf"),
        ("underarm", W("b7", "underarms"), W("b7", "chest"), 0.3), ("nails", W("b11", "rub"), S("b12", 0.0), 0.3, "jf")]
rows = [(1, "talking", HOOK, "holds the bottle up at the lens", "right: bottle", "bottle", "full", "unchanged"),
        (2, "talking", lines[1][2], "pours oil into the palm", "right: bottle, left: palm", "palm", "empty palm", "oil in palm"),
        (3, "talking", lines[2][2], "smooths oil through the hair", "both palms in hair", "none", "flyaways", "smooth, glossy"),
        (4, "talking", lines[3][2], "spreads oil on damp skin", "fingertips on skin", "skin", "damp", "oiled"),
        (5, "talking", lines[4][2], "razor glides on oiled skin", "razor", "skin", "oiled", "shaved smooth"),
        (6, "talking", lines[5][2], "drops oil onto a cotton pad", "left: pad, right: bottle", "pad", "dry pad", "oily pad"),
        (7, "talking", lines[6][2], "wipes behind the ear", "right: pad", "pad", "oily pad", "wiping"),
        (8, "talking", lines[7][2], "wipes neck and upper chest", "right: pad", "pad", "oily pad", "faint grey marks"),
        (9, "talking", lines[8][2], "shows the dirty pad at the lens", "right: pad, left: pointing", "pad", "dirty pad", "unchanged"),
        (10, "talking", lines[9][2], "holds the pad, finger up", "right: pad, left: finger", "pad", "dirty pad", "unchanged"),
        (11, "talking", lines[10][2], "rubs the pad around the nails", "right: pad, left: hand at lens", "pad", "dirty pad + oil", "rubbing"),
        (12, "talking", lines[11][2], "shows shiny nails at the lens", "left hand at lens", "none", "rubbed", "shiny nails"),
        (13, "overlay", "baby oil", "oil runs into the palm", "bottle + palm", "palm", "empty", "oil"),
        (14, "overlay", "razor glide", "razor glides on oiled skin", "razor", "skin", "oiled", "smooth"),
        (15, "overlay", "underarms", "pad wipes the underarm", "pad", "pad", "oily", "wiping"),
        (16, "overlay", "rub it around your nails", "pad rubs around the nails", "pad", "pad", "dirty + oil", "glossy cuticles")]
finish(f"babyoil-{K}", "Baby oil skincare tips", fr, lines, cs, cues,
       ("Black,never,tell," if K == "naomi" else f"{PLACE},") + "baby,oil,babies,hair,flyaways,silky,shiny,shaving,beard,arms,legs,damp,skin,razor,glide,smoothly,cotton,pad,underarms,ears,chest,belly,button,sweat,odor,Look,throw,nails,cuticles,neat",
       rows, ("bottle of baby oil", "the clear bottle of baby oil", f"The bottle: {BOTTLE}, nothing else.", "bottle"),
       ("woven tray with the baby oil and cotton pads", "a small round woven tray with the clear bottle of baby oil and a neat stack of fresh white cotton pads on it",
        f"On the tray: {BOTTLE} and a neat stack of fresh white cotton pads, nothing else.", "tray"))

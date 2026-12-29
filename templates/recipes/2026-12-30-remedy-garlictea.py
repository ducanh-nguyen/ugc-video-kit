# Recipe file for tools/mkpacks.py: 2026-12-30 LEMON, GARLIC AND TURMERIC DRINK (Georgian, Sardinian, Japanese Man).
# Owner script 2026-12-29 word for word; only [COUNTRY] is filled. Kidneys (owner 2026-12-29): a worn one BESIDE a healthy one, a comparison only: nothing changes, nothing is poured on them.
CUPW = {"georgian-man": "a small rustic brown clay cup", "sardinian-man": "a small rustic terracotta cup", "japanese-man": "a small handleless grey ceramic yunomi cup"}[K]
LEAN = "He leans in very close to the camera"
DR = "clear, deep golden-yellow lemon and turmeric drink"   # COLOUR LOCK: the same words in every shot
CUP = f"{CUPW} full of {DR}, light steam rising"
POT = "an old dark metal pot of water over a low open fire"
KID = (f"two life-size anatomical kidney models standing side by side on the {ch['counter']}: on the left a worn-out kidney, dull dark brown, shrivelled, its surface rough and cracked, with a few small yellow-white kidney stones on it; "
       "on the right a healthy kidney, smooth, glossy, deep reddish-pink; clearly different at first sight")
fr = [T(1, f"{LEAN} and holds {CUP}, right up at the lens with his right hand; his left hand holds one whole fresh yellow lemon and one whole garlic bulb beside it.", "cup of golden drink, the lemon and the garlic", f"In his right hand: {CUP}. In his left hand: exactly one lemon and one garlic bulb." + SCALE("cup"), "Secret-sharing look straight into the lens."),
 T(2, f"{LEAN} behind {POT} at the bottom of the frame right against the lens. His right hand drops one lemon half into the water; his left hand holds three peeled garlic cloves right at the lens.", "pot, the lemon half and the garlic", "In the pot: clear water, not coloured yet. In his right hand: exactly one lemon half. In his left hand: three peeled garlic cloves. No turmeric yet."),
 X(3, f"Looking straight down into {POT} with two lemon halves and three peeled garlic cloves in it: a teaspoon of bright orange-yellow turmeric powder tips in and the water turns golden.", "tips a teaspoon of turmeric", "rests on the table beside the pot, away from the fire", "REMEDY LOCK: two lemon halves, three garlic cloves, one spoon, one pot."),
 T(4, f"{LEAN} and holds two cups right up at the lens, one in each hand: each is {CUP}.", "two cups of golden drink", f"In each hand exactly one cup, both the same: {CUPW} full of {DR}. Exactly two cups." + SCALE("cup"), "Encouraging look straight into the lens."),
 T(5, f"{LEAN}. His right hand holds a wooden honey dipper right up at the lens, golden honey running into {CUPW} of {DR} that his left hand holds just below.", "honey and the cup", f"In the cup: {DR}. " + LIQ("golden honey", "honey dipper")),
 T(6, f"He sits behind {KID}, the two kidneys large and close to the lens at the bottom of the frame, his face just above them. In his right hand, at chest height beside the kidneys and not over them, he holds {CUP}.", "two kidney models", f"On the table: {KID}. Exactly two kidneys. In his right hand: {CUP}. Nothing is poured.", "Caring, knowing look straight into the lens.")]
lines = [("t1", 1, f"Did you know in {PLACE}, we mix lemon with garlic to never visit a hospital?", SUPER("cup of golden drink", "golden drink in the cup", "the golden drink sways a little in the cup and steam rises", 1.5, 3), "He holds the cup, the lemon and the garlic still; he does not drink.", None),
 ("t2", 2, "Boil lemon, garlic, turmeric and water for 13 minutes.", ZT("pot"), "His right hand lets the lemon half go; the left hand holds the garlic still.", None),
 ("t3", 4, "Drink two cups a day for 15 days.", ZT("two cups"), "He holds both cups still; he does not drink.", None),
 ("t4", 5, "Add a teaspoon of honey to boost the nutrients.", ZT("honey and the cup"), "The honey runs slowly into the cup; the other hand holds the cup still.", None),
 ("t5", 6, "This powerful drink supports your kidneys, clears your skin and supports good circulation.", ZT("two kidney models"), "He holds the cup still beside the kidneys; he does not drink or pour. The two kidneys never change: the left one stays worn, the right one stays healthy.", None)]
cs = [("turmeric", 3, 4, f"the turmeric tips in and the water turns golden; {ZOOM('pot')}", "Two lemon halves, three garlic cloves, one spoon, one pot.")]
cues = [("turmeric", W("t2", "turmeric"), S("t3", 0.0), 0.3, "jf")]
ACT = ["holds the golden drink, a lemon and garlic", "drops lemon into the pot, garlic in the other hand", "tips turmeric into the pot", "holds up two cups", "runs honey into the cup", "sits behind a worn and a healthy kidney"]
talk = {l[1]: l[2] for l in lines}
rows = [(i + 1, "talking" if i + 1 in talk else "overlay", talk.get(i + 1, "cutaway"), a, "as in the photo", "as in the photo", "as in the photo", "as in the action") for i, a in enumerate(ACT)]
finish(f"garlictea-{K}", "Lemon, garlic and turmeric drink", fr, lines, cs, cues, f"{PLACE},lemon,garlic,hospital,boil,turmeric,13,minutes,two,cups,15,days,honey,nutrients,powerful,kidneys,skin,circulation", rows,
 ("cup of golden drink", CUPW, f"In the cup: {DR}, nothing else.", "cup"),
 ("tray with the golden drink", "a small wooden tray", f"On the tray: one cup of {DR}, one whole lemon, one garlic bulb, nothing else.", "tray"))

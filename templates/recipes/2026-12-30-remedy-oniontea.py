# Recipe file for tools/mkpacks.py: 2026-12-30 LEMON, RED ONION, GARLIC AND GINGER DRINK (Georgian, Sardinian, Japanese Man).
# Owner script 2026-12-29; the ending of the last line is the wording the owner accepted the same day. Lungs: congested BESIDE healthy, a comparison only: nothing changes, nothing is poured on them.
CUPW = {"georgian-man": "a small rustic brown clay cup", "sardinian-man": "a small rustic terracotta cup", "japanese-man": "a small handleless grey ceramic yunomi cup"}[K]
LEAN = "He leans in very close to the camera"
DR = "clear, warm amber-orange fruit and spice drink"   # COLOUR LOCK: the same words in every shot
CUP = f"{CUPW} full of {DR}, light steam rising"
POT = "an old dark metal pot of water over a low open fire"
ING = "lemon halves, red onion quarters, garlic cloves, orange slices, ginger slices and one cinnamon stick"
LUNG = (f"two life-size anatomical models of a pair of lungs standing side by side on the {ch['counter']}: on the left a congested pair, dull grey-brown, blotchy, with sticky yellowish phlegm on the surface; "
        "on the right a healthy pair, clean, smooth, soft pink; clearly different at first sight")
fr = [T(1, f"{LEAN} and holds {CUP}, right up at the lens with his right hand; his left hand is raised, one finger up.", "cup of amber drink", f"In his right hand: {CUP}. Exactly one cup. Nothing in his left hand." + SCALE("cup"), "Secret-sharing look straight into the lens."),
 T(2, f"{LEAN} behind {POT} at the bottom of the frame right against the lens. His right hand drops one red onion half into the water; his left hand holds one lemon half right at the lens.", "pot, the red onion and the lemon", "In the pot: clear water, not coloured yet, with two orange slices and a few garlic cloves. In his right hand: exactly one red onion half. In his left hand: exactly one lemon half."),
 X(3, f"Looking straight down into {POT}, full of {ING}: two slices of ginger drop in and the water begins to turn amber.", "drops two ginger slices", "rests on the table beside the pot, away from the fire", f"REMEDY LOCK: only {ING}; one pot."),
 T(4, f"He sits behind {LUNG}, both large and close to the lens at the bottom of the frame, his face just above them. In his right hand, at chest height beside the lungs and not over them, he holds {CUP}.", "two lung models", f"On the table: {LUNG}. Exactly two pairs of lungs. In his right hand: {CUP}. Nothing is poured.", "Caring, knowing look straight into the lens.")]
lines = [("t1", 1, "Do you know why Chinese people never go to the doctor?", SUPER("cup of amber drink", "amber drink in the cup", "the amber drink sways a little in the cup and steam rises", 1.5, 3), "He holds the cup still, one finger up; he does not drink.", None),
 ("t2", 2, "They just boil lemon, red onion, garlic, orange, ginger and cinnamon.", ZT("pot"), "His right hand lets the red onion go; the left hand holds the lemon half still.", None),
 ("t3", 4, "Just one cup twice a day, and they loosen phlegm, soothe their throat, and calm a cough.", ZT("two lung models"), "He holds the cup still beside the lungs; he does not drink or pour. The two pairs of lungs never change: the left stays congested, the right stays healthy.", None)]
cs = [("ginger", 3, 4, f"the ginger slices drop in and the pot simmers; {ZOOM('pot')}", f"Only {ING}; one pot.")]
cues = [("ginger", W("t2", "orange"), S("t3", 0.0), 0.3, "jf")]
ACT = ["holds the amber drink, one finger up", "drops red onion into the pot, lemon in the other hand", "drops ginger into the full pot", "sits behind congested and healthy lungs"]
talk = {l[1]: l[2] for l in lines}
rows = [(i + 1, "talking" if i + 1 in talk else "overlay", talk.get(i + 1, "cutaway"), a, "as in the photo", "as in the photo", "as in the photo", "as in the action") for i, a in enumerate(ACT)]
finish(f"oniontea-{K}", "Lemon, red onion and ginger drink", fr, lines, cs, cues, "Chinese,doctor,boil,lemon,red,onion,garlic,orange,ginger,cinnamon,one,cup,twice,phlegm,throat,cough", rows,
 ("cup of amber drink", CUPW, f"In the cup: {DR}, nothing else.", "cup"),
 ("tray with the amber drink", "a small wooden tray", f"On the tray: one cup of {DR}, one lemon half, half a red onion, nothing else.", "tray"))

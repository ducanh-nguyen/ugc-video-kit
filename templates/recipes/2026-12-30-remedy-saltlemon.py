# Recipe file for tools/mkpacks.py: 2026-12-30 LEMON, VINEGAR AND A PINCH OF SALT DRINK (Georgian, Sardinian, Japanese Man).
# Owner script 2026-12-29 word for word; the only change is the amount of salt and baking soda (a pinch), agreed with the owner.
# Hands: a tired one BESIDE a rested one, a comparison only: nothing changes, nothing is poured on them.
LEAN = "He leans in very close to the camera"
GL = "a plain clear drinking glass"
DR = "pale, cloudy lemon water"   # COLOUR LOCK: the same words in every shot
HAND = (f"two life-size mannequin hands standing upright side by side on the {ch['counter']}: on the left a tired-looking hand, slightly swollen, a little pale, with raised bluish veins; "
        "on the right a rested hand, smooth, even, healthy skin colour; clearly different at first sight, no wounds")
fr = [T(1, f"He sits behind {HAND}, both large and close to the lens at the bottom of the frame, his face just above them. In his right hand, at chest height beside the mannequin hands and not over them, he holds {GL} of {DR}.", "two mannequin hands", f"On the table: {HAND}. Exactly two mannequin hands. In his right hand: exactly one glass of {DR}. Nothing is poured.", "Caring look straight into the lens."),
 T(2, f"{LEAN} and holds {GL} of clear water right up at the lens with his left hand; his right hand drops one small pinch of white salt from his fingertips over it.", "glass of water and the pinch of salt", "In the glass: clear water. Between his fingertips: only a small pinch of white salt, no spoon." + SCALE("glass")),
 X(3, f"Looking straight down into {GL} of clear water: one teaspoon tips golden apple cider vinegar in.", "tips one teaspoon of golden vinegar", "holds the glass", "REMEDY LOCK: one glass, one spoon."),
 X(4, f"Looking straight down into {GL} of water: one lemon half is squeezed over it and the juice runs in, the water turns pale and cloudy.", "squeezes one lemon half", "holds the glass", "REMEDY LOCK: one glass, one lemon half."),
 T(5, f"{LEAN} and holds {GL} of {DR} right up at the lens with his right hand; his left hand is raised, three fingers up.", "glass of lemon water", f"In his right hand: exactly one glass of {DR}. Nothing in his left hand." + SCALE("glass"), "Encouraging look straight into the lens.")]
lines = [("t1", 1, "If your hands go numb, your legs ache, or you get headaches, fatigue or heaviness, try this.", SUPER("two mannequin hands", "two mannequin hands", "nothing on the table moves or changes", 1.5, 3), "He holds the glass still; he does not drink or pour. The two mannequin hands never change: the left stays tired, the right stays rested.", None),
 ("t2", 2, "In a glass of water, add a pinch of salt, a pinch of baking soda, two teaspoons of apple cider vinegar and the juice of one lemon.", ZT("glass of water"), "The small pinch falls into the water; the other hand holds the glass still.", None),
 ("t3", 5, "Drink it for three days to help your circulation, boost your arteries and reduce stomach pain.", ZT("glass of lemon water"), "He holds the glass still, three fingers up; he does not drink.", None)]
cs = [("vinegar", 3, 4, f"the golden vinegar runs into the water; {ZOOM('glass')}", "One glass, one spoon."),
 ("lemon", 4, 4, f"the lemon juice runs in and the water turns cloudy; {ZOOM('glass')}", "One glass, one lemon half.")]
cues = [("vinegar", W("t2", "teaspoons"), W("t2", "juice"), 0.3), ("lemon", W("t2", "juice"), S("t3", 0.0), 0.3, "jf")]
ACT = ["sits behind a tired and a rested mannequin hand", "drops a pinch of salt into the water", "tips vinegar into the glass", "squeezes lemon into the glass", "holds the lemon water, three fingers up"]
talk = {l[1]: l[2] for l in lines}
rows = [(i + 1, "talking" if i + 1 in talk else "overlay", talk.get(i + 1, "cutaway"), a, "as in the photo", "as in the photo", "as in the photo", "as in the action") for i, a in enumerate(ACT)]
finish(f"saltlemon-{K}", "Lemon and vinegar water", fr, lines, cs, cues, "hands,numb,legs,ache,headaches,fatigue,heaviness,glass,water,pinch,salt,baking,soda,two,teaspoons,apple,cider,vinegar,juice,lemon,three,days,circulation,arteries,stomach,pain", rows,
 ("glass of lemon water", GL, f"In the glass: {DR}, nothing else.", "glass"),
 ("tray with the lemon water", "a small wooden tray", f"On the tray: one glass of {DR}, one lemon half, nothing else.", "tray"))

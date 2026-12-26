# Recipe file for tools/mkpacks.py: 2026-12-27 GREEN APPLE, CINNAMON, TURMERIC DRINK (Georgian, Sardinian, Japanese Man).
# Owner script 2026-12-26 word for word; the last line is the owner's own final wording of the same day.
CUPW = {"georgian-man": "a small rustic brown clay cup", "sardinian-man": "a small rustic terracotta cup", "japanese-man": "a small handleless grey ceramic yunomi cup"}[K]
LEAN = "He leans in very close to the camera"
DR = "clear, deep golden-orange turmeric drink"   # COLOUR LOCK: the same words in every shot
CUP = f"{CUPW} full of {DR}, light steam rising"
POT = "an old dark metal pot of water over a low open fire"
AP = "one whole fresh green apple"
fr = [T(1, f"{LEAN} and holds {CUP}, right up at the lens with his right hand, tilted toward it; his left hand is raised, one finger up, as a playful warning.", "cup of golden drink", f"In his right hand: {CUP}. Exactly one cup." + SCALE("cup"), "Playful, warning look straight into the lens."),
 T(2, f"{LEAN} behind {POT} at the bottom of the frame right against the lens. His right hand lowers {AP} into the water; his left hand holds one cinnamon stick right at the lens.", "green apple and the pot", f"In the pot: clear water, not coloured yet. In his right hand: {AP}. In his left hand: exactly one cinnamon stick. No turmeric yet."),
 X(3, f"Looking straight down into {POT} with one whole green apple and one cinnamon stick in it: a tablespoon of bright orange turmeric powder tips in and the water turns golden.", "tips a tablespoon of turmeric", "rests on the table beside the pot, away from the fire", "REMEDY LOCK: one apple, one cinnamon stick, one spoon, one pot."),
 T(4, f"{LEAN}. His right hand tips a small dark metal pot and the drink runs through a small metal strainer that his left hand holds over a wide clay bowl, right up at the lens.", "strainer and the bowl", f"In the bowl: {DR}. " + LIQ(DR, "pot")),
 X(5, f"Looking straight down into an old dark metal pot standing IN a low open wood fire on the ground, orange flames and glowing embers clearly visible all around the pot, no table under it: {DR} boils hard, one whole green apple and one cinnamon stick rolling in it, steam rising.", "holds a long wooden spoon resting on the rim", "rests on the ground at the bottom-left edge, well away from the flames", "REMEDY LOCK: one apple, one cinnamon stick, one pot, one spoon."),
 T(6, f"{LEAN} and holds {CUP}, right up at the lens with his right hand; his left hand holds one cinnamon stick beside it.", "cup of golden drink", f"In his right hand: {CUP}. In his left hand: exactly one cinnamon stick." + SCALE("cup"), "Caring, knowing look straight into the lens.")]
lines = [("t1", 1, "Don't drink this too often because your family will think you had liposuction.", ZT("cup"), "His left finger makes one small warning wave; the right hand holds the cup still; he does not drink.", None),
 ("t2", 2, "Add one green apple, a cinnamon stick, and a tablespoon of turmeric to a pot of water.", lambda L: "[0-1s: the camera holds on his face and the apple while he starts speaking] [1-2.3s: one fast, continuous zoom past his face and into the pot of water, while the green apple sinks into the water] " + f"[2.3-{L}s: the pot fills the whole frame, more than twice as big as at the start, and the camera holds]. The voice carries on when the face has left the picture. One unbroken shot, no cut.", "His right hand lets the apple go; the left hand holds the cinnamon stick still.", None),
 ("t3", 4, "Let everything boil for eight minutes, then strain the mixture.", ZT("strainer"), "His right hand pours slowly; the left hand holds the strainer still.", None),
 ("t4", 6, "This remedy helps stop your sugar from spiking, and that supports steadier fat loss.", ZT("cup"), "He holds the cup and the cinnamon stick still; he does not drink.", None)]
cs = [("turmeric", 3, 4, f"the turmeric tips in and the water turns golden; {ZOOM('pot')}", "One apple, one cinnamon stick, one spoon."),
 ("boil", 5, 4, f"the golden drink boils hard and the apple rolls in it; {ZOOM('pot')}", "One apple, one cinnamon stick, one pot.")]
cues = [("turmeric", W("t2", "tablespoon"), S("t3", 0.0), 0.3, "jf"), ("boil", W("t3", "boil"), W("t3", "strain"), 0.3)]
ACT = ["holds the golden drink at the lens, one finger up", "lowers a green apple into the pot", "tips turmeric into the pot", "strains the golden drink", "the drink boils over the fire", "holds the cup and a cinnamon stick"]
talk = {l[1]: l[2] for l in lines}
rows = [(i + 1, "talking" if i + 1 in talk else "overlay", talk.get(i + 1, "cutaway"), a, "as in the photo", "as in the photo", "as in the photo", "as in the action") for i, a in enumerate(ACT)]
finish(f"appletea-{K}", "Green apple, cinnamon and turmeric drink", fr, lines, cs, cues, "often,family,liposuction,green,apple,cinnamon,stick,tablespoon,turmeric,boil,eight,strain,sugar,spiking,steadier,fat,loss", rows,
 ("cup of golden drink", CUPW, f"In the cup: {DR}, nothing else.", "cup"),
 ("tray with the golden drink", "a small wooden tray", f"On the tray: one cup of {DR}, one whole green apple, one cinnamon stick, nothing else.", "tray"))

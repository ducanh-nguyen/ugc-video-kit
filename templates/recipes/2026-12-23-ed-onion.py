# Recipe file for tools/mkpacks.py: editor job 2026-12-23, ONION REMEDY (Georgian, Sardinian, Japanese Man). Script word for word.
# Build as onion-<key> (the builder finds remedy characters by <word>-<key>), then rename the pack folders to ed-onion-<key>.

PAN, PANF = {
 "georgian-man": ("small shallow blackened iron pan with a short handle", "over low glowing embers in a ring of stones"),
 "sardinian-man": ("small shallow blackened copper pan with a short handle", "over low glowing embers in a ring of stones"),
 "japanese-man": ("small shallow dark clay pan with a short handle", "on a small charcoal brazier (shichirin) with low glowing coals")}[K]
PANA = f"a {PAN} {PANF}"
# REMEDY LOCK: the same onion half in every shot; it is a large onion, so its hollow really holds the lemon juice and the honey.
HALF = "one half of a large raw red onion, about 10 cm wide, shiny dark purple-red outer layer, crisp white and purple rings on the flat cut side"
CUP = "one half of a large red onion, about 10 cm wide, cut side up, its centre rings removed so it is a round hollow cup with a thick wall of white and purple rings and a shiny dark purple-red outside"
LEM = CUP + ", with a little pale cloudy lemon juice in the hollow"
HON = CUP + ", its hollow filled almost to the rim with glossy golden honey and lemon juice"
DONE = ("one half of a large red onion, about 10 cm wide, cut side up, a round hollow cup with a thick wall of rings, now cooked: the rings soft, glossy and translucent pink-purple, "
        "the rim lightly browned, the hollow full of shiny deep-amber honey syrup")
ONE = "Exactly one onion half; nothing else in the pan."
CT = ch["counter"]
fr = [T(1, f"Low angle: he leans in very close to the camera and holds {CUP} right up at the lens with his left hand, tilted a little toward it; with his right hand he holds a wooden honey dipper just above it, and thick golden honey runs from the dipper into the hollow of the onion.",
        "hollow red onion half", f"In his left hand: {HON}. The dipper, the onion and his face are in one straight line, the dipper and the hand holding it fully visible. " + LIQ("thick golden honey", "honey dipper") + SCALE("onion"), "Secretive, knowing look straight into the lens."),
      T(2, f"He leans in very close to the camera and holds {HALF} right up at the lens with his left hand, the flat cut side facing the camera; the thumb and two fingers of his right hand pull the small round centre rings out of the middle, already halfway out.",
        "red onion half", f"In his left hand: {HALF}, the small centre of the onion already halfway out. Raw, nothing added." + SCALE("onion")),
      X(3, f"Looking straight down at {HALF}, held close above the {CT}: a small metal spoon lifts the round centre rings out of the middle, leaving a clean round hollow.", "holds the small metal spoon and lifts out the centre", "holds the onion half still", "REMEDY LOCK: one raw onion half and its one small centre piece; no honey, no lemon."),
      T(4, f"Low angle from just beside the fire: he crouches very close to the camera behind {PANA}, at the bottom of the frame right against the lens. His right hand sets the hollow onion half down in the middle of the pan, cut side up; his left hand holds the pan's handle.",
        "pan with the hollow onion half", f"In the pan: {CUP}. The hollow is EMPTY: no lemon juice, no honey yet. Raw, not cooked. {ONE} The embers glow low and orange, no tall flames."),
      T(5, f"Slightly high angle: he leans in very close to the camera behind {PANA}, at the bottom of the frame right against the lens. His right hand squeezes half a yellow lemon just above the onion half, juice dripping into its hollow; his left hand holds the pan's handle.",
        "pan with the hollow onion half", f"In the pan: {LEM}. A few drops of lemon juice falling. NO HONEY YET. Raw, not cooked. {ONE}"),
      T(6, f"He leans in very close to the camera behind {PANA}, at the bottom of the frame right against the lens, his head turned slightly to one side. His right hand holds a wooden tablespoon close to the lens, and thick golden honey runs from it into the hollow of the onion half; his left hand holds the pan's handle.",
        "wooden spoon of honey and the onion half", f"In the pan: {HON}, still being filled. Raw, not cooked. {ONE} " + LIQ("thick golden honey", "wooden spoon") + SCALE("spoon")),
      X(7, f"Looking straight down into the {PAN}: {HON}; a pinch of white salt falls from the fingertips onto the honey.", "sprinkles a pinch of white salt", "holds the pan's handle", f"REMEDY LOCK: {ONE} Raw, not cooked."),
      T(8, f"Low angle: he crouches very close to the camera behind {PANA}, at the bottom of the frame right against the lens. His right hand slowly stirs the syrup inside the hollow of the onion half with a small wooden spoon; his left hand holds the pan's handle.",
        "pan with the bubbling onion half", f"In the pan: {DONE}, small bubbles in the syrup, light steam rising. {ONE}", "Delighted, amazed look straight into the lens."),
      noperson(9, f"MACRO CLOSE-UP from slightly above, the phone 10 cm away: a {PAN} fills the frame and is cut off by the left, right and bottom edges; in the middle of it {DONE}, the syrup gently bubbling, light steam rising. {ONE}",
               f"Outdoors, {PANF}; the background is only a thin soft blur, no person."),
      T(10, "He leans in very close to the camera and holds a small wooden spoon full of shiny deep-amber honey syrup right up at the lens with his right hand; his left hand rests flat on the front of his throat.",
        "wooden spoon of amber syrup", "On the spoon: shiny deep-amber honey syrup, one slow drop hanging from it, nothing else." + SCALE("spoon"), "Caring, knowing look straight into the lens."),
      X(11, f"Close view of a small wooden spoon lifting shiny deep-amber syrup out of the hollow of {DONE}, in the {PAN}, a thin golden thread of syrup falling back into the onion.", "lifts the small wooden spoon", "holds the pan's handle", f"COUNT LOCK: one spoon. {ONE}"),
      T(12, f"He holds a small round wooden board right up at the lens with his left hand, tilted toward it, with the cooked onion half on it; his right hand is a closed fist resting firmly on his chest.",
        "wooden board with the cooked onion half", f"On the board: {DONE}, nothing else." + SCALE("onion"), "Strong, proud look straight into the lens.")]
lines = [("o1", 1, f"In {PLACE}, we use this traditional remedy, so we never get sick.", SUPER("honey running into the red onion", "hollow of the onion", "the golden honey keeps running into it", 1.5, 4), "His right hand holds the honey dipper still above the onion; the left hand holds the onion still.", None),
         ("o2", 2, "Take half a red onion and remove the center,", ZT("red onion half"), "His right hand slowly pulls the one centre piece out and holds it; the left hand holds the onion half still.", None),
         ("o3", 4, "place it over low heat,", ZT("pan"), "His right hand sets the onion half down and lets go; the left hand stays on the handle.", None),
         ("o4", 5, "then add the juice of half a lemon,", ZT("onion half"), "His right hand keeps squeezing the lemon gently; the left hand stays on the handle.", None),
         ("o5", 6, "two tablespoons of honey, and a pinch of salt.", ZT("onion half"), "His right hand holds the spoon tilted and the honey keeps running; the left hand stays on the handle.", None),
         ("o6", 8, "Let everything cook gently and watch the magic happen.", ZT("bubbling onion half"), "His right hand stirs slowly inside the onion half; the left hand stays on the handle.", None),
         ("o7", 10, "Phlegm and an irritated throat disappear like magic,", ZT("wooden spoon"), "He holds the spoon still and does not eat; his left hand rests on his throat.", None),
         ("o8", 12, "and your immune system will become stronger than steel.", ZT("wooden board"), "He holds the board still; his right fist rests on his chest.", None)]
cs = [("center", 3, 4, f"the spoon lifts the one centre piece out of the onion half; {ZOOM('onion half')}", "One onion half, one centre piece, one spoon; nothing else appears."),
      ("salt", 7, 4, f"a pinch of white salt falls slowly onto the golden honey; {ZOOM('onion half')}", "One onion half; the honey stays in the hollow; no third hand."),
      ("cook", 9, 4, f"the amber syrup bubbles gently inside the onion half, light steam rising; {ZOOM('onion half')}", "One onion half; no hands; the onion keeps its shape."),
      ("payoff", 11, 4, f"the spoon lifts the shiny amber syrup slowly toward the lens; {ZOOM('spoon')}", "One spoon, one onion half; the onion keeps its shape.")]
cues = [("center", W("o2", "onion"), S("o3", 0.0), 0.3, "jf"), ("salt", W("o5", "and"), S("o6", 0.0), 0.3, "jf"),
        ("cook", W("o6", "watch"), S("o7", 0.0), 0.3, "jf"), ("payoff", W("o8", "become"), S("cta1", 0.15), 0.3, "jf")]
rows = [(1, "super zoom + talking", lines[0][2], "honey runs into the hollow onion half", "left: onion, right: honey dipper", "onion half", "hollow", "honey in"),
        (2, "talking while preparing", lines[1][2], "pulls out the centre of the onion", "left: onion, right: centre", "none", "raw half", "centre halfway out"),
        (3, "remedy overlay", "remove the center", "spoon lifts out the centre", "right: spoon, left: onion", "none", "raw half", "hollow"),
        (4, "talking while preparing", lines[2][2], "sets the onion half in the pan", "right: onion, left: handle", "pan", "empty pan", "hollow onion in the pan"),
        (5, "talking while preparing", lines[3][2], "squeezes lemon into the hollow", "right: lemon, left: handle", "pan", "hollow", "+ lemon juice"),
        (6, "talking while preparing", lines[4][2], "honey runs into the hollow", "right: spoon, left: handle", "pan", "+ lemon juice", "+ honey"),
        (7, "remedy overlay", "a pinch of salt", "pinch of salt", "right: pinch, left: handle", "pan", "+ honey", "+ salt"),
        (8, "talking while preparing", lines[5][2], "stirs the bubbling syrup", "right: spoon, left: handle", "pan", "raw", "cooked, amber"),
        (9, "remedy overlay", "watch the magic happen", "syrup bubbles in the onion", "none", "pan", "cooked, amber", "bubbling"),
        (10, "talking", lines[6][2], "holds a spoon of syrup, hand on throat", "right: spoon, left: throat", "spoon", "syrup", "unchanged"),
        (11, "payoff overlay", "become stronger than steel", "spoon lifts amber syrup", "right: spoon, left: handle", "pan", "cooked, amber", "syrup lifted"),
        (12, "talking", lines[7][2], "holds the cooked onion on a board, fist on chest", "left: board, right: fist", "board", "cooked, amber", "unchanged")]
finish(f"onion-{K}", "Red onion honey remedy", fr, lines, cs, cues,
       f"{PLACE},traditional,remedy,never,sick,half,red,onion,center,low,heat,juice,lemon,two,tablespoons,honey,pinch,salt,cook,gently,magic,Phlegm,irritated,throat,immune,system,stronger,steel",
       rows, ("pan with the cooked onion half", f"the {PAN}, off the fire, both hands wrapped in a thick folded cloth,", f"In the pan: {DONE}, light steam rising. {ONE}", "pan"),
       ("clay bowl with the cooked onion half", "a small rustic brown clay bowl", f"In the bowl: {DONE}, nothing else.", "bowl"))

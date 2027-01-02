# Recipe file for tools/mkpacks.py: the 2027-01-04 food batch (marinated jammy eggs, quinoa flatbread, grandmas' milk dessert).
# Scripts word for word as the owner sent them 2027-01-02; only the [BLANKS] are filled. CTA = presets.json cta. Openings follow the owner's [visual notes].
# Eggs: all nine cookbook characters (Japanese version for everyone in Japan). Flatbread and milk dessert: Greek, Mexican and Japanese Grandma only.
LEAN = "He leans in very close to the camera"
def UP(what): return f"{LEAN} and holds {what} right up at the lens"
def BEHIND(what): return f"{LEAN} behind {what} at the bottom of the frame right against the lens"
NIGHT = " PLACE AND TIME: the same Tokyo omakase restaurant at night, warm low light on the pale cypress counter, no daylight." if K == "japanese-chef" else ""
def pack(slug, title, shots, lines, cs, cues, serif, dA, dB, acts):
    lines = ZOOMS(lines, acts); act_ = list(ZACT); talk = {}
    for l in lines: talk.setdefault(l[1], []).append(l[2])
    rows = [(f["n"], "talking" if f["n"] in talk else "overlay", " / ".join(talk.get(f["n"], [])) or next(c[0] for c in cs if c[1] == f["n"]),
             G(act), "as in the photo", "as in the photo", "as in the photo", "as in the action") for f, act in shots]
    finish(f"{slug}-{K}", title, [f for f, _ in shots], lines, cs, cues, serif, rows, dA, dB)
    out[f"{slug}-{K}"]["edit"]["cam_act"] = act_
NOEAT = "he does not eat it"
HOB = ch.get("hob") or ("a sleek modern black gas hob built into the pale cypress counter" if K == "japanese-chef" else "a simple old Japanese table-top gas stove with a black iron grate on the dark wooden worktop" if K == "japanese-grandma" else "an old white enamel gas stove with black iron grates")
STILLV = lambda v: f" The {v} stands still from the first frame to the last, as if screwed down: it never lifts, slides, tilts or floats; when the phone comes closer, it only grows in the picture."
def HOOK(obj, act): return lambda L: f"[0-3s: from the very first moment {act.replace('from the very first moment ', '')}, and at the same time the phone zooms straight into it, one clear, steady push-in: the {obj} comes to the middle of the picture and is twice as big as at the start after 3 seconds; his eyes may leave the picture at the top, his voice carries on] [3-{L}s: this goes on and the phone keeps creeping closer to the {obj}, slowly]. He speaks from the very first frame. It never pulls back and never stands still. One unbroken shot, no cut."
FILL_ = "jp" if PLACE == "Japan" else "mx" if PLACE == "Mexico" else "gr"

# ---------------- SCRIPT 1: MARINATED JAMMY EGGS (all nine) ----------------
DISH, I1, I2, I3, FLV, LIQD, EGGC, V1, V2, V3 = {
    "jp": ("ajitama", "Soy sauce", "mirin", "sugar", "savory", "clear, dark brown soy marinade", "evenly light brown, glossy", "dark brown soy sauce", "clear, pale golden mirin", "fine white sugar"),
    "mx": ("huevos en escabeche", "Apple cider vinegar", "jalapeño juice", "sugar", "tangy", "clear, pale amber vinegar marinade with a few green jalapeño rings", "pale ivory, glossy", "clear amber apple cider vinegar", "clear, pale green jalapeño juice", "fine white sugar"),
    "gr": ("avga marinata", "Red wine vinegar", "lemon juice", "honey", "tangy", "clear, ruby red vinegar marinade", "pale pink, glossy", "clear ruby red wine vinegar", "cloudy pale yellow lemon juice", "thick golden honey")}[FILL_]
YOLK = "thick, glossy, deep orange jammy yolk"
EGG = f"peeled, {EGGC} marinated egg"
HALF = f"half of one {EGG}, firm white around a {YOLK}"
POT = "one wide, low stainless steel cooking pot, about 24 cm wide"
ICE = "one wide clear glass bowl of ice water"
BOX = "one rectangular clear glass food container, about 20 cm long"
JUG = "a small clear glass jug"
RIMB = "the other hand holds the rim of the container"
def INX(n, comp, food, look="Friendly, confident look straight into the lens."): return T(n, BEHIND(BOX) + ". " + comp, "glass container", "In the container: " + food + " One container.", look)
s = [(T(1, f"{LEAN}. Both hands hold one egg UP in the air in the middle of the picture right at the lens, the fingertips of one hand on its left side, of the other hand on its right side, breaking it open.", "marinated egg breaking in half", f"In his fingertips: exactly one huge {EGG}, torn open down the middle but its two halves still touching at the back; the {YOLK} wells out of the gap and runs down over the egg white and the fingers in two thick drips. Nothing else, no bowl, no plate.", "Excited, secret-sharing look straight into the lens."), "breaks a marinated egg in half, the yolk drips everywhere"),
 (T(2, BEHIND(POT) + ". One hand lowers one egg into it on a slotted spoon right up at the lens; the other hand holds the handle of the pot with a folded cloth.", "pot of boiling eggs", "In the pot: bubbling clear water with exactly four whole brown eggs in their shells, each one a perfect smooth oval without any dent or bump, floating high with half of it above the water, and one more on the slotted spoon just above the water. Five eggs, one spoon.", "Precise, serious look straight into the lens."), "lowers the eggs into boiling water"),
 (T(3, BEHIND(ICE) + ". One hand lowers one boiled egg into it right up at the lens; the other hand holds the rim of the bowl.", "bowl of ice water", "In the bowl: clear water full of big ice cubes and exactly four whole brown eggs in their shells, each one a perfect smooth oval without any dent or bump, floating high with half of it above the water; the fifth one in the fingers, half in the water. Five eggs."), "puts the eggs into ice water"),
 (T(4, UP(f"{JUG} of {V1}") + " with one hand; his other hand is open beside it.", "small glass jug", f"In the jug: only {V1}. No label, no text. The other hand is empty." + SCALE("jug")), f"shows the {I1.lower()}"),
 (INX(5, f"One hand pours {V2} into it from {JUG} right up at the lens; {RIMB}.", f"a shallow pool of {V1}, no eggs yet. " + LIQ(V2, "small glass jug")), f"pours in the {I2}"),
 (INX(6, f"One hand pours clear water into it from a plain clear drinking glass right up at the lens; {RIMB}.", f"{LIQD}, half full, no eggs yet. " + LIQ("clear water", "drinking glass")), "pours in the water"),
 (INX(7, f"One hand holds one teaspoon of {V3} just above it right at the lens, {'held level, all of it lies on the spoon, nothing falls and nothing is in the air' if 'sugar' in V3 else 'tipping'}; {RIMB}.", f"{LIQD}, no eggs yet. On the teaspoon: only {V3}. One spoon."), f"adds a little {I3}"),
 (INX(8, f"One hand lowers the last peeled egg into it right up at the lens; {RIMB}.", f"{LIQD} and exactly four peeled, smooth, white boiled eggs lying in it side by side; the fifth one in the fingers just above. Five eggs, no shells."), "lays the peeled eggs in the marinade"),
 (T(9, UP(BOX) + " with both hands, its flat clear lid on.", "closed glass container", f"In the container: {LIQD} and exactly five {EGG}s lying in it side by side." + SCALE("container"), "Patient, knowing smile straight into the lens."), "the closed container is ready for the refrigerator"),
 (T(10, UP("one egg half") + " between the fingertips of one hand, its cut side facing the camera; his other hand is open below it.", "egg half with the jammy yolk", f"In the fingertips: exactly one {HALF}, the yolk bulging and just starting to drip. The other hand is empty." + SCALE("egg half"), "Amazed 'look at that' look straight into the lens."), "shows the jammy yolk")]
lines = [("e1", 1, f"In {PLACE} this is the secret to {DISH}, the perfect {WORD} egg.", HOOK("breaking egg", "from the very first moment the fingers pull the egg apart right in the middle of the picture, the two halves open wide and the thick orange yolk bursts out and drips everywhere, over the egg white, over the fingers and down in long, slow drops until the last frame"), f"Each hand keeps its own half. Exactly two halves of one egg, no third piece appears; {NOEAT}.", None),
 ("e2", 2, "Boil the eggs for exactly six and a half minutes.", ZT("eggs in the pot"), "The spoon lowers the one egg into the water once and stays there. Exactly five eggs." + STILLV("pot"), None),
 ("e3", 3, "Ice water stops the cooking and keeps the yolk jammy.", ZT("eggs in the ice water"), "The fingers let the one egg sink into the water once; the hand is EMPTY from then on. Exactly five eggs." + STILLV("bowl"), None),
 ("e4", 4, f"{I1},", ZT("glass jug"), "He holds the jug still; the other hand stays open and empty.", None),
 ("e5", 5, f"{I2},", ZT("glass container"), "The stream pours steadily; the other hand stays on the rim." + STILLV("container"), None),
 ("e6", 6, "water,", ZT("glass container"), "The water pours in one clear stream; the other hand stays on the rim." + STILLV("container"), None),
 ("e7", 7, f"and a little {I3}.", ZT("teaspoon"), "The teaspoon tips once and is EMPTY from then on; the other hand stays on the rim." + STILLV("container"), None),
 ("e8", 8, "Marinate for four to 12 hours", ZT("eggs in the marinade"), "The fingers let the one egg sink into the marinade once; the hand is EMPTY from then on. Exactly five eggs." + STILLV("container"), None),
 ("e9", 9, "in the refrigerator.", ZT("closed container"), "Both hands hold the container still; the lid stays on.", None),
 ("e10", 10, f"Soft, {FLV}, and full of protein.", ZT("jammy yolk"), f"The yolk drips slowly once; the other hand stays open below it; {NOEAT}.", None)]
pack("jammyeggs", f"{DISH[0].upper() + DISH[1:]}, marinated jammy eggs", s, lines, [], [], f"{PLACE},secret,{','.join(DISH.split())},perfect,{WORD},egg,Boil,eggs,six,half,minutes,Ice,water,yolk,jammy,{','.join(I1.split())},{','.join(I2.split())},{I3},Marinate,four,12,hours,refrigerator,Soft,{FLV},protein",
 ("plate of egg halves", "a white plate", f"On the plate: exactly six egg halves, each {HALF}, cut sides up, covering almost the whole plate, nothing else.", "plate"),
 ("bowl of marinated eggs", "a wide, low ceramic bowl", f"In the bowl: exactly three whole {EGG}s and two halves with the {YOLK} facing the camera, in a little {LIQD}, nothing else.", "bowl"),
 {"e2": ("egg and the boiling water", "the spoon lowers the egg into the bubbling water"), "e3": ("egg in the ice water", "the fingers let the egg sink into the ice water, the ice cubes sway"), "e5": (f"stream of {I2}", f"the {I2} pours into the container in one clear stream"),
  "e6": ("stream of water", "the water pours into the container in one clear stream"), "e7": (f"teaspoon and the falling {I3}", f"the teaspoon tips and the {I3} falls into the marinade"), "e8": ("egg and the marinade", "the fingers let the egg sink into the marinade"), "e10": ("dripping jammy yolk", "the thick orange yolk bulges out and drips slowly")})
_s = f"jammyeggs-{K}"
near(_s, {1: ("marinated egg breaking in half in the two hands", "held"), 2: ("pot of boiling eggs", "stove: " + HOB), 3: ("glass bowl of ice water and eggs", "wide"), 4: ("small glass jug", "tall"), **{n: ("glass container", "wide") for n in (5, 6, 7, 8, 9)}, 10: ("egg half with the jammy yolk", "small"), 11: ("white plate of egg halves", "wide"), 12: ("bowl of marinated eggs", "wide")})
sure(_s, {1: "the egg is in the exact MIDDLE of the picture, right below the free mouth, and the orange yolk is the brightest thing in the picture; every drip still hangs on the egg or the fingers, no drop is in the air."},
     {**{n: "Calm, normal speaking voice, the same pitch and the same person as in every other scene." for n in (4, 5, 6, 7, 9)}}, KEEP)

if K in ("greek-grandma", "mexican-grandma", "japanese-grandma"):
    # ---------------- SCRIPT 2: QUINOA FLATBREAD ----------------
    FP = "one wide, clean white food processor bowl of see-through clear plastic with its blade in the middle"
    QU = "soaked, drained, pale beige quinoa grains"
    BAT = "smooth, thick, pale cream quinoa batter"
    PAN = "one large round black frying pan, about 28 cm wide"
    RAWF = f"one even, round, flat circle of {BAT}, about 26 cm wide, covering the pan almost to its edge"
    FB = "round, soft, fluffy, puffed-up quinoa flatbread, about 26 cm wide and 1 cm thick, pale golden with brown toasted spots"
    FILLG = {"gr": "crumbled white feta, cucumber slices and tomato", "mx": "sliced avocado, black beans and tomato", "jp": "grilled salmon flakes, cucumber slices and thin scallion rings"}[FILL_]
    RP = "the other hand holds the handle of the pan"; RF = "the other hand holds the rim of the bowl"
    def INF(n, comp, food, obj="food processor bowl", look="Friendly, confident look straight into the lens."): return T(n, BEHIND(FP) + ". " + comp, obj, "In the bowl: " + food + " One bowl, no logo, the lid is off.", look)
    def INPN(n, comp, food, look="Friendly, confident look straight into the lens."): return T(n, BEHIND(PAN) + ". " + comp, "frying pan", "In the pan: " + food + " One pan.", look)
    s = [(INF(1, f"One hand tips a big glass cup of soaked quinoa into it right up at the lens, the grains caught in the middle of the pour; {RF}.", f"a growing heap of {QU}. " + LIQ(QU, "glass cup"), look="Curious, secret-sharing look straight into the lens."), "pours a cup of soaked quinoa into the food processor"),
     (INF(2, f"One hand pours clear water into it from a small clear glass jug right up at the lens, held only by the glass handle at its back, no finger behind or inside the glass; {RF}.", f"{QU}, filling it a third. " + LIQ("clear water", "small glass jug")), "adds half a cup of water"),
     (INF(3, f"One hand holds one tablespoon of golden olive oil just above it right at the lens, tipping; {RF}.", f"{QU} in a little water. On the tablespoon: only clear golden-green olive oil. One spoon."), "adds the olive oil"),
     (INF(4, f"One hand holds one small teaspoon of fine white powder just above it right at the lens; {RF}.", f"{QU} with shiny golden oil drops on top. On the teaspoon: only fine white baking powder. One spoon."), "adds the baking powder"),
     (INF(5, f"One hand holds a pinch of white salt between the fingertips just above it right up at the lens, nothing is in the air; {RF}.", f"{QU} with a little white powder on top. In the fingertips: only a pinch of white salt."), "adds a pinch of salt"),
     (T(6, f"{LEAN}. One hand presses down the clear lid of the food processor right up at the lens; the other hand rests on its side.", "food processor", f"In the closed clear bowl: {BAT}, swirling around the blade, no whole grains left. One plain food processor without a logo."), "closes the lid and blends it smooth"),
     (INPN(7, f"One hand brushes the pan with a small kitchen brush right up at the lens; {RP}.", "only a thin, shiny film of olive oil on the black base, no pool. One brush."), "brushes the hot pan with olive oil"),
     (INPN(8, f"One hand spreads the batter into a circle with the round back of one metal ladle right up at the lens; {RP}.", f"{RAWF}, still wet and shiny. One ladle."), "spreads the batter into an even circle"),
     (INPN(9, f"One hand slides one wide spatula under the flatbread and has lifted its near edge a little right up at the lens; {RP}.", f"exactly one {FB}, as big as the circle of batter before: it covers the whole base of the pan almost to its edge all around, only a narrow ring of black pan is free. Its surface is dry with many small bubbles. One spatula."), "flips it and it fluffs up"),
     (T(10, UP("one whole flatbread") + " with the fingertips of both hands, bending it softly.", "fluffy quinoa flatbread", f"In his hands: exactly one {FB}, bending softly without breaking, light steam." + SCALE("flatbread"), "Amazed 'look at that' look straight into the lens."), "shows the fluffiest flatbread"),
     (T(11, UP("one folded, filled flatbread") + " with both hands, its open side facing the camera.", "filled flatbread", f"In his hands: exactly one {FB}, folded in half and filled generously with {FILLG}." + SCALE("flatbread"), "Happy, proud smile straight into the lens."), "shows the filled flatbread"),
     (T(12, f"{LEAN}. Both hands tear one flatbread apart right up at the lens, the soft crumb stretching between the halves.", "torn flatbread", f"In his hands: exactly two halves of one {FB}, airy and soft where it tears, light steam." + SCALE("flatbread"), "Delighted smile straight into the lens."), "tears the soft flatbread")]
    EMP = lambda w: f"The {w} tips once, empties in one go and is EMPTY from then on; the other hand stays on the rim." + STILLV("bowl")
    lines = [("q1", 1, "How old were you when you found out that if you add one cup of soaked quinoa to a food processor", HOOK("quinoa", "the quinoa pours out of the cup in one thick, heavy stream and piles up in the bowl until the cup is empty"), "The other hand stays on the rim." + STILLV("bowl"), None),
     ("q2", 2, "with half a cup of water,", ZT("food processor bowl"), EMP("jug"), None),
     ("q3", 3, "two tablespoons of olive oil,", ZT("tablespoon of oil"), EMP("tablespoon"), None),
     ("q4", 4, "half a teaspoon of baking powder,", ZT("teaspoon"), EMP("teaspoon"), None),
     ("q5", 5, "and a pinch of salt,", ZT("food processor bowl"), "The fingertips rub once, the salt falls and the hand is EMPTY from then on; the other hand stays on the rim." + STILLV("bowl"), None),
     ("q6", 6, "then close the lid and blend it until it's smooth.", ZT("batter in the food processor"), "The batter keeps swirling, the machine only hums softly, his voice is much louder; both hands stay where they are; the lid stays on.", None),
     ("q7", 7, "Then brush a hot pan with a little olive oil.", ZT("frying pan"), "The brush strokes slowly across the pan twice; the other hand stays on the handle." + STILLV("pan"), None),
     ("q8", 8, "Pour in a scoop of the batter and spread it into an even circle.", ZT("circle of batter"), "The ladle moves in one slow spiral from the middle outward; the circle stays round; the other hand stays on the handle." + STILLV("pan"), None),
     ("q9", 9, "Let it cook for about three minutes, then flip it and watch it fluff right up.", ZT("flatbread in the pan"), "The spatula turns the one flatbread over once; then it lies still and slowly puffs up, its golden side up. Exactly one flatbread, one piece." + STILLV("pan"), None),
     ("q10", 10, "You just made yourself the fluffiest flatbread, made with no flour and no yeast,", ZT("fluffy flatbread"), f"The hands bend the flatbread softly once and hold it still; {NOEAT}.", None),
     ("q11", 11, "and you can fill it with anything you like.", ZT("filled flatbread"), f"Both hands hold it still; nothing falls out; {NOEAT}.", None),
     ("q12", 12, "So convenient, and it tastes like you got it straight from a bakery.", ZT("torn flatbread"), f"Both hands slowly pull the two halves a little further apart and hold them still; exactly two halves; {NOEAT}.", None)]
    pack("quinoabread", "Quinoa flatbread", s, lines, [], [], "old,one,cup,soaked,quinoa,food,processor,half,water,two,tablespoons,olive,oil,baking,powder,pinch,salt,lid,blend,smooth,brush,hot,pan,scoop,batter,circle,three,minutes,flip,fluff,fluffiest,flatbread,no,flour,yeast,fill,convenient,bakery",
     ("plate of flatbreads", "a white plate", f"On the plate: a stack of exactly four flatbreads, each a {FB}, covering almost the whole plate, nothing else.", "plate"),
     ("board with the filled flatbread", "a wooden board", f"On the board: exactly two {FB}s, each folded in half and filled with {FILLG}, nothing else.", "board"),
     {"q2": ("stream of water", "the water pours out of the jug onto the quinoa"), "q3": ("golden oil", "the tablespoon tips and the golden oil runs onto the quinoa"), "q4": ("falling white powder", "the teaspoon tips and the white powder falls onto the quinoa"), "q5": ("falling salt", "the fingertips rub and the salt falls onto the quinoa"),
      "q6": ("swirling batter", "the batter swirls around the blade, fast and smooth"), "q7": ("brush and the shining oil", "the brush strokes across the hot pan and leaves a shining film of oil"), "q8": ("spreading circle of batter", "the ladle spreads the batter in one slow spiral"),
      "q9": ("flatbread puffing up in the pan", "the spatula turns the flatbread over once and it puffs up"), "q12": ("tearing flatbread and its soft crumb", "both hands pull the flatbread apart and the soft crumb stretches")})
    _s = f"quinoabread-{K}"
    near(_s, {1: ("clear food processor bowl with the quinoa", "deep"), **{n: ("clear food processor bowl", "wide") for n in (2, 3, 4, 5)}, 6: ("clear food processor", "tall"), **{n: ("frying pan", "stove: " + HOB) for n in (7, 8, 9)}, 10: ("fluffy flatbread", "held"), 11: ("filled flatbread", "held"), 12: ("torn flatbread", "held"), 13: ("white plate of flatbreads", "wide"), 14: ("wooden board with the filled flatbreads", "wide")})
    sure(_s, {6: "MOUTH FREE: the whole mouth and the chin are visible above the lid; the lid ends just below the chin and never covers the mouth.",
     1: "the food processor bowl is EXTREMELY LARGE and close, as wide as the picture or wider, its clear far rim right under the chin, its plastic walls and the handle clearly recognisable. The heap of quinoa rises high in it, right up at the lens, every grain big and sharp. The glass cup and the pouring stream are just as large.",
     9: "the flatbread is as big as the batter circle it was made from: it fills the pan from side to side, much wider than his face."}, every=KEEP)

    # ---------------- SCRIPT 3: GRANDMAS' MILK DESSERT ----------------
    DES, FLM, FLL, FLMP = {
        "gr": ("galatopita", "lemon peel", "three wide strips of yellow lemon peel", "lemon,peel"),
        "mx": ("pastel de leche", "cinnamon", "two brown cinnamon sticks", "cinnamon"),
        "jp": ("milk kasutera", "ginger", "four thin slices of pale yellow ginger", "ginger")}[FILL_]
    PT = "one wide, low stainless steel saucepan, about 22 cm wide"
    BW = "a wide, low cream ceramic mixing bowl with straight sides, about 28 cm wide"
    TIN = "one square cream-white ceramic baking dish with straight sides, about 22 cm wide"
    YB = "smooth, thick, pale yellow egg yolk cream"
    BTR = "light, airy, pale yellow batter with soft foam on top"
    CK = "milk dessert, about 5 cm high, with a smooth, deep golden-brown top and a pale yellow, creamy, custard-like inside"
    SQ = f"square piece of {CK}"
    RIMW = "the other hand holds the rim of the bowl"
    def INW(n, comp, food, look="Friendly, confident look straight into the lens."): return T(n, BEHIND(BW) + ". " + comp, "mixing bowl", "In the bowl: " + food + " One bowl.", look)
    # owner 2027-01-02: "Use this as the hook" on the lifted square, the board with the ingredients second
    s = [(T(1, f"{LEAN}. One hand lifts one big square piece of the dessert out of the dish on a wide metal spatula right up at the lens; the other hand holds the near handle of the dish.", "square piece of the milk dessert on the spatula", f"On the spatula: exactly one {SQ}, trembling softly. Under it {TIN} with the rest of the {CK}, the free place where the piece was.", "Proud, loving smile straight into the lens."), f"lifts out a square of {DES}"),
     (T(2, UP("a wide wooden board with the ingredients") + " with both hands, tilted toward it.", "board with milk, eggs and flour", "On the board, side by side and nothing else: one clear glass bottle of white milk without a label, exactly four brown eggs, and one small wooden bowl heaped with white flour.", "Warm, nostalgic, secret-sharing look straight into the lens."), "holds up milk, eggs and flour"),
     (T(3, BEHIND(PT) + f". One hand dips {FLM} into the milk right up at the lens, held firmly in the fingers and already touching the milk, nothing is in the air; the other hand holds the handle of the saucepan.", "saucepan of milk", f"In the saucepan: white milk, a little steam, {FLL} floating on it. Nothing else."), f"warms the milk with sugar and {FLM}"),
     (T(4, f"{LEAN}. One hand pours warm milk from a small steel saucepan through one fine metal sieve right up at the lens; the other hand holds the sieve by its handle over a clear glass jug.", "sieve and the glass jug", f"In the sieve: {FLL}. In the jug: only clean white milk. " + LIQ("white milk", "small saucepan")), "strains the milk"),
     (INW(5, f"One hand holds half a brown eggshell with one whole round orange yolk in it just above it right at the lens; the other hand holds the other, empty half shell beside it.", "only clear, see-through, runny raw egg white in a shallow pool. There is NO yolk in the bowl, nothing orange or yellow lies in it: the only yolk in the whole picture is the one in the eggshell."), "separates the eggs"),
     (INW(6, f"One hand whisks in it with one metal whisk right up at the lens; {RIMW}.", f"{YB} with a little white flour on top just being whisked in. One whisk."), "whisks the yolks with sugar and flour"),
     (INW(7, f"One hand pours white milk into it from a clear glass jug right up at the lens; {RIMW}.", f"{YB}. " + LIQ("white milk", "glass jug")), "slowly adds the warm milk"),
     (INW(8, f"One hand folds white egg foam into it with one wide spatula right up at the lens; {RIMW}.", f"pale yellow egg yolk cream with big, soft, snow-white clouds of stiff whipped egg white on top, half folded in. One spatula."), "folds in the whipped whites"),
     (T(9, UP(TIN) + " with both hands in thick oven gloves, tilted toward it.", "baking dish of batter", f"In the dish: {BTR}, level and raw, filling it three quarters. No steam."), "the dish is ready for the oven"),
     (noperson(10, OVENV + TIN[0].upper() + TIN[1:] + f", in it the {CK}{ONRACK}." + GLOW, OVENE), "the top turns golden in the oven"),
     (T(11, f"{LEAN} across the kitchen table, behind a wide wooden cutting board that lies flat on the table top. One hand cuts with one long knife right up at the lens; the other hand rests flat on the board beside it.", "wooden board with the dessert", f"On the board: one whole square {CK}, cut into exactly nine equal squares, three rows of three, the knife in the last cut. Cold, firm, no steam. One knife."), "cuts it into squares"),
     (T(12, UP("one square piece of the dessert") + " on the open palm of one hand; his other hand rests on his heart.", "square of the milk dessert", f"On the palm: exactly one {SQ}." + SCALE("square piece"), "Warm, touched, loving smile straight into the lens."), "a square in the palm, hand on the heart")]
    lines = [("g1", 1, f"This is what the {WORD} grandmas made when they had only milk, eggs and flour.", HOOK("square of the dessert", "the spatula lifts the big square piece up out of the dish and brings it right up to the lens, it trembles and wobbles softly, the creamy inside shines"), f"The piece stays whole and lies on the spatula; {NOEAT}. Exactly one piece on the spatula." + STILLV("dish"), None),
     ("g2", 2, f"It's {DES}, an old {WORD} countryside dessert made with simple ingredients.", ZT("milk, eggs and flour"), "Both hands hold the board still; no egg rolls. Exactly four eggs.", None),
     ("g3", 3, f"Start by warming the milk with sugar and {FLM}.", ZT("milk in the saucepan"), "The fingers let go once and the hand is EMPTY from then on; the other hand stays on the handle." + STILLV("saucepan"), None),
     ("g4", 4, "Bring it gently to a simmer, then let it cool and strain it.", ZT("sieve"), "The milk pours slowly in one thin stream through the sieve into the jug; the sieve and the jug stay still.", None),
     ("g5", 5, "In the meantime, separate the eggs.", ZT("yolk in the eggshell"), "A thin clear strand of egg white runs from the shell with the yolk down into the bowl; the one yolk stays whole in its shell until the last frame. No yolk ever lies in the bowl." + STILLV("bowl"), None),
     ("g6", 6, "Then whisk the yolks with sugar and a little flour.", ZT("yolk cream"), "The whisk moves in slow circles; the other hand stays on the rim." + STILLV("bowl"), None),
     ("g7", 7, "Slowly add the warm milk.", ZT("milk in the bowl"), "The milk pours slowly in one thin stream; the other hand stays on the rim." + STILLV("bowl"), None),
     ("g8", 8, "Now whip the whites separately and fold them in gently.", ZT("white egg foam"), "The spatula folds the white foam in slowly, once around; the other hand stays on the rim." + STILLV("bowl"), None),
     ("g9", 9, "Then bake everything low and slow until the top is golden.", ZT("baking dish"), "Both gloved hands hold the dish still.", None),
     ("g10", 11, "Once it's completely cold, it's firm enough to cut into squares.", ZT("squares of the dessert"), "The knife cuts straight down once and stays there; the other hand keeps its place. Exactly nine squares." + STILLV("board"), None),
     ("g11", 12, f"A dessert born in the {WORD} countryside, when people made something special out of whatever they already had at home.", ZT("square of the dessert"), f"The palm stays still, the other hand rests on the heart; {NOEAT}.", None)]
    cs = [("oven", 10, 4, "the top of the dessert slowly turns from pale to deep golden brown; the camera moves clearly closer to it", "One baking dish; no hands, no person; the oven door stays closed.")]
    cues = [("oven", W("g9", "slow"), S("g10", 0.0), 0.3, "jf")]
    pack("milkdessert", f"{DES[0].upper() + DES[1:]}, the old milk dessert", s, lines, cs, cues, f"{WORD},grandmas,only,milk,eggs,flour,{','.join(DES.split())},old,countryside,dessert,simple,sugar,{FLMP},simmer,cool,strain,separate,whisk,yolks,warm,whip,whites,fold,gently,bake,low,slow,golden,cold,firm,squares,special,home",
     ("plate of milk dessert squares", "a white plate", f"On the plate: exactly three pieces, each a {SQ}, covering almost the whole plate, nothing else.", "plate"),
     ("baking dish of milk dessert", TIN, f"In the dish: the whole {CK}, cut into nine squares, nothing else.", "dish"),
     {"g3": (f"{FLM} and the warm milk", f"the {FLM} drops into the steaming milk"), "g4": ("milk running through the sieve", "the milk pours through the sieve into the jug"), "g5": ("yolk in the eggshell", "a clear strand of egg white runs down out of the shell with the yolk"), "g6": ("whisk and the yolk cream", "the whisk circles through the yellow cream"),
      "g7": ("stream of milk", "the milk pours into the yellow cream in one stream"), "g8": ("white foam being folded in", "the spatula folds the white foam into the cream"), "g10": ("knife and the cut squares", "the knife cuts straight down through the dessert")})
    _s = f"milkdessert-{K}"
    near(_s, {2: ("wooden board with milk, eggs and flour", "deep"), 1: ("square piece of the milk dessert", "held"), 3: ("saucepan of milk", "stove: " + HOB), 4: ("sieve over the glass jug", "tall"), **{n: ("mixing bowl", "wide natural") for n in (5, 6, 7, 8)}, 9: ("baking dish", "wide"), 11: ("wooden board with the milk dessert", "table"), 12: ("square piece of the milk dessert", "small"), 13: ("white plate of milk dessert", "wide"), 14: ("baking dish of milk dessert", "wide")})
    sure(_s, {2: "the milk bottle, the four eggs and the bowl of flour are gigantic and right at the lens: the bottle is as tall as the face, each egg as large as an eye with its eyebrow or larger, side by side they fill the lower part from the left edge to the right edge; all of them completely visible, almost no empty wood in front of them."}, every=KEEP)

for _p in out.values(): _p["edit"]["cam"] = "in"

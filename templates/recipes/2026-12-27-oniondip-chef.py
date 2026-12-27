# Recipe file for tools/mkpacks.py: the 2026-12-27 onion dip for the JAPANESE CHEF only (owner 2026-12-27). From 2026-12-27.py, with the squeeze, the "moment after" close-up, the mixing close-up and night light.
# Scripts word for word as the owner sent them 2026-12-26; only the [BLANKS] are filled ("Ikiria" spelled Ikaria). CTA = presets.json cta.
LEAN = "He leans in very close to the camera"
def UP(what): return f"{LEAN} and holds {what} right up at the lens"
def BEHIND(what): return f"{LEAN} behind {what} at the bottom of the frame right against the lens"
def pack(slug, title, shots, lines, cs, cues, serif, dA, dB):
    talk = {}
    for l in lines: talk.setdefault(l[1], []).append(l[2])
    rows = [(f["n"], "talking" if f["n"] in talk else "overlay", " / ".join(talk.get(f["n"], [])) or next(c[0] for c in cs if c[1] == f["n"]),
             G(act), "as in the photo", "as in the photo", "as in the photo", "as in the action") for f, act in shots]
    finish(f"{slug}-{K}", title, [f for f, _ in shots], lines, cs, cues, serif, rows, dA, dB)
NOEAT = "he does not eat it"

# ---------------- SCRIPT 1: ONION DIP ----------------
ING = {"greek-grandma": "dried oregano", "mexican-grandma": "chipotle powder", "korean-chef": "gochugaru", "japanese-chef": "white miso"}[K]
INGV = {"greek-grandma": "dried green oregano", "mexican-grandma": "dark red chipotle powder", "korean-chef": "bright red gochugaru chili flakes", "japanese-chef": "smooth pale white miso paste"}[K]
RAWO = "one large whole raw yellow onion, papery golden-brown skin on"
ROAST = "four whole roasted onions, skins on, dark golden, wrinkled, soft and slumped, sticky caramel juices around them"
TRAY = "a dark metal baking tray"
JAM = "a sweet, glossy, golden-brown roasted onion jam"
OBOWL = "a large clear glass mixing bowl"
DIPR = "a thick, creamy, pale golden onion dip flecked with green chives"
BDISH = "a small round white ceramic baking dish with two small side handles"
DIP = f"{BDISH} of hot onion dip, the cheesy top bubbling, golden and browned in spots, a few green chives on it"
s = [(T(1, UP(RAWO) + " with his right hand; his left hand is raised, palm out, saying no.", "onion", f"In his right hand: {RAWO}. Exactly one onion." + SCALE("onion"), "Playful, refusing look straight into the lens."), "holds a raw onion at the lens, saying no"),
 (T(2, UP(f"{TRAY} with {ROAST}") + " with both hands in folded thick oven gloves, tilted toward it, steam rising.", "tray of roasted onions", f"On the tray: {ROAST}. Exactly four onions." + SCALE("tray")), "holds the tray of four roasted onions"),
 (noperson(3, OVENV + f"{TRAY} with four whole onions, skins on, turning dark golden, the tray only 15 cm from the lens so the four onions fill the bottom two-thirds of the picture edge to edge, no empty rack and no oven floor below the tray{ONRACK}." + GLOW, OVENE), "four whole onions roast in the oven"),
 (T(4, f"{LEAN}. Both hands squeeze one soft roasted onion right up at the lens, its brown skin still on; the soft golden insides are slid only half-way out of the cut end, in one piece, still firmly held by the skin, over {OBOWL} just below.", "squeezed roasted onion", "In his hands: exactly one roasted onion, empty brown skin at one end, soft golden insides half-way out at the other, one single joined piece. The glass bowl below is EMPTY and clean: no onion in it yet.", "Amazed look straight into the lens."), "squeezes the soft onion out of its skin"),
 (T(5, UP("one empty, flat, squeezed-out brown onion skin") + f" with his right hand; his left hand holds {OBOWL} with one soft golden peeled roasted onion in it just below.", "empty onion skin", "In his right hand: one empty brown onion skin. In the bowl: exactly one soft golden peeled roasted onion." + SCALE("onion skin"), "Mischievous, 'wait for it' look straight into the lens."), "holds up the empty onion skin"),
 (T(6, UP(f"a wooden board heaped with {JAM}") + f" with his left hand, tilted toward it; his right hand lifts a heap of the jam on the flat of a chef's knife, the blade pointing away.", "board of onion jam", f"On the board: {JAM}, chopped fine, no skin. One knife."), "lifts the golden onion jam on the knife"),
 (X(7, f"Looking down at soft golden roasted onion on a wooden board: a chef's knife chops it into {JAM}.", "holds the chef's knife", "rests flat on the back of the blade", "FOOD LOCK: only onion, no skin, one knife, one board."), "chops the onion into a jam"),
 (T(8, BEHIND(f"{OBOWL} with {JAM} in it") + ". His right hand tips a small bowl of thick white creme fraiche into it; his left hand steadies the rim.", "mixing bowl", f"In the bowl: {JAM} and thick white creme fraiche falling onto it. No chives, no cheese yet."), "adds creme fraiche to the onions"),
 (X(9, f"Looking straight down into {OBOWL} of {JAM} and white creme fraiche: a big handful of finely chopped green chives falls in.", "drops the chives", "holds the rim of the bowl", "FOOD LOCK: onion jam, creme fraiche, chives; no cheese yet; nothing mixed."), "a handful of chives falls in"),
 (T(10, BEHIND(f"{OBOWL} of onion jam, white creme fraiche, green chives and grated yellow cheese") + f". His right hand tips a teaspoon of {INGV} over the bowl right at the lens; his left hand steadies the rim.", "teaspoon and the bowl", f"In the bowl: golden onion jam, white creme fraiche, green chives, grated cheese, not mixed. On the spoon: {INGV}. One teaspoon."), f"adds a teaspoon of {ING}"),
 (T(11, BEHIND(BDISH) + f". His right hand scoops a big spoonful of {DIPR} into the dish; his left hand holds the edge of the dish.", "baking dish", f"In the dish: {DIPR}, half full and filling, not baked yet. One spoon."), "scoops the dip into the baking dish"),
 (noperson(12, OVENV + f"{BDISH} of onion dip with a cheesy top bubbling and turning golden{ONRACK}." + GLOW, OVENE), "the dip bubbles in the oven"),
 (T(13, UP(DIP) + " with both hands in folded thick oven gloves, tilted toward it, steam rising.", "bubbling onion dip", f"In the dish: {DIP}, whole, nothing dipped yet." + SCALE("dish"), "Delighted, amazed look straight into the lens."), "holds the bubbling dip at the lens"),
 (T(14, f"{LEAN}. His left hand holds {DIP} right up at the lens; his right hand lifts a piece of toasted bread out of it, long strings of melted cheese stretching.", "onion dip and the bread", f"In his left hand: {DIP}. In his right hand: one piece of toasted bread loaded with dip, cheese strings." + SCALE("dish"), "Proud, happy smile straight into the lens."), "lifts a cheesy scoop of dip on bread"),
 (T(15, UP(f"{RAWO}") + " with his right hand and a thick bunch of fresh green chives with his left hand, side by side.", "onion and chives", "In his right hand: one onion. In his left hand: one bunch of green chives." + SCALE("onion"), "Caring, knowing look straight into the lens."), "holds an onion and a bunch of chives"),
 (cutphoto(16, f"The moment just AFTER the onion has slid out: one whole soft, glossy, golden-brown roasted onion, without its skin, already LIES on the bottom of {OBOWL}, slightly slumped, its juicy layers glistening, very large in the lower middle of the frame. Above the bowl, in the upper part of the frame, both hands still pinch ONE brown papery onion skin that is completely EMPTY: thin, flat, wrinkled and collapsed like an empty toothpaste tube. A clear gap of air is between the skin and the onion; nothing hangs from the skin. FOOD LOCK: exactly one flat, collapsed, empty brown skin in his hands, and exactly one golden soft peeled roasted onion in the bowl. The skin is NOT round, NOT full; no second onion, no raw white onion, nothing falling. " + HP("pinches the right side of the empty onion skin", "pinches the left side of the same empty onion skin") + " " + CUT_TAIL), "the empty skin above the golden onion in the bowl"),
 (X(17, f"Looking straight down into {OBOWL} of {DIPR}, thick and creamy with golden onion jam and melting shreds of grated yellow cheese through it: one large metal spoon stirs it all together.", "stirs with the one spoon", "holds the rim of the bowl", "FOOD LOCK: one bowl, one spoon, one even creamy mixture."), "mixes it all together")]
lines = [("o1", 1, f"In {PLACE}, we never eat onions.", ZT("onion"), "His right hand holds the onion still; his left hand makes one small 'no' wave.", None),
 ("o2", 2, "Instead, we roast four whole onions for 90 minutes, skin and all, until they're soft.", SUPER("roasted onions", "tray of soft roasted onions", "the sticky juices bubble around the onions", 1, 2.3), "He holds the tray still; exactly four onions.", None),
 ("o3", 4, "Then squeeze them, and the insides slide right out, like toothpaste from a tube.", ZT("onion"), "Both hands press the skin gently; the soft inside slides out only a little further, in one piece, and stays joined to the skin and in his hands until the last frame. Nothing falls and the bowl stays empty.", None),
 ("o4", 5, "Your neighbour will think you lost your mind, but wait for it.", ZT("empty onion skin"), "His right hand holds the flat empty skin still on its side; his left hand holds the bowl still; nothing falls.", None),
 ("o5", 6, "Chop it until it becomes a sweet golden jam.", ZT("onion jam"), "He holds the board and the knife still.", None),
 ("o6", 8, "Add half a cup of creme fraiche, a big handful of chives,", ZT("bowl"), "His right hand tips the small bowl slowly; the left hand stays on the rim.", None),
 ("o7", 10, f"half a cup of grated cheese, a teaspoon of {ING}, and a pinch of salt, and mix it all together.", ZT("bowl"), "The hand with the teaspoon tips it once, all the miso drops off it into the bowl, and the spoon is EMPTY, bare shiny metal, from then until the last frame; nothing ever comes back on the spoon. The empty spoon leaves through its own side of the picture and does not come back. The other hand stays on the rim.", None),
 ("o8", 11, "Scoop it into a small baking dish, and bake it at 400 for 15 minutes.", ZT("baking dish"), "His right hand scoops slowly; the left hand stays on the dish.", None),
 ("o9", 13, "Look how it bubbles like magic.", ZT("bubbling dip"), "He holds the dish still; the cheese keeps bubbling.", None),
 ("o10", 14, "You just made yourself a hot, cheesy onion dip with no mayo, no flour, and no packet mix.", ZT("cheesy dip"), f"His right hand lifts the bread slowly, the cheese stretching; {NOEAT}.", None),
 ("o11", 15, "Onions help protect your cells, and the chives strengthen your bones.", ZT("onion and the chives"), "He holds both still.", None)]
cs = [("roast", 3, 4, "the onions slowly darken and their juices bubble; the camera holds still", "Exactly four onions; no hands, no person; the oven door stays closed."),
 ("chop", 7, 4, f"the knife chops the soft onion into a golden jam; {ZOOM('onion jam')}", "One knife, one board; the fingers stay away from the edge."),
 ("chives", 9, 4, f"the chives keep falling into the bowl; {ZOOM('bowl')}", "One bowl; only chives fall."),
 ("oven", 12, 4, "the cheesy top bubbles and turns golden; the camera holds still", "One dish; no hands, no person; the oven door stays closed."),
 ("after", 16, 4, "the camera pushes in smoothly and steadily toward the soft golden onion lying in the bowl, which stays still, glistening, a little steam rising from it; his hands hold the flat empty skin almost still above it", "Nothing falls, nothing comes out of the skin, nothing moves in the bowl. The skin stays one flat, closed, EMPTY piece and never tears or opens. Exactly one golden onion in the whole clip; it lies in the bowl from the first frame to the last."),
 ("mix", 17, 4, f"the spoon stirs the thick creamy dip slowly in circles; {ZOOM('bowl')}", "One bowl, one spoon; the spoon stays in the dip and in the same hand; nothing is added.")]
cues = [("roast", W("o2", "minutes"), S("o3", 0.0), 0.3, "jf"), ("chop", W("o5", "until"), S("o6", 0.0), 0.3, "jf"), ("chives", W("o6", "handful"), S("o7", 0.0), 0.3, "jf"), ("oven", W("o8", "bake"), S("o9", 0.0), 0.3, "jf"),
 ("after", W("o3", "like"), S("o4", 0.0), 0.8, "jf"), ("mix", W("o7", "mix"), S("o8", 0.0), 0.3, "jf")]
pack("oniondip", "Roasted onion dip", s, lines, cs, cues, f"{PLACE},onions,roast,four,90,skin,soft,squeeze,toothpaste,neighbour,mind,wait,sweet,golden,jam,creme,fraiche,chives,cheese,{ING.replace(' ', ',')},salt,400,15,bubbles,magic,hot,cheesy,dip,mayo,flour,packet,cells,bones",
 ("dish of onion dip", BDISH, f"In the dish: hot onion dip, golden bubbling cheese on top, a few chives, whole, nothing else.", "dish"),
 ("toast with onion dip", "a small white plate", f"On the plate: two pieces of toasted bread heaped with {DIPR}, melted cheese on top, nothing else.", "plate"))

# Night light in every close-up (PLAYBOOK 2026-12-27, chef close-ups looked like daylight)
NIGHT = " It is night in a minimalist Tokyo omakase restaurant: soft warm low light from a hidden lamp, gentle warm shadows on the counter, no daylight, no window light."
for f in out[f"oniondip-{K}"]["frames"]:
    if "TRUE FIRST-PERSON VIEW" in f["prompt"]:
        f["prompt"] = f["prompt"].replace(f"Only the counter surface shows: {ch['counter']}.", f"Only the counter surface shows: {ch['counter']}." + NIGHT).replace("Soft natural window light.", "Soft warm restaurant light.")
    f["prompt"] = f["prompt"].replace("Beyond the glass door, the kitchen with small warm lights", "Beyond the glass door, a dark Tokyo omakase restaurant kitchen at night with small warm lights")

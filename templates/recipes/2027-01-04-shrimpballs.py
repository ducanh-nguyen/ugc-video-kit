# Recipe file for tools/mkpacks.py: remake of the shrimp cream cheese balls (2026-12-30 script) for Silver Bob (owner 2027-01-02).
# Script word for word as sent 2026-12-29; only the [BLANKS] are filled ([OCCASION] = game day). Zooms, framing and CTA as in 2027-01-04.py.
LEAN = "He leans in very close to the camera"
def UP(what): return f"{LEAN} and holds {what} right up at the lens"
def BEHIND(what): return f"{LEAN} behind {what} at the bottom of the frame right against the lens"
def pack(slug, title, shots, lines, cs, cues, serif, dA, dB, acts):
    lines = ZOOMS(lines, acts); act_ = list(ZACT); talk = {}
    for l in lines: talk.setdefault(l[1], []).append(l[2])
    rows = [(f["n"], "talking" if f["n"] in talk else "overlay", " / ".join(talk.get(f["n"], [])) or next(c[0] for c in cs if c[1] == f["n"]),
             G(act), "as in the photo", "as in the photo", "as in the photo", "as in the action") for f, act in shots]
    finish(f"{slug}-{K}", title, [f for f, _ in shots], lines, cs, cues, serif, rows, dA, dB)
    out[f"{slug}-{K}"]["edit"].update(cam_act=sorted(set(act_)), cam="in")
NOEAT = "he does not eat it"
STILLV = lambda v: f" The {v} stands still from the first frame to the last, as if screwed down: it never lifts, slides, tilts or floats; when the phone comes closer, it only grows in the picture."
FLAV, FLAVV, SPOUSE, OCC = "wasabi", "a small mound of pale green wasabi paste", "wife" if ch["g"] == "m" else "husband", "game day"
BWL = "a large clear glass mixing bowl"
RAWS = "raw peeled shrimp, grey-pink and glossy, no shells, no tails, no heads"
CC = "one whole rectangular block of smooth white cream cheese"
MASH = "a thick, sticky pale pink mash of chopped raw shrimp and white cream cheese with small green onion rings"
RBALL = "small round ball, about 3 cm wide, of pale pink shrimp and cream cheese, coated all around in fine pale grated Parmesan, not baked yet"
BALL = "small round shrimp ball, about 3 cm wide, with a crisp, golden-brown crust of baked Parmesan all around, not breaded, not fried"
INSIDE = "hot, creamy melted white cream cheese with small pieces of cooked pink-and-white shrimp inside, no grey raw shrimp"
TRS = "a dark metal baking tray lined with white parchment"
RB = "the other hand holds the rim of the bowl"
s = [(T(1, BEHIND(BWL) + f". Both his hands together hold two big handfuls of {RAWS}, right up at the lens just above the bowl.", "handfuls of shrimp and the bowl", f"In his hands: two generous handfuls of {RAWS}. In the bowl: only {CC}. No onion, no garlic yet.", "Secret-sharing, curious look straight into the lens."), "drops two handfuls of raw shrimp onto the cream cheese"),
 (T(2, BEHIND(f"{BWL} of shrimp and cream cheese") + f". One hand presses a potato masher down into it; {RB}.", "bowl and the masher", f"In the bowl: half-mashed {RAWS} and soft white cream cheese, big pieces of both still visible. One masher. No onion, no garlic yet."), "mashes the shrimp into the cream cheese"),
 (T(3, BEHIND(f"{BWL} of pale pink shrimp and cream cheese mash") + ". His two hands hold a wide rectangular wooden cutting board, one hand at each short end, just above the bowl right up at the lens, starting to tip.", "cutting board and the bowl", f"On the cutting board: exactly three generous heaps side by side with space between them: sliced green onion rings, minced white garlic, and {FLAVV}. In the bowl: pale pink mashed shrimp and cream cheese, nothing green in it yet."), "tips green onion, garlic and the flavour in"),
 (T(4, BEHIND(BWL) + f". One hand presses a potato masher into the mash; {RB}.", "bowl and the masher", f"In the bowl: {MASH}, almost smooth. One masher.", "Playful, slightly guilty smile straight into the lens."), "keeps mashing, with a playful smile"),
 (T(5, UP("one small round ball of the pale pink shrimp mash") + " between the fingertips of one hand; his other hand holds a small plate heaped with fine grated Parmesan right below it.", "shrimp ball and the Parmesan", f"In the fingertips: exactly one smooth raw ball of {MASH}, about 3 cm wide, no Parmesan on it yet. On the plate: only fine pale grated Parmesan." + SCALE("ball")), "puts one raw ball into the Parmesan"),
 (X(6, f"Looking down at a small plate heaped with fine pale grated Parmesan: exactly one {RBALL} lies in it.", "rolls the one ball with the fingertips", "holds the edge of the plate", "COUNT LOCK: exactly one ball on the plate."), "one ball rolls through the Parmesan"),
 (T(7, UP(TRS) + " with both hands, tilted toward it.", "tray of raw shrimp balls", f"On the tray: exactly twelve of these in three rows of four: {RBALL}. All pale, none golden." + SCALE("tray")), "holds the tray of coated raw balls"),
 (noperson(8, OVENV + f"{TRS} with exactly twelve shrimp balls in three rows of four, each a {BALL}{ONRACK}." + GLOW, OVENE), "the balls turn golden in the oven"),
 (T(9, UP("one shrimp ball broken open in two halves") + ", one half in the fingertips of each hand, the melted inside facing the camera, a string of melted cheese between them.", "broken-open shrimp ball", f"In his hands: exactly two halves of one {BALL}; inside: {INSIDE}.", "Amazed 'look at that' look straight into the lens."), "breaks one ball open"),
 (T(10, UP("one whole golden shrimp ball on a small fork") + " with one hand; his other hand holds a small white plate with three more balls just below.", "golden shrimp ball", f"On the fork: exactly one {BALL}. On the plate: exactly three more, the same." + SCALE("shrimp ball"), "Proud, confident look straight into the lens."), "holds one crisp ball on a fork"),
 (T(11, UP("a round wooden serving board of golden shrimp balls") + " with both hands, tilted toward it.", "serving board of shrimp balls", f"On the board: exactly twelve shrimp balls close together, each a {BALL}, a few green onion rings on top." + SCALE("board"), "Cheeky, happy smile straight into the lens."), "holds the party board at the lens")]
lines = [("a1", 1, "Japanese " + ("chefs" if ch["g"] == "m" else "grandmas") + " will never tell you this,", ZT("shrimp"), "Both hands let all the shrimp fall into the bowl once and are EMPTY from then on." + STILLV("bowl"), None),
 ("a2", 2, "but if you mash two handfuls of shrimp into a block of cream cheese, you'll never order popcorn shrimp again.", ZT("bowl"), "One hand works the one masher; the other stays on the rim." + STILLV("bowl"), None),
 ("a3", 3, f"Green onion, garlic, {FLAV}.", ZT("bowl"), "The three heaps slide off the board into the bowl once; the board is EMPTY from then on. Both hands keep holding the board, one at each end." + STILLV("bowl"), None),
 ("a4", 4, f"Keep mashing, my {SPOUSE} says I do this too loud.", ZT("bowl"), "One hand works the one masher; the other stays on the rim." + STILLV("bowl"), None),
 ("a5", 5, "Roll it into little balls, then straight into Parmesan, all the way around.", ZT("shrimp ball"), "Exactly one ball and one plate; the other hand holds the plate still.", None),
 ("a6", 7, "Into the freezer for 15 minutes, then in the oven at 425 for 15 minutes until they're golden.", ZT("tray of shrimp balls"), "He holds the tray still with both hands; exactly twelve balls, three rows of four, none rolls.", None),
 ("a7", 9, "Break one open, look at that.", ZT("melted inside"), f"Each hand keeps its own half; exactly two halves; {NOEAT}.", None),
 ("a8", 10, "Crispy outside, melted inside, no batter, no frying.", ZT("golden shrimp ball"), f"He holds the fork and the plate still; {NOEAT}.", None),
 ("a9", 11, f"Put these out on {OCC} and stand back.", ZT("shrimp balls"), "He holds the board still with both hands; no ball rolls.", None)]
cs = [("roll", 6, 4, f"the fingertips roll the one ball slowly through the Parmesan; {ZOOM('ball')}", "Exactly one ball, one plate."),
 ("oven", 8, 4, f"the Parmesan crust turns golden and sizzles; {ZOOM('golden balls')}", "Exactly twelve balls; no hands, no person; the oven door stays closed.")]
cues = [("roll", W("a5", "Parmesan"), S("a6", 0.0), 0.3, "jf"), ("oven", W("a6", "oven"), S("a7", 0.0), 0.3, "jf")]
pack("shrimpballs", "Crispy shrimp cream cheese balls", s, lines, cs, cues, f"{WORD},never,mash,two,shrimp,cream,cheese,popcorn,onion,garlic,{FLAV},{SPOUSE},loud,balls,Parmesan,freezer,15,oven,425,golden,open,Crispy,melted,batter,frying,game,day",
 ("serving board of shrimp balls", "a round wooden serving board", f"On the board: exactly twelve shrimp balls, each a {BALL}, laid out loosely in a natural round group, not in straight rows, a few green onion rings on top and between them, nothing else.", "board"),
 ("plate of shrimp balls", "a small white plate", f"On the plate: exactly three shrimp balls, each a {BALL}, one of them broken open with {INSIDE}, nothing else.", "plate"),
 {"a1": ("shrimp and the cream cheese", "both hands open and all the shrimp tumble down into the bowl onto the cream cheese"), "a2": ("shrimp and cream cheese under the masher", "the masher presses down into the shrimp and the cream cheese again and again"),
  "a3": ("green onion, garlic and wasabi falling into the bowl", "the board tips and the three heaps slide into the bowl"), "a4": ("pink mash under the masher", "the masher presses down into the mash again and again"),
  "a5": ("ball in the Parmesan", "the fingertips lower the one ball onto the Parmesan and roll it slowly around in it"), "a7": ("melted inside", "the two hands pull the halves slowly apart and the melted white cheese stretches between them")})
_s = f"shrimpballs-{K}"
near(_s, {**{n: ("glass mixing bowl", "wide") for n in (1, 2, 3, 4)}, 5: ("small shrimp ball and the plate of Parmesan", "held"), 7: ("baking tray of shrimp balls", "wide"), 9: ("broken-open shrimp ball", "small"), 10: ("golden shrimp ball on the fork", "small"), 11: ("round serving board of shrimp balls", "wide"), 12: ("serving board of shrimp balls", "wide"), 13: ("white plate of shrimp balls", "wide")})
sure(_s, {1: "both hands full of shrimp are large and in the exact MIDDLE of the picture, right below the free mouth; no shrimp is in the air."}, {}, KEEP)

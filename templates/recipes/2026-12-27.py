# Recipe file for tools/mkpacks.py: the 2026-12-27 batch (onion dip, honey lemon garlic chicken, "Stop calling this ..." one dish per character).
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
ING = {"greek-grandma": "dried oregano", "mexican-grandma": "chipotle powder", "korean-chef": "gochugaru", "japanese-grandma": "white miso"}[K]
INGV = {"greek-grandma": "dried green oregano", "mexican-grandma": "dark red chipotle powder", "korean-chef": "bright red gochugaru chili flakes", "japanese-grandma": "smooth pale white miso paste"}[K]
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
 (T(4, f"{LEAN}. Both hands squeeze one soft roasted onion right up at the lens, its brown skin still on; the soft golden insides slide out of the cut end in one piece and hang over {OBOWL} just below.", "squeezed roasted onion", "In his hands: exactly one roasted onion, empty brown skin at one end, soft golden insides sliding out at the other. In the bowl: soft golden roasted onion.", "Amazed look straight into the lens."), "squeezes the soft onion out of its skin"),
 (T(5, UP("one empty, squeezed-out brown onion skin") + " with his right hand; his left hand holds a small plate with soft golden roasted onion below it.", "empty onion skin", "In his right hand: one empty brown onion skin. On the plate: soft golden roasted onion." + SCALE("onion skin"), "Mischievous, 'wait for it' look straight into the lens."), "holds up the empty onion skin"),
 (T(6, UP(f"a wooden board heaped with {JAM}") + f" with his left hand, tilted toward it; his right hand lifts a heap of the jam on the flat of a chef's knife, the blade pointing away.", "board of onion jam", f"On the board: {JAM}, chopped fine, no skin. One knife."), "lifts the golden onion jam on the knife"),
 (X(7, f"Looking down at soft golden roasted onion on a wooden board: a chef's knife chops it into {JAM}.", "holds the chef's knife", "rests flat on the back of the blade", "FOOD LOCK: only onion, no skin, one knife, one board."), "chops the onion into a jam"),
 (T(8, BEHIND(f"{OBOWL} with {JAM} in it") + ". His right hand tips a small bowl of thick white creme fraiche into it; his left hand steadies the rim.", "mixing bowl", f"In the bowl: {JAM} and thick white creme fraiche falling onto it. No chives, no cheese yet."), "adds creme fraiche to the onions"),
 (X(9, f"Looking straight down into {OBOWL} of {JAM} and white creme fraiche: a big handful of finely chopped green chives falls in.", "drops the chives", "holds the rim of the bowl", "FOOD LOCK: onion jam, creme fraiche, chives; no cheese yet; nothing mixed."), "a handful of chives falls in"),
 (T(10, BEHIND(f"{OBOWL} of onion jam, white creme fraiche, green chives and grated yellow cheese") + f". His right hand tips a teaspoon of {INGV} over the bowl right at the lens; his left hand steadies the rim.", "teaspoon and the bowl", f"In the bowl: golden onion jam, white creme fraiche, green chives, grated cheese, not mixed. On the spoon: {INGV}. One teaspoon."), f"adds a teaspoon of {ING}"),
 (T(11, BEHIND(BDISH) + f". His right hand scoops a big spoonful of {DIPR} into the dish; his left hand holds the edge of the dish.", "baking dish", f"In the dish: {DIPR}, half full and filling, not baked yet. One spoon."), "scoops the dip into the baking dish"),
 (noperson(12, OVENV + f"{BDISH} of onion dip with a cheesy top bubbling and turning golden{ONRACK}." + GLOW, OVENE), "the dip bubbles in the oven"),
 (T(13, UP(DIP) + " with both hands in folded thick oven gloves, tilted toward it, steam rising.", "bubbling onion dip", f"In the dish: {DIP}, whole, nothing dipped yet." + SCALE("dish"), "Delighted, amazed look straight into the lens."), "holds the bubbling dip at the lens"),
 (T(14, f"{LEAN}. His left hand holds {DIP} right up at the lens; his right hand lifts a piece of toasted bread out of it, long strings of melted cheese stretching.", "onion dip and the bread", f"In his left hand: {DIP}. In his right hand: one piece of toasted bread loaded with dip, cheese strings." + SCALE("dish"), "Proud, happy smile straight into the lens."), "lifts a cheesy scoop of dip on bread"),
 (T(15, UP(f"{RAWO}") + " with his right hand and a thick bunch of fresh green chives with his left hand, side by side.", "onion and chives", "In his right hand: one onion. In his left hand: one bunch of green chives." + SCALE("onion"), "Caring, knowing look straight into the lens."), "holds an onion and a bunch of chives")]
lines = [("o1", 1, f"In {PLACE}, we never eat onions.", ZT("onion"), "His right hand holds the onion still; his left hand makes one small 'no' wave.", None),
 ("o2", 2, "Instead, we roast four whole onions for 90 minutes, skin and all, until they're soft.", SUPER("roasted onions", "tray of soft roasted onions", "the sticky juices bubble around the onions", 1, 2.3), "He holds the tray still; exactly four onions.", None),
 ("o3", 4, "Then squeeze them, and the insides slide right out, like toothpaste from a tube.", ZT("onion"), "Both hands squeeze slowly while he talks and the soft inside slides out in one piece.", None),
 ("o4", 5, "Your neighbour will think you lost your mind, but wait for it.", ZT("empty onion skin"), "He holds the skin and the plate still.", None),
 ("o5", 6, "Chop it until it becomes a sweet golden jam.", ZT("onion jam"), "He holds the board and the knife still.", None),
 ("o6", 8, "Add half a cup of creme fraiche, a big handful of chives,", ZT("bowl"), "His right hand tips the small bowl slowly; the left hand stays on the rim.", None),
 ("o7", 10, f"half a cup of grated cheese, a teaspoon of {ING}, and a pinch of salt, and mix it all together.", ZT("bowl"), "His right hand tips the spoon once and then holds it still; the left hand stays on the rim.", None),
 ("o8", 11, "Scoop it into a small baking dish, and bake it at 400 for 15 minutes.", ZT("baking dish"), "His right hand scoops slowly; the left hand stays on the dish.", None),
 ("o9", 13, "Look how it bubbles like magic.", ZT("bubbling dip"), "He holds the dish still; the cheese keeps bubbling.", None),
 ("o10", 14, "You just made yourself a hot, cheesy onion dip with no mayo, no flour, and no packet mix.", ZT("cheesy dip"), f"His right hand lifts the bread slowly, the cheese stretching; {NOEAT}.", None),
 ("o11", 15, "Onions help protect your cells, and the chives strengthen your bones.", ZT("onion and the chives"), "He holds both still.", None)]
cs = [("roast", 3, 4, "the onions slowly darken and their juices bubble; the camera holds still", "Exactly four onions; no hands, no person; the oven door stays closed."),
 ("chop", 7, 4, f"the knife chops the soft onion into a golden jam; {ZOOM('onion jam')}", "One knife, one board; the fingers stay away from the edge."),
 ("chives", 9, 4, f"the chives keep falling into the bowl; {ZOOM('bowl')}", "One bowl; only chives fall."),
 ("oven", 12, 4, "the cheesy top bubbles and turns golden; the camera holds still", "One dish; no hands, no person; the oven door stays closed.")]
cues = [("roast", W("o2", "minutes"), S("o3", 0.0), 0.3, "jf"), ("chop", W("o5", "until"), S("o6", 0.0), 0.3, "jf"), ("chives", W("o6", "handful"), S("o7", 0.0), 0.3, "jf"), ("oven", W("o8", "bake"), S("o9", 0.0), 0.3, "jf")]
pack("oniondip", "Roasted onion dip", s, lines, cs, cues, f"{PLACE},onions,roast,four,90,skin,soft,squeeze,toothpaste,neighbour,mind,wait,sweet,golden,jam,creme,fraiche,chives,cheese,{ING.replace(' ', ',')},salt,400,15,bubbles,magic,hot,cheesy,dip,mayo,flour,packet,cells,bones",
 ("dish of onion dip", BDISH, f"In the dish: hot onion dip, golden bubbling cheese on top, a few chives, whole, nothing else.", "dish"),
 ("toast with onion dip", "a small white plate", f"On the plate: two pieces of toasted bread heaped with {DIPR}, melted cheese on top, nothing else.", "plate"))

# ---------------- SCRIPT 2: HONEY LEMON GARLIC CHICKEN ----------------
S1, S2, SP, SPV, SIDE, BEN, SAUC = {
 "greek-grandma": ("Dijon mustard", "white wine vinegar", "oregano", "dried green oregano", "lemon rice", "antioxidants that help protect your cells", "glossy golden honey-mustard sauce with green oregano flecks"),
 "mexican-grandma": ("chipotle adobo sauce", "Worcestershire sauce", "cumin", "ground brown cumin", "cilantro rice", "a little iron for your energy", "glossy deep red-brown honey chipotle sauce"),
 "korean-chef": ("soy sauce", "gochujang", "gochugaru", "bright red gochugaru chili flakes", "steamed rice", "a little vitamin A for your eyes", "glossy deep red honey gochujang sauce"),
 "japanese-grandma": ("soy sauce", "mirin", "ginger", "freshly grated pale ginger", "steamed rice", "a calmer stomach", "glossy amber-brown honey soy sauce")}[K]
PAN = "a wide black cast iron pan"
CTH = "four normal bone-in chicken thighs, skin on"
CRISP = "four normal bone-in chicken thighs with crackly, deep golden-brown crispy skin"
GLAZ = f"four normal bone-in chicken thighs with crispy golden-brown skin, coated in {SAUC}"
SERVE = f"a bowl of {SIDE} with two sliced glazed chicken thighs on top, crispy golden skin, {SAUC} running down"
s = [(T(1, f"{LEAN}. His left hand holds a large plate with {GLAZ} right up at the lens; his right hand taps the crackly skin of the top one with a fork.", "crispy glazed chicken", f"On the plate: {GLAZ}. Exactly four thighs. One fork." + SCALE("plate"), "Proud, inviting smile straight into the lens."), "taps the crispy chicken skin at the lens"),
 (T(2, f"{LEAN}. His right hand lifts one raw chicken thigh, skin on, fully coated in white cornstarch, right up at the lens, shaking the powder off; his left hand holds the rim of a wide white bowl of cornstarch below.", "cornstarch-coated chicken thigh", "In his right hand: one raw chicken thigh coated in white cornstarch. In the bowl: white cornstarch and three coated thighs."), "shakes the cornstarch off a chicken thigh"),
 (X(3, f"Looking down at {CTH}, raw, on a wooden board: salt and black pepper fall on them.", "sprinkles salt and black pepper", "holds the edge of the board", "COUNT LOCK: exactly four raw thighs; no cornstarch yet."), "seasons the raw thighs"),
 (T(4, BEHIND(f"{PAN} on the stove") + ". His right hand lays the last chicken thigh into the hot pan with metal tongs, skin side down; his left hand holds the pan's handle.", "pan of chicken", "In the pan: exactly four raw pink chicken thighs in total, turned upside down: facing the camera is the raw, smooth, deep-pink MEAT side of each thigh, with the thin thigh bone running through the middle of the pink meat and a light dusting of cornstarch; the skin is underneath, only a thin pale rim of it peeks out along the edges, sizzling in the hot oil. One pair of tongs."), "lays the chicken in the pan skin side down"),
 (T(5, BEHIND(f"{PAN} on the stove") + ". His right hand holds one flipped chicken thigh in metal tongs right up at the lens, its skin crackly and deep golden; his left hand holds the pan's handle.", "crispy skin and the pan", "In the tongs: one chicken thigh with deep golden crispy skin. In the pan: exactly three more, skin side up, golden. No sauce yet."), "flips the chicken, showing the crispy skin"),
 (T(6, BEHIND(f"{PAN} on the stove") + f" with foaming melted butter and minced garlic. His right hand pours {S1} into it from a small white bowl; his left hand holds the pan's handle.", "pan of butter and garlic", f"In the pan: melted butter, minced garlic, {S1} going in. No chicken in the pan."), f"adds {S1} to the garlic butter"),
 (X(7, f"Looking straight down into {PAN} of garlic butter sauce: a thick golden stream of honey runs into it from a small glass jar.", "tips the honey jar", "holds the pan's handle", LIQ("golden honey", "jar")), "honey runs into the sauce"),
 (T(8, f"{LEAN}. His left hand holds one whole lemon and his right hand rubs it on a metal hand grater held right up at the lens, yellow zest falling into the {PAN[2:]} just below.", "lemon and grater", f"In his hands: one lemon and one metal grater. In the pan: {SAUC}, still thin. No chicken in the pan." + SCALE("lemon")), "grates lemon zest over the sauce"),
 (T(9, BEHIND(f"{PAN} on the stove") + f" of {SAUC}. His right hand lifts a big spoon right up at the lens, the thick sauce dripping slowly off it; his left hand holds the pan's handle.", "spoon of thick sauce", f"In the pan and on the spoon: {SAUC}, thick and bubbling. No chicken in the pan. One spoon."), "lifts a spoon of thick glossy sauce"),
 (T(10, BEHIND(f"{PAN} on the stove with {GLAZ}") + ". His right hand spoons the sauce over the chicken; his left hand holds the pan's handle.", "pan of glazed chicken", f"In the pan: {GLAZ}. Exactly four. One spoon."), "bastes the chicken with the sauce"),
 (T(11, UP(SERVE) + " with both hands, tilted toward it.", "bowl of chicken and rice", f"In the bowl: {SERVE}." + SCALE("bowl"), "Delighted look straight into the lens."), "holds the bowl of chicken and rice"),
 (T(12, UP(f"a small wooden bowl heaped with {SPV}") + " with his left hand, tilted toward it; his right fingertips hold a pinch of it above the bowl.", f"bowl of {SP}", f"In the bowl: {SPV}, nothing else." + SCALE("bowl"), "Caring, knowing look straight into the lens."), f"holds a bowl of {SP} at the lens")]
lines = [("h1", 1, f"In {PLACE}, this is the crispiest honey lemon garlic chicken and it only takes 20 minutes.", SUPER("crispy chicken", "crackly glazed skin", "the sauce glistens on the crispy skin", 1.5, 3), f"His right hand taps the skin with the fork; {NOEAT}.", None),
 ("h2", 2, "Season chicken thighs with salt and pepper, coat them in cornstarch and shake off the excess.", ZT("coated chicken"), "His right hand shakes the thigh gently, powder falling; the left hand stays on the rim.", None),
 ("h3", 4, "Put them in the pan, skin side down.", ZT("pan"), "His right hand lays the thigh down slowly; the left hand stays on the handle.", None),
 ("h4", 5, "Once the skin is crispy, flip them and cook for another six minutes.", ZT("crispy skin"), "His right hand turns the thigh slowly toward the lens; the left hand stays on the handle.", None),
 ("h5", 6, f"Then melt some butter and add garlic, {S1}, {S2}, honey,", ZT("pan"), "His right hand pours slowly; the left hand stays on the handle.", None),
 ("h6", 8, f"{SP}, lemon zest, lemon juice, and black pepper.", ZT("lemon"), "He keeps grating the lemon slowly.", None),
 ("h7", 9, "Cook the sauce until it thickens.", ZT("thick sauce"), "The sauce drips slowly off the spoon; the left hand stays on the handle.", None),
 ("h8", 10, "Then put the chicken back and baste it with the sauce.", ZT("glazed chicken"), "His right hand spoons the sauce over slowly; the left hand stays on the handle.", None),
 ("h9", 11, f"Serve it over {SIDE}. So crispy.", ZT("chicken"), "He holds the bowl still with both hands.", None),
 ("h10", 12, f"The {SP} gives you {BEN}.", ZT(f"{SP}"), "The pinch falls slowly back into the bowl.", None)]
cs = [("season", 3, 4, f"salt and pepper fall on the chicken; {ZOOM('chicken')}", "Exactly four thighs, one board."),
 ("honey", 7, 4, f"the honey keeps running into the sauce; {ZOOM('pan')}", "One honey jar, one pan; no chicken.")]
cues = [("season", S("h2", 0.0), W("h2", "coat"), 0.3, "jf"), ("honey", W("h5", "honey"), S("h6", 0.0), 0.3, "jf")]
pack("honeychicken", "Honey lemon garlic chicken", s, lines, cs, cues, f"{PLACE},crispiest,honey,lemon,garlic,chicken,20,salt,pepper,cornstarch,pan,skin,crispy,flip,six,butter,{S1.replace(' ', ',')},{S2.replace(' ', ',')},{SP},zest,juice,thickens,baste,{SIDE.replace(' ', ',')},{BEN.split()[-1]}",
 ("plate of glazed chicken", "a large plate", f"On the plate: {GLAZ}, two lemon slices, nothing else.", "plate"),
 ("bowl of chicken and rice", "a small bowl", f"In the bowl: {SERVE}, nothing else.", "bowl"))

# ---------------- SCRIPT 3: "STOP CALLING THIS ..." (one dish per character) ----------------
D = {
"greek-grandma": dict(slug="tiramisu", title="Real tiramisu", serif="tiramisu,cake,Ikaria,Savoyardi,Whipped,cream,Mascarpone,egg,yolks,sugar,Liquor,strong,espresso,Soggy,One,second,secret,night,fridge",
 wrong="a tall slice of brown layered sponge cake with thick white whipped cream piped on top", wh="cake slice",
 real="a square slice of real tiramisu, soft ladyfinger layers soaked with coffee, thick pale yellow mascarpone cream, dark cocoa on top", rh="tiramisu", vessel="a small white plate",
 l=["Stop calling this tiramisu! It's a cake!", "This is tiramisu from Ikaria.", "Savoyardi, not cake.", "Whipped cream? No. Mascarpone, egg yolks, sugar. That's it.", "Liquor? No. Just strong espresso.", "Soggy? No. One second in the coffee. One.", "The secret? One night in the fridge."],
 p3=(UP("three dry, sugar-dusted golden Savoyardi ladyfinger biscuits") + " fanned out in his right hand.", "ladyfingers", "In his right hand: exactly three dry ladyfingers.", "He holds the three biscuits still."),
 p4=(BEHIND("a large clear glass bowl of thick, smooth, pale yellow mascarpone cream") + ". His right hand lifts a whisk with a thick peak of the cream right up at the lens; his left hand holds the rim.", "bowl of mascarpone cream", "In the bowl and on the whisk: thick pale yellow mascarpone cream. One whisk.", "The cream slowly slides off the whisk; the left hand stays on the rim."),
 p5=(f"{LEAN}. His right hand pours black espresso from a small metal moka pot into a wide shallow white bowl that his left hand holds right up at the lens.", "bowl of espresso", "In the bowl: black espresso, nothing else. " + LIQ("black espresso", "moka pot"), "His right hand pours slowly; the left hand holds the bowl still."),
 p6=(f"{LEAN}. His right hand holds one ladyfinger right at the lens, just lifted out of the coffee, its lower half brown and dripping, still firm and straight; his left hand holds a wide shallow white bowl of black espresso below it.", "dipped ladyfinger", "In his right hand: exactly one ladyfinger, firm, coffee dripping. In the bowl: black espresso.", "One drop of coffee falls; the biscuit stays whole and straight."),
 p7=(UP("a clear glass dish of whole layered tiramisu, dark cocoa on top, cold mist on the glass") + " with both hands in front of the open fridge.", "dish of tiramisu", "In the dish: whole tiramisu, not cut, dark cocoa on top.", "He holds the dish still."),
 x8=("Looking straight down at a clear glass dish of pale yellow mascarpone cream: dark cocoa powder falls on it from a small metal sieve and covers it.", "taps the small sieve", "holds the edge of the dish", "FOOD LOCK: one dish, one sieve, smooth cream, dark cocoa.", "cocoa powder falls over the cream", "dish", ("d3", 3)),
 A=("dish of tiramisu", "a clear glass dish", "In the dish: whole layered tiramisu with dark cocoa on top, nothing else.", "dish")),
"korean-chef": dict(slug="kimchi", title="Real kimchi", serif="kimchi,salad,Korea,Fermented,cabbage,Vinegar,Garlic,ginger,fish,sauce,Sriracha,Korean,chili,flakes,Watery,Two,hours,salt,secret,night,counter",
 wrong="a glass bowl of raw shredded white cabbage and carrot salad in thin watery orange dressing", wh="cabbage salad",
 real="deep red fermented napa cabbage kimchi, whole folded leaves coated in thick chili paste, glossy and juicy", rh="kimchi", vessel="a small dark ceramic bowl",
 l=["Stop calling this kimchi! It's a salad!", "This is kimchi from Korea.", "Fermented cabbage, not salad.", "Vinegar? No. Garlic, ginger, fish sauce. That's it.", "Sriracha? No. Just Korean chili flakes.", "Watery? No. Two hours in the salt. Two.", "The secret? One night on the counter."],
 p3=(f"{LEAN}. His right hand lifts one long whole leaf of deep red fermented kimchi right up at the lens with metal chopsticks; his left hand holds a small dark bowl of kimchi below it.", "kimchi leaf", "In the chopsticks: one long red kimchi leaf. In the bowl: red kimchi.", "The leaf hangs and drips slowly; the chopsticks stay in the same hand."),
 p4=(UP("a wooden board with a heap of peeled garlic cloves, one knob of fresh ginger and a small white bowl of amber fish sauce") + " with both hands, tilted a little toward it.", "board of garlic, ginger and fish sauce", "On the board: peeled garlic cloves, one knob of ginger, one small bowl of amber fish sauce, nothing else.", "He holds the board still."),
 p5=(UP("a wooden bowl heaped with bright red gochugaru chili flakes") + " with his left hand, tilted toward it; a few flakes fall from his right fingertips back into the bowl.", "bowl of chili flakes", "In the bowl: bright red Korean chili flakes, nothing else.", "The flakes keep falling slowly from his fingertips."),
 p6=(f"{LEAN}. Both hands open the leaves of one half of a raw napa cabbage right up at the lens, coarse white salt between the pale green leaves, a wide metal bowl below.", "salted cabbage", "In his hands: one half of a raw napa cabbage, coarse salt between the leaves. No chili yet.", "He holds the leaves open; a little salt falls."),
 p7=(UP("a large clear glass jar packed full of deep red kimchi, small bubbles between the leaves, lid on") + " with both hands.", "jar of kimchi", "In the jar: red kimchi packed tight, tiny bubbles. One lid, closed.", "He holds the jar still."),
 x8=("Looking straight down into a wide metal bowl: a gloved hand rubs thick red chili paste over the pale leaves of a salted napa cabbage half.", "wears a clear kitchen glove and rubs the red paste over the leaves", "wears a clear kitchen glove and holds the cabbage", "FOOD LOCK: one cabbage half, one bowl, thick red paste.", "the gloved hand spreads the red paste over the leaves", "cabbage", ("d5", 5)),
 A=("jar of kimchi", "a large clear glass jar", "In the jar: deep red kimchi packed tight, nothing else.", "jar")),
"mexican-grandma": dict(slug="tacos", title="Real tacos", serif="taco,chip,Mexico,Corn,tortilla,Ground,beef,Grilled,steak,onion,cilantro,Sour,cream,fresh,salsa,Soggy,One,minute,hot,pan,secret,hour,lime",
 wrong="one hard yellow U-shaped taco shell filled with ground beef, shredded lettuce, yellow cheese and sour cream", wh="hard shell taco",
 real="two small soft corn tortilla tacos filled with chopped charred grilled steak, white onion and green cilantro", rh="tacos", vessel="a small clay plate",
 l=["Stop calling this a taco! It's a chip!", "This is a taco from Mexico.", "Corn tortilla, not a chip.", "Ground beef? No. Grilled steak, onion, cilantro. That's it.", "Sour cream? No. Just fresh salsa.", "Soggy? No. One minute in a hot pan. One.", "The secret? One hour in the lime."],
 p3=(UP("one soft, warm, round corn tortilla") + " with both hands, folding it gently in half so it bends without cracking.", "corn tortilla", "In his hands: exactly one soft corn tortilla with light brown spots.", "He folds it slowly and opens it again; it never cracks."),
 p4=(UP("a wooden board heaped with chopped charred grilled steak, a small heap of diced white onion and a small heap of chopped green cilantro") + " with both hands, tilted toward it.", "board of grilled steak", "On the board: chopped grilled steak, diced white onion, chopped cilantro, nothing else.", "He holds the board still; steam rises."),
 p5=(f"{LEAN}. His left hand holds one soft corn taco of grilled steak, onion and cilantro right up at the lens; his right hand drips chunky fresh red salsa onto it from a small spoon.", "taco and the salsa", "In his left hand: exactly one soft steak taco. On the spoon: chunky fresh red salsa.", "The salsa drips slowly onto the taco."),
 p6=(BEHIND("a flat black cast iron comal on the stove") + ". His right hand lifts one corn tortilla off the hot comal with metal tongs right up at the lens, puffed, light brown spots; his left hand holds the handle.", "hot corn tortilla", "In the tongs: one corn tortilla. On the comal: exactly one more tortilla.", "He holds the tortilla still in the tongs; steam rises."),
 p7=(f"{LEAN}. His right hand squeezes one lime half right up at the lens, juice dripping onto raw skirt steak in a wide clear glass dish that his left hand holds just below.", "lime half and the steak", "In his right hand: one lime half. In the dish: raw red skirt steak in lime juice.", "His right hand squeezes slowly; the left hand holds the dish still."),
 x8=("Looking down at a flat black cast iron grill pan on the stove: one piece of skirt steak sears on it, dark char marks, smoke rising.", "turns the steak with metal tongs", "holds the pan's handle", "FOOD LOCK: one piece of steak, one pan, one pair of tongs.", "the steak sizzles and smokes", "steak", ("d4", 4)),
 A=("plate of steak tacos", "a clay plate", "On the plate: exactly three soft corn tortilla tacos with chopped grilled steak, white onion and cilantro, one lime wedge, nothing else.", "plate")),
"japanese-grandma": dict(slug="sushi", title="Real sushi", serif="sushi,burrito,Japan,Nigiri,Cream,cheese,Fresh,fish,rice,vinegar,Spicy,mayo,good,soy,sauce,Soaked,One,dip,side,secret,Thirty,minutes,soaking",
 wrong="one huge fat sushi roll as big as a burrito, stuffed with cream cheese, covered in orange spicy mayo", wh="giant roll",
 real="four pieces of nigiri, small hand-pressed ovals of white rice each with one glossy slice of fresh fish on top, two salmon and two tuna", rh="nigiri", vessel="a small wooden board",
 l=["Stop calling this sushi! It's a burrito!", "This is sushi from Japan.", "Nigiri, not a burrito.", "Cream cheese? No. Fresh fish, rice, vinegar. That's it.", "Spicy mayo? No. Just good soy sauce.", "Soaked? No. One dip, fish side down. One.", "The secret? Thirty minutes soaking the rice."],
 p3=(UP("one piece of salmon nigiri") + " between the thumb and two fingertips of his right hand.", "salmon nigiri", "In his right hand: exactly one piece of salmon nigiri.", "He holds the nigiri still."),
 p4=(UP("a wooden board with one glossy block of fresh red tuna, one block of fresh orange salmon, a small bowl of white rice and a small glass bottle of clear rice vinegar") + " with both hands, tilted a little toward it.", "board of fresh fish and rice", "On the board: one block of tuna, one block of salmon, one bowl of white rice, one small bottle of rice vinegar with its real label, nothing else.", "He holds the board still."),
 p5=(f"{LEAN}. His right hand pours dark soy sauce from a small ceramic jug into a tiny white dish that his left hand holds right up at the lens.", "dish of soy sauce", "In the dish: dark soy sauce, nothing else. " + LIQ("dark soy sauce", "ceramic jug"), "His right hand pours a thin stream; the left hand holds the dish still."),
 p6=(f"{LEAN}. His right hand holds one piece of tuna nigiri upside down, fish side down, just touching the soy sauce in a tiny white dish that his left hand holds right up at the lens.", "nigiri and the soy sauce", "In his right hand: exactly one tuna nigiri, fish side down, the rice on top and dry. In the dish: a little soy sauce.", "He dips the fish once and lifts it; the rice stays dry and whole."),
 p7=(UP("a clear glass bowl of white rice soaking in clear water") + " with both hands, tilted a little toward it.", "bowl of soaking rice", "In the bowl: raw white rice grains under clear water, nothing else.", "He holds the bowl still; the water moves a little."),
 x8=("Looking down at two hands pressing a small oval of white sushi rice, one glossy slice of salmon laid on it.", "presses the salmon gently with two fingertips", "holds the oval of rice in the palm", "FOOD LOCK: exactly one piece of nigiri being made; one slice of salmon.", "two fingertips press the salmon onto the rice", "nigiri", ("d3", 3)),
 A=("board of nigiri", "a wooden board", "On the board: exactly six pieces of nigiri in one row, three salmon and three tuna, nothing else.", "board"))}[K]
REALUP = f"{D['vessel']} with {D['real']}"
NOF = "Convinced, serious look straight into the lens."
s = [(T(1, UP(D["wrong"]) + " with his left hand; his right index finger points at it.", D["wh"], f"In his left hand: {D['wrong']}. Nothing else." + SCALE(D["wh"]), "Playfully outraged look straight into the lens."), f"points at the wrong one: {D['wh']}"),
 (T(2, UP(REALUP) + " with both hands, tilted toward it.", D["rh"], f"On it: {D['real']}. Nothing else." + SCALE(D["rh"]), "Proud smile straight into the lens."), f"holds the real {D['rh']} at the lens")]
s += [(T(n, D[f"p{n}"][0], D[f"p{n}"][1], D[f"p{n}"][2] + ("" if "LIQUID" in D[f"p{n}"][2] else SCALE(D[f"p{n}"][1])), NOF), f"shows the {D[f'p{n}'][1]}") for n in range(3, 8)]
x = D["x8"]
s.append((X(8, x[0], x[1], x[2], x[3]), x[4]))
mot = ["His right finger points once; the left hand holds it still.", f"He holds it still; {NOEAT}."] + [D[f"p{n}"][3] for n in range(3, 8)]
lines = [(f"d{i+1}", i + 1, t, SUPER(D["rh"], D["vessel"][2:] + f" of {D['rh']}", "it stays whole and glistens", 0.6, 2) if i == 1 else ZT(D["wh"] if i == 0 else D[f"p{i+1}"][1]), mot[i], None) for i, t in enumerate(D["l"])]
cs = [("close", 8, 4, f"{x[4]}; {ZOOM(x[5])}", x[3])]
CW = {"greek-grandma": ("not", S("d4", 0.0)), "korean-chef": ("Just", S("d6", 0.0)), "mexican-grandma": ("Grilled", W("d4", "onion")), "japanese-grandma": ("not", S("d4", 0.0))}[K]
cues = [("close", W(x[6][0], CW[0]), CW[1], 0.3, "jf")]
pack(D["slug"], D["title"], s, lines, cs, cues, D["serif"], D["A"], (D["rh"], D["vessel"], f"On it: {D['real']}, nothing else.", D["vessel"].split()[-1]))

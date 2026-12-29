# Recipe file for tools/mkpacks.py: the 2026-12-30 food batch (shrimp cream cheese balls, spaghetti lo mein, one-egg mug flan).
# Scripts word for word as the owner sent them 2026-12-29; only the [BLANKS] are filled. CTA = presets.json cta.
LEAN = "He leans in very close to the camera"
def UP(what): return f"{LEAN} and holds {what} right up at the lens"
def BEHIND(what): return f"{LEAN} behind {what} at the bottom of the frame right against the lens"
NIGHT = " PLACE AND TIME: the same Tokyo omakase restaurant at night, warm low light on the pale cypress counter, no daylight." if K == "japanese-chef" else ""
def XX(n, comp, right, left, food): return X(n, comp, right, left, food + NIGHT)
def pack(slug, title, shots, lines, cs, cues, serif, dA, dB):
    talk = {}
    for l in lines: talk.setdefault(l[1], []).append(l[2])
    rows = [(f["n"], "talking" if f["n"] in talk else "overlay", " / ".join(talk.get(f["n"], [])) or next(c[0] for c in cs if c[1] == f["n"]),
             G(act), "as in the photo", "as in the photo", "as in the photo", "as in the action") for f, act in shots]
    finish(f"{slug}-{K}", title, [f for f, _ in shots], lines, cs, cues, serif, rows, dA, dB)
NOEAT = "he does not eat it"
FILL_ = {  # shrimp flavour, how it looks, spouse, noodle twist (words), how the twist looks, its container
 "japanese-chef": ("wasabi", "a small mound of pale green wasabi paste", "wife", "a little grated ginger", "finely grated pale yellow fresh ginger", "a teaspoon"),
 "japanese-grandma": ("wasabi", "a small mound of pale green wasabi paste", "husband", "a little grated ginger", "finely grated pale yellow fresh ginger", "a teaspoon"),
 "mexican-grandma": ("chipotle", "a small mound of dark red chopped chipotle in sauce", "husband", "a spoon of chipotle", "dark red chopped chipotle in sauce", "a teaspoon"),
 "greek-grandma": ("dill", "a small mound of chopped fresh green dill", "husband", "a little lemon zest", "finely grated bright yellow lemon zest", "a teaspoon")}[K]
FLAV, FLAVV, SPOUSE, TWIST, TWISTV, TWISTC = FILL_
HOB = {"japanese-chef": "a sleek modern black gas hob built into the pale cypress counter", "japanese-grandma": "a simple old Japanese table-top gas stove with a black iron grate on the dark wooden worktop", "mexican-grandma": "an old white enamel gas stove with black iron grates", "greek-grandma": "an old white enamel gas stove with black iron grates"}[K]
def STOVE(v): return f" STOVE LOCK (owner note 2026-12-28, overrides the framing above): this is real cooking on a stove. The {v} stands on the black iron grate of {HOB}, over a LIT burner: small bright blue gas flames are clearly visible under its front rim. The stove top shows on the left, on the right and in a strip in front of the {v}, the bottom 10 percent of the picture. The {v} never stands on wood, on a counter or on a table. It is still very large, as wide as the picture."
def onstove(f, v):
    f["prompt"] = f["prompt"].replace("is cut off by the bottom edge and both side edges,", "is cut off by both side edges, a narrow strip of the lit stove stays visible under its front rim,") + G(props(STOVE(v)))
    return f

# ---------------- SCRIPT 1: SHRIMP CREAM CHEESE BALLS ----------------
BWL = "a large clear glass mixing bowl"
RAWS = "raw peeled shrimp, grey-pink and glossy, no shells, no tails, no heads"
CC = "one whole rectangular block of smooth white cream cheese"
MASH = f"a thick, sticky pale pink mash of chopped raw shrimp and white cream cheese with small green onion rings"
RBALL = "small round ball, about 3 cm wide, of pale pink shrimp and cream cheese, coated all around in fine pale grated Parmesan, not baked yet"
BALL = "small round shrimp ball, about 3 cm wide, with a crisp, golden-brown crust of baked Parmesan all around, not breaded, not fried"
INSIDE = "hot, creamy melted white cream cheese with small pieces of cooked pink-and-white shrimp inside, no grey raw shrimp"
TRS = "a dark metal baking tray lined with white parchment"
s = [(T(1, BEHIND(f"{BWL}") + f". Both his hands together hold two big handfuls of {RAWS}, right up at the lens just above the bowl.", "handfuls of shrimp and the bowl", f"In his hands: two generous handfuls of {RAWS}. In the bowl: only {CC}. No onion, no garlic yet." + SCALE("shrimp"), "Secret-sharing, curious look straight into the lens."), "holds two handfuls of raw shrimp over the cream cheese"),
 (T(2, BEHIND(f"{BWL} of shrimp and cream cheese") + ". His right hand presses a potato masher down into it; his left hand holds the rim of the bowl.", "bowl and the masher", f"In the bowl: half-mashed {RAWS} and soft white cream cheese, big pieces of both still visible. One masher. No onion, no garlic yet."), "mashes the shrimp into the cream cheese"),
 (T(3, BEHIND(f"{BWL} of pale pink shrimp and cream cheese mash") + ". His right hand tips a small wooden board over it right up at the lens; his left hand holds the rim of the bowl.", "small board and the bowl", f"On the small board: exactly three small heaps side by side: sliced green onion rings, minced white garlic, and {FLAVV}. In the bowl: pale pink mashed shrimp and cream cheese, nothing green in it yet."), "tips green onion, garlic and the flavour in"),
 (T(4, BEHIND(f"{BWL}") + ". His right hand presses a potato masher into the mash; his left hand holds the rim of the bowl.", "bowl and the masher", f"In the bowl: {MASH}, almost smooth. One masher.", "Playful, slightly guilty smile straight into the lens."), "keeps mashing, with a playful smile"),
 (T(5, UP("one small round ball of the pale pink shrimp mash") + " between the fingertips of his right hand; his left hand holds a small plate heaped with fine grated Parmesan just below it.", "shrimp ball and the Parmesan", f"In his right hand: exactly one smooth raw ball of {MASH}, about 3 cm wide, no Parmesan on it yet. On the plate: only fine pale grated Parmesan." + SCALE("ball")), "holds a raw ball over the Parmesan"),
 (XX(6, f"Looking down at a small plate heaped with fine pale grated Parmesan: exactly one {RBALL} lies in it.", "rolls the one ball with the fingertips", "holds the edge of the plate", "COUNT LOCK: exactly one ball on the plate."), "one ball rolls through the Parmesan"),
 (T(7, UP(f"{TRS}") + " with both hands, tilted toward it.", "tray of raw shrimp balls", f"On the tray: exactly twelve of these in three rows of four: {RBALL}. All pale, none golden." + SCALE("tray")), "holds the tray of coated raw balls"),
 (noperson(8, OVENV + f"{TRS} with exactly twelve shrimp balls in three rows of four, each a {BALL}{ONRACK}." + GLOW, OVENE), "the balls turn golden in the oven"),
 (T(9, UP("one shrimp ball broken open in two halves") + ", one half in the fingertips of each hand, the melted inside facing the camera, a string of melted cheese between them.", "broken-open shrimp ball", f"In his hands: exactly two halves of one {BALL}; inside: {INSIDE}." + SCALE("shrimp ball"), "Amazed 'look at that' look straight into the lens."), "breaks one ball open"),
 (T(10, UP(f"one whole golden shrimp ball on a small fork") + " with his right hand; his left hand holds a small white plate with three more balls just below.", "golden shrimp ball", f"On the fork: exactly one {BALL}. On the plate: exactly three more, the same." + SCALE("shrimp ball"), "Proud, confident look straight into the lens."), "holds one crisp ball on a fork"),
 (T(11, UP("a round wooden serving board of golden shrimp balls") + " with both hands, tilted toward it.", "serving board of shrimp balls", f"On the board: exactly twelve shrimp balls close together, each a {BALL}, a few green onion rings on top." + SCALE("board"), "Cheeky, festive smile straight into the lens."), "holds the party board at the lens")]
lines = [("a1", 1, {"japanese-chef": "Japanese chefs", "japanese-grandma": "Japanese grandmas", "mexican-grandma": "Mexican grandmas", "greek-grandma": "Greek grandmas"}[K] + " will never tell you this,", ZT("shrimp"), "Both hands keep holding the shrimp above the bowl; nothing falls.", None),
 ("a2", 2, "but if you mash two handfuls of shrimp into a block of cream cheese, you'll never order popcorn shrimp again.", SUPER("shrimp and the cream cheese", "glass bowl", "the masher presses slowly down into the shrimp and cream cheese", 1.5, 3.5), "The camera pushes into the shrimp and cream cheese. One hand works the one masher; the other stays on the rim.", None),
 ("a3", 3, f"Green onion, garlic, {FLAV}.", ZT("bowl"), "The three heaps slide off the board into the bowl once; the board is EMPTY from then on. The other hand stays on the rim.", None),
 ("a4", 4, f"Keep mashing, my {SPOUSE} says I do this too loud.", ZT("bowl"), "One hand presses the masher down again and again; the other stays on the rim. One masher.", None),
 ("a5", 5, "Roll it into little balls, then straight into Parmesan, all the way around.", ZT("shrimp ball"), "He holds the one ball and the plate still.", None),
 ("a6", 7, "Into the freezer for 15 minutes, then in the oven at 425 for 15 minutes until they're golden.", ZT("tray of shrimp balls"), "He holds the tray still with both hands; exactly twelve balls, three rows of four, none rolls.", None),
 ("a7", 9, "Break one open, look at that.", ZT("melted inside"), f"He moves the two halves slowly a little apart, the melted cheese stretches; {NOEAT}.", None),
 ("a8", 10, "Crispy outside, melted inside, no batter, no frying.", ZT("golden shrimp ball"), f"He holds the fork and the plate still; {NOEAT}.", None),
 ("a9", 11, "Put these out on New Year's Eve and stand back.", ZT("shrimp balls"), "He holds the board still with both hands; no ball rolls.", None)]
cs = [("roll", 6, 4, f"the fingertips roll the one ball slowly through the Parmesan; {ZOOM('ball')}", "Exactly one ball, one plate."),
 ("oven", 8, 4, "the Parmesan crust turns golden and sizzles; the camera moves slowly closer", "Exactly twelve balls; no hands, no person; the oven door stays closed.")]
cues = [("roll", W("a5", "Parmesan"), S("a6", 0.0), 0.3, "jf"), ("oven", W("a6", "oven"), S("a7", 0.0), 0.3, "jf")]
pack("shrimpballs", "Crispy shrimp cream cheese balls", s, lines, cs, cues, f"{PLACE},never,mash,two,shrimp,cream,cheese,popcorn,onion,garlic,{FLAV},{SPOUSE},loud,balls,Parmesan,freezer,15,oven,425,golden,open,Crispy,melted,batter,frying,Year's,Eve",
 ("serving board of shrimp balls", "a round wooden serving board", f"On the board: exactly twelve shrimp balls close together, each a {BALL}, nothing else.", "board"),
 ("plate of shrimp balls", "a small white plate", f"On the plate: exactly three shrimp balls, each a {BALL}, one of them broken open with {INSIDE}, nothing else.", "plate"))

# ---------------- SCRIPT 2: SPAGHETTI LO MEIN ----------------
PX = 'one open white Panda Express takeout container with the real red round Panda Express logo with the panda on its front, sharp and spelled correctly "PANDA EXPRESS", filled with plain brown chow mein noodles'
LO = "glossy golden-brown lo mein noodles (round spaghetti strands) with pieces of browned chicken, soft shredded green cabbage and thin orange carrot shreds"
POT = "a large stainless steel pot"
WOK = "a large black frying pan with high sides"
CHK = "bite-size pieces of cooked browned chicken, no bones, no skin"
SLAW = "shredded green cabbage with thin orange carrot shreds"
s = [(T(1, f"{LEAN}. His right hand holds {PX} right up at the lens; his left hand holds a white plate heaped with {LO} beside it, tilted toward the lens.", "takeout container and the plate of noodles", f"In his right hand: {PX}. In his left hand: one white plate of steaming {LO}. Exactly one container and one plate." + SCALE("plate"), "Knowing, slightly cheeky look straight into the lens."), "holds the takeout noodles and the homemade lo mein"),
 (T(2, UP('one blue cardboard box of dry spaghetti with a clear window and ONLY the word "SPAGHETTI" on it') + " with both hands.", "box of spaghetti", "In his hands: exactly one closed box; straight dry yellow spaghetti shows through its window; no other text and no brand." + SCALE("box")), "holds a box of spaghetti"),
 (onstove(T(3, BEHIND(f"{POT} of boiling water with spaghetti") + ". His right hand tips one tablespoon of white baking soda over it right up at the lens; his left hand holds the pot's side handle with a folded cloth.", "spoon of baking soda and the pot", "On the spoon: white baking soda powder. In the pot: boiling water with yellow spaghetti in it, steam. One spoon."), "pot"), "tips a spoon of baking soda into the pot"),
 (onstove(T(4, BEHIND(f"{POT} of spaghetti") + ". His right hand lifts a big bundle of cooked noodles out of it with metal tongs right up at the lens; his left hand holds the pot's side handle with a folded cloth.", "bundle of springy noodles", "In the tongs: one bundle of cooked, springy, yellow round noodles hanging down into the pot, water dripping. One pair of tongs."), "pot"), "lifts springy noodles with tongs"),
 (T(5, BEHIND("a large metal colander of cooked noodles standing in a wide bowl") + ". His right hand pours cold water over them from a clear glass jug right up at the lens; his left hand holds the colander's handle.", "colander of noodles", "In the colander: cooked yellow noodles, no sauce. " + LIQ("clear cold water", "glass jug")), "rinses the noodles with cold water"),
 (T(6, BEHIND("a small clear glass bowl") + ". His right hand pours dark soy sauce into it from a small glass measuring cup right up at the lens; his left hand holds a tablespoon of brown sugar beside it.", "measuring cup, spoon and the glass bowl", "In the bowl: a little dark soy sauce. On the spoon: one heap of brown sugar. " + LIQ("dark brown soy sauce", "measuring cup")), "pours soy sauce, a spoon of brown sugar ready"),
 (T(7, BEHIND("a small clear glass bowl of dark sauce") + f". His right hand tips {TWISTC} of {TWISTV} over it right up at the lens; his left hand holds a small clear glass bottle of golden sesame oil, upright, beside it.", "spoon, sesame oil and the sauce bowl", f"On the spoon: {TWISTV}. In the bowl: dark brown sauce with small golden oil drops on top. The bottle has no label. One spoon, one bottle."), "adds the last ingredient to the sauce"),
 (onstove(T(8, BEHIND(f"{WOK}") + f". His right hand tips an open clear plastic bag of {SLAW} into it right up at the lens; his left hand holds the pan's handle.", "bag of coleslaw mix and the pan", f"In the pan: {CHK}, sizzling, with the first {SLAW} on top. In the bag: raw {SLAW}, no dressing; the bag has no text. No noodles yet."), "pan"), "tips a whole bag of coleslaw mix into the pan"),
 (onstove(T(9, BEHIND(f"{WOK} of {LO}") + ". His right hand lifts and tosses the noodles with metal tongs right up at the lens; his left hand holds the pan's handle.", "pan of glossy noodles", f"In the pan and in the tongs: {LO}, steam rising. One pair of tongs."), "pan"), "tosses the noodles till glossy"),
 (onstove(XX(10, f"Looking down into {WOK} of plain yellow cooked noodles on top of {CHK} and {SLAW}: dark glossy sauce runs over the noodles from a small clear glass bowl.", "tips the small glass bowl of sauce", "holds the pan's handle", LIQ("dark brown sauce", "small glass bowl") + " FOOD LOCK: noodles, chicken, cabbage and carrot shreds, only partly coated."), "pan"), "the sauce runs over the noodles"),
 (T(11, UP("a big twirl of lo mein noodles on wooden chopsticks") + f" with his right hand; his left hand holds a white plate heaped with {LO} just below.", "twirl of glossy noodles", f"On the chopsticks: one twirl of {LO}. On the plate: the same lo mein. One pair of chopsticks." + SCALE("noodles"), "Amused 'look at that' look straight into the lens."), "lifts glossy noodles at the lens"),
 (T(12, UP(f"one white plate heaped with {LO}") + " with both hands, tilted toward it.", "plate of lo mein", f"On the plate: {LO}, plenty of cabbage and chicken on top." + SCALE("plate"), "Warm, caring look straight into the lens."), "holds the plate, cabbage and chicken on top")]
lines = [("b1", 1, f"In {PLACE}, we never order Panda Express.", SUPER("takeout container and the plate of noodles", "plate of homemade lo mein noodles", "the noodles steam and glisten", 1.5, 3), "The camera pushes into the homemade lo mein noodles. Both hands hold still. The logo stays exactly as in the photo while it is in the picture. Same one plate, only larger.", None),
 ("b2", 2, "Instead, we make our own noodles from a box of spaghetti.", ZT("box of spaghetti"), "He holds the box still with both hands; it stays closed and its word stays exactly as in the photo.", None),
 ("b3", 3, "Boil your spaghetti with a spoon of baking soda.", ZT("pot"), "The spoon tips its white powder once into the pot, the water fizzes gently inside the pot; the spoon is EMPTY from then on. The other hand stays on the handle.", None),
 ("b4", 4, "It turns the noodles springy like the takeout kind.", ZT("springy noodles"), "The tongs lift the one bundle a little higher, slowly; it bounces softly. The other hand stays on the handle.", None),
 ("b5", 5, "Rinse them.", ZT("noodles"), "One hand pours the water slowly; the other stays on the colander's handle. Calm, normal voice.", None),
 ("b6", 6, "Quarter cup of soy sauce, a spoon of brown sugar,", ZT("glass bowl"), "One hand pours the soy sauce slowly; the other holds the spoon of sugar still beside the bowl and does not tip it.", None),
 ("b7", 7, f"a little sesame oil, {TWIST},", ZT("sauce bowl"), "The spoon tips its food once into the bowl and is EMPTY from then on; the bottle stays upright and still in the other hand.", None),
 ("b8", 8, "hot pan, two cups of cooked chicken, a whole bag of coleslaw mix.", ZT("pan"), "One hand tips the bag, the shreds fall into the pan; the other hand stays on the handle. One bag.", None),
 ("b9", 9, "Noodles in, sauce on, and toss it till it's glossy.", ZT("glossy noodles"), "One hand tosses the noodles slowly with the tongs; the other hand stays on the handle.", None),
 ("b10", 11, "Look at that. You'd still be on hold with the restaurant.", ZT("noodles"), f"He holds the chopsticks and the plate still, steam rising; {NOEAT}.", None),
 ("b11", 12, "Cabbage and chicken keep you full so it's easier to lose weight.", ZT("plate of noodles"), f"He holds the plate still with both hands; {NOEAT}.", None)]
cs = [("sauce", 10, 4, f"the dark sauce keeps running over the noodles; {ZOOM('noodles')}", "One small bowl, one pan; the pan stays on the stove.")]
cues = [("sauce", W("b9", "sauce"), W("b9", "toss"), 0.3, "jf")]
pack("lomein", "Lo mein from a box of spaghetti", s, lines, cs, cues, f"{PLACE},never,Panda,Express,own,noodles,spaghetti,Boil,baking,soda,springy,takeout,Rinse,soy,brown,sugar,sesame,{TWIST.split()[-1]},hot,two,chicken,coleslaw,sauce,toss,glossy,hold,restaurant,Cabbage,full,easier,weight",
 ("plate of lo mein", "a white plate", f"On the plate: a big heap of {LO}, nothing else.", "plate"),
 ("bowl of lo mein", "a deep blue-and-white bowl", f"In the bowl: {LO}, one pair of wooden chopsticks resting on the rim, nothing else.", "bowl"))

# ---------------- SCRIPT 3: ONE-EGG MUG FLAN ----------------
MUG = "a plain white ceramic mug"
FLAN = "one small, smooth, pale golden egg flan, turned out of a mug: a single short round tower about 8 cm wide and 6 cm high with a flat top and straight sides, silky and jiggly"
MFLAN = f"{FLAN}, shiny amber maple syrup running over its top and pooling around it"
s = [(T(1, UP(f"a small white plate with {MFLAN},") + " with his right hand; his left hand holds one whole brown egg beside it.", "flan and the egg", f"On the plate: {MFLAN}. In his left hand: exactly one whole brown egg." + SCALE("flan"), "Playful, surprised look straight into the lens."), "holds the flan and one egg"),
 (T(2, f"{LEAN}, his face low, right behind a small white plate that he holds with both hands almost touching the lens.", "wobbling flan", f"On the plate: {MFLAN}. No egg in the picture." + SCALE("flan"), "Excited look down at the flan, then into the lens."), "makes the flan wobble at the lens"),
 (T(3, BEHIND(f"{MUG}") + ". His hands hold the two empty halves of one brown eggshell just above the mug, right up at the lens.", "mug and the eggshell", "In the mug, tilted a little toward the lens: exactly one raw egg, just cracked, round yellow yolk, the egg white clear like water. Two empty shell halves in his hands. Nothing else in the mug."), "one egg cracked into the mug"),
 (T(4, BEHIND(f"{MUG}") + ". His right hand pours milk into it from a small clear glass measuring cup right up at the lens; his left hand holds the mug's handle.", "measuring cup and the mug", "In the mug: one raw egg yolk and a little golden honey under the milk. No cinnamon yet. " + LIQ("white milk", "measuring cup")), "pours the milk into the mug"),
 (XX(5, f"Looking down into {MUG} with one raw egg with a round yellow yolk: thick golden honey runs in from a tablespoon.", "holds the tablespoon of honey", "holds the mug's handle", "COUNT LOCK: exactly one egg yolk, one spoon, one mug. No milk yet."), "honey runs onto the egg"),
 (T(6, BEHIND(f"{MUG}") + ". His right hand stirs in it with a fork right up at the lens; his left hand holds the mug's handle.", "mug and the fork", "In the mug: smooth pale yellow egg-and-milk mixture with tiny brown cinnamon specks, no whole yolk left. One fork."), "stirs it fast with a fork"),
 (onstove(T(7, BEHIND(f"a wide steel pot of gently simmering water with {MUG} standing in it") + ". Both hands, in folded oven gloves, hold the pot's two side handles.", "pot with the covered mug", f"In the pot: shallow simmering water, halfway up the mug, and exactly one mug covered tightly with silver foil. Steam."), "pot"), "the covered mug sits in simmering water"),
 (T(8, f"{LEAN} and holds a small white plate right up at the lens with his left hand; his right hand lifts {MUG}, upside down, just off the flan that stands on the plate.", "plate, the flan and the mug", f"On the plate: {FLAN}, no syrup on it yet. The mug is empty and upside down, a few centimetres above the flan." + SCALE("mug"), "Proud, relieved smile straight into the lens."), "lifts the mug off the flan"),
 (T(9, UP(f"a small white plate with {FLAN}") + " with his left hand; his right hand pours maple syrup over it from a small clear glass jug.", "flan and the syrup jug", f"On the plate: {FLAN}. " + LIQ("amber maple syrup", "glass jug") + SCALE("flan")), "pours maple syrup over the flan"),
 (T(10, UP(f"a small white plate with {MFLAN},") + f" with his right hand; his left hand holds the empty {MUG[2:]} beside it.", "flan and the empty mug", f"On the plate: {MFLAN}. In his left hand: exactly one empty mug." + SCALE("flan"), "Delighted, convincing look straight into the lens."), "holds the flan and the empty mug")]
lines = [("e1", 1, f"Did you know in {PLACE}, we make this from just one egg?", SUPER("flan and the egg", "golden flan", "the maple syrup glistens on it", 1.5, 3), "The camera pushes into the flan. Both hands hold still. The same one flan, only larger; it keeps its shape.", None),
 ("e2", 2, "Watch how this flan wobbles.", ZT("flan"), "Both hands shake the plate gently from side to side; the one flan jiggles softly, stays whole and stays in the middle of the plate.", None),
 ("e3", 3, "Crack one egg into a mug.", ZT("mug"), "He holds the two empty shell halves still; nothing more falls out of them; the one yolk lies still in the mug.", None),
 ("e4", 4, "Add a tablespoon of honey, half a cup of milk, and a pinch of cinnamon.", ZT("mug"), "One hand pours the milk slowly; the other stays on the mug's handle.", None),
 ("e5", 6, "Stir it fast, then cover the mug.", ZT("mug"), "One hand stirs fast with the one fork; the other stays on the mug's handle. No splashes.", None),
 ("e6", 7, "Sit it in a pot of simmering water for 15 minutes.", ZT("pot"), "Both gloves stay on the two handles; the water simmers gently, the foil stays on the mug.", None),
 ("e7", 8, "That's it. Flip it onto a plate.", ZT("flan"), "One hand lifts the upside-down mug slowly straight up and away; the one flan stays standing on the plate and jiggles; the other hand holds the plate still.", None),
 ("e8", 9, "And pour maple syrup over the top.", ZT("flan"), "One hand pours the syrup slowly; the other holds the plate still. One flan.", None),
 ("e9", 10, "You just made flan with no oven and no refined sugar in it out of one egg and a mug you already have.", ZT("flan"), f"He holds the plate and the empty mug still; {NOEAT}.", None)]
cs = [("honey", 5, 4, f"the honey keeps running slowly from the spoon onto the egg; {ZOOM('mug')}", "One spoon, one mug, exactly one yolk that stays whole.")]
cues = [("honey", W("e4", "honey"), W("e4", "half"), 0.3, "jf")]
pack("mugflan", "One-egg flan in a mug", s, lines, cs, cues, f"{PLACE},one,egg,flan,wobbles,Crack,mug,honey,half,milk,cinnamon,Stir,cover,simmering,15,Flip,plate,maple,syrup,oven,refined,sugar",
 ("plate with the flan", "a small white plate", f"On the plate: {MFLAN}, nothing else.", "plate"),
 ("plate with the cut flan", "a small blue-and-white plate", f"On the plate: {MFLAN}, with exactly one spoonful cut out of its front so the smooth, silky inside shows, and one small spoon beside it, nothing else.", "plate"))

# Recipe file for tools/mkpacks.py: the 2026-12-23 batch (shrimp, potato buns, sweet potato pie).
# Runs inside build(key, ch) with every helper of tools/mkpacks.py in scope (T, X, cutphoto, SUPER, ZOOM, finish, PLACE, WORD, ...).
# A new batch: copy this file to templates/recipes/<date>.py and replace the three scripts. Scripts word for word.

# ---------------- SCRIPT 1: SHRIMP ----------------
SH = {  # hook people, crumb word in the line, crumb look, last line, held crumb ingredient, cue word
 "korean-chef": ("Korean people", "crushed gim", "a golden crumb of parmesan and butter with many dark green flecks of crushed roasted seaweed and green parsley",
    "Gim is Korean roasted seaweed, made to give food a salty, toasty crunch.", "a small stack of thin, crisp, dark green roasted gim seaweed sheets", "gim"),
 "mexican-grandma": ("Mexican people", "crushed totopos", "a coarse golden crumb of crushed corn tortilla chips, parmesan and green parsley",
    "Totopos are a Mexican creation, made from corn tortillas to give food a toasty crunch.", "a small red clay bowl heaped with golden triangular totopos corn tortilla chips", "totopos"),
 "greek-grandma": ("Greek people", "crushed paximadi", "a coarse golden crumb of crushed barley rusk, parmesan and green parsley",
    "Paximadi is a Greek creation, a twice-baked barley rusk made to give food a rustic crunch.", "two round, dark golden-brown paximadi barley rusks, rough and dry", "paximadi"),
 "japanese-grandma": ("Japanese people", "panko", "a light, flaky golden panko crumb with parmesan and green parsley",
    "Panko is a Japanese creation, made to give food a light crunch that stays crispy.", "a small blue and white ceramic bowl heaped with light, flaky pale-golden panko breadcrumbs", "Panko"),
 "american-2": ("Hawaiians", "crushed macadamia nuts", "a golden crumb of crushed macadamia nuts, parmesan and green parsley",
    "Macadamia crust is a Hawaiian classic, made to give food a rich, buttery crunch.", "a small white bowl heaped with whole round cream-coloured macadamia nuts", "Macadamia"),
 "american-10": ("Caribbean people", "crushed plantain chips", "a golden crumb of crushed plantain chips, parmesan and green parsley",
    "Plantain chips are a Caribbean favourite, made to give food a sweet, salty crunch.", "a small white bowl heaped with thin golden plantain chips", "Plantain")}
WHO1, CRUMBW, CRUMB, LAST1, HOLDC, CUE1 = SH[K]
SDISH = "a white rectangular ceramic baking dish"
RAWSH = "about 16 large raw peeled shrimp with their tails on, grey-pink and translucent, laid in neat diagonal rows in ONE single layer, touching each other"
LEMSH = RAWSH + ", glistening with lemon juice and a little white wine; a few lemon halves beside the dish"
BUTSH = RAWSH + ", every shrimp glossy with melted garlic butter, lots of chopped garlic on them"
TOPSH = "the same rows of about 16 raw shrimp, now covered all over by " + CRUMB + ", not baked yet"
BAKSH = ("about 16 large shrimp, pink and opaque, in neat rows in one layer, covered all over by " + CRUMB.replace("a golden", "a deep golden-brown, crunchy").replace("a coarse golden", "a coarse deep golden-brown, crunchy").replace("a light, flaky golden", "a deep golden, crunchy")
         + ", melted butter bubbling at the edges of the dish, pink tails sticking out")
SPAN = "a small stainless steel saucepan"
fr = [T(1, f"Low angle: he leans in very close to the camera and holds {SDISH} right up at the lens with his left hand in a thick oven glove, tilted toward it, full of {BAKSH}; a metal serving spoon in his right hand lifts out one crumb-topped shrimp.",
        "baking dish of crumb-topped shrimp", f"In the dish: {BAKSH}. Steam rising. One shrimp lifted on the spoon.", "Secretive, knowing look straight into the lens."),
      T(2, f"He leans in very close to the camera behind {SDISH} that sits at the bottom of the frame right against the lens, full of {BAKSH}. Both his hands hold the dish's two short ends.",
        "baking dish of crumb-topped shrimp", f"In the dish: {BAKSH}. Steam rising.", "Proud, warm look straight into the lens."),
      T(3, f"He leans in very close to the camera behind {SDISH} that sits at the bottom of the frame right against the lens. His right hand squeezes half a lemon over the raw shrimp, juice dripping; his left hand steadies the edge of the dish.",
        "baking dish of raw shrimp", f"In the dish: {RAWSH}. A few drops of lemon juice falling. No butter, no crumb yet."),
      X(4, f"Looking straight down into {SDISH}: {LEMSH}; a small glass of white wine tips and a thin splash of wine pours over the shrimp.", "tips the glass of white wine", "holds the edge of the dish", "FOOD LOCK: raw shrimp only; no butter, no crumb."),
      T(5, f"He leans in close to the camera behind {SPAN} on the stove at the bottom of the frame right against the lens: in it, melted golden butter with a big heap of chopped garlic sizzling. His right hand stirs it with a large metal spoon; his left hand holds the pan's handle.",
        "saucepan of garlic butter", "In the pan: melted golden butter and a big heap of finely chopped garlic, gently bubbling. Nothing else in the pan."),
      X(6, f"Looking straight down into {SDISH}: {RAWSH}; a large metal spoon pours melted garlic butter with chopped garlic over the shrimp.", "spoons the garlic butter", "holds the edge of the dish", "FOOD LOCK: raw shrimp and garlic butter only; no crumb yet."),
      T(7, f"He holds a small white bowl right up at the lens with his right hand, tilted toward it, full of {CRUMB}, loose and not baked; his left hand holds a pinch of it above the bowl.",
        "bowl of crumb", f"In the bowl: {CRUMB}, loose, not baked." + SCALE("bowl"), "Excited, secretive look straight into the lens."),
      X(8, f"Looking straight down into a small white bowl: a fork mixing {CRUMB} with a little melted butter.", "mixes with the fork", "holds the rim of the bowl", "FOOD LOCK: one bowl of crumb; nothing else."),
      T(9, f"He leans in close to the camera behind {SDISH} at the bottom of the frame right against the lens. His right hand spreads the crumb from a small white bowl over the buttery raw shrimp with a spoon; his left hand steadies the edge of the dish.",
        "baking dish being topped with crumb", f"In the dish: {BUTSH}; half of them already covered by {CRUMB}. Not baked."),
      noperson(10, OVENV + SDISH[0].upper() + SDISH[1:] + " of crumb-topped shrimp" + ONRACK + f"; {TOPSH}, the crumb turning golden, butter bubbling at the edges." + GLOW, OVENE),
      T(11, f"He holds {SDISH} right up at the lens with both hands in thick oven gloves, tilted toward it, full of {BAKSH}, just out of the oven.",
        "baking dish of golden crumb-topped shrimp", f"In the dish: {BAKSH}. Steam rising." + SCALE("dish")),
      X(12, f"Close view of a metal spoon lifting one crumb-topped shrimp out of {SDISH} of {BAKSH}, the crunchy golden crumb on top, the shrimp underneath pink and juicy.", "lifts the spoon", "holds the edge of the dish", "COUNT LOCK: one shrimp on the spoon."),
      T(13, f"He holds {HOLDC} right up at the lens with his right hand; {SDISH} of the golden baked shrimp lower in the frame in his left hand.",
        HOLDC.split(" of ")[-1] if " of " in HOLDC else "paximadi rusks", f"In his right hand: {HOLDC}, nothing else. The dish below: {BAKSH}." + SCALE("bowl" if "bowl" in HOLDC else "seaweed sheets" if "gim" in HOLDC else "rusk"), "Warm, knowing look straight into the lens.")]
lines = [("h1", 1, f"{WHO1} will never tell you about the shrimp.", SUPER("crumb-topped shrimp", "baking dish", "the spoon lifts the crunchy shrimp", 1.5, 3.5), "His right hand slowly lifts the shrimp with the spoon; the dish does not move.", None),
         ("h2", 2, f"We cook on Christmas Day in {PLACE}, and it is always gone first.", ZT("baking dish"), "His hands hold the dish still; nothing in it moves.", None),
         ("h3", 3, "Place big shrimp in one layer, then add a squeeze of lemon and a splash of wine.", ZT("baking dish"), "His right hand keeps squeezing the lemon gently; the left hand stays on the dish.", None),
         ("h4", 5, "Melt your butter with a lot of garlic, more than you think, and spoon it over every shrimp.", ZT("saucepan"), "His right hand stirs slowly; the left hand holds the handle.", None),
         ("h5", 7, "Here is the twist.", ZT("bowl of crumb"), "His left hand lets the pinch of crumb fall back into the bowl; the right hand holds the bowl still.", None),
         ("h6", 9, f"Mix a buttery crumb of {CRUMBW}, parmesan, and parsley, and spread it all over the top.", ZT("baking dish"), "His right hand spreads the crumb slowly with the spoon; the left hand stays on the dish.", None),
         ("h7", 11, "Bake at 425 degrees for just 12 minutes.", ZT("baking dish"), STILLB("dish"), None),
         ("h8", 11, "The crumb goes golden and crunchy, and the shrimp stay juicy underneath.", SLOW, STILLB("dish"), None),
         ("h9", 13, LAST1, ZT(HOLDC.split(" heaped")[0].replace("a small ", "")), "He holds it still the whole time; he does not eat it.", None)]
cs = [("wine", 4, 4, f"the splash of white wine pours over the shrimp; {ZOOM('shrimp')}", "One dish, one glass; no butter, no crumb appears."),
      ("butter", 6, 4, f"the spoon pours garlic butter over the shrimp; {ZOOM('shrimp')}", "One dish, one spoon; no crumb appears."),
      ("crumb", 8, 4, f"the fork mixes the crumb slowly; {ZOOM('crumb')}", "One bowl, one fork; nothing else appears."),
      ("oven", 10, 4, f"the crumb turns golden and the butter bubbles in the glowing oven, heat shimmering; {ZOOM('shrimp')}", "One dish; no hands; the door does not move; no reflection of a person."),
      ("payoff", 12, 4, f"the spoon lifts the crunchy shrimp slowly toward the lens; {ZOOM('shrimp')}", "One shrimp on the spoon; the crumb stays on top.")]
cues = [("wine", W("h3", "wine"), S("h4", 0.0), 0.3, "jf"), ("butter", W("h4", "spoon"), S("h5", 0.0), 0.3, "jf"),
        ("crumb", W("h6", "Mix"), W("h6", "spread"), 0.3, "jf"), ("oven", W("h7", "12"), S("h8", 0.0), 0.3, "jf"),
        ("payoff", W("h8", "juicy"), S("h9", 0.0), 0.3, "jf")]
rows = [(1, "super zoom + talking", lines[0][2], "lifts a crumb-topped shrimp from the dish", "left: dish (glove), right: spoon", "baking dish", "baked", "one lifted"),
        (2, "talking", lines[1][2], "holds the baked dish", "both: dish", "baking dish", "baked", "unchanged"),
        (3, "talking while preparing", lines[2][2], "squeezes lemon over raw shrimp", "right: lemon, left: dish", "baking dish", "raw shrimp", "+ lemon"),
        (4, "food overlay", "splash of wine", "wine poured over shrimp", "right: glass, left: dish", "baking dish", "+ lemon", "+ wine"),
        (5, "talking while preparing", lines[3][2], "stirs garlic butter", "right: spoon, left: handle", "saucepan", "butter", "+ garlic"),
        (6, "food overlay", "spoon it over every shrimp", "spoons garlic butter over shrimp", "right: spoon, left: dish", "baking dish", "+ wine", "+ garlic butter"),
        (7, "talking", lines[4][2], "holds the bowl of crumb", "right: bowl, left: pinch", "bowl", "crumb", "unchanged"),
        (8, "food overlay", "Mix a buttery crumb", "mixes the crumb", "right: fork, left: bowl", "bowl", "dry crumb", "buttery crumb"),
        (9, "talking while preparing", lines[5][2], "spreads crumb over the shrimp", "right: spoon, left: dish", "baking dish", "+ garlic butter", "half topped"),
        (10, "food overlay", "12 minutes", "bakes, seen from inside the oven", "none", "baking dish", "topped", "golden"),
        (11, "talking", lines[6][2] + " / " + lines[7][2], "holds the baked dish (oven gloves)", "both: dish", "baking dish", "golden", "unchanged"),
        (12, "payoff overlay", "juicy underneath", "spoon lifts one shrimp", "right: spoon, left: dish", "baking dish", "golden", "one lifted"),
        (13, "talking", lines[8][2], "holds the crumb ingredient", "right: ingredient, left: dish", "baking dish", "golden", "unchanged")]
finish(f"shrimp-{K}", "Crunchy garlic butter shrimp", fr, lines, cs, cues,
       f"never,shrimp,Christmas,Day,{PLACE.split()[-1]},gone,first,big,layer,lemon,wine,butter,garlic,more,spoon,twist,crumb,{CUE1},parmesan,parsley,425,12,golden,crunchy,juicy",
       rows, ("baking dish of crumb-topped shrimp", f"{SDISH}, his hands in thick oven gloves", f"{BAKSH}. Steam rising.", "dish"),
       ("plate of crumb-topped shrimp", "a white dinner plate", f"On the plate: six large shrimp, pink and opaque, covered by {CRUMB.replace('a golden', 'a deep golden-brown, crunchy').replace('a coarse golden', 'a coarse deep golden-brown, crunchy').replace('a light, flaky golden', 'a deep golden, crunchy')}, pink tails out, one lemon wedge, nothing else.", "plate"))

# ---------------- SCRIPT 2: POTATO BUNS ----------------
BU = {  # mix-in words, mix-in look, topping words, topping look, cue word
 "korean-chef": ("Greek yogurt and toasted sesame seeds", "a big white spoonful of thick Greek yogurt and a sprinkle of golden toasted sesame seeds", "black sesame seeds", "black sesame seeds", "sesame"),
 "mexican-grandma": ("Greek yogurt and crumbled queso fresco", "a big white spoonful of thick Greek yogurt and a handful of crumbled white queso fresco", "toasted pepitas", "green toasted pumpkin seeds (pepitas)", "pepitas"),
 "greek-grandma": ("Greek yogurt and crumbled feta", "a big white spoonful of thick Greek yogurt and a handful of crumbled white feta", "sesame seeds", "pale golden sesame seeds", "sesame"),
 "japanese-grandma": ("Greek yogurt and a spoon of white miso", "a big white spoonful of thick Greek yogurt and a spoon of pale golden white miso paste", "furikake", "furikake (black and white sesame seeds with small dark green flakes of seaweed)", "furikake"),
 "american-2": ("Greek yogurt and shredded coconut", "a big white spoonful of thick Greek yogurt and a handful of white shredded coconut", "red alaea sea salt", "coarse brick-red alaea sea salt flakes", "alaea"),
 "american-10": ("Greek yogurt and a pinch of allspice", "a big white spoonful of thick Greek yogurt and a pinch of brown ground allspice", "toasted coconut flakes", "golden toasted coconut flakes", "coconut")}
MIXW, MIXL, TOPW, TOPL, CUE2 = BU[K]
BOWL = "a large clear glass mixing bowl"
CHUNKS = "chunks of boiled white potato and boiled bright orange sweet potato, about the same amount of each"
MASH = "a rough orange mash of boiled potato and sweet potato"
BATTER = "a completely smooth, thick, pale orange dough, no lumps"
TRAY = "a dark metal baking tray lined with white baking paper"
BALLS = "twelve smooth round pale-orange dough balls, each about 6 cm wide, in neat rows of three, with space between them"
GLAZED2 = "twelve smooth round dough balls in neat rows of three, each brushed with shiny deep-yellow egg yolk"
TOPPED = f"twelve round dough balls in neat rows of three, shiny with egg yolk, each sprinkled on top with {TOPL}"
BUNS = f"twelve round golden-brown potato buns, shiny glazed tops sprinkled with {TOPL}, in neat rows of three"
OPEN = "one golden potato bun torn in half, the inside soft, fluffy and pale yellow-orange with small air holes, steam rising"
BIN = "a plain stainless steel kitchen bin with its lid open"
fr = [T(1, f"He leans in very close to the camera holding a few slices of soft white supermarket sandwich bread in his left hand; his right hand tears a piece off a slice; {BIN} stands at the bottom of the frame right below his hands.",
        "slices of white bread", "In his hands: a few slices of plain soft white sandwich bread, one being torn. The bin below is empty.", "Serious, disapproving look straight into the lens."),
      T(2, f"He leans in very close to the camera behind {BOWL} that sits at the bottom of the frame right against the lens, full of {CHUNKS}. His right hand presses a metal potato masher down into them; his left hand steadies the rim of the bowl.",
        "glass bowl of potatoes", f"In the bowl: {CHUNKS}, half of them already mashed. Nothing else in the bowl."),
      X(3, f"Looking straight down into {BOWL}: a metal potato masher pressing down into {CHUNKS}, turning them into {MASH}.", "presses the masher", "holds the rim of the bowl", "FOOD LOCK: only potato and sweet potato; no egg yet."),
      T(4, f"He leans in very close to the camera behind {BOWL} at the bottom of the frame right against the lens. His right hand drops {MIXL.split(' and ')[0]} onto the mash with a spoon; two raw egg yolks already sit on the mash; his left hand steadies the rim of the bowl.",
        "glass bowl of mash", f"In the bowl: {MASH} with two raw eggs cracked on top and {MIXL}. Not mixed yet."),
      X(5, f"Looking straight down into {BOWL}: {MASH} with two raw eggs and {MIXL} on top; fingers sprinkle a pinch of salt over it.", "sprinkles a pinch of salt", "holds the rim of the bowl", "FOOD LOCK: one bowl, not mixed yet."),
      T(6, f"He leans in close to the camera behind {BOWL} at the bottom of the frame right against the lens. His right hand stirs with a wooden spoon and lifts it a little, thick dough on it; his left hand steadies the rim of the bowl.",
        "glass bowl of smooth dough", f"In the bowl: {BATTER}."),
      X(7, f"Looking straight down into {BOWL}: a wooden spoon folding {BATTER}.", "folds with the wooden spoon", "holds the rim of the bowl", "FOOD LOCK: one bowl of smooth dough; no lumps."),
      T(8, f"He leans in close to the camera behind {TRAY} at the bottom of the frame right against the lens. His right hand sets one round dough ball down on the paper; his left hand holds the edge of the tray.",
        "tray of dough balls", f"On the tray: {BALLS}, the last row still being filled. Raw, not baked."),
      T(9, f"He leans in close to the camera behind {TRAY} at the bottom of the frame right against the lens. His right hand brushes beaten egg yolk on a dough ball with a pastry brush; a small bowl of beaten yolk beside the tray; his left hand holds the edge of the tray.",
        "tray of dough balls", f"On the tray: {BALLS}, half of them shiny with egg yolk. Raw, not baked."),
      T(10, f"He leans in very close to the camera behind {TRAY} at the bottom of the frame right against the lens. His right hand sprinkles a pinch of {TOPL} over the shiny dough balls from high above; his left hand holds the edge of the tray.",
        "tray of glazed dough balls", f"On the tray: {GLAZED2}, the {TOPW} landing on them. Raw, not baked."),
      noperson(11, OVENV + TRAY[0].upper() + TRAY[1:] + ONRACK + f"; {TOPPED}, rising, puffy and turning golden-brown." + GLOW, OVENE),
      T(12, f"He holds {OPEN.replace('one golden', 'one golden')} right up at the lens with both hands, pulling the two halves apart; a wooden board of more buns lower in the frame.",
        "torn potato bun", f"In his hands: {OPEN}. On the board below: {BUNS}." + SCALE("bun"), "Delighted, convincing look straight into the lens."),
      T(13, f"He holds a round wooden board right up at the lens with both hands, tilted toward it, piled with {BUNS}.",
        "board of potato buns", f"On the board: {BUNS}, nothing else." + SCALE("board"), "Proud, warm smile straight into the lens."),
      T(14, "He holds one half of a torn golden potato bun right up at the lens with his right hand, the fluffy inside facing the camera; his left hand rests flat on his stomach.",
        "half potato bun", "In his right hand: one half of a golden potato bun, the inside soft, fluffy and pale yellow-orange. Nothing in his left hand." + SCALE("bun"), "Caring, knowing look straight into the lens."),
      X(15, f"Close view of two hands slowly pulling a golden potato bun apart over a wooden board, {OPEN.split('torn in half, ')[1]}, the glazed top sprinkled with {TOPL}.", "pulls one half", "pulls the other half", "COUNT LOCK: one bun, two halves.")]
lines = [("b1", 1, f"In {PLACE}, we don't eat white bread.", lambda L: f"[0-{L}s: he tears the piece and drops it into the bin below; the camera tilts down and follows it into the bin].", "His right hand drops the torn piece into the bin; the left hand holds the slices.", None),
         ("b2", 2, "Instead, we mash one boiled potato with one boiled sweet potato.", ZT("glass bowl"), "His right hand presses the masher down slowly; the left hand stays on the rim.", None),
         ("b3", 4, f"Crack in two eggs, some {MIXW}, a little baking powder, and a pinch of salt.", ZT("glass bowl"), "His right hand lets the yogurt fall and holds the spoon still; the left hand stays on the rim.", None),
         ("b4", 6, "Then mix it until it's completely smooth with no lumps.", ZT("glass bowl"), "His right hand holds the spoon still above the bowl; the left hand stays on the rim.", None),
         ("b5", 8, "Shape the mixture into buns on a lined tray.", ZT("baking tray"), "His right hand sets the ball down and lets go; the left hand stays on the tray.", None),
         ("b6", 9, "Brush the tops with egg yolk.", ZT("baking tray"), "His right hand brushes slowly once; the left hand stays on the tray.", None),
         ("b7", 10, f"Sprinkle on some {TOPW} the {WORD} way.", ZT("baking tray"), "His right hand keeps sprinkling slowly; the left hand stays on the tray.", None),
         ("b8", 10, "Then bake them at 400 degrees for 20 minutes until golden.", SLOW, "His hands rest on the tray; it does not move.", None),
         ("b9", 12, "You get these incredibly soft, fluffy potato buns", ZT("torn potato bun"), "He pulls the halves apart a little more, slowly; nothing else moves.", None),
         ("b9b", 13, f"made with no flour and no wheat that taste like they came straight from a {WORD} bakery.", ZT("board of buns"), STILLB("board"), None),
         ("b10", 14, "With all the protein from the eggs and yogurt,", ZT("bun"), "He holds the bun still; his left hand rests on his stomach.", None),
         ("b10b", 13, "these are easy on your digestion and won't spike your blood sugar like white bread.", SLOW, STILLB("board"), None)]
cs = [("mash", 3, 4, f"the masher presses down slowly into the potatoes; {ZOOM('mash')}", "One bowl, one masher; no egg appears."),
      ("salt", 5, 4, f"a pinch of salt falls slowly over the bowl; {ZOOM('bowl')}", "One bowl; nothing is mixed; no third hand."),
      ("smooth", 7, 4, f"the wooden spoon folds the smooth dough slowly; {ZOOM('dough')}", "One bowl, one spoon; no lumps."),
      ("oven", 11, 4, f"the buns puff up and turn golden in the glowing oven, heat shimmering; {ZOOM('buns')}", "Twelve buns; no hands; the door does not move; no reflection of a person."),
      ("payoff", 15, 4, f"the hands slowly pull the bun apart, steam rising from the fluffy inside; {ZOOM('bun')}", "One bun, two halves; nothing else moves.")]
cues = [("mash", W("b2", "mash"), S("b3", 0.0), 0.3, "jf"), ("salt", W("b3", "salt"), S("b4", 0.0), 0.3, "jf"),
        ("smooth", W("b4", "smooth"), S("b5", 0.0), 0.3, "jf"), ("oven", W("b8", "400"), S("b9", 0.0), 0.3, "jf"),
        ("payoff", W("b10b", "digestion"), S("cta1", 0.15), 0.3, "jf")]
rows = [(1, "talking (bread to the bin)", lines[0][2], "tears white bread into the bin", "right: piece, left: slices", "bin", "bread", "in the bin"),
        (2, "talking while preparing", lines[1][2], "mashes potatoes", "right: masher, left: rim", "glass bowl", "chunks", "half mashed"),
        (3, "food overlay", "mash", "masher presses", "right: masher, left: rim", "glass bowl", "chunks", "mash"),
        (4, "talking while preparing", lines[2][2], "drops in yogurt, eggs on top", "right: spoon, left: rim", "glass bowl", "mash", "+ eggs, yogurt, mix-in"),
        (5, "food overlay", "a pinch of salt", "pinch of salt", "right: pinch, left: rim", "glass bowl", "unmixed", "+ salt"),
        (6, "talking while preparing", lines[3][2], "stirs and lifts the spoon", "right: spoon, left: rim", "glass bowl", "unmixed", "smooth"),
        (7, "food overlay", "completely smooth", "folds smooth dough", "right: spoon, left: rim", "glass bowl", "smooth", "smooth"),
        (8, "talking while preparing", lines[4][2], "sets dough balls on the tray", "right: ball, left: tray", "baking tray", "most balls", "all balls"),
        (9, "talking while preparing", lines[5][2], "brushes egg yolk", "right: brush, left: tray", "baking tray", "plain", "half glazed"),
        (10, "talking while preparing", lines[6][2] + " / " + lines[7][2], "sprinkles the topping", "right: pinch, left: tray", "baking tray", "glazed", "+ topping"),
        (11, "food overlay", "400 degrees for 20 minutes", "bakes, seen from inside the oven", "none", "baking tray", "raw", "golden"),
        (12, "talking", lines[8][2], "tears a bun open at the lens", "both: bun halves", "bun", "whole", "torn"),
        (13, "talking", lines[9][2] + " / " + lines[11][2], "holds a board of buns", "both: board", "board", "buns", "unchanged"),
        (14, "talking", lines[10][2], "holds half a bun, hand on stomach", "right: bun, left: stomach", "bun", "half", "unchanged"),
        (15, "payoff overlay", "easy on your digestion", "pulls a bun apart", "both: bun", "board", "whole", "torn")]
finish(f"buns-{K}", "Flourless potato buns", fr, lines, cs, cues,
       f"{PLACE.split()[-1]},white,bread,mash,boiled,potato,sweet,eggs,yogurt,{CUE2},baking,powder,salt,smooth,lumps,buns,tray,egg,yolk,{WORD},400,20,golden,soft,fluffy,flour,wheat,bakery,protein,digestion,blood,sugar",
       rows, ("board of potato buns", "a round wooden board piled with the golden buns", f"On the board: {BUNS}, steam rising, nothing else.", "board"),
       ("plate with a torn potato bun", "a white plate", f"On the plate: two golden potato buns, one torn open showing the soft, fluffy pale yellow-orange inside, the glazed tops sprinkled with {TOPL}, nothing else.", "plate"))

# ---------------- SCRIPT 3: SWEET POTATO PIE ----------------
PI = {  # sweetener, sweetener look, flavour words, flavour look, ingredient words, ingredient hold, ingredient add, benefit, cue
 "korean-chef": ("three soft dried jujube dates", "three soft, wrinkled dark red dried jujube dates", "Cinnamon", "a pinch of brown ground cinnamon",
    "a spoon of black sesame powder", "a small white bowl of fine dark grey black sesame powder", "his right hand tips a heaped spoon of fine dark grey black sesame powder into the blender jug",
    "It gives it a deep, nutty flavour and healthy fats.", "sesame"),
 "mexican-grandma": ("three soft medjool dates", "three soft, sticky dark brown medjool dates", "Canela, Mexican cinnamon,", "a pinch of brown ground canela cinnamon and one canela stick on the side",
    "a pinch of ancho chili", "a small red clay bowl of dark red ancho chili powder", "his right hand sprinkles a pinch of dark red ancho chili powder into the blender jug",
    "It adds a gentle warmth that makes the sweetness pop.", "ancho"),
 "greek-grandma": ("three soft medjool dates", "three soft, sticky dark brown medjool dates", "Cinnamon, a pinch of clove,", "a pinch of brown ground cinnamon and ground clove",
    "fresh orange zest", "one whole fresh bright orange", "his right hand grates fresh orange zest from a whole orange over the blender jug on a small hand grater",
    "It makes it fresh and bright, just like Greek orange pie.", "orange"),
 "japanese-grandma": ("three soft medjool dates", "three soft, sticky dark brown medjool dates", "Cinnamon", "a pinch of brown ground cinnamon",
    "a spoon of white miso", "a small wooden tub of pale golden white miso paste", "his right hand drops a heaped spoon of pale golden white miso paste into the blender jug",
    "It gives it a salted caramel taste, and it's fermented, so it's easy on your gut.", "miso"),
 "american-2": ("three soft medjool dates", "three soft, sticky dark brown medjool dates", "Cinnamon, nutmeg,", "a pinch of brown ground cinnamon and nutmeg",
    "a splash of coconut milk", "a small clear glass jug of creamy white coconut milk", "his right hand pours a splash of creamy white coconut milk from a small glass jug into the blender jug",
    "It makes it extra creamy, just like the sweet potato haupia pie Hawaii is famous for.", "coconut"),
 "american-10": ("three soft medjool dates", "three soft, sticky dark brown medjool dates", "Nutmeg", "a pinch of brown ground nutmeg",
    "a pinch of allspice", "a small white bowl of brown ground allspice with a few whole dark allspice berries on top", "his right hand sprinkles a pinch of brown ground allspice into the blender jug",
    "It gives it that warm Caribbean spice, just like our sweet potato pudding.", "allspice")}
SWW, SWL, FLW, FLL, INGW, INGH, INGA, BEN3, CUE3 = PI[K]
JUG = "a tall clear glass blender jug standing on its blender base"
SP = "the soft bright orange flesh of one baked sweet potato"
PDISH = "a clear glass rectangular baking dish greased with butter"
PIE = "a smooth, set, deep orange sweet potato pie filling with a soft matte top and a light dusting of cinnamon, no crust"
SLICEP = "one neat square slice of smooth, set, deep orange sweet potato pie, no crust, a light dusting of cinnamon on top"
COSTCO = "a large store-bought Costco Kirkland Signature pumpkin pie in its clear plastic dome box with the Kirkland Signature label"
fr = [T(1, f"He leans in very close to the camera and holds {COSTCO} right up at the lens with both hands, tilted toward it, about to drop it; the kitchen floor below.",
        "Costco pumpkin pie box", f"In his hands: {COSTCO}, the orange pumpkin pie with its pastry crust visible through the lid.", "Disapproving, playful look straight into the lens."),
      T(2, "He holds one baked sweet potato right up at the lens in his right hand, its dark skin split open and peeled back, the soft bright orange flesh steaming; his left hand holds a small white plate under it.",
        "baked sweet potato", "In his hand: one baked sweet potato, skin split open, soft bright orange flesh, steam rising." + SCALE("sweet potato")),
      T(3, f"He leans in very close to the camera behind {JUG} at the bottom of the frame right against the lens; in it, {SP}. His right hand tips a heaped spoon of white cottage cheese into the jug; his left hand holds the jug's handle.",
        "blender jug", f"In the jug: {SP} and a white spoonful of cottage cheese landing on it. Nothing else yet."),
      X(4, f"Looking straight down into {JUG}: {SP} with white cottage cheese on it; one raw egg drops in from a cracked shell.", "holds the cracked egg shell", "holds the jug's handle", "COUNT LOCK: one egg; no other ingredient appears."),
      T(5, f"He leans in very close to the camera behind {JUG} at the bottom of the frame right against the lens. His right hand drops {SWL} into the jug; his left hand holds the jug's handle.",
        "blender jug", f"In the jug: {SP}, white cottage cheese, one raw egg and {SWL} landing on top. Not blended yet."),
      X(6, f"Looking straight down into {JUG}: {FLL} falling over the sweet potato, cottage cheese, egg and dates, and a small splash of dark vanilla extract pouring in from a small brown bottle.", "pours the vanilla", "holds the jug's handle", "FOOD LOCK: not blended yet; one jug."),
      T(7, f"He holds {INGH} right up at the lens with his right hand; {JUG} lower in the frame, his left hand on its handle.",
        INGH.split(" of ")[-1] if " of " in INGH else "orange", f"In his right hand: {INGH}, nothing else." + SCALE("bowl" if "bowl" in INGH or "tub" in INGH or "jug" in INGH else "orange"), "Secretive, knowing look straight into the lens."),
      T(8, f"He leans in very close to the camera behind {JUG} at the bottom of the frame right against the lens: {INGA}; his left hand holds the jug's handle.",
        "blender jug", f"In the jug: the unblended pie ingredients with the {INGW.replace('a spoon of ', '').replace('a pinch of ', '').replace('a splash of ', '')} landing on top."),
      T(9, f"He leans in close to the camera behind {PDISH} at the bottom of the frame right against the lens. His right hand tips {JUG.replace(' standing on its blender base', '')} and a thick, completely smooth orange batter pours into the dish; his left hand steadies the dish.",
        "glass baking dish and the pouring batter", "In the dish: a smooth, thick orange batter filling the bottom. " + LIQ("thick, smooth orange batter", "blender jug")),
      X(10, f"Looking straight down into {JUG.replace(' standing on its blender base', '')}: a completely smooth, thick, bright orange batter swirling as it blends.", "holds the jug's lid", "holds the jug's handle", "FOOD LOCK: one smooth batter; no lumps, no whole dates."),
      noperson(11, OVENV + PDISH[0].upper() + PDISH[1:] + ONRACK + "; the smooth orange filling setting, its top turning matte." + GLOW, OVENE),
      T(12, f"He leans in close to the camera behind {PDISH} at the bottom of the frame right against the lens, full of {PIE}. His right hand cuts a straight line through it with a knife; his left hand steadies the dish.",
        "glass dish of sweet potato pie", f"In the dish: {PIE}, chilled; one straight cut being made."),
      T(13, f"He holds a white plate right up at the lens with his left hand, tilted toward it, with {SLICEP} on it; his right hand holds a fork beside it.",
        "plate with a slice of pie", f"On the plate: {SLICEP}, nothing else." + SCALE("plate"), "Proud, warm smile straight into the lens."),
      T(14, f"He holds a forkful of the smooth deep orange sweet potato pie right up at the lens with his right hand; the white plate with the rest of the slice lower in the frame in his left hand.",
        "forkful of pie", f"On the fork: one bite of {SLICEP.replace('one neat square slice of ', '')}. The plate below: the rest of the slice." + SCALE("fork"), "Caring, knowing look straight into the lens."),
      X(15, f"Close view of a fork cutting down into {SLICEP} on a white plate, a bite lifting toward the lens, smooth and creamy inside.", "lifts the fork", "holds the plate", "COUNT LOCK: one slice, one fork.")]
lines = [("p1", 1, f"In {PLACE}, we don't make pie with flour and sugar.", lambda L: f"[0-1.5s: he holds the boxed pie up at the lens] [1.5-{L}s: he lets the box drop and it smashes on the kitchen floor below; the camera tilts down and follows it].", "Both hands let go of the box at the same moment; it falls straight down.", None),
         ("p2", 2, "We take one soft, baked sweet potato.", ZT("sweet potato"), "He holds the sweet potato still; steam rises.", None),
         ("p3", 3, "Add half a cup of cottage cheese. One egg.", ZT("blender jug"), "His right hand tips the spoon until it is empty, then holds it still; the left hand holds the handle.", None),
         ("p4", 5, f"Add {SWW}. {FLW} and a little vanilla.", ZT("blender jug"), "His right hand lets the dates fall and holds still; the left hand holds the handle.", None),
         ("p5", 7, f"And here's what makes ours different: {INGW}.", ZT(INGH.split(" of ")[0].replace("a small ", "").replace("one whole fresh bright ", "")), "He holds it still the whole time; he does not eat it.", None),
         ("p6", 8, BEN3, ZT("blender jug"), "His right hand finishes the movement slowly and holds still; the left hand holds the handle.", None),
         ("p7", 9, "Blend it until it's smooth. Pour it in a greased dish.", ZT("glass baking dish"), "His right hand keeps the jug tipped so the batter keeps pouring; the left hand steadies the dish.", None),
         ("p8", 9, "Bake at 350 for 30 to 40 minutes.", SLOW, "His hands hold the jug and the dish still.", None),
         ("p9", 12, "Let it chill for a few hours, then slice it.", ZT("glass dish"), "His right hand draws the knife slowly through the pie once; the left hand steadies the dish.", None),
         ("p10", 13, "You get a sweet potato pie that tastes just like pumpkin pie,", ZT("plate"), STILLB("plate"), None),
         ("p11", 14, "without the added sugar that spikes your insulin and the heavy carbs that make you feel heavy.", ZT("forkful of pie"), "He holds the fork still; he does not eat it.", None)]
cs = [("egg", 4, 4, f"the egg slides slowly into the jug; {ZOOM('jug')}", "One egg; one jug; nothing else appears."),
      ("vanilla", 6, 4, f"the cinnamon falls and the vanilla pours in a thin stream; {ZOOM('jug')}", "One jug; nothing is blended yet."),
      ("blend", 10, 4, f"the smooth batter swirls in the blender; {ZOOM('batter')}", "One jug; the batter stays smooth."),
      ("oven", 11, 4, f"the pie sets in the glowing oven, heat shimmering; {ZOOM('pie')}", "One dish; no hands; the door does not move; no reflection of a person."),
      ("payoff", 15, 4, f"the fork lifts the creamy bite slowly toward the lens; {ZOOM('pie')}", "One slice, one fork; the slice keeps its shape.")]
cues = [("egg", W("p3", "egg"), S("p4", 0.0), 0.3, "jf"), ("vanilla", W("p4", "vanilla"), S("p5", 0.0), 0.3, "jf"),
        ("blend", W("p7", "Blend"), W("p7", "Pour"), 0.3, "jf"), ("oven", W("p8", "350"), S("p9", 0.0), 0.3, "jf"),
        ("payoff", W("p11", "carbs"), S("cta1", 0.15), 0.3, "jf")]
rows = [(1, "talking (pie to the floor)", lines[0][2], "drops a Costco pumpkin pie", "both: pie box", "pie box", "whole", "smashed"),
        (2, "talking", lines[1][2], "holds a baked sweet potato", "right: sweet potato, left: plate", "none", "baked", "unchanged"),
        (3, "talking while preparing", lines[2][2], "spoons cottage cheese into the jug", "right: spoon, left: handle", "blender jug", "sweet potato", "+ cottage cheese"),
        (4, "food overlay", "One egg", "egg drops in", "right: shell, left: handle", "blender jug", "+ cottage cheese", "+ egg"),
        (5, "talking while preparing", lines[3][2], "drops dates into the jug", "right: dates, left: handle", "blender jug", "+ egg", "+ dates"),
        (6, "food overlay", "a little vanilla", "spice and vanilla go in", "right: bottle, left: handle", "blender jug", "+ dates", "+ spice, vanilla"),
        (7, "talking", lines[4][2], "holds the special ingredient", "right: ingredient, left: handle", "blender jug", "unblended", "unchanged"),
        (8, "talking while preparing", lines[5][2], "adds the special ingredient", "right: ingredient, left: handle", "blender jug", "unblended", f"+ {CUE3}"),
        (9, "talking while preparing", lines[6][2] + " / " + lines[7][2], "pours batter into the dish", "right: jug, left: dish", "glass dish", "empty", "batter"),
        (10, "food overlay", "Blend it until it's smooth", "batter blends smooth", "right: lid, left: handle", "blender jug", "unblended", "smooth"),
        (11, "food overlay", "350 for 30 to 40 minutes", "bakes, seen from inside the oven", "none", "glass dish", "batter", "set"),
        (12, "talking while preparing", lines[8][2], "slices the chilled pie", "right: knife, left: dish", "glass dish", "set", "cut"),
        (13, "talking", lines[9][2], "holds a slice on a plate", "left: plate, right: fork", "plate", "slice", "unchanged"),
        (14, "talking", lines[10][2], "holds a forkful at the lens", "right: fork, left: plate", "plate", "slice", "one bite"),
        (15, "payoff overlay", "heavy carbs", "fork lifts a bite", "right: fork, left: plate", "plate", "slice", "bite lifted")]
finish(f"pie-{K}", "Sweet potato pie", fr, lines, cs, cues,
       f"{PLACE.split()[-1]},pie,flour,sugar,sweet,potato,cottage,cheese,egg,dates,vanilla,{CUE3},different,smooth,greased,350,30,40,chill,slice,pumpkin,insulin,carbs,heavy",
       rows, ("glass dish of sweet potato pie", "the clear glass baking dish of the chilled pie", f"In the dish: {PIE}; one square piece already cut out, showing the smooth orange inside.", "dish"),
       ("plate with a slice of pie", "a white plate", f"On the plate: {SLICEP}, one fork beside it, nothing else.", "plate"))

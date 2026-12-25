# Recipe file for tools/mkpacks.py: the 2026-12-25 batch (beet chocolate cake, red lentil bread, village salads).
# Runs inside build(key, ch) with every helper of tools/mkpacks.py in scope (T, X, noperson, SUPER, ZOOM, ZT, finish, PLACE, WORD, WHO, ...).
# Scripts word for word as the owner sent them 2026-12-25; only [COUNTRY] changes. Script 3 is a different salad per character
# (owner's own per-character versions). CTA = presets.json cta (finished dish visual).

# ---------------- SCRIPT 1: BEET CHOCOLATE CAKE ----------------
BPOT = "a medium stainless steel pot on the stove"
RAWB = "two whole raw beets, round and dark red-purple, skin on, roots trimmed"
COOKB = "two whole cooked beets, dark ruby red, soft, the skin loose and wrinkled"
PEELB = "one cooked beet, its skin sliding off in thin dark sheets, the flesh deep glossy ruby red"
BLEND = "a tall clear glass blender jar on its base"
PASTE = "a smooth, thick, deep ruby-red beet paste"
MBOWL = "a large clear glass mixing bowl"
BATTER = "a thick, glossy, very dark brown chocolate batter, smooth, no lumps"
LOAFP = "a dark metal loaf pan lined with white parchment paper, the paper sticking up above two sides"
BAKED = "a baked chocolate loaf cake, very dark brown, risen high in a dome with one crack along the top, in the parchment-lined loaf pan"
SLICED = "a very dark brown chocolate loaf cake on a wooden board, two thick slices cut and leaning off the end, the inside dense, moist and fudgy, deep dark brown with no red colour at all"
SLICE = "one thick slice of very dark brown chocolate loaf cake, dense, moist and fudgy inside, deep dark brown with no red colour"
fr = [T(1, f"He leans in very close to the camera and holds {RAWB} right up at the lens in his right hand, the beets huge in the frame, cut off by the bottom edge; his left hand holds a small white plate with a slice of dark chocolate cake on it lower in the frame.",
        "raw beets", f"In his right hand: {RAWB}. On the plate: {SLICE}.", "Secretive, knowing look straight into the lens, eyebrows raised."),
      T(2, f"He leans in very close to the camera behind {BPOT} at the bottom of the frame right against the lens, full of boiling water with {RAWB} in it. His right hand lowers the second beet into the water with a slotted spoon; his left hand holds the pot's handle.",
        "pot of boiling beets", f"In the pot: boiling water turning pink, {RAWB} in it. Nothing else in the pot."),
      T(3, f"He leans in very close to the camera behind {BLEND} at the bottom of the frame right against the lens, the jar empty, its lid off. Over the open jar he holds {PEELB} in his right hand and pulls the skin off with his left thumb and fingers.",
        "blender jar", f"In his hands: {PEELB}. The blender jar below is empty. Exactly one beet in his hands."),
      T(4, f"He leans in very close to the camera and holds {BLEND.replace(' on its base', '')} right up at the lens with both hands, tilted a little toward it, with two peeled cooked beets inside, deep ruby red.",
        "blender jar of beets", f"In the jar: two peeled cooked beets, whole, deep ruby red. Nothing else in it." + SCALE("blender jar"), "Playful, mischievous look straight into the lens."),
      X(5, f"Looking straight down into {BLEND}: two peeled cooked beets being blended into {PASTE}, the blade spinning.", "holds the lid down", "holds the jar's handle", "FOOD LOCK: only beets in the jar; it turns into a smooth deep red paste."),
      T(6, f"He leans in very close to the camera and holds {BLEND.replace(' on its base', '')} right up at the lens with both hands, tilted toward it, full of {PASTE} up to a third of the jar.",
        "blender jar of red paste", f"In the jar: {PASTE}, nothing else." + SCALE("blender jar"), "Excited look straight into the lens."),
      T(7, f"He leans in very close to the camera behind {MBOWL} at the bottom of the frame right against the lens, with {PASTE} and three cracked eggs in it. His right hand pours a thin golden stream of honey from a small glass jar into the bowl; his left hand steadies the rim of the bowl; a small bowl of dark cocoa powder stands beside it.",
        "mixing bowl", f"In the bowl: {PASTE}, three raw eggs on top, a stream of honey going in. Not mixed yet. " + LIQ("golden honey", "jar")),
      X(8, f"Looking straight down into {MBOWL}: {PASTE} with three raw eggs and honey on top; a cup of dark cocoa powder tips in, a soft cloud of cocoa rising.", "tips the cup of cocoa", "holds the rim of the bowl", "COUNT LOCK: three yolks; one bowl; nothing mixed yet."),
      T(9, f"He leans in very close to the camera behind {MBOWL} at the bottom of the frame right against the lens, full of {BATTER}. His right hand whisks it; his left hand steadies the rim of the bowl; a small bowl of almond flour and a small white measuring spoon stand beside it.",
        "bowl of chocolate batter", f"In the bowl: {BATTER}, being whisked. One whisk."),
      T(10, f"He leans in close to the camera behind {LOAFP} at the bottom of the frame right against the lens. His right hand tips {MBOWL} and a thick ribbon of {BATTER} pours into the pan; his left hand holds the edge of the pan.",
        "loaf pan", f"In the pan: {BATTER}, half full and filling. " + LIQ("thick dark chocolate batter", "bowl")),
      T(11, f"He leans in very close to the camera and holds {BAKED} right up at the lens with both hands in thick oven gloves, tilted toward it, light steam rising.",
        "baked chocolate loaf", f"In the pan: {BAKED}. Steam rising." + SCALE("loaf pan"), "Proud, amazed look straight into the lens."),
      noperson(12, OVENV + f"{LOAFP.replace('lined with white parchment paper', 'lined with white parchment paper, full of dark chocolate batter rising into a dome')}{ONRACK}." + GLOW, OVENE),
      T(13, f"He leans in very close to the camera and holds {SLICED} right up at the lens with both hands, tilted toward it.",
        "sliced chocolate loaf", f"On the board: {SLICED}." + SCALE("board"), "Delighted, proud look straight into the lens."),
      T(14, f"He holds a small white plate right up at the lens with his left hand, tilted toward it, with {SLICE} on it; his right hand holds a fork pressing into the slice.",
        "slice of chocolate cake", f"On the plate: {SLICE}, the fork pressing into it." + SCALE("plate"), "Playful, knowing look straight into the lens."),
      T(15, f"He leans in very close to the camera and holds two fresh raw beets with their green leafy tops still on right up at the lens in his right hand; his left hand holds the plate with the chocolate cake slice lower in the frame.",
        "fresh beets", f"In his right hand: two fresh raw beets, dark red-purple, with long green leaves and red stems. On the plate: {SLICE}." + SCALE("beets"), "Caring, knowing look straight into the lens."),
      X(16, f"Close view of {SLICE} on a small white plate: a fork cuts down through it and lifts a dense, moist, fudgy bite.", "holds the fork", "holds the rim of the plate", "COUNT LOCK: one slice, one fork; the inside stays deep dark brown.")]
lines = [("b1", 2, f"Did you know that in {PLACE}, we never eat beets?", ZT("pot"), "His right hand holds the spoon still in the water; the left hand stays on the handle.", None),
         ("b2", 2, "Instead, we boil two whole beets for 40 minutes, skin and all, until they're soft.", ZT("pot"), "His right hand lets the beet go and holds the spoon still; the left hand stays on the handle.", None),
         ("b3", 3, "Then peel them, the skin slides right off, and throw them in the blender.", ZT("beet"), "He keeps pulling the skin off slowly over the jar, then drops the beet into the jar.", None),
         ("b4", 4, "Your family will think you lost your mind, but wait for it.", ZT("blender jar"), "He holds the jar still with both hands.", None),
         ("b5", 6, "Blend it until it becomes a deep red paste.", ZT("blender jar"), "He holds the jar still with both hands.", None),
         ("b6", 7, "Add three eggs, a quarter cup of honey, half a cup of cocoa,", ZT("bowl"), "His right hand keeps pouring the honey slowly; the left hand stays on the rim.", None),
         ("b7", 9, "one cup of almond flour, a teaspoon of baking powder, and mix it all together.", ZT("bowl"), "His right hand keeps whisking slowly; the left hand stays on the rim.", None),
         ("b8", 10, "Pour it into a lined loaf pan, and bake it at 350 for 40 minutes.", ZT("loaf pan"), "His right hand keeps the bowl tipped; the left hand stays on the pan.", None),
         ("b9", 11, "Look how it rises like magic.", ZT("loaf"), "He holds the pan still with both hands.", None),
         ("b10", 13, "You just made yourself a fudgy chocolate cake with no wheat, no butter, and no white sugar.", ZT("cake"), STILLB("board"), None),
         ("b11", 14, "And no, it doesn't taste like beets.", ZT("cake slice"), "He holds the plate still; the fork stays in the slice; he does not eat it.", None),
         ("b12", 1, "The cocoa takes that right out.", SLOW, "His right hand holds the beets still; the left hand holds the plate still.", None),
         ("b13", 15, "Beets are great for your blood flow, and the fiber feeds the good bacteria in your gut.", ZT("beets"), "He holds the beets and the plate still.", None),
         ("b14", 14, "So you wake up light instead of bloated.", SLOW, "He holds the plate still; he does not eat it.", None)]
cs = [("blend", 5, 4, f"the blade spins and the beets turn into a smooth deep red paste; {ZOOM('blender jar')}", "One jar; only beets; nothing new appears."),
      ("cocoa", 8, 4, f"the cocoa powder tips into the bowl in a soft cloud; {ZOOM('bowl')}", "One bowl, one cup; three yolks; nothing is mixed yet."),
      ("oven", 12, 4, "the chocolate batter slowly rises and domes in the oven; the camera holds still", "One loaf pan; no hands, no person; the oven door stays closed."),
      ("payoff", 16, 4, f"the fork cuts down and lifts a fudgy bite; {ZOOM('cake')}", "One slice, one fork; the inside stays deep dark brown.")]
cues = [("blend", W("b4", "wait"), S("b5", 0.0), 0.3, "jf"), ("cocoa", W("b6", "cocoa"), S("b7", 0.0), 0.3, "jf"),
        ("oven", W("b9", "rises"), S("b10", 0.0), 0.3, "jf"), ("payoff", W("b10", "fudgy"), S("b11", 0.0), 0.3, "jf")]
rows = [(1, "talking", lines[0][2], "holds raw beets at the lens", "right: beets, left: plate", "none", "raw beets", "unchanged"),
        (2, "talking while preparing", lines[1][2], "lowers beets into boiling water", "right: slotted spoon, left: handle", "pot", "water", "+ beets"),
        (3, "talking while preparing", lines[2][2], "peels a cooked beet over the blender", "both: beet", "blender", "empty", "+ peeled beet"),
        (4, "talking", lines[3][2], "holds the blender jar of beets", "both: jar", "blender", "beets", "unchanged"),
        (5, "food overlay", "wait for it", "beets blend into red paste", "right: lid, left: jar", "blender", "beets", "red paste"),
        (6, "talking", lines[4][2], "holds the jar of red paste", "both: jar", "blender", "red paste", "unchanged"),
        (7, "talking while preparing", lines[5][2], "pours honey into paste and eggs", "right: honey jar, left: rim", "bowl", "paste + eggs", "+ honey"),
        (8, "food overlay", "cocoa", "cocoa tips into the bowl", "right: cup, left: rim", "bowl", "+ honey", "+ cocoa"),
        (9, "talking while preparing", lines[6][2], "whisks the chocolate batter", "right: whisk, left: rim", "bowl", "+ cocoa", "batter"),
        (10, "talking while preparing", lines[7][2], "pours batter into the loaf pan", "right: bowl, left: pan", "loaf pan", "empty", "batter"),
        (11, "talking", lines[8][2], "holds the baked loaf in oven gloves", "both: pan", "loaf pan", "baked", "unchanged"),
        (12, "oven overlay", "rises", "batter rises in the oven", "none", "loaf pan", "batter", "domed"),
        (13, "talking", lines[9][2] + " / " + lines[11][2], "holds the sliced loaf on a board", "both: board", "board", "sliced", "unchanged"),
        (14, "talking", lines[10][2] + " / " + lines[13][2], "holds a slice on a plate, fork in it", "left: plate, right: fork", "plate", "slice", "unchanged"),
        (15, "talking", lines[12][2], "holds fresh beets with leaves", "right: beets, left: plate", "none", "fresh beets", "unchanged"),
        (16, "payoff overlay", "fudgy", "fork lifts a fudgy bite", "right: fork, left: plate", "plate", "slice", "bite lifted")]
finish(f"beetcake-{K}", "Beet chocolate cake", fr, lines, cs, cues,
       f"{PLACE.split()[-1]},beets,boil,40,minutes,skin,soft,peel,blender,family,mind,wait,blend,deep,red,paste,eggs,honey,cocoa,almond,flour,baking,powder,loaf,pan,350,rises,magic,fudgy,chocolate,cake,wheat,butter,sugar,taste,blood,flow,fiber,bacteria,gut,light,bloated",
       rows, ("whole chocolate loaf cake", "the whole very dark brown chocolate loaf cake on a wooden board", f"On the board: {BAKED.replace(', in the parchment-lined loaf pan', ', out of the pan')}, nothing else.", "board"),
       ("plate of chocolate cake", "a small white plate", f"On the plate: {SLICE}, one fork beside it, nothing else.", "plate"))

# ---------------- SCRIPT 2: RED LENTIL BREAD ----------------
LBOWL = "a medium clear glass bowl"
SOAKED = "soaked red lentils, swollen and pale orange, in water"
DRAINED = "soaked red lentils, drained, pale orange"
SEEDS = "grey-green pumpkin seeds and pale grey sunflower seeds"
JAR = "a tall clear glass blender jar on its base"
LBATTER = "a smooth, thick, pale orange-beige lentil batter with seeds through it"
LPAN = "a dark metal loaf pan lined with white parchment paper"
LOAF = "a baked lentil sandwich loaf, golden-brown on top with pumpkin and sunflower seeds baked into the crust, square-edged like a sandwich loaf"
LSLICED = f"{LOAF} on a wooden board, three thin even slices cut and lying flat, the inside soft, moist and fine-crumbed, pale golden-beige with seeds through it"
LSLICE = "one thin even slice of lentil sandwich bread, soft and fine-crumbed, pale golden-beige with pumpkin and sunflower seeds through it, golden crust"
SANDW = "a sandwich of two slices of the pale golden lentil bread filled with sliced tomato, crisp lettuce and sliced cucumber, cut in half"
fr = [T(1, f"He leans in very close to the camera and holds {LSLICED.replace(' on a wooden board', ' on a small wooden board')} right up at the lens with both hands, tilted toward it.",
        "sliced lentil bread", f"On the board: {LSLICED}." + SCALE("board"), "Secretive, knowing look straight into the lens."),
      T(2, f"He leans in very close to the camera behind a fine metal sieve over {LBOWL} at the bottom of the frame right against the lens. His right hand tips a bowl of {SOAKED} into the sieve and the water drains through; his left hand holds the sieve's handle.",
        "sieve of red lentils", f"In the sieve: {DRAINED}, water dripping into the bowl below."),
      T(3, f"He leans in very close to the camera behind {JAR} at the bottom of the frame right against the lens. His right hand tips the sieve and {DRAINED} slide into the jar; his left hand holds a small bowl of {SEEDS}.",
        "blender jar", f"In the jar: {DRAINED}, sliding in. In the small bowl: {SEEDS}."),
      T(4, f"He leans in very close to the camera behind {JAR} at the bottom of the frame right against the lens, with {DRAINED} and {SEEDS} in it. His right hand tips a small white measuring spoon of white baking powder into the jar; his left hand pinches salt over it.",
        "blender jar", f"In the jar: {DRAINED} with {SEEDS} on top, the baking powder going in. Not blended yet."),
      X(5, f"Looking straight down into {JAR}: {DRAINED}; a small bowl tips {SEEDS} in on top of them.", "tips the bowl of seeds", "holds the jar's handle", "FOOD LOCK: only lentils and seeds; nothing is blended yet."),
      T(6, f"He leans in very close to the camera and holds a clear glass measuring cup of water right up at the lens in his left hand, tilted toward it; his right hand stirs a splash of pale golden apple cider vinegar into it with a small spoon; a small glass bottle of apple cider vinegar stands beside it.",
        "measuring cup", "In the measuring cup: half a cup of water, faintly golden from the vinegar, the spoon stirring." + SCALE("measuring cup")),
      T(7, f"He leans in very close to the camera behind {JAR} at the bottom of the frame right against the lens, with lentils and seeds in it. His right hand pours the water from the clear measuring cup over them; his left hand holds the jar's handle.",
        "blender jar", f"In the jar: {DRAINED} and {SEEDS}, the water going in. " + LIQ("faintly golden water", "measuring cup")),
      X(8, f"Looking straight down into {JAR}: the blade spins and the lentils, seeds and water turn into {LBATTER}.", "holds the lid down", "holds the jar's handle", "FOOD LOCK: one jar; it turns into a smooth thick batter."),
      T(9, f"He leans in close to the camera behind {LPAN} at the bottom of the frame right against the lens, full of {LBATTER}. His right hand smooths the top flat with a spatula; his left hand holds the edge of the pan.",
        "loaf pan", f"In the pan: {LBATTER}, being smoothed flat. Not baked."),
      T(10, f"He leans in very close to the camera and holds {LOAF.replace('a baked', 'a whole baked')} right up at the lens with both hands, tilted toward it, one end sliced open to show the soft inside.",
        "lentil loaf", f"In his hands: {LOAF}, one end cut, soft fine crumb showing." + SCALE("loaf"), "Proud, amazed look straight into the lens."),
      T(11, f"He leans in very close to the camera behind a wooden board at the bottom of the frame right against the lens with {LOAF} on it. His right hand cuts a thin even slice with a bread knife; his left hand steadies the loaf.",
        "loaf on a board", f"On the board: {LOAF}, a thin slice falling away clean, no crumbs."),
      X(12, f"Close view of {LOAF} on a wooden board: a bread knife cuts a thin, even slice that falls away clean and whole, no crumbs.", "holds the bread knife", "steadies the loaf", "COUNT LOCK: one loaf, one knife; the slice stays whole."),
      T(13, f"He holds {LSLICE} right up at the lens with his right hand, the slice bending a little without breaking; his left hand holds the board with the loaf lower in the frame.",
        "slice of lentil bread", f"In his right hand: {LSLICE}." + SCALE("slice"), "Warm, convincing look straight into the lens."),
      T(14, f"He leans in very close to the camera and holds {LBOWL} heaped with dry red lentils right up at the lens with his right hand, tilted toward it; his left hand holds a small bowl of {SEEDS} lower in the frame.",
        "bowl of red lentils", f"In the bowl: dry split red lentils, bright orange. In the small bowl: {SEEDS}." + SCALE("bowl"), "Caring, knowing look straight into the lens."),
      T(15, f"He holds {SANDW} right up at the lens with both hands, the cut side facing the camera.",
        "sandwich", f"In his hands: {SANDW}. The bread holds together perfectly." + SCALE("sandwich"), "Happy, satisfied look straight into the lens."),
      X(16, f"Close view of {LSLICE} held over a wooden board: two fingers bend it gently into a curve and it springs back without cracking or crumbling.", "bends the slice", "holds the board", "COUNT LOCK: one slice; it never breaks.")]
lines = [("l1", 2, f"{WHO} will never tell you that.", ZT("sieve"), "His right hand keeps the bowl tipped; the left hand holds the sieve still.", None),
         ("l2", 2, "If you soak red lentils in water for about four hours, drain them,", ZT("sieve"), "His right hand keeps the bowl tipped; the left hand holds the sieve still.", None),
         ("l3", 3, "transfer them to a blender, and add sunflower seeds, pumpkin seeds,", ZT("blender jar"), "His right hand keeps tipping the sieve slowly; the left hand holds the bowl of seeds still.", None),
         ("l4", 4, "a pinch of salt, and a teaspoon of baking powder.", ZT("blender jar"), "His right hand tips the spoon slowly; the left hand lets a pinch of salt fall.", None),
         ("l5", 6, "Then stir a splash of apple cider vinegar into half a cup of water,", ZT("measuring cup"), "His right hand keeps stirring slowly; the left hand holds the cup still.", None),
         ("l6", 7, "pour it over the lentils, blend it until smooth, let it sit for a few minutes,", ZT("blender jar"), "His right hand keeps pouring slowly; the left hand stays on the handle.", None),
         ("l7", 9, "transfer it to a loaf pan, smooth it down, and bake it.", ZT("loaf pan"), "His right hand keeps smoothing slowly; the left hand stays on the pan.", None),
         ("l8", 10, "You end up with the softest sandwich bread with no flour and no yeast", ZT("loaf"), "He holds the loaf still with both hands.", None),
         ("l9", 11, "that slices perfectly and never falls apart.", ZT("loaf"), "His right hand finishes the slice slowly; the left hand steadies the loaf.", None),
         ("l10", 13, "It is packed with plant protein.", ZT("bread slice"), "He holds the slice still; he does not eat it.", None),
         ("l11", 14, "The lentils give you fiber that keeps you regular and feeds the good bacteria in your gut.", ZT("lentils"), "He holds both bowls still.", None),
         ("l12", 13, "They also keep your blood sugar steady.", SLOW, "He holds the slice still; he does not eat it.", None),
         ("l13", 15, "And it keeps you full for hours without the heavy bloated feeling regular bread gives you.", ZT("sandwich"), "He holds the sandwich still; he does not eat it.", None),
         ("l14", 1, f"In {PLACE}, we have always understood that the foods that sustain you longest", SLOW, STILLB("board"), None),
         ("l15", 14, "are the ones built from beans and seeds, not from refined flour and additives.", SLOW, "He holds both bowls still.", None)]
cs = [("seeds", 5, 4, f"the seeds tip in on top of the lentils; {ZOOM('blender jar')}", "One jar; only lentils and seeds; nothing is blended."),
      ("blend", 8, 4, f"the blade spins and everything turns into a smooth thick batter; {ZOOM('blender jar')}", "One jar; the batter stays thick and pale orange."),
      ("slice", 12, 4, f"the knife cuts a thin slice that falls away whole; {ZOOM('bread')}", "One loaf, one knife; no crumbs; the slice stays whole."),
      ("payoff", 16, 4, f"the slice bends into a curve and springs back; {ZOOM('bread slice')}", "One slice; it never cracks or breaks.")]
cues = [("seeds", W("l3", "sunflower"), S("l4", 0.0), 0.3, "jf"), ("blend", W("l6", "blend"), S("l7", 0.0), 0.3, "jf"),
        ("slice", W("l9", "slices"), S("l10", 0.0), 0.3, "jf"), ("payoff", W("l13", "full"), S("l14", 0.0), 0.3, "jf")]
rows = [(1, "talking", lines[0][2] + " / " + lines[13][2], "holds the sliced lentil loaf", "both: board", "board", "sliced loaf", "unchanged"),
        (2, "talking while preparing", lines[1][2], "drains soaked lentils in a sieve", "right: bowl, left: sieve", "sieve", "soaked", "drained"),
        (3, "talking while preparing", lines[2][2], "tips lentils into the blender", "right: sieve, left: seeds", "blender", "empty", "+ lentils"),
        (4, "talking while preparing", lines[3][2], "adds baking powder and salt", "right: spoon, left: pinch", "blender", "+ seeds", "+ baking powder"),
        (5, "food overlay", "sunflower seeds", "seeds tip onto the lentils", "right: bowl, left: jar", "blender", "lentils", "+ seeds"),
        (6, "talking while preparing", lines[4][2], "stirs vinegar into water", "right: spoon, left: cup", "measuring cup", "water", "+ vinegar"),
        (7, "talking while preparing", lines[5][2], "pours the water into the blender", "right: cup, left: handle", "blender", "dry", "+ water"),
        (8, "food overlay", "blend", "everything blends into batter", "right: lid, left: handle", "blender", "+ water", "batter"),
        (9, "talking while preparing", lines[6][2], "smooths batter in the loaf pan", "right: spatula, left: pan", "loaf pan", "batter", "smooth"),
        (10, "talking", lines[7][2], "holds the baked loaf", "both: loaf", "none", "baked", "unchanged"),
        (11, "talking while preparing", lines[8][2], "cuts a slice", "right: knife, left: loaf", "board", "whole loaf", "sliced"),
        (12, "food overlay", "slices", "knife cuts a clean slice", "right: knife, left: loaf", "board", "loaf", "slice"),
        (13, "talking", lines[9][2] + " / " + lines[11][2], "holds one slice at the lens", "right: slice, left: board", "board", "slice", "unchanged"),
        (14, "talking", lines[10][2] + " / " + lines[14][2], "holds a bowl of red lentils", "right: lentils, left: seeds", "bowl", "dry lentils", "unchanged"),
        (15, "talking", lines[12][2], "holds a sandwich", "both: sandwich", "none", "sandwich", "unchanged"),
        (16, "payoff overlay", "full", "slice bends and springs back", "right: slice, left: board", "board", "slice", "bent")]
finish(f"lentilbread-{K}", "Red lentil bread", fr, lines, cs, cues,
       f"{WHO.split()[0]},never,tell,soak,red,lentils,four,hours,drain,blender,sunflower,pumpkin,seeds,salt,baking,powder,apple,cider,vinegar,water,blend,smooth,loaf,pan,bake,softest,sandwich,bread,flour,yeast,slices,perfectly,plant,protein,fiber,regular,bacteria,gut,blood,sugar,full,hours,bloated,{PLACE.split()[-1]},sustain,beans,refined,additives",
       rows, ("whole lentil loaf", "the whole baked lentil sandwich loaf on a wooden board", f"On the board: {LOAF}, whole, nothing else.", "board"),
       ("plate of lentil bread", "a small white plate", f"On the plate: two slices of the lentil bread made into {SANDW.replace('a sandwich of two slices of the pale golden lentil bread', 'a sandwich')}, nothing else.", "plate"))

# ---------------- SCRIPT 3: THE REAL VILLAGE SALAD (one salad per character) ----------------
# (name of the fake salad, dish line, held "real" key ingredient + not-line, prep line, bottle line, dressing line, juice line, benefit lines,
#  ingredient looks, key prop look, dressing look, carb look, cue word ingredients, cue word dressing)
SAL = {
 "greek-grandma": dict(
    you="You call this a Greek salad?", here="In Greece, nobody makes it like this. This is horiatiki, the village salad.",
    ingr="Tomato, cucumber, red onion, green pepper, Kalamata olives.", key="Feta, not crumbled. One big piece on top, and everybody breaks off their own.",
    bottle="Dressing from a bottle? No.", dress="Olive oil, a little vinegar, oregano. That's it.", juice="And the juice at the bottom, that's for the bread, my doll.",
    ben1="This is the real one. The olive oil gives you the good fats your heart loves.", ben2="And the village grown vegetables are real fiber for your gut.",
    ingl="big wedges of ripe red tomato, thick half-moons of cucumber, rings of red onion, rings of green bell pepper and whole dark purple Kalamata olives",
    keyl="one thick rectangular slab of white feta, whole, uncrumbled", keyact="lays one thick whole slab of white feta on top of the salad",
    dressl="a golden stream of olive oil, a splash of red wine vinegar and a pinch of dried oregano",
    carbl="a thick piece of crusty white village bread", carbact="dips a thick piece of crusty white bread into the red olive-oil juice at the bottom of the bowl",
    real="the real Greek village salad: " , cue1="cucumber", cue2="oregano", serif="Greek,Greece,horiatiki,village,lettuce,tomato,cucumber,onion,pepper,Kalamata,olives,feta,crumbled,piece,bottle,olive,oil,vinegar,oregano,juice,bread,doll,real,fats,heart,fiber,gut"),
 "korean-chef": dict(
    you="You call this a Korean salad?", here="In Korea, nobody makes it like this. This is oi muchim, the spicy cucumber salad.",
    ingr="Cucumber, onion, garlic, green onion, sesame seeds.", key="Cucumber, not sliced thin. Big thick chunks, salted first, and squeezed so they crunch.",
    bottle="Dressing from a bottle? No.", dress="Gochugaru, a little soy sauce, sesame oil. That's it.", juice="And the juice at the bottom, that's for the rice, my friend.",
    ben1="This is the real one. The sesame oil gives you the good fats your heart loves.", ben2="And the fresh vegetables are real fiber for your gut.",
    ingl="thick chunks of green cucumber, thin slices of white onion, minced garlic, chopped green onion and toasted sesame seeds",
    keyl="a handful of thick salted cucumber chunks", keyact="squeezes a handful of thick salted cucumber chunks in his fist over the bowl, water dripping out",
    dressl="bright red gochugaru chili flakes, a splash of dark soy sauce and a thin golden stream of sesame oil",
    carbl="a small bowl of steamed white rice", carbact="spoons the red juice from the bottom of the salad bowl over a small bowl of steamed white rice",
    real="", cue1="garlic", cue2="sesame", serif="Korean,Korea,oi,muchim,spicy,lettuce,cucumber,onion,garlic,green,sesame,seeds,thick,chunks,salted,squeezed,crunch,bottle,gochugaru,soy,sauce,oil,juice,rice,friend,real,fats,heart,fresh,fiber,gut"),
 "mexican-grandma": dict(
    you="You call this a Mexican salad?", here="In Mexico, nobody makes it like this. This is ensalada de nopales, the cactus salad.",
    ingr="Nopales, tomato, white onion, cilantro, serrano pepper.", key="Queso fresco, not shredded. One big block on top, and everybody crumbles their own.",
    bottle="Dressing from a bottle? No.", dress="Lime, a little olive oil, oregano. That's it.", juice="And the juice at the bottom, that's for the tortilla, mija.",
    ben1="This is the real one. The olive oil gives you the good fats your heart loves.", ben2="And the nopales are real fiber for your gut.",
    ingl="bright green strips of cooked nopal cactus paddle, diced red tomato, diced white onion, chopped fresh cilantro and thin slices of green serrano pepper",
    keyl="one thick block of white queso fresco, whole, unshredded", keyact="sets one thick whole block of white queso fresco on top of the salad",
    dressl="lime juice squeezed from a lime half, a thin stream of olive oil and a pinch of dried oregano",
    carbl="a warm folded corn tortilla", carbact="dips a warm folded corn tortilla into the juice at the bottom of the salad bowl",
    real="", cue1="tomato", cue2="oregano", serif="Mexican,Mexico,ensalada,nopales,cactus,lettuce,tomato,onion,cilantro,serrano,pepper,queso,fresco,shredded,block,crumbles,bottle,lime,olive,oil,oregano,juice,tortilla,mija,real,fats,heart,fiber,gut"),
 "japanese-grandma": dict(
    you="You call this a Japanese salad?", here="In Japan, nobody makes it like this. This is sunomono, the cucumber seaweed salad.",
    ingr="Cucumber, wakame seaweed, ginger, sesame seeds, a few shrimp.", key="Cucumber, not chopped. Sliced thin like paper, and salted until it goes soft.",
    bottle="Dressing from a bottle? No.", dress="Rice vinegar, a little soy sauce, sugar. That's it.", juice="And the vinegar at the bottom, that's for the rice, my dear.",
    ben1="This is the real one. The sesame seeds give you the good fats your heart loves.", ben2="And the seaweed and cucumber are real fiber for your gut.",
    ingl="paper-thin rounds of green cucumber, dark green rehydrated wakame seaweed, thin shreds of pale ginger, white sesame seeds and a few small pink cooked shrimp",
    keyl="paper-thin rounds of cucumber falling from a knife", keyact="slices a cucumber paper-thin with a sharp knife on a small wooden board, the thin rounds falling in a neat row",
    dressl="clear rice vinegar, a splash of dark soy sauce and a small spoon of white sugar",
    carbl="a small bowl of steamed white rice", carbact="spoons the clear vinegar dressing from the bottom of the salad bowl over a small bowl of steamed white rice",
    real="", cue1="ginger", cue2="soy", serif="Japanese,Japan,sunomono,cucumber,seaweed,lettuce,wakame,ginger,sesame,seeds,shrimp,chopped,sliced,thin,paper,salted,soft,bottle,rice,vinegar,soy,sauce,sugar,dear,real,fats,heart,fiber,gut")}
if K in SAL:
    D = SAL[K]
    FAKE = "a wide glass bowl of chopped pale iceberg lettuce drowned in thick white creamy bottled dressing, a few sad cherry tomatoes and croutons on top"
    SALBOWL = "a wide shallow white ceramic salad bowl"
    REAL = f"{D['ingl']}, generously piled, glistening"
    FINALS = f"{REAL}, {D['dressl'].split(',')[0]} pooled at the bottom of the bowl" + (f", {D['keyl']} on top" if K in ("greek-grandma", "mexican-grandma") else "")
    BOTTLE = "a plastic squeeze bottle of creamy white salad dressing from the store, its label turned away from the camera"
    # owner 2026-12-25 board flag: "In the hook have the two salad bowls side by side to compare"
    fr = [T(1, f"He leans in very close to the camera behind two bowls standing side by side on the counter at the bottom of the frame right against the lens: on the left, {FAKE}; on the right, {SALBOWL} full of {FINALS}. His right hand points a fork at the lettuce bowl on the left, pulling a face at it; his left hand rests on the counter beside the right bowl.",
            "two salad bowls side by side", f"On the left: {FAKE}. On the right: {SALBOWL} full of {FINALS}, no lettuce at all. Exactly two bowls, both fully in view side by side, the same size; one fork in his right hand." + SCALE("bowls"), "Disapproving, playful frown straight into the lens."),
          T(2, f"He leans in very close to the camera and holds {SALBOWL} right up at the lens with both hands, tilted toward it, full of {FINALS}.",
            "bowl of salad", f"In the bowl: {FINALS}. No lettuce at all." + SCALE("bowl"), "Proud, knowing look straight into the lens."),
          T(3, f"He leans in very close to the camera and holds one whole head of pale iceberg lettuce right up at the lens with his right hand, shaking his head; his left hand holds {SALBOWL} of the real salad lower in the frame.",
            "head of lettuce", f"In his right hand: one head of iceberg lettuce. In the bowl: {FINALS}." + SCALE("lettuce"), "Playful, refusing look straight into the lens."),
          T(4, f"He leans in very close to the camera behind {SALBOWL} at the bottom of the frame right against the lens, half full of {D['ingl']}. His right hand tips more of them from a small wooden chopping board into the bowl; his left hand steadies the rim of the bowl.",
            "salad bowl", f"In the bowl: {D['ingl']}, being added. No lettuce. No dressing yet."),
          X(5, f"Looking straight down into {SALBOWL}: {D['ingl']} tumble into the bowl from a small wooden chopping board.", "tips the chopping board", "holds the rim of the bowl", "FOOD LOCK: no lettuce; no dressing yet."),
          T(6, f"He leans in very close to the camera behind {SALBOWL} at the bottom of the frame right against the lens, full of {D['ingl']}. His right hand {D['keyact']}; his left hand steadies the rim of the bowl.",
            "salad bowl", f"In the bowl: {D['ingl']}. In his right hand: {D['keyl']}."),
          T(7, f"He leans in very close to the camera and holds {BOTTLE} right up at the lens with his right hand, tilted toward it, frowning at it; his left hand holds {SALBOWL} of the real salad lower in the frame.",
            "bottle of dressing", f"In his right hand: {BOTTLE}. In the bowl: {REAL}." + SCALE("bottle"), "Disapproving, playful look straight into the lens."),
          T(8, f"He leans in very close to the camera behind {SALBOWL} at the bottom of the frame right against the lens, full of {REAL}. His right hand adds {D['dressl']} over it; his left hand steadies the rim of the bowl.",
            "salad bowl", f"In the bowl: {REAL}, the dressing going on."),
          X(9, f"Looking straight down into {SALBOWL}: {REAL}; {D['dressl']} fall over it.", "adds the dressing", "holds the rim of the bowl", "FOOD LOCK: one bowl; no lettuce; no creamy dressing."),
          T(10, f"He leans in very close to the camera behind {SALBOWL} at the bottom of the frame right against the lens, the salad mostly eaten, a pool of juice and dressing at the bottom. His right hand {D['carbact']}; his left hand steadies the rim of the bowl.",
            "salad bowl", f"In the bowl: a few pieces of the salad left and a glossy pool of juice and dressing at the bottom. In his right hand: {D['carbl']}."),
          T(11, f"He holds {SALBOWL} right up at the lens with his left hand, tilted toward it, full of {FINALS}; his right hand points at it.",
            "bowl of salad", f"In the bowl: {FINALS}." + SCALE("bowl"), "Warm, convincing look straight into the lens."),
          T(12, f"He leans in very close to the camera and holds a handful of the fresh whole vegetables of this salad right up at the lens in both hands: {D['ingl'].replace('big wedges of ', '').replace('thick half-moons of ', '')}, uncut where possible.",
            "fresh vegetables", f"In his hands: fresh whole vegetables, bright and crisp." + SCALE("vegetables"), "Caring, knowing look straight into the lens."),
          X(13, f"Close view into {SALBOWL}: {D['carbact'].replace('dips', 'a hand dips').replace('spoons', 'a spoon pours')}.", "holds it", "holds the rim of the bowl", "COUNT LOCK: one bowl; nothing else appears.")]
    lines = [("v1", 1, D["you"], ZT("two bowls"), "His fork stays pointed at the lettuce bowl; both bowls stay still on the counter.", None),
             ("v2", 2, D["here"], ZT("bowl"), "He holds the bowl still with both hands.", None),
             ("v3", 1, "Same thing? No.", SLOW, "His fork stays pointed at the lettuce bowl; both bowls stay still on the counter.", None),
             ("v4", 3, "Yours? Lettuce. Mine? Never.", ZT("lettuce"), "He holds the lettuce and the bowl still.", None),
             ("v5", 4, D["ingr"], ZT("bowl"), "His right hand keeps tipping slowly; the left hand stays on the rim.", None),
             ("v6", 6, D["key"], ZT("bowl"), "His right hand finishes the movement slowly and holds still; the left hand stays on the rim.", None),
             ("v7", 7, D["bottle"], ZT("bottle"), "He holds the bottle and the bowl still.", None),
             ("v8", 8, D["dress"], ZT("bowl"), "His right hand keeps adding the dressing slowly; the left hand stays on the rim.", None),
             ("v9", 10, D["juice"], ZT("bowl"), "His right hand keeps the movement slow; the left hand stays on the rim; he does not eat.", None),
             ("v10", 11, D["ben1"], ZT("bowl"), "He holds the bowl still; he does not eat it.", None),
             ("v11", 12, D["ben2"], ZT("vegetables"), "He holds the vegetables still.", None)]
    cs = [("ingr", 5, 4, f"the vegetables tumble into the bowl; {ZOOM('bowl')}", "One bowl, one board; no lettuce; nothing else appears."),
          ("dress", 9, 4, f"the dressing falls over the salad; {ZOOM('bowl')}", "One bowl; no lettuce; no creamy dressing."),
          ("payoff", 13, 4, f"the juice at the bottom of the bowl is scooped up; {ZOOM('bowl')}", "One bowl; nothing else appears.")]
    cues = [("ingr", W("v5", D["cue1"]), S("v6", 0.0), 0.3, "jf"), ("dress", W("v8", D["cue2"]), S("v9", 0.0), 0.3, "jf"),
            ("payoff", W("v9", "bottom"), S("v10", 0.0), 0.3, "jf")]
    rows = [(1, "talking", D["you"] + " / Same thing? No.", "points a fork at the lettuce bowl beside the real salad", "right: fork, left: counter", "two bowls", "fake vs real", "unchanged"),
            (2, "talking", D["here"], "holds the real salad", "both: bowl", "bowl", "real salad", "unchanged"),
            (3, "talking", "Yours? Lettuce. Mine? Never.", "holds a head of lettuce, shaking head", "right: lettuce, left: bowl", "none", "lettuce", "unchanged"),
            (4, "talking while preparing", D["ingr"], "tips vegetables into the bowl", "right: board, left: rim", "bowl", "half full", "full"),
            (5, "food overlay", D["cue1"], "vegetables tumble in", "right: board, left: rim", "bowl", "half full", "full"),
            (6, "talking while preparing", D["key"], "the key step", "right: key prop, left: rim", "bowl", "vegetables", "key step"),
            (7, "talking", D["bottle"], "holds a bottle of dressing, frowning", "right: bottle, left: bowl", "bowl", "undressed", "unchanged"),
            (8, "talking while preparing", D["dress"], "adds the dressing", "right: dressing, left: rim", "bowl", "undressed", "dressed"),
            (9, "food overlay", D["cue2"], "dressing falls over the salad", "right: dressing, left: rim", "bowl", "undressed", "dressed"),
            (10, "talking while preparing", D["juice"], "uses the juice at the bottom", "right: carb, left: rim", "bowl", "eaten", "juice used"),
            (11, "talking", D["ben1"], "holds the finished salad", "left: bowl, right: pointing", "bowl", "finished", "unchanged"),
            (12, "talking", D["ben2"], "holds fresh vegetables", "both: vegetables", "none", "fresh", "unchanged"),
            (13, "payoff overlay", "bottom", "juice scooped from the bottom", "right: carb, left: rim", "bowl", "eaten", "juice used")]
    finish(f"salad-{K}", "The real village salad", fr, lines, cs, cues, D["serif"], rows,
           ("bowl of salad", SALBOWL, f"In the bowl: {FINALS}, nothing else.", "bowl"),
           ("plate of salad", "a small white plate", f"On the plate: one served portion of {FINALS.replace(' pooled at the bottom of the bowl', ' over it')}, a fork beside it, nothing else.", "plate"))

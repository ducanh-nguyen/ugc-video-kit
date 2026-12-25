# Recipe file for tools/mkpacks.py: the 2026-12-26 batch (pumpkin bread, apple cake, New Year fried chicken).
# Scripts word for word as the owner sent them 2026-12-25 (approved the same day, "keep it as it is"); only [COUNTRY] and script 3's two [INGREDIENT] blanks are filled.
# Every photo shows the person doing what the line says, tool and food large at the lens. CTA = presets.json cta (finished dish visual).
JAR = "a tall clear glass blender jar"
MBOWL = "a large clear glass mixing bowl"
POTB = "a medium stainless steel pot on the stove"
LEAN = "He leans in very close to the camera"
def UP(what): return f"{LEAN} and holds {what} right up at the lens"
def BEHIND(what): return f"{LEAN} behind {what} at the bottom of the frame right against the lens"
def pack(slug, title, shots, lines, cs, cues, serif, dA, dB):
    """shots: [(photo, what we see)] ; rows of the shot plan are built from the lines and cutaways"""
    talk = {}
    for l in lines: talk.setdefault(l[1], []).append(l[2])
    rows = [(f["n"], "talking" if f["n"] in talk else "overlay", " / ".join(talk.get(f["n"], [])) or next(c[0] for c in cs if c[1] == f["n"]),
             G(act), "as in the photo", "as in the photo", "as in the photo", "as in the action") for f, act in shots]
    finish(f"{slug}-{K}", title, [f for f, _ in shots], lines, cs, cues, serif, rows, dA, dB)

# ---------------- SCRIPT 1: PUMPKIN BREAD ----------------
RAWP = "one half of a small round orange pumpkin, raw, cut side toward the lens, bright orange flesh, stringy middle and flat white seeds, half a green stem on top"
COOKP = "one half of a small pumpkin, boiled very soft, skin still on, deep orange and wet, light steam rising"
CHUNKP = "soft boiled pumpkin chunks with their orange skin still on"
PASTEP = "a smooth, thick, bright orange pumpkin paste"
BATP = "a thick, smooth, orange-gold pumpkin batter"
LOAFP = "a dark metal loaf pan lined with white parchment paper, the paper sticking up above two sides"
SLP = "a golden-orange pumpkin loaf cake on a wooden board, two thick slices cut and leaning off the end, the inside moist, soft and evenly orange"
SLICEP = "one thick slice of golden-orange pumpkin loaf cake, moist and evenly orange inside"
s = [(T(1, UP(RAWP) + " with his right hand; his left hand is raised, palm out, saying no.", "half pumpkin", f"In his right hand: {RAWP}. Exactly one pumpkin half." + SCALE("pumpkin half"), "Playful, refusing look straight into the lens."), "holds half a raw pumpkin at the lens, saying no"),
     (T(2, BEHIND(POTB) + ", full of boiling water. His right hand lowers " + RAWP.replace(", cut side toward the lens", "") + " into the water with a big slotted spoon; his left hand holds the pot's handle.", "pot of boiling pumpkin", "In the pot: boiling water and exactly one pumpkin half, skin on, half under the water."), "lowers the pumpkin half, skin on, into boiling water"),
     (T(3, f"{LEAN}. His left hand holds {COOKP} right up at the lens, tilted toward it; his right hand scoops the seeds and strings out of it with a large metal spoon, a heap of seeds on the spoon.", "boiled pumpkin half and the spoon", f"In his left hand: {COOKP}. On the spoon: wet seeds and orange strings. One pumpkin half, one spoon."), "scoops the seeds out of the boiled pumpkin"),
     (X(4, f"Looking down at {COOKP}, seeds already gone, lying on a wooden board: a chef's knife has just cut the green stem off.", "holds the chef's knife", "holds the pumpkin half steady, fingertips curled back from the blade", "FOOD LOCK: one pumpkin half, one stem piece, one knife."), "cuts the stem off"),
     (X(5, f"Looking down into {JAR}: {CHUNKP} drop into the open jar.", "drops a chunk of pumpkin into the jar", "holds the jar's handle", "FOOD LOCK: only pumpkin chunks, skin on; no seeds."), "drops the pumpkin chunks into the blender"),
     (T(6, UP(JAR + f" full of {CHUNKP}") + " with both hands, tilted a little toward it.", "blender jar", f"In the jar: {CHUNKP}, not blended yet. Nothing else." + SCALE("blender jar"), "Mischievous, 'wait for it' look straight into the lens."), "holds the blender jar full of pumpkin, skin and all"),
     (T(7, UP(JAR + f" a third full of {PASTEP}") + " with both hands, tilted toward it.", "blender jar of orange paste", f"In the jar: {PASTEP}. Nothing else." + SCALE("blender jar"), "Excited look straight into the lens."), "holds the jar of thick orange paste"),
     (X(8, f"Looking straight down into {JAR}: {CHUNKP} being blended into {PASTEP}, the blade spinning.", "holds the lid's edge", "holds the jar's handle", "FOOD LOCK: only pumpkin in the jar; every bit of skin is orange, nothing green. The jar fills the frame edge to edge."), "pumpkin spins into a thick orange paste"),
     (T(9, BEHIND(MBOWL) + f". His right hand tips {JAR} and {PASTEP} pours into the bowl; his left hand steadies the rim of the bowl.", "mixing bowl", f"In the bowl: {PASTEP}, filling. No eggs, no flour yet. " + LIQ("thick orange pumpkin paste", "jar")), "pours the paste into the bowl"),
     (X(10, f"Looking straight down into {MBOWL} of {PASTEP}: three raw eggs already lie on the paste and the fourth drops out of its cracked shell.", "holds the cracked eggshell over the bowl", "holds the rim of the bowl", "COUNT LOCK: four yolks in total, no more; one bowl; no flour yet."), "the fourth egg drops onto the paste"),
     (X(11, f"Looking straight down into {MBOWL} of {PASTEP} with four raw eggs on top: a cup of pale almond flour tips in.", "tips a measuring cup of almond flour", "holds the rim of the bowl", "COUNT LOCK: four yolks; one bowl; nothing mixed yet."), "almond flour falls into the bowl"),
     (T(12, BEHIND(MBOWL + f" of {BATP}") + ". His right hand tips a teaspoon heaped with brown cinnamon over the bowl, right at the lens, a little cloud of cinnamon falling; his left hand steadies the rim of the bowl.", "teaspoon of cinnamon and the bowl", f"In the bowl: {BATP}. On the spoon: ground cinnamon. One teaspoon."), "tips a teaspoon of cinnamon into the bowl"),
     (X(13, f"Looking straight down into {MBOWL} of {BATP}: a thick golden stream of honey runs into it from a small glass jar.", "tips the honey jar", "holds the rim of the bowl", LIQ("golden honey", "jar")), "a thick stream of honey runs in"),
     (T(14, BEHIND(LOAFP) + f". His right hand tips {MBOWL} and a thick ribbon of {BATP} pours into the pan; his left hand holds the edge of the pan.", "loaf pan", f"In the pan: {BATP}, half full and filling. " + LIQ("thick orange batter", "bowl")), "pours the batter into the lined loaf pan"),
     (noperson(15, OVENV + f"{LOAFP}, full of orange pumpkin batter risen into a golden dome{ONRACK}." + GLOW, OVENE), "the loaf rises in the oven"),
     (T(16, UP(SLP) + " with his left hand under the board; his right hand pulls one thick slice away toward the lens so the moist inside shows.", "sliced pumpkin loaf", f"On the board: {SLP}." + SCALE("board"), "Delighted, proud look straight into the lens."), "pulls a moist slice away from the loaf"),
     (T(17, f"{LEAN} and holds {SLICEP} right up at the lens with both hands, breaking it in half, soft crumbs falling.", "slice of pumpkin bread", f"In his hands: {SLICEP}, broken into two halves, no dark bits and no pieces of skin inside." + SCALE("slice"), "Playful, knowing look straight into the lens."), "breaks a slice open: smooth crumb, no skin"),
     (T(18, f"{LEAN}. His left hand holds a small plate with a piece of boiled orange pumpkin skin right up at the lens; his right hand presses a spoon straight through the soft skin, squashing it into a purée.", "plate of soft pumpkin skin and the spoon", "On the plate: one piece of boiled orange pumpkin skin, half squashed under the spoon." + SCALE("plate"), "Showing, convincing look straight into the lens."), "squashes the soft boiled skin with a spoon"),
     (T(19, UP("one large curved piece of raw orange pumpkin skin, shiny outside, a thin layer of flesh inside") + " with his right hand.", "piece of pumpkin skin", "In his right hand: one curved piece of orange pumpkin skin, nothing else." + SCALE("piece of pumpkin skin"), "Caring, knowing look straight into the lens."), "holds a piece of pumpkin skin at the lens"),
     (T(20, UP(f"a small white plate with {SLICEP}") + " with his right hand; his left palm rests flat on his stomach.", "slice of pumpkin bread", f"On the plate: {SLICEP}." + SCALE("plate"), "Relaxed, happy smile straight into the lens."), "holds a slice up, hand on stomach")]
lines = [("p1", 1, f"In {PLACE}, we never eat pumpkin.", ZT("pumpkin"), "His right hand holds the pumpkin still; his left hand makes one small 'no' wave.", None),
 ("p2", 2, "Instead, we boil half a pumpkin for twenty minutes, skin and all.", SUPER("pumpkin half", "steaming pot", "the pumpkin half bobs in the boiling water", 1, 2.3), "His right hand lets the pumpkin sink and holds the spoon still; the left hand stays on the handle.", None),
 ("p3", 3, "Then scoop out the seeds, cut off the stem, and throw it in the blender.", ZT("pumpkin half"), "His right hand keeps scooping the seeds out slowly; the left hand holds the pumpkin still.", None),
 ("p4", 6, "Your family will think you lost your mind, but wait for it.", ZT("blender jar"), "He holds the jar still with both hands.", None),
 ("p5", 7, "Blend it until it becomes a thick orange paste.", ZT("blender jar"), "He holds the jar still with both hands.", None),
 ("p6", 9, "Pour it into a bowl, then add in four eggs, two cups of almond flour, and gently mix it all together.", ZT("bowl"), "His right hand keeps pouring slowly; the left hand stays on the rim.", None),
 ("p7", 12, "One teaspoon of cinnamon, three quarters of a cup of honey, and one teaspoon of baking powder.", ZT("bowl"), "His right hand tips the spoon slowly and then holds it still; the left hand stays on the rim.", None),
 ("p8", 14, "Mix it all together and pour it into a lined loaf pan and bake it at 350 degrees for 55 minutes.", ZT("loaf pan"), "His right hand keeps the bowl tipped; the left hand stays on the pan.", None),
 ("p9", 16, "You get a soft, moist pumpkin bread with no wheat, no butter, and no white sugar.", ZT("pumpkin bread"), "His right hand pulls the slice away slowly, then holds it still.", None),
 ("p10", 17, "And no, you won't notice the skin.", ZT("slice"), "He pulls the two halves apart slowly; he does not eat it.", None),
 ("p11", 18, "The boiling makes it so soft it blends right in.", ZT("plate"), "His right hand presses the spoon down slowly once; the left hand holds the plate still.", None),
 ("p12", 19, "Pumpkin skin is full of fiber that helps feed the good bacteria in your gut,", ZT("pumpkin skin"), "He holds the skin still.", None),
 ("p13", 20, "so you feel light instead of bloated.", ZT("slice"), "He holds the plate still; his left palm stays on his stomach; he does not eat.", None)]
cs = [("stem", 4, 4, f"the knife finishes the cut and the stem rolls away; {ZOOM('pumpkin')}", "One knife, one pumpkin half; the fingers stay away from the blade."),
 ("drop", 5, 4, f"the pumpkin chunk drops into the jar; {ZOOM('blender jar')}", "One jar; only pumpkin."),
 ("blend", 8, 4, f"the blade spins and the pumpkin turns into a smooth orange paste; {ZOOM('blender jar')}", "One jar; nothing new appears."),
 ("eggs", 10, 4, f"the fourth egg drops onto the paste; {ZOOM('bowl')}", "Four yolks in total; one bowl."),
 ("flour", 11, 4, f"the almond flour tips into the bowl; {ZOOM('bowl')}", "Four yolks; one cup; one bowl."),
 ("honey", 13, 4, f"the honey keeps running into the bowl; {ZOOM('bowl')}", "One honey jar, one bowl."),
 ("oven", 15, 4, "the orange loaf slowly rises and domes; the camera holds still", "One loaf pan; no hands, no person; the oven door stays closed.")]
cues = [("stem", W("p3", "cut"), W("p3", "throw"), 0.3), ("drop", W("p3", "throw"), S("p4", 0.0), 0.3, "jf"), ("blend", W("p5", "until"), S("p6", 0.0), 0.3, "jf"),
 ("eggs", W("p6", "four"), W("p6", "two"), 0.3), ("flour", W("p6", "two"), W("p6", "gently"), 0.3), ("honey", W("p7", "three"), W("p7", "baking"), 0.3), ("oven", W("p8", "bake"), S("p9", 0.0), 0.3, "jf")]
pack("pumpkinbread", "Pumpkin bread", s, lines, cs, cues, f"{PLACE},pumpkin,boil,twenty,skin,seeds,stem,blender,family,mind,wait,thick,orange,paste,eggs,almond,flour,cinnamon,honey,baking,powder,loaf,350,55,soft,moist,wheat,butter,sugar,boiling,fiber,gut,bacteria,light,bloated",
 ("whole pumpkin loaf", "the whole golden-orange pumpkin loaf cake on a wooden board", "On the board: one whole golden-orange pumpkin loaf, risen high with one crack along the top, nothing else.", "board"),
 ("slices of pumpkin bread", "a small white plate", f"On the plate: two thick slices of golden-orange pumpkin loaf, moist inside, nothing else.", "plate"))

# ---------------- SCRIPT 2: APPLE CAKE ----------------
PIE = "a real McDonald's baked apple pie: a small rectangular golden-brown pastry turnover, about 13 cm long, with slits across the top"
CARTON = "its real red McDonald's cardboard sleeve with the yellow golden arches logo, sharp and correct"
APW = "two whole red apples, skin on"
APB = "boiled whole apples, very soft, the red skin faded and wrinkled"
PASTEA = "a smooth, thick, pale golden-beige apple paste"
BATA = "a thick, completely smooth, pale golden apple batter with no apple cubes, chunks or pieces in it"
PANA = "a round dark metal cake pan lined with white parchment paper"
CAKE = "a round golden-brown apple cake, its whole top covered by a neat circle of overlapping paper-thin apple slices with red edges, baked golden and shiny"
WEDGE = "one thick wedge of golden apple cake, moist and soft inside, thin baked apple slices on top"
s = [(T(1, f"{LEAN} and holds {PIE}, huge right at the lens, in both hands, breaking it apart in the middle, the hot glossy apple filling with small apple cubes oozing out between the two halves; {CARTON} stands on the counter just below his hands.", "apple pie", f"In his hands: exactly one apple pie, broken into two halves still joined by dripping apple filling. On the counter: {CARTON}." + SCALE("pie"), "Disapproving, playful look straight into the lens."), "breaks a McDonald's apple pie apart at the lens"),
 (T(2, BEHIND(POTB) + f", full of boiling water with one whole red apple in it. His right hand lowers the second whole red apple into the water with a big slotted spoon; his left hand holds the pot's handle.", "pot of boiling apples", f"In the pot: boiling water. Exactly {APW} in total: one in the water, one on the spoon."), "lowers two whole apples into boiling water"),
 (T(3, f"{LEAN}. His left hand holds one half of a boiled apple right up at the lens, cut side toward it, soft and steaming, skin on; his right thumb and index finger pull the dark seeds out of the core.", "boiled apple half", "In his left hand: one soft boiled apple half, pale golden flesh, dark seeds in the middle, one seed between his fingertips." + SCALE("apple half")), "pulls the seeds out of a boiled apple"),
 (X(4, f"Looking down at one of the {APB} on a wooden board: a chef's knife cuts it open, the soft flesh falling apart, steam rising.", "holds the chef's knife", "holds the apple steady, fingertips curled back from the blade", "FOOD LOCK: one apple, one knife."), "cuts the boiled apple open"),
 (X(5, f"Looking down into {JAR}: soft boiled apple halves with their skin on drop into the open jar.", "drops an apple half into the jar", "holds the jar's handle", "COUNT LOCK: exactly four apple halves in total from two apples: three lying in the jar and one in his hand, none hidden underneath; cores already scooped out, no seeds; one jar. The jar fills the frame edge to edge."), "drops the apple halves into the blender"),
 (T(6, UP(JAR + " with four soft boiled apple halves in it, skin on") + " with both hands, tilted a little toward it.", "blender jar of apples", "In the jar: four boiled apple halves, skin on, not blended yet." + SCALE("blender jar"), "Mischievous, 'wait for it' look straight into the lens."), "holds the jar of boiled apples, skin and all"),
 (T(7, UP(JAR + f" a third full of {PASTEA}") + " with both hands, tilted toward it.", "blender jar of apple paste", f"In the jar: {PASTEA}. Nothing else." + SCALE("blender jar"), "Excited look straight into the lens."), "holds the jar of thick apple paste"),
 (X(8, f"Looking straight down into {JAR}: soft boiled apples being blended into {PASTEA}, the blade spinning.", "holds the lid's edge", "holds the jar's handle", "FOOD LOCK: only apples in the jar."), "apples spin into a thick paste"),
 (T(9, BEHIND(MBOWL) + f". His right hand tips {JAR} and {PASTEA} pours into the bowl; his left hand steadies the rim of the bowl.", "mixing bowl", f"In the bowl: {PASTEA}, filling. No eggs, no flour yet. " + LIQ("thick golden apple paste", "jar")), "pours the apple paste into the bowl"),
 (X(10, f"Looking straight down into {MBOWL} of {PASTEA}: three raw eggs already lie on the paste and the fourth drops out of its cracked shell.", "holds the cracked eggshell over the bowl", "holds the rim of the bowl", "COUNT LOCK: four yolks in total, no more; no flour yet."), "the fourth egg drops onto the paste"),
 (X(11, f"Looking straight down into {MBOWL} of {PASTEA} with four raw eggs on top: a cup of pale almond flour tips in.", "tips a measuring cup of almond flour", "holds the rim of the bowl", "COUNT LOCK: four yolks; one bowl; nothing mixed yet."), "almond flour falls into the bowl"),
 (T(12, BEHIND(MBOWL + f" of {BATA}") + ". His right hand tips a teaspoon heaped with brown cinnamon over the bowl, right at the lens, a little cloud of cinnamon falling; his left hand steadies the rim of the bowl.", "teaspoon of cinnamon and the bowl", f"In the bowl: {BATA}. On the spoon: ground cinnamon. One teaspoon."), "tips a teaspoon of cinnamon into the bowl"),
 (X(13, f"Looking straight down into {MBOWL} of {BATA}: a thick golden stream of honey runs into it from a small glass jar.", "tips the honey jar", "holds the rim of the bowl", LIQ("golden honey", "jar")), "a thick stream of honey runs in"),
 (T(14, BEHIND(PANA) + f". His right hand tips {MBOWL} and a thick ribbon of {BATA} pours into the pan; his left hand holds the edge of the pan.", "round cake pan", f"In the pan: {BATA}, half full and filling. No apple slices yet. " + LIQ("thick golden batter", "bowl")), "pours the batter into the round pan"),
 (X(15, "Looking down at one raw red apple on a wooden board: a chef's knife cuts it into paper-thin, almost see-through slices with red edges, a fan of thin slices beside it.", "holds the chef's knife", "holds the apple steady, fingertips curled back from the blade", "FOOD LOCK: one apple, one knife."), "slices an apple paper thin"),
 (T(16, BEHIND(PANA + f" full of {BATA}") + ", tilted toward the lens. His right hand lays the last paper-thin apple slice into a neat overlapping circle on top; his left hand holds the edge of the pan.", "cake pan with the circle of apple slices", f"In the pan: raw {BATA}, a neat circle of overlapping paper-thin raw apple slices with red edges on top. Not baked yet."), "lays the thin slices on top in a circle"),
 (noperson(17, OVENV + f"{PANA}, a circle of thin apple slices on top turning golden{ONRACK}." + GLOW, OVENE), "the cake turns golden in the oven"),
 (T(18, f"{LEAN} and holds {CAKE} on a flat plate right up at the lens with his left hand, tilted so the apple circle faces the lens; his right hand lifts {WEDGE} out toward the lens on a cake server.", "apple cake", f"On the plate: {CAKE}, one wedge being lifted out." + SCALE("cake"), "Delighted, proud look straight into the lens."), "lifts a moist wedge out of the apple cake"),
 (T(19, UP(CAKE + " on a flat plate") + " with both hands, tilted so the apple circle faces the lens.", "apple cake", f"On the plate: {CAKE}, whole, not cut." + SCALE("cake"), "Proud, convincing look straight into the lens."), "holds the whole cake at the lens"),
 (T(20, f"{LEAN} and holds a fork with one big moist bite of the apple cake right up at the lens in his right hand, his face right behind it; his left hand holds a small plate with {WEDGE} below it.", "forkful of apple cake", "On the fork: one bite of golden apple cake. On the plate: the rest of the wedge." + SCALE("fork"), "Playful, knowing look straight into the lens."), "holds a forkful of cake at the lens"),
 (T(21, f"{LEAN}. His left hand holds a small plate with one half of a boiled apple, skin on, right up at the lens; his right hand presses a spoon down and squashes it flat into soft purée.", "plate with the squashed apple", "On the plate: one boiled apple half, skin on, half squashed under the spoon." + SCALE("plate"), "Showing, convincing look straight into the lens."), "squashes a boiled apple with a spoon"),
 (T(22, UP("one long curl of shiny red apple peel hanging from his fingers") + " with his right hand; his left hand holds the peeled apple lower in the frame.", "curl of apple peel", "In his right hand: one long curl of red apple peel. In his left hand: one peeled apple." + SCALE("peel"), "Caring, knowing look straight into the lens."), "holds a long curl of apple peel at the lens"),
 (T(23, UP(f"a small white plate with {WEDGE}") + " with his right hand; his left palm rests flat on his stomach.", "wedge of apple cake", f"On the plate: {WEDGE}." + SCALE("plate"), "Relaxed, happy smile straight into the lens."), "holds the cake up, hand on stomach")]
lines = [("a1", 1, f"In {PLACE}, we never eat McDonald's apple pie.", SUPER("apple pie", "broken pie", "the hot apple filling oozes out", 1, 2.3), "He slowly pulls the two halves apart; he does not eat it.", None),
 ("a2", 2, "Instead, we boil two whole apples for one hour, skin and all.", ZT("pot"), "His right hand lets the apple go and holds the spoon still; the left hand stays on the handle.", None),
 ("a3", 3, "Then cut them open, pull out the seeds, and throw them in the blender.", ZT("apple half"), "His right hand pulls the seeds out slowly; the left hand holds the apple still.", None),
 ("a4", 6, "Your family will think you lost your mind, but wait for it.", ZT("blender jar"), "He holds the jar still with both hands.", None),
 ("a5", 7, "Blend it until it becomes a thick apple paste.", ZT("blender jar"), "He holds the jar still with both hands.", None),
 ("a6", 9, "Pour it into a bowl, then add in four eggs, two cups of almond flour,", ZT("bowl"), "His right hand keeps pouring slowly; the left hand stays on the rim.", None),
 ("a7", 12, "one teaspoon of cinnamon, half a cup of honey, and one teaspoon of baking powder.", ZT("bowl"), "His right hand tips the spoon slowly and then holds it still; the left hand stays on the rim.", None),
 ("a8", 14, "Mix it all together, pour it into a round cake pan, slice one apple paper thin,", ZT("cake pan"), "His right hand keeps the bowl tipped; the left hand stays on the pan.", None),
 ("a9", 16, "and lay the slices on top in a circle, and bake it at 350 degrees for 45 minutes.", ZT("cake pan"), "His right hand lays the slice down slowly; the left hand stays on the pan.", None),
 ("a10", 18, "You get a soft, moist apple cake that tastes like the inside of that apple pie,", ZT("apple cake"), "His right hand lifts the wedge slowly toward the lens; the left hand holds the plate still.", None),
 ("a11", 19, "with no wheat, no butter, and no white sugar.", ZT("apple cake"), STILLB("plate"), None),
 ("a12", 20, "And no, you can't taste the skin.", ZT("fork"), "He holds the fork and the plate still; he does not eat it.", None),
 ("a13", 21, "The boiling makes it melt right in.", ZT("plate"), "His right hand presses the spoon down slowly once; the left hand holds the plate still.", None),
 ("a14", 22, "Apple peel is full of a fiber called pectin that feeds the good bacteria in your gut,", ZT("apple peel"), "He holds the peel and the apple still.", None),
 ("a15", 23, "so you wake up light instead of bloated.", ZT("cake"), "He holds the plate still; his left palm stays on his stomach; he does not eat.", None)]
cs = [("open", 4, 4, f"the knife cuts the soft apple open; {ZOOM('apple')}", "One knife, one apple; the fingers stay away from the blade."),
 ("drop", 5, 4, f"the apple half drops into the jar; {ZOOM('blender jar')}", "One jar; only apples."),
 ("blend", 8, 4, f"the blade spins and the apples turn into a smooth paste; {ZOOM('blender jar')}", "One jar; nothing new appears."),
 ("eggs", 10, 4, f"the fourth egg drops onto the paste; {ZOOM('bowl')}", "Four yolks in total; one bowl."),
 ("flour", 11, 4, f"the almond flour tips into the bowl; {ZOOM('bowl')}", "Four yolks; one cup; one bowl."),
 ("honey", 13, 4, f"the honey keeps running into the bowl; {ZOOM('bowl')}", "One honey jar, one bowl."),
 ("slice", 15, 4, f"the knife cuts one more paper-thin slice; {ZOOM('apple slices')}", "One knife, one apple; the fingers stay away from the blade."),
 ("oven", 17, 4, "the apple slices slowly turn golden; the camera holds still", "One round pan; no hands, no person; the oven door stays closed.")]
cues = [("open", W("a3", "cut"), W("a3", "pull"), 0.3), ("drop", W("a3", "throw"), S("a4", 0.0), 0.3, "jf"), ("blend", W("a5", "until"), S("a6", 0.0), 0.3, "jf"),
 ("eggs", W("a6", "four"), W("a6", "two"), 0.3), ("flour", W("a6", "two"), S("a7", 0.0), 0.3, "jf"), ("honey", W("a7", "half"), W("a7", "baking"), 0.3),
 ("slice", W("a8", "slice"), S("a9", 0.0), 0.3, "jf"), ("oven", W("a9", "bake"), S("a10", 0.0), 0.3, "jf")]
pack("applecake", "Apple cake", s, lines, cs, cues, f"{PLACE},McDonald's,apple,pie,boil,hour,skin,seeds,blender,family,mind,wait,thick,paste,eggs,almond,flour,cinnamon,honey,baking,powder,round,paper,thin,circle,350,45,soft,moist,inside,wheat,butter,sugar,melt,peel,pectin,fiber,gut,bacteria,light,bloated",
 ("whole apple cake", "the whole round apple cake on a flat plate", f"On the plate: {CAKE}, whole, nothing else.", "cake"),
 ("wedge of apple cake", "a small white plate", f"On the plate: {WEDGE}, a fork beside it, nothing else.", "plate"))

# ---------------- SCRIPT 3: NEW YEAR FRIED CHICKEN ----------------
I1, I2, I2V = {"korean-chef": ("Korean chili flakes", "rice wine", "clear rice wine from a small ceramic cup"), "mexican-grandma": ("smoky chipotle", "orange juice", "orange juice from a small glass"),
 "greek-grandma": ("dried oregano", "white wine", "pale white wine from a small glass"), "japanese-grandma": ("soy sauce", "sake", "clear sake from a small ceramic cup")}[K]
MARL = {"korean-chef": "red Korean chili flakes", "mexican-grandma": "dark red smoky chipotle sauce", "greek-grandma": "dried green oregano", "japanese-grandma": "brown soy sauce"}[K]
RAWC = f"bite-size pieces of raw chicken thigh coated in {MARL}, minced garlic and grated ginger"
CHK = "bite-size pieces of deep-fried chicken thigh with a craggy, crackly, deep golden-brown potato-starch crust"
PALE = "bite-size fried chicken pieces with a pale blond, light golden crust"
OILP = "a deep black iron pot of clear hot bubbling oil on the stove"
s = [(T(1, f"{LEAN} and holds a large plate heaped high with {CHK} right up at the lens with his left hand, tilted toward it; with his right hand he pulls the top piece apart right in front of the lens, juicy white meat inside, steam rising.", "plate of fried chicken", f"On the plate: a heap of {CHK}. In his right hand: one piece torn open, fully cooked, white and juicy inside." + SCALE("plate"), "Festive, inviting smile straight into the lens."), "tears open crispy fried chicken at the lens"),
 (T(2, f"{LEAN}. He grates a big knob of fresh ginger on a metal hand grater held right up at the lens: his left hand holds the grater, his right hand rubs the ginger down it, pale shreds falling into {MBOWL} of {RAWC} just below.", "ginger and metal grater", f"In his hands: one knob of ginger and one metal grater, both huge in the frame. In the bowl below: {RAWC}." + SCALE("grater")), "grates ginger over the bowl of chicken"),
 (X(3, "Looking down at raw boneless chicken thighs on a wooden board: a chef's knife cuts them into bite-size pieces.", "holds the chef's knife", "holds the chicken steady, fingertips curled back from the blade", "FOOD LOCK: raw pink chicken thigh, one knife, one board."), "cuts chicken thighs into bites"),
 (X(4, f"Looking straight down into {MBOWL} of {RAWC}: a splash of {I2V} pours in.", "tips the small vessel", "holds the rim of the bowl", LIQ(I2, "small vessel")), f"a splash of {I2} goes in"),
 (T(5, BEHIND("a wide shallow white bowl of fine white potato starch") + ". His right hand lifts one bite of raw chicken, completely coated in thick white starch, right up at the lens, powder falling; his left hand holds the rim of the bowl.", "starch-coated piece of chicken and the bowl of starch", "In his right hand: one raw chicken bite fully coated in white potato starch. In the bowl: white starch with a few coated pieces."), "coats a piece of chicken in potato starch"),
 (T(6, BEHIND(OILP) + ". His right hand lowers starch-coated chicken pieces into the oil with a metal spider strainer, bubbles rising around them; his left hand stays well away from the pot, resting on the counter.", "pot of bubbling oil", "In the pot: hot oil, small bubbles, five white starch-coated chicken pieces going in. Not golden yet."), "lowers the chicken into bubbling oil"),
 (T(7, UP(f"a metal wire rack with {PALE}") + " with both hands, tilted toward it, tiny drops of oil falling.", "rack of pale fried chicken", f"On the rack: {PALE}, resting after the first fry." + SCALE("rack"), "Knowing, 'one more step' look straight into the lens."), "holds the once-fried chicken resting on a rack"),
 (noperson(8, f"MACRO CLOSE-UP from slightly above, the phone 20 cm from {OILP}: {CHK} bubble hard in the oil and fill the frame, a metal spider strainer resting under them.", f"Only the {ch['stove']}; the kitchen is a thin soft blur."), "the second fry turns it deep golden"),
 (T(9, f"{LEAN} and squeezes half a lemon right up at the lens with his right hand, juice dripping onto a plate heaped with {CHK} that his left hand holds just below, tilted toward the lens.", "lemon half and the plate of fried chicken", f"In his right hand: one lemon half, squeezed, juice dripping. On the plate: a heap of {CHK}." + SCALE("lemon"), "Proud, satisfied smile straight into the lens."), "squeezes lemon over the fried chicken")]
lines = [("f1", 1, f"In {PLACE}, New Year's dinner is fried chicken and this is the one I make.", SUPER("fried chicken", "torn piece of chicken", "steam rises from the juicy meat", 1.5, 3), "He slowly pulls the piece apart; he does not eat it.", None),
 ("f2", 2, f"Cut chicken thighs into bites with {I1}, grated ginger, garlic and a splash of {I2}.", ZT("ginger and the grater"), "His right hand keeps grating slowly; the left hand holds the grater still.", None),
 ("f3", 5, "Coat every piece in potato starch.", ZT("coated chicken"), "His right hand holds the piece still, powder falling; the left hand stays on the rim.", None),
 ("f4", 6, "Fry them at 320 degrees for four minutes.", ZT("bubbling oil"), "His right hand lowers the strainer slowly and holds it still; the oil never splashes out.", None),
 ("f5", 7, "Rest them then fry again for one minute so they stay crispy.", ZT("fried chicken"), STILLB("rack"), None),
 ("f6", 9, "A squeeze of lemon and it's perfect.", ZT("lemon"), "His right hand squeezes slowly; the left hand holds the plate still; he does not eat.", None)]
cs = [("cut", 3, 4, f"the knife cuts one more bite; {ZOOM('chicken')}", "One knife, one board; the fingers stay away from the blade."),
 ("splash", 4, 4, f"the {I2} splashes over the chicken; {ZOOM('bowl')}", "One bowl; nothing else pours."),
 ("again", 8, 4, f"the chicken bubbles hard and turns deep golden; {ZOOM('chicken')}", "One pot; no hands; nothing splashes out.")]
cues = [("cut", S("f2", 0.0), W("f2", "with"), 0.3, "jf"), ("splash", W("f2", "splash"), S("f3", 0.0), 0.3, "jf"), ("again", W("f5", "again"), S("f6", 0.0), 0.3, "jf")]
pack("friedchicken", "New Year's fried chicken", s, lines, cs, cues, f"{PLACE},New,Year's,dinner,fried,chicken,make,thighs,{I1.replace(' ', ',')},ginger,garlic,{I2.replace(' ', ',')},potato,starch,320,four,Rest,again,crispy,lemon,perfect",
 ("plate of fried chicken", "a large plate", f"On the plate: a heap of {CHK}, two lemon wedges beside them, nothing else.", "plate"),
 ("bowl of fried chicken", "a small bowl", f"In the bowl: five {CHK.replace('bite-size pieces', 'bite-size pieces')}, one lemon wedge, nothing else.", "bowl"))

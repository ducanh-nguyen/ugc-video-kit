# Recipe file for tools/mkpacks.py: the 2026-12-28 batch (turkey breakfast sausage, avocado buns, tofu chocolate mousse).
# Scripts word for word as the owner sent them 2026-12-27; only the [BLANKS] are filled. CTA = presets.json cta (owner wording 2026-12-27, "has 99").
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
BOWL = "a large clear glass mixing bowl"

# ---------------- SCRIPT 1: TURKEY BREAKFAST SAUSAGE ----------------
HEART = "one realistic fist-sized anatomical heart model, worn out, dull brown and dirty, its surface covered in thick yellowish fat tissue and greasy grime, no blood"
PACKG = 'one plastic-wrapped American supermarket pack of raw pork breakfast sausage links with a red, white and blue label facing the camera, large, sharp and spelled correctly, with ONLY these words on it: "BREAKFAST SAUSAGE" and "PORK"; an invented generic label, no real brand name or logo'
TURK = "pale pink raw ground turkey"
MIXT = "raw ground turkey mixed with grated apple, chopped green spinach, smoked paprika POWDER already rubbed in (only a faint rusty tint on the meat) and tiny brown flax flecks; NO pieces of red pepper, bell pepper, chili, tomato or carrot anywhere"
RAWP = "eight small round raw turkey patties flecked with green spinach, white sesame seeds on top"
DONE = "small round browned turkey sausage patties flecked with green spinach, golden sesame seeds on top"
TRAYP = "a dark metal baking tray lined with parchment"
s = [(T(1, f"{LEAN}. His right hand holds {HEART} right up at the lens; his left hand holds {PACKG} beside it.", "worn-out heart and the sausage pack", f"In his right hand: {HEART}. In his left hand: {PACKG}. Exactly one heart and one pack." + SCALE("heart"), "Serious, warning look straight into the lens."), "holds a worn-out fatty heart and a sausage pack at the lens"),
 (T(2, BEHIND(f"{BOWL} of {TURK}") + ". His right hand rubs one whole red apple on a metal box grater that his left hand holds over the bowl, pale apple shreds falling onto the turkey.", "apple, grater and the bowl", f"In the bowl: {TURK} with pale grated apple on top. One apple, one grater. No garlic, no spinach yet."), "grates an apple into the ground turkey"),
 (X(3, f"Looking straight down into {BOWL} of {TURK} with grated apple and a little minced garlic on it: a handful of fresh green spinach leaves falls in.", "drops the spinach", "holds the rim of the bowl", "FOOD LOCK: turkey, grated apple, minced garlic, spinach; nothing mixed yet."), "a handful of spinach falls in"),
 (T(4, BEHIND(f"{BOWL} of {TURK}, grated apple, garlic and green spinach") + ". His right hand tips a teaspoon of bright red smoked paprika right up at the lens; his left hand holds the rim.", "spoon of paprika and the bowl", "On the spoon: bright red smoked paprika. In the bowl: turkey, grated apple, garlic, spinach, a pinch of green sage. One spoon. Not mixed yet."), "tips smoked paprika into the bowl"),
 (X(5, f"Looking straight down into {BOWL} of {MIXT}: one hand mixes it all together.", "mixes the turkey", "holds the rim of the bowl", "FOOD LOCK: one bowl, one even mixture, no loose spices left."), "mixes it all together by hand"),
 (T(6, UP("one small round raw turkey patty flecked with green spinach") + f" between both palms, over {TRAYP} with more raw patties just below.", "raw patty and the tray", "In his hands: exactly one raw patty. On the tray: exactly seven raw patties, EXACTLY EIGHT with the one in his hands. No sesame seeds yet." + SCALE("patty")), "shapes a small patty at the lens"),
 (X(7, f"Looking straight down at {TRAYP} with {RAWP}: more white sesame seeds fall on them.", "sprinkles sesame seeds", "holds the edge of the tray", "COUNT LOCK: exactly eight raw patties."), "sprinkles sesame seeds on the patties"),
 (noperson(8, OVENV + f"{TRAYP} with eight {DONE}, sizzling{ONRACK}." + GLOW, OVENE), "the patties brown in the oven"),
 (T(9, UP(f"a plate with four {DONE} next to two sunny-side-up fried eggs") + " with both hands, tilted toward it, steam rising.", "plate of sausage patties and eggs", f"On the plate: exactly four {DONE} and exactly two fried eggs with whole yellow yolks." + SCALE("plate"), "Proud, inviting smile straight into the lens."), "holds the sausage and eggs plate at the lens"),
 (T(10, f"{LEAN}. Both hands hold one browned turkey patty broken in half right up at the lens, the juicy steaming inside facing the camera.", "juicy broken patty", "In his hands: exactly one patty in two halves, browned outside, fully cooked pale juicy inside with green spinach flecks, no pink." + SCALE("patty") + " SAME PATTY AS THE OTHER SHOTS: a small round breakfast sausage patty about 6 cm wide and 1.5 cm thick, browned, golden sesame seeds on its top, green spinach flecks; it is NOT a burger. The two halves are held in the fingertips and are clearly smaller than the hands. It looks large only because it is right at the lens.", "Delighted look straight into the lens."), "breaks a juicy patty open at the lens"),
 (T(11, UP("a small wooden bowl of brown ground flax seeds") + " with his right hand and a big bunch of fresh green spinach with his left hand, side by side.", "flax seeds and spinach", "In his right hand: one small bowl of ground flax seeds. In his left hand: one bunch of spinach." + SCALE("bowl"), "Caring, knowing look straight into the lens."), "holds flax seeds and spinach"),
 (T(12, UP(f"one of the {DONE} on a fork") + " with his right hand; his left hand is raised beside it, palm out, saying no.", "sausage patty on a fork", "On the fork: exactly one browned patty. Nothing in his left hand." + SCALE("patty") + " SAME PATTY AS THE OTHER SHOTS: a small round breakfast sausage patty about 6 cm wide and 1.5 cm thick, it is NOT a burger: it covers only about the width of three of the fingers of the raised hand and is clearly smaller than the palm; the fork head is almost as wide as the patty. The patty and the raised hand are at the same distance from the lens.", "Reassuring, confident look straight into the lens."), "holds one patty on a fork, saying no to salt")]
lines = [("s1", 1, "Stop spiking your blood pressure with your morning sausage.", SUPER("worn-out heart", "brown, fatty surface of the heart", "the greasy fat on it glistens", 1, 2.3), "He holds the heart and the pack still; the heart does not beat, drip or change; the label stays exactly as in the photo.", None),
 ("s2", 2, "Grate an apple into a pound of ground turkey, add two cloves of garlic, a handful of spinach,", ZT("apple and the bowl"), "His right hand grates the apple slowly; the left hand holds the grater still.", None),
 ("s3", 4, "a pinch of sage, half a teaspoon of smoked paprika, and a spoonful of ground flax seeds, and mix it all together.", ZT("bowl"), "One hand tips the spoon once, all the powder falls off it into the bowl, and the spoon is EMPTY, bare shiny metal, from then until the last frame; no powder ever comes back on the spoon. The empty spoon leaves through its own side of the picture and does not come back. The other hand stays on the rim.", None),
 ("s4", 6, "Shape it into small patties, sprinkle sesame seeds on top, and bake them at 400 degrees for 20 minutes.", ZT("patty"), "Both palms press the patty gently; it stays whole.", None),
 ("s5", 9, "You just made the perfect breakfast sausage for your morning eggs.", ZT("sausage patties"), "He holds the plate still with both hands.", None),
 ("s6", 10, "It is juicy, smoky, and tastes like it came straight from a diner.", ZT("juicy patty"), f"He holds the two halves still, steam rising; {NOEAT}.", None),
 ("s7", 11, "It is high in protein, and the flax seeds and spinach are packed with fiber and potassium.", ZT("flax seeds and spinach"), "He holds both still.", None),
 ("s8", 12, "Since there is no added salt at all, it will not spike your blood pressure like regular sausage.", ZT("sausage patty"), f"His left hand makes one small 'no' wave; the fork stays still; {NOEAT}.", None)]
cs = [("spinach", 3, 4, f"the spinach leaves keep falling into the bowl; {ZOOM('bowl')}", "One bowl; only spinach falls."),
 ("mix", 5, 4, f"the hand mixes the turkey slowly; {ZOOM('bowl')}", "One bowl, one mixing hand; the other hand stays on the rim."),
 ("sesame", 7, 4, f"the sesame seeds keep falling on the patties; {ZOOM('patties')}", "Exactly eight patties, one tray; only sesame seeds fall."),
 ("oven", 8, 4, "the patties sizzle and turn golden brown; the camera holds still", "Exactly eight patties; no hands, no person; the oven door stays closed.")]
cues = [("spinach", W("s2", "handful"), S("s3", 0.0), 0.3, "jf"), ("mix", W("s3", "mix"), S("s4", 0.0), 0.3, "jf"),
 ("sesame", W("s4", "sprinkle"), W("s4", "bake"), 0.3), ("oven", W("s4", "bake"), S("s5", 0.0), 0.3, "jf")]
pack("turkeysausage", "Turkey apple breakfast sausage", s, lines, cs, cues, "Stop,blood,pressure,morning,sausage,apple,pound,turkey,two,garlic,spinach,sage,smoked,paprika,flax,seeds,patties,sesame,400,20,perfect,breakfast,eggs,juicy,smoky,diner,protein,fiber,potassium,salt,regular",
 ("plate of sausage patties", "a large plate", f"On the plate: eight {DONE}, nothing else.", "plate"),
 ("sausage and eggs plate", "a small white plate", f"On the plate: two {DONE} and one sunny-side-up fried egg, nothing else.", "plate"))

# ---------------- SCRIPT 2: AVOCADO BUNS ----------------
MASH = "smooth orange cooked sweet potato mashed with bright green avocado"
BATT = "a thick, smooth, pale green-orange sweet potato and avocado dough"
RAWB = "six round, smooth, pale green-orange raw buns"
BUNS = "round, soft, golden-brown baked buns with shiny tops and white sesame seeds"
CRUMB = "soft, moist, pale green-gold crumb"
s = [(T(1, BEHIND(f"{BOWL} with soft cooked orange sweet potato and a halved ripe green avocado in it") + ". His right hand presses a metal potato masher into it; his left hand holds the rim.", "bowl of sweet potato and avocado", f"In the bowl: {MASH}, half mashed, orange and green clearly visible. One masher. No eggs, no yogurt yet.", "Secret-sharing smile straight into the lens."), "mashes sweet potato with avocado"),
 (T(2, BEHIND(f"{BOWL} of {MASH}") + ". His right hand tips a small glass bowl of thick white Greek yogurt into it, right up at the lens; his left hand holds the rim.", "yogurt and the bowl", f"In the bowl: {MASH}, exactly two raw eggs with whole yellow yolks, white yogurt going in. Not mixed yet."), "adds Greek yogurt over the eggs"),
 (X(3, f"Looking straight down into {BOWL} of {BATT}: a wooden spoon stirs it smooth.", "stirs with a wooden spoon", "holds the rim of the bowl", "FOOD LOCK: one even smooth dough, no yolks, no lumps, one spoon."), "stirs the dough smooth"),
 (T(4, BEHIND(f"{TRAYP} with {RAWB}") + ". His right hand brushes shiny egg yolk on the nearest bun with a small pastry brush, right at the lens; his left hand holds the edge of the tray.", "tray of buns and the brush", f"On the tray: exactly {RAWB}. One pastry brush with yellow egg yolk. No sesame seeds yet."), "brushes the buns with egg yolk"),
 (X(5, f"Looking straight down at {TRAYP} with {RAWB}, tops shiny with egg yolk: white sesame seeds fall on them.", "sprinkles sesame seeds", "holds the edge of the tray", "COUNT LOCK: exactly six raw buns."), "sprinkles sesame seeds on the buns"),
 (noperson(6, OVENV + f"{TRAYP} with six {BUNS}{ONRACK}." + GLOW, OVENE), "the buns turn golden in the oven"),
 (T(7, UP(f"{TRAYP} with six {BUNS}") + " with both hands in folded thick oven gloves, tilted toward it, steam rising.", "tray of golden buns", f"On the tray: exactly six {BUNS}." + SCALE("tray"), "Delighted look straight into the lens."), "holds the tray of golden buns"),
 (T(8, f"{LEAN}. Both hands pull one golden sesame bun apart right up at the lens, steam rising from the {CRUMB}.", "bun pulled apart", f"In his hands: exactly one bun in two halves, golden sesame top, {CRUMB}." + SCALE("bun") + " SAME BUN AS THE OTHER SHOTS: a small soft dinner bun about 8 cm wide, smooth shiny golden-brown top with only a light scatter of white sesame seeds on the crown, smooth plain sides; it is NOT a big seeded loaf. The two halves together are no wider than one of the hands; the fingers look big beside them. It looks large only because it is right at the lens.", "Amazed, happy look straight into the lens."), "pulls a soft bun apart at the lens"),
 (T(9, UP("one ripe avocado cut in half, the green flesh and the brown stone facing the camera") + ", one half in each hand.", "avocado halves", "In his hands: exactly two halves of one avocado, the stone in one half only." + SCALE("avocado"), "Caring, knowing look straight into the lens."), "holds the avocado halves at the lens"),
 (T(10, UP(f"one whole golden sesame bun from the {BUNS}") + " with his right hand; his left hand rests flat on his stomach.", "golden bun", "In his right hand: exactly one whole golden sesame bun. Nothing in his left hand." + SCALE("bun"), "Relaxed, reassuring smile straight into the lens."), "holds a bun, hand on the stomach")]
lines = [("b1", 1, f"Did you know that in {PLACE} we mash one sweet potato with avocado,", SUPER("sweet potato and avocado", "bowl of orange and green mash", "the masher presses into it", 1.5, 3), "His right hand presses the masher slowly; the left hand stays on the rim.", None),
 ("b2", 2, "add two eggs, half a cup of Greek yogurt, a little baking powder and a pinch of salt and mix everything together until it's smooth.", ZT("bowl"), "The hand that holds the small glass cup in the first frame tips the yogurt slowly and leaves through its own side of the picture with the empty cup. The other hand stays on the bowl rim the whole clip and never touches the cup. Exactly two yolks.", None),
 ("b3", 4, "Then shape it into buns, brush the tops with egg yolk, sprinkle on some sesame seeds", ZT("buns"), "One hand brushes one bun slowly; the other hand stays on the tray. His clothes stay exactly as in the first frame the whole clip. The sesame seeds are white.", None),
 ("b4", 7, "and bake them at 350 for 25 minutes until they're golden.", ZT("golden buns"), "He holds the tray still; exactly six buns.", None),
 ("b5", 8, "You get the softest avocado buns without a bit of flour in them.", ZT("soft bun"), f"Both hands pull the halves apart slowly; {NOEAT}.", None),
 ("b6", 9, "The avocado gives you healthy fats and fiber so they keep you full for hours.", ZT("avocado"), "He holds the avocado halves still.", None),
 ("b7", 10, "And with no white flour in them, they won't sit heavy in your stomach like regular bread.", ZT("bun"), f"He holds the bun still; {NOEAT}.", None)]
cs = [("stir", 3, 4, f"the spoon stirs the smooth dough slowly; {ZOOM('bowl')}", "One bowl, one spoon."),
 ("sesame", 5, 4, f"the sesame seeds keep falling on the buns; {ZOOM('buns')}", "Exactly six buns, one tray; only sesame seeds fall."),
 ("oven", 6, 4, "the buns turn golden; the camera holds still", "Exactly six buns; no hands, no person; the oven door stays closed.")]
cues = [("stir", W("b2", "mix"), S("b3", 0.0), 0.3, "jf"), ("sesame", W("b3", "sprinkle"), S("b4", 0.0), 0.3, "jf"), ("oven", W("b4", "350"), W("b4", "until"), 0.3)]
pack("avobuns", "Flourless avocado sweet potato buns", s, lines, cs, cues, f"{PLACE},mash,sweet,potato,avocado,two,eggs,yogurt,baking,powder,salt,smooth,buns,yolk,sesame,350,25,golden,softest,flour,healthy,fats,fiber,full,hours,heavy,stomach,bread",
 ("board of golden buns", "a wooden board", f"On the board: exactly six {BUNS}, nothing else.", "board"),
 ("plate with an opened bun", "a small white plate", f"On the plate: one golden sesame bun in two halves, {CRUMB} facing the camera, nothing else.", "plate"))

# ---------------- SCRIPT 3: TOFU CHOCOLATE MOUSSE ----------------
MING, FLAV, MINGV, MACT = {
 "greek-grandma": ("a little orange zest", "orange", "bright orange zest", "His right hand rubs one whole orange on a small metal hand grater that his left hand holds, orange zest falling into the blender jar just below"),
 "mexican-grandma": ("a pinch of cinnamon", "cinnamon", "brown ground cinnamon", "His right fingertips drop a pinch of brown ground cinnamon into the blender jar just below; his left hand holds the jar"),
 "korean-chef": ("a spoonful of yuja syrup", "yuja", "glossy golden yuja citrus syrup with thin peel strips", "His right hand tips a spoon of glossy golden yuja syrup with thin peel strips into the blender jar just below; his left hand holds the jar"),
 "japanese-chef": ("a spoonful of matcha", "matcha", "bright green matcha powder", "His right hand tips a small spoon of bright green matcha powder into the blender jar just below; his left hand holds the jar"),
 "japanese-grandma": ("a spoonful of matcha", "matcha", "bright green matcha powder", "His right hand tips a small spoon of bright green matcha powder into the blender jar just below; his left hand holds the jar")}[K]
MOU = "thick, glossy, silky dark chocolate mousse with soft swirls"
JAR = "a clear glass blender jar with the lid off, no logo"
TOFU = "one whole smooth white block of silken tofu"
GLASS = "a small clear dessert glass"
s = [(T(1, f"{LEAN}. His right hand lifts a big spoon heaped with {MOU} right up at the lens; his left hand holds {GLASS} full of it just below.", "spoon of chocolate mousse", f"On the spoon and in the glass: {MOU}. One spoon, one glass." + SCALE("spoon"), "Secret-sharing look straight into the lens."), "lifts a spoon of chocolate mousse at the lens"),
 (T(2, UP(f"{TOFU} on a small white plate") + " with both hands, tilted toward it.", "block of silken tofu", f"On the plate: {TOFU}, drained, no liquid." + SCALE("tofu"), "Playful, 'wait for it' look straight into the lens."), "shows the block of silken tofu"),
 (T(3, BEHIND(f"{JAR} with white silken tofu in it") + ". His right hand tips a spoon of dark cocoa powder over it, right up at the lens; his left hand holds the jar.", "spoon of cocoa and the jar", "In the jar: white silken tofu with dark cocoa powder on top. One spoon. No honey yet. Not blended."), "tips cocoa powder onto the tofu"),
 (X(4, f"Looking straight down into {JAR} of white silken tofu and dark cocoa powder: a thin golden stream of honey runs into it from a wooden honey dipper.", "holds the honey dipper", "holds the side of the jar", LIQ("golden honey", "honey dipper")), "honey runs onto the cocoa"),
 (T(5, f"{LEAN}. {MACT}.", f"{FLAV} and the blender jar", f"Going into the jar: {MINGV}. In the jar: white silken tofu, dark cocoa powder, golden honey. Not blended yet."), f"adds {MING}"),
 (T(6, BEHIND(f"{JAR} with white tofu, dark cocoa, honey and {MINGV} in it") + ". His left hand holds the jar; his right hand is raised beside it, palm out, saying no.", "blender jar", f"In the jar: white silken tofu, dark cocoa powder, honey, {MINGV}, in layers, not blended. Nothing in his right hand.", "Confident look straight into the lens."), "shows the jar, saying no cream, no eggs"),
 (T(7, f"{LEAN}. His left hand tilts {JAR} right up at the lens and his right hand lifts a spatula out of it, {MOU} hanging off it in a thick ribbon.", "jar and spatula of mousse", f"In the jar and on the spatula: {MOU}, fully smooth, no white bits. One spatula.", "Amazed look straight into the lens."), "lifts the silky mousse out of the jar"),
 (noperson(8, f"MACRO CLOSE-UP from the side, the phone 10 cm from a clear glass blender jar with its lid on, standing on its base: white tofu and dark cocoa spin into a smooth, dark, glossy chocolate cream. The jar fills the frame edge to edge.", f"Only the counter surface shows: {ch['counter']}."), "the blender turns it silky"),
 (T(9, UP(f"{GLASS} of {MOU}") + " with his right hand; his left hand holds a small plate with a few white cubes of silken tofu beside it.", "glass of mousse and the tofu", f"In the glass: {MOU}. On the plate: a few white tofu cubes." + SCALE("glass"), "Caring, knowing look straight into the lens."), "holds the mousse and tofu side by side"),
 (T(10, f"{LEAN}. His right hand sinks a spoon into {GLASS} of {MOU} that his left hand holds right up at the lens, a smooth curl of mousse on the spoon.", "glass of mousse", f"In the glass: {MOU}, topped with a little {MINGV}. One spoon." + SCALE("glass"), "Happy, guilt-free smile straight into the lens."), "takes a silky spoonful at the lens")]
lines = [("m1", 1, f"{WORD} chefs will never tell you that you can make chocolate mousse without any cream.", SUPER("chocolate mousse", "glossy chocolate mousse", "the mousse glistens on the spoon", 1.5, 3), f"He holds the spoon and the glass still; {NOEAT}.", None),
 ("m2", 2, "Here's how to do it. A block of silken tofu, drained,", ZT("tofu"), "He holds the plate still; the tofu wobbles a little and stays whole.", None),
 ("m3", 3, f"three spoons of cocoa powder, a drizzle of honey,", ZT("cocoa and the jar"), "One hand tips the spoon once, all the cocoa falls off it into the jar, and the spoon is EMPTY, bare shiny metal, from then until the last frame; no cocoa ever comes back on the spoon. The empty spoon leaves through its own side of the picture and does not come back. The other hand stays on the jar.", None),
 ("m4", 5, f"and {MING}.", ZT("blender jar"), f"The {FLAV} keeps going in slowly; the other hand stays still.", None),
 ("m5", 6, "No cream, no eggs, and a fraction of the fat.", ZT("blender jar"), "His right hand makes one small 'no' wave; the left hand stays on the jar.", None),
 ("m6", 7, "Throw it all in a blender for one minute, and it turns silky and smooth, just like real chocolate mousse.", ZT("silky mousse"), "The mousse slides slowly off the spatula; the left hand holds the jar still.", None),
 ("m7", 9, "The tofu is full of protein, so it keeps you full without that heavy feeling after dessert.", ZT("mousse"), "He holds both still.", None),
 ("m8", 10, f"With so little fat, there's no regret feeling later, and the cocoa and {FLAV} give it all the flavor you'd expect.", ZT("mousse"), f"The spoon lifts the mousse slowly; {NOEAT}.", None)]
cs = [("honey", 4, 4, f"the honey keeps running onto the cocoa; {ZOOM('jar')}", "One honey dipper, one jar."),
 ("blend", 8, 4, "the mixture spins and turns smooth, dark and glossy; the camera holds still", "One blender jar, the lid stays on; no hands, no person.")]
cues = [("honey", W("m3", "drizzle"), S("m4", 0.0), 0.3, "jf"), ("blend", W("m6", "blender"), W("m6", "silky"), 0.3)]
pack("tofumousse", "Chocolate mousse without cream", s, lines, cs, cues, f"{WORD},chefs,never,chocolate,mousse,cream,silken,tofu,drained,three,cocoa,honey,{FLAV},eggs,fraction,fat,blender,one,minute,silky,smooth,real,protein,full,heavy,dessert,regret,flavor",
 ("glass of chocolate mousse", "a large glass bowl", f"In the bowl: {MOU}, a little {MINGV} on top, nothing else.", "bowl"),
 ("dessert glass of mousse", GLASS, f"In the glass: {MOU}, a little {MINGV} on top, nothing else.", "glass"))

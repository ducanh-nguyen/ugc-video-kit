# Recipe file for tools/mkpacks.py: 2026-12-29 CHIA, OAT AND APPLE SMOOTHIE (Sardinian, Georgian, Japanese Man).
# Owner script 2026-12-28 word for word; only [COUNTRY] is filled. CTA = presets.json cta (remedy book).
GLASSW = "a plain clear drinking glass"
LEAN = "He leans in very close to the camera"
SM = "thick, creamy, pale beige smoothie with tiny dark chia specks"   # COLOUR LOCK: the same words in every shot
BL = "the clear glass jar of a countertop blender, with a glass handle, no logo"
SOAK = "soaked chia seeds and oats, thick, grey-beige, like a soft gel"
BOWL = "a small wooden bowl"
fr = [T(1, f"{LEAN} and holds {GLASSW} full of {SM} right up at the lens with his right hand; his left hand rests flat on his stomach.", "glass of smoothie", f"In his right hand: exactly one glass of {SM}." + SCALE("glass"), "Secret-sharing look straight into the lens."),
 T(2, f"{LEAN} behind {BOWL} at the bottom of the frame right against the lens. His right hand pours clear water into it from a small clay jug; his left hand holds the bowl.", "bowl of chia seeds and oats", "In the bowl: dry tiny black and white chia seeds and pale rolled oats, half covered with water. " + LIQ("clear water", "clay jug")),
 X(3, f"Looking straight down into {BOWL} of {SOAK}: a wooden spoon lifts one thick spoonful.", "lifts one wooden spoonful", "holds the rim of the bowl", "REMEDY LOCK: one bowl, one spoon, chia seeds swollen and shiny."),
 T(4, f"{LEAN} behind {BL} at the bottom of the frame right against the lens. His right hand drops one piece of red apple into it; his left hand holds the jar.", "blender jar and the apple", f"In the jar: {SOAK}, and a few pieces of red-skinned apple. In his right hand: exactly one apple piece. Not blended yet."),
 noperson(5, "CLOSE-UP from the side, straight on, the phone 35 cm away, of one COMPLETE countertop blender, whole from lid to feet inside the picture and filling it from top to bottom: on top the clear glass jar with a glass handle and a dark lid, and under it the big, heavy, dark grey electric MOTOR BASE, as wide as the jar and one third of the blender's height, with one round speed dial and two buttons on its front and small rubber feet on the table. The jar is locked into the motor base. In the jar apple, chia seeds and oats spin into a thick, creamy, pale beige smoothie. No logo, no words.", f"Only the table surface shows: {ch['counter']}, soft daylight outdoors."),
 T(6, f"{LEAN}. His right hand holds a wooden honey dipper right up at the lens, golden honey running into {GLASSW} of {SM} that his left hand holds just below.", "honey and the glass", f"In the glass: {SM}. " + LIQ("golden honey", "honey dipper")),
 T(7, f"{LEAN} and holds {GLASSW} full of {SM} right up at the lens with his right hand; his left hand is raised, one finger up. Soft early morning light.", "glass of smoothie", f"In his right hand: exactly one glass of {SM}. Nothing in his left hand." + SCALE("glass"), "Encouraging look straight into the lens."),
 T(8, f"{LEAN}. His right hand lifts a wooden spoon heaped with {SOAK} right up at the lens, a thick shiny drop hanging from it; his left hand holds {BOWL} of it just below.", "spoon of chia gel", f"On the spoon and in the bowl: {SOAK}. One spoon." + SCALE("spoon"), "Caring, knowing look straight into the lens."),
 T(9, f"{LEAN} and holds {GLASSW} full of {SM} right up at the lens with his left hand; his right hand holds one whole red apple beside it.", "glass of smoothie and the apple", f"In his left hand: exactly one glass of {SM}. In his right hand: exactly one whole red apple." + SCALE("glass"), "Relaxed, happy smile straight into the lens.")]
lines = [("s1", 1, f"Did you know in {PLACE}, we drink this smoothie to clear our colon, reduce belly bloating, constipation, and support weight loss?", SUPER("glass of smoothie", "creamy smoothie in the glass", "the thick smoothie sways a little in the glass", 1.5, 3), "He holds the glass still, the same hand wrapped round it the whole clip; the other hand stays on his stomach; he does not drink.", None),
 ("s2", 2, "Soak chia seeds and oats in water for one hour.", ZT("bowl"), "The hand with the clay jug pours slowly; the other stays on the bowl.", None),
 ("s3", 4, "Cut an apple into pieces and blend it with the soaked chia seeds and oats.", ZT("blender jar"), "One hand drops its one apple piece into the jar, is EMPTY and leaves through its own side of the picture; the other holds the jar still.", None),
 ("s4", 6, "Pour into a glass, add honey, and mix well.", ZT("honey and the glass"), "The honey runs slowly into the glass; the other hand holds the glass still.", None),
 ("s5", 7, "Drink it before breakfast every day for one week.", ZT("glass of smoothie"), "He holds the glass still; his finger stays raised; he does not drink.", None),
 ("s6", 8, "The chia turns into a gel that clears out what's stuck inside,", ZT("spoon of chia gel"), "He holds the spoon and the bowl still; he does not eat.", None),
 ("s7", 9, "so your belly looks less bloated, and keeps you full for hours so you eat less.", ZT("glass of smoothie"), "He holds the glass and the apple still; he does not drink.", None)]
cs = [("soaked", 3, 4, f"the spoon lifts one thick spoonful slowly; {ZOOM('bowl')}", "One spoon, one bowl."),
 ("blend", 5, 4, "the mixture spins and turns smooth and creamy; the camera holds still", "One jar, the lid stays on; no hands, no person.")]
cues = [("soaked", W("s2", "one"), S("s3", 0.0), 0.3, "jf"), ("blend", W("s3", "soaked"), S("s4", 0.0), 0.3, "jf")]
ACT = ["holds the smoothie, hand on the stomach", "pours water on chia seeds and oats", "lifts the soaked chia and oats", "drops apple into the blender", "the blender turns it creamy", "runs honey into the glass", "holds the glass, one finger up", "lifts a spoon of chia gel", "holds the smoothie and an apple"]
talk = {l[1]: l[2] for l in lines}
rows = [(i + 1, "talking" if i + 1 in talk else "overlay", talk.get(i + 1, "cutaway"), a, "as in the photo", "as in the photo", "as in the photo", "as in the action") for i, a in enumerate(ACT)]
finish(f"chiasmoothie-{K}", "Chia, oat and apple smoothie", fr, lines, cs, cues, f"{PLACE},smoothie,colon,belly,bloating,constipation,weight,loss,chia,oats,one,hour,apple,blend,soaked,honey,breakfast,week,gel,stuck,bloated,full,hours,less", rows,
 ("glass of chia smoothie", GLASSW, f"In the glass: {SM}, nothing else.", "glass"),
 ("tray with the smoothie", "a small wooden tray", f"On the tray: one glass of {SM}, one whole red apple, nothing else.", "tray"))

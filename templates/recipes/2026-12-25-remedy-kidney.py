# Recipe file for tools/mkpacks.py: 2026-12-25, GRAPE GARLIC LEMON KIDNEY REMEDY (Georgian, Sardinian, Japanese Man).
# Owner script 2026-12-25. Benefit line + last line HELD for the owner's OK (Claude 2026-12-25): the owner asked for a "supported benefit, no cures";
# "you will see how your kidney improves" would tell dialysis patients that a drink improves kidney failure (false). Lines R4/R5 below are the proposed
# safe wording; the photos do not depend on them. Change R1/R4/R5 here if the owner picks other words, BEFORE clips are made.
# Build: python tools/mkpacks.py templates/recipes/2026-12-25-remedy-kidney.py /root/packs2026-12-25-remedy georgian-man,sardinian-man,japanese-man
R1 = f"If you suffer from kidney failure and undergo dialysis, here is the {PLACE} secret remedy you should know."
R4 = "Grapes, garlic and lemon are low in potassium and rich in antioxidants, which is why they fit a kidney-friendly diet."
R5 = "Drink this at night for three days, and if you're on dialysis, check with your doctor first."
CUPW = {"georgian-man": "a small rustic brown clay cup", "sardinian-man": "a small rustic terracotta cup", "japanese-man": "a small handleless grey ceramic yunomi cup"}[K]
CT = ch["counter"]
KIDNEYS = (f"two life-size anatomical kidney models standing side by side on the {CT}: on the left, a sick, junky kidney, dark muddy brown, almost black in patches, "
           "filthy and grimy, caked with dirt and dark crusty grime, shrivelled, its surface deeply cracked, with many small hard yellow-white kidney stones stuck in it; "
           "on the right, a healthy kidney, clean, smooth, glossy and bright deep reddish-pink; the two look night and day apart")  # owner 2026-12-25 board flag: left one browner, dirtier, junkier
GRAPES = "a small wooden bowl heaped with a cup of fresh red grapes"
GARLIC = "two peeled cloves of garlic"
LEMON = "half a fresh lemon"
BLENDER = "a small clear glass blender jar on its base standing on the table"
DRINK = "a smooth, light purple-red drink, freshly blended, a little froth on top"
CUPF = f"{CUPW} full of {DRINK}"
fr = [T(1, f"He sits behind {KIDNEYS}, the two kidneys large and close to the lens at the bottom of the frame, his face just above them. In his right hand, at chest height, he holds {CUPF}.",
        "two kidney models", f"On the table: {KIDNEYS}. Exactly two kidneys. In his right hand: {CUPF}.", "Serious, caring look straight into the lens."),
      T(2, f"He leans in very close to the camera and holds {GRAPES} right up at the lens with his right hand, tilted toward it; on the {CT} below: {GARLIC}, {LEMON} and a small clay saucer of black peppercorns.",
        "bowl of red grapes", f"In the bowl: fresh red grapes, about one cup. On the table: {GARLIC}, {LEMON}, black pepper." + SCALE("bowl")),
      X(3, f"Looking straight down into {BLENDER}: red grapes, {GARLIC}, a squeeze of lemon and a pinch of black pepper go into the jar.", "squeezes the lemon half", "holds the jar's handle", "REMEDY LOCK: only grapes, garlic, lemon and pepper; one jar."),
      T(4, f"He leans in very close to the camera behind {BLENDER} at the bottom of the frame pressed right against the lens, so close that the jar fills the whole bottom two-thirds of the frame, wider than his shoulders, its rim just below his chin (owner 2026-12-25: blender larger and closer), with red grapes, garlic and lemon juice in it. His right hand pours a cup of clear water into the jar from a clay jug; his left hand holds the jar's handle.",
        "blender jar", f"In the jar: red grapes, {GARLIC}, lemon juice, the water going in. " + LIQ("clear water", "clay jug")),
      X(5, f"Looking straight down into {BLENDER}: the blade spins and the grapes, garlic and water turn into {DRINK}.", "holds the lid down", "holds the jar's handle", "REMEDY LOCK: one jar; it turns smooth and light purple-red."),
      T(6, f"He leans in very close to the camera and holds {CUPF} right up at the lens with his right hand, tilted toward it; the healthy reddish-pink kidney model stands beside it on the {CT}, lower in the frame.",
        "cup of grape drink", f"In his right hand: {CUPF}. Beside it: the healthy kidney model only." + SCALE("cup"), "Caring, knowing look straight into the lens."),
      T(7, f"Evening, warm low light from a small fire: he holds {CUPF} up close to the lens with both hands, tilted toward it, the sky behind him dark blue.",
        "cup of grape drink", f"In his hands: {CUPF}." + SCALE("cup"), "Calm, reassuring look straight into the lens."),
      noperson(8, f"MACRO CLOSE-UP from slightly above, the phone 10 cm away: {CUPF} fills the frame and is cut off by the left, right and bottom edges, a few red grapes and half a lemon beside it.",
               f"Outdoors on the {CT}; the background is only a thin soft blur, no person.")]
lines = [("r1", 1, R1, lambda L: f"[0-{L/2:.1f}s: the camera zooms in slowly toward the worn-out, dirty kidney on the left] [{L/2:.1f}-{L}s: the camera moves across and zooms in slowly toward the healthy kidney on the right].", "He holds the cup still and does not drink.", None),
         ("r2", 2, "You will need one cup of grapes, two cloves of garlic, a pinch of black pepper, and half a lemon.", ZT("bowl of grapes"), "He holds the bowl still.", None),
         ("r3", 4, "Blend everything together with a cup of water.", ZT("blender jar"), "His right hand keeps pouring slowly; the left hand stays on the handle.", None),
         ("r4", 6, R4, ZT("cup"), "He holds the cup still and does not drink.", None),
         ("r5", 7, R5, ZT("cup"), "He holds the cup still with both hands and does not drink.", None)]
cs = [("ingr", 3, 4, f"the lemon is squeezed over the grapes and garlic in the jar; {ZOOM('blender jar')}", "One jar, one lemon half; nothing else appears."),
      ("blend", 5, 4, f"the blade spins and everything turns into a smooth purple-red drink; {ZOOM('blender jar')}", "One jar; the drink stays smooth."),
      ("payoff", 8, 4, f"a little froth settles slowly on the drink; {ZOOM('cup')}", "One cup; no hands; nothing else appears.")]
cues = [("ingr", W("r2", "garlic"), S("r3", 0.0), 0.3, "jf"), ("blend", W("r3", "Blend"), S("r4", 0.0), 0.3, "jf"),
        ("payoff", W("r4", "antioxidants"), S("r5", 0.0), 0.3, "jf")]
rows = [(1, "talking behind two kidney models", R1, "sits behind a worn and a healthy kidney, holding the cup", "right: cup", "kidneys", "two kidneys", "unchanged"),
        (2, "talking", lines[1][2], "holds a bowl of red grapes", "right: bowl", "bowl", "grapes", "unchanged"),
        (3, "remedy overlay", "garlic", "grapes, garlic, lemon go into the jar", "right: lemon, left: jar", "blender", "empty", "ingredients"),
        (4, "talking while preparing", lines[2][2], "pours water into the blender", "right: jug, left: handle", "blender", "ingredients", "+ water"),
        (5, "remedy overlay", "Blend", "everything blends into a drink", "right: lid, left: handle", "blender", "+ water", "drink"),
        (6, "talking", R4, "holds the cup beside the healthy kidney", "right: cup", "cup", "drink", "unchanged"),
        (7, "talking (evening)", R5, "holds the cup in evening light", "both: cup", "cup", "drink", "unchanged"),
        (8, "payoff overlay", "antioxidants", "froth settles on the drink", "none", "cup", "drink", "unchanged")]
finish(f"kidney-{K}", "Grape garlic lemon kidney drink", fr, lines, cs, cues,
       f"{PLACE},kidney,failure,dialysis,secret,remedy,cup,grapes,cloves,garlic,pinch,black,pepper,lemon,blend,water,potassium,antioxidants,kidney-friendly,diet,night,three,days,doctor",
       rows, ("jar of grape drink", "the small clear glass blender jar, off its base,", f"In the jar: {DRINK}, nothing else.", "jar"),
       ("cup of grape drink", CUPW, f"In the cup: {DRINK}, nothing else.", "cup"))

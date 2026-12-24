# Recipe file for tools/mkpacks.py: the 2026-12-24 batch (salmon in broth, avocado chicken soup, tuna fish sticks).
# Runs inside build(key, ch) with every helper of tools/mkpacks.py in scope (T, X, cutphoto, SUPER, ZOOM, finish, PLACE, WORD, ...).
# Scripts word for word as approved 2026-12-24 (scripts-2026-12-24.md). CTA = presets.json cta (finished dish visual).

# ---------------- SCRIPT 1: SALMON IN BROTH ----------------
SA = {  # i1 words, i2 words, topping words, flavour words, i1 action, i2 look, seasoned broth look, topping look, cue
 "korean-chef": ("a spoon of gochujang", "minced garlic", "sliced green onions and toasted sesame seeds", "spicy, savory",
    "his right hand stirs a heaped spoon of glossy red gochujang paste into the broth", "a small spoon of finely minced garlic",
    "a red-orange spicy chicken broth", "thinly sliced green onions and golden toasted sesame seeds", "gochujang"),
 "japanese-grandma": ("a splash of soy sauce", "grated ginger", "green onions", "savory",
    "his right hand pours a splash of dark soy sauce from a small glass bottle into the broth", "a small spoon of freshly grated pale yellow ginger",
    "a clear amber soy and ginger chicken broth", "thinly sliced green onions", "soy"),
 "mexican-grandma": ("a spoon of chipotle in adobo", "minced garlic", "fresh cilantro and a squeeze of lime", "smoky",
    "his right hand drops a spoon of dark red chipotle peppers in adobo sauce into the broth", "a small spoon of finely minced garlic",
    "a smoky red-brown chipotle chicken broth", "chopped fresh green cilantro and a lime wedge squeezed over it", "chipotle"),
 "greek-grandma": ("a squeeze of lemon", "fresh dill", "crumbled feta and more dill", "lemony",
    "his right hand squeezes half a lemon into the broth, juice dripping", "a small pinch of chopped fresh green dill",
    "a pale golden lemon chicken broth with green flecks of dill", "crumbled white feta and chopped fresh green dill", "lemon"),
 "american-2": ("a splash of shoyu", "grated ginger", "green onions and a sprinkle of furikake", "savory",
    "his right hand pours a splash of dark shoyu from a small glass bottle into the broth", "a small spoon of freshly grated pale yellow ginger",
    "a clear amber shoyu and ginger chicken broth", "sliced green onions and a sprinkle of furikake (black and white sesame seeds with small dark green flakes of seaweed)", "shoyu"),
 "american-10": ("a sprig of fresh thyme", "scotch bonnet pepper", "green onions and a squeeze of lime", "peppery",
    "his right hand drops one sprig of fresh green thyme into the broth", "one small whole orange scotch bonnet pepper",
    "a golden chicken broth with sprigs of fresh thyme and one whole orange scotch bonnet pepper floating in it", "sliced green onions and a lime wedge squeezed over it", "thyme")}
I1W, I2W, TOPW1, FLW1, I1A, I2L, SBROTH, TOPL1, CUEA = SA[K]
POT = "a medium stainless steel pot on the stove"
CLEARB = "clear golden chicken broth"
RAWS = "one raw salmon fillet cut into about eight 4 cm chunks, bright orange-pink with thin white fat lines, no skin"
COOKS = "about eight chunks of cooked salmon, pale pink and opaque, soft and flaky, each holding its shape"
SBOWL = "a wide white ceramic soup bowl"
SOUP1 = f"{SBROTH} with {COOKS} in it"
FINAL1 = f"{SOUP1}, topped with {TOPL1}"
fr = [T(1, f"He leans in very close to the camera and holds a small white plate right up at the lens with his right hand, tilted toward it, with {RAWS} on it; {POT} sits directly below the plate at the bottom of the frame, steaming, full of {SBROTH} at a rolling boil. His left hand holds the pot's handle.",
        "plate of raw salmon", f"On the plate: {RAWS}. In the pot below: {SBROTH}, boiling, nothing in it yet.", "Secretive, knowing look straight into the lens."),
      T(2, f"He leans in very close to the camera behind {POT} at the bottom of the frame right against the lens, full of {SBROTH} at a rolling boil. His right hand holds chopsticks dropping one raw salmon chunk into the broth; his left hand holds a white plate of more raw chunks right up at the lens, tilted toward it, in front of the pot: the plate is very large in the frame, cut off by the bottom and side edges, closer to the lens than the pot (owner 2026-12-24, STOP 1: the salmon plate larger and closer).",
        "plate of raw salmon", f"In the pot: {SBROTH}, boiling hard, one raw orange-pink salmon chunk entering it. On the plate: the other raw chunks."),
      X(3, f"Looking straight down into {POT}: {SBROTH} at a rolling boil; raw orange-pink salmon chunks slide into it from a white plate held right at the lens: the plate is large and close, filling the lower third of the frame, its rim cut off by the frame edges (owner 2026-12-24, STOP 1: the salmon plate larger and closer).", "tips the plate", "holds the pot's handle", "COUNT LOCK: about eight salmon chunks; nothing else goes in."),
      T(4, f"He leans in very close to the camera behind {POT} at the bottom of the frame right against the lens, the pot empty and clean inside. His right hand pours {CLEARB} from a large clear glass measuring jug into the pot; his left hand holds the pot's handle.",
        "pot and measuring jug", f"The pot holds only the broth being poured in. " + LIQ(CLEARB, "measuring jug")),
      T(5, f"He leans in very close to the camera behind {POT} at the bottom of the frame right against the lens, full of {CLEARB}. {I1A[0].upper() + I1A[1:]}; his left hand holds the pot's handle.",
        "pot of broth", f"In the pot: {CLEARB}, the {CUEA} just going in. No salmon yet."),
      X(6, f"Looking straight down into {POT}: {SBROTH} starting to bubble; {I2L} falls into it.", "drops the " + I2W, "holds the pot's handle", "FOOD LOCK: broth only; no salmon yet."),
      T(7, f"He leans in very close to the camera behind {POT} at the bottom of the frame right against the lens, full of {SBROTH} at a rolling boil. His right hand tips a small white plate so the raw salmon chunks slide into the broth; his left hand holds the pot's handle.",
        "pot of boiling broth", f"In the pot: {SBROTH}, boiling. On the plate: {RAWS}, sliding off into the pot."),
      T(8, f"He leans in close to the camera behind {POT} at the bottom of the frame right against the lens, full of {SBROTH} with raw salmon chunks in it. His right hand sets a clear glass lid on the pot; his left hand holds the pot's handle.",
        "pot with glass lid", f"In the pot: {SBROTH} with {RAWS.replace('one raw salmon fillet cut into ', '')} just added, starting to turn pale at the edges."),
      X(9, f"Looking straight down into {SBOWL}: a ladle pours {SOUP1} into the bowl.", "holds the ladle", "holds the rim of the bowl", "FOOD LOCK: the salmon chunks keep their shape; one ladle, one bowl."),
      T(10, f"He leans in close to the camera behind {SBOWL} at the bottom of the frame right against the lens, full of {SOUP1}. His right hand adds the topping from high above: {TOPL1}; his left hand steadies the rim of the bowl.",
        "bowl of salmon soup", f"In the bowl: {SOUP1}, the topping landing on it."),
      T(11, f"He holds {SBOWL} right up at the lens with his left hand, tilted toward it, full of {FINAL1}; his right hand lifts one soft salmon chunk with a spoon.",
        "bowl of salmon soup", f"In the bowl: {FINAL1}. Steam rising. One chunk on the spoon." + SCALE("bowl"), "Warm, convincing look straight into the lens."),
      T(12, f"He holds a spoon right up at the lens with his right hand: on it, one soft cooked salmon chunk breaking into moist, pale pink flakes, a little broth in the spoon, the spoon almost touching the lens; the bowl of soup right below it in his left hand, also large and close, filling the bottom of the frame (owner 2026-12-24, STOP 1: bowl larger, salmon closer).",
        "spoon of flaky salmon", f"On the spoon: one cooked salmon chunk, pale pink, moist and flaky, with a little {SBROTH.split(' with ')[0]}. The bowl below: {FINAL1}." + SCALE("spoon"), "Caring, knowing look straight into the lens."),
      X(13, f"Close view into {SBOWL} of {FINAL1}: a spoon presses one salmon chunk and it breaks into moist, soft flakes in the broth.", "presses with the spoon", "holds the rim of the bowl", "COUNT LOCK: one spoon; the other chunks stay whole.")]
lines = [("s1", 1, f"In {PLACE}, this is the only way we eat salmon.", SUPER("raw salmon", "pot", "the salmon chunks slide off the plate into the boiling broth", 1.5, 3.5), "His right hand tips the plate slowly; the left hand stays on the handle.", None),
         ("s2", 2, "Drop it straight into a pot of boiling broth.", ZT("pot"), "His right hand lets the chunk go and holds the chopsticks still; the left hand holds the plate.", None),
         ("s3", 4, "Pour two cups of chicken broth into a pot.", ZT("pot"), "His right hand keeps pouring in one steady stream; the left hand stays on the handle.", None),
         ("s4", 5, f"Add {I1W} and a little {I2W} and bring it to a boil.", ZT("pot"), "His right hand finishes the movement slowly and holds still; the left hand stays on the handle.", None),
         ("s5", 7, "Drop in one salmon filet cut into chunks.", ZT("pot"), "His right hand keeps the plate tipped until it is empty; the left hand stays on the handle.", None),
         ("s6", 8, "Cover it and let it cook for four minutes.", ZT("pot"), "His right hand lets go of the lid and rests; the left hand stays on the handle.", None),
         ("s7", 10, f"Pour it all into a bowl and top it with {TOPW1}.", ZT("bowl"), "His right hand keeps adding the topping slowly; the left hand stays on the bowl.", None),
         ("s8", 11, f"You get soft, flaky salmon sitting in a warm, {FLW1} soup.", ZT("bowl"), "He holds the bowl still; the salmon stays on the spoon; he does not eat it.", None),
         ("s9", 12, "And no, it doesn't dry out.", ZT("spoon"), "He holds the spoon still; he does not eat it.", None),
         ("s10", 11, "The broth cooks it gently from all sides.", SLOW, "He holds the bowl still; he does not eat it.", None),
         ("s11", 12, "And with no oil or butter, it's about 30 grams of protein in one bowl plus omega-3s for your heart and brain.", SLOW, "He holds the spoon still; he does not eat it.", None)]
cs = [("drop", 3, 4, f"the salmon chunks slide into the boiling broth one after another; {ZOOM('pot')}", "One pot, one plate; about eight chunks; no splash out of the pot."),
      ("boil", 6, 4, f"the {I2W} falls into the broth as it comes to a boil; {ZOOM('broth')}", "One pot; broth only; no salmon appears."),
      ("ladle", 9, 4, f"the ladle pours the soup and salmon into the bowl; {ZOOM('bowl')}", "One ladle, one bowl; the chunks keep their shape."),
      ("payoff", 13, 4, f"the spoon presses the salmon and it breaks into soft flakes; {ZOOM('salmon')}", "One spoon; the other chunks stay whole.")]
cues = [("drop", W("s2", "boiling"), S("s3", 0.0), 0.3, "jf"), ("boil", W("s4", "boil"), S("s5", 0.0), 0.3, "jf"),
        ("ladle", W("s7", "Pour"), W("s7", "top"), 0.3, "jf"), ("payoff", W("s11", "protein"), S("cta1", 0.15), 0.3, "jf")]
rows = [(1, "super zoom + talking", lines[0][2], "tips raw salmon into the boiling pot", "right: plate, left: handle", "pot", "seasoned broth", "+ salmon"),
        (2, "talking while preparing", lines[1][2], "drops a salmon chunk with chopsticks", "right: chopsticks, left: plate", "pot", "seasoned broth", "+ one chunk"),
        (3, "food overlay", "boiling broth", "salmon chunks drop into the broth", "right: plate, left: handle", "pot", "broth", "+ salmon"),
        (4, "talking while preparing", lines[2][2], "pours broth into the pot", "right: jug, left: handle", "pot", "empty", "broth"),
        (5, "talking while preparing", lines[3][2], f"adds {CUEA}", "right: ingredient, left: handle", "pot", "clear broth", f"+ {CUEA}"),
        (6, "food overlay", "bring it to a boil", f"{I2W} falls in", "right: ingredient, left: handle", "pot", f"+ {CUEA}", "seasoned, boiling"),
        (7, "talking while preparing", lines[4][2], "tips the salmon chunks in", "right: plate, left: handle", "pot", "boiling broth", "+ salmon"),
        (8, "talking while preparing", lines[5][2], "sets the glass lid on", "right: lid, left: handle", "pot", "+ salmon", "covered"),
        (9, "food overlay", "Pour it all into a bowl", "ladles soup into the bowl", "right: ladle, left: bowl", "bowl", "empty", "soup"),
        (10, "talking while preparing", lines[6][2], "adds the topping", "right: topping, left: bowl", "bowl", "soup", "+ topping"),
        (11, "talking", lines[7][2] + " / " + lines[9][2], "holds the bowl, lifts a chunk", "left: bowl, right: spoon", "bowl", "finished", "one chunk lifted"),
        (12, "talking", lines[8][2] + " / " + lines[10][2], "holds a spoon of flaky salmon", "right: spoon, left: bowl", "bowl", "finished", "unchanged"),
        (13, "payoff overlay", "protein", "spoon breaks the salmon into flakes", "right: spoon, left: bowl", "bowl", "finished", "flaked")]
finish(f"salmon-{K}", "Salmon in broth", fr, lines, cs, cues,
       f"{PLACE.split()[-1]},only,salmon,boiling,broth,two,cups,{CUEA},boil,filet,chunks,four,minutes,bowl,soft,flaky,warm,dry,gently,oil,butter,30,protein,omega-3s,heart,brain",
       rows, ("pot of salmon soup", "the stainless steel pot of the finished salmon soup", f"In the pot: {SOUP1}. Steam rising.", "pot"),
       ("bowl of salmon soup", SBOWL, f"In the bowl: {FINAL1}, one spoon resting in it, nothing else.", "bowl"))

# ---------------- SCRIPT 2: AVOCADO CHICKEN SOUP ----------------
AV = {  # i1 words, spice words, dish words, benefit subject, benefit, i1 look going in, i1 held, spice look, soup extra, i1 cue, spice cue
 "korean-chef": ("a cup of chopped kimchi", "gochugaru", "a creamy Korean kimchi stew", "Kimchi", "probiotics for your gut",
    "a cup of chopped red napa cabbage kimchi", "a small white bowl heaped with chopped red napa cabbage kimchi", "bright red gochugaru chili flakes",
    "pieces of red kimchi and a sprinkle of red chili flakes", "kimchi", "gochugaru"),
 "japanese-grandma": ("a cup of sliced shiitake mushrooms", "white miso", "a creamy miso ramen broth", "Shiitake", "B vitamins for steady energy",
    "a cup of sliced brown shiitake mushrooms", "a small white bowl heaped with sliced brown shiitake mushrooms", "a heaped spoon of pale golden white miso paste",
    "slices of brown shiitake mushroom", "shiitake", "miso"),
 "mexican-grandma": ("a jar of salsa verde", "cumin", "a creamy chicken enchilada soup", "Salsa verde", "vitamin C from the tomatillos and chiles",
    "a jar of bright green tomatillo salsa verde", "an open glass jar of bright green salsa verde, no label", "brown ground cumin",
    "swirls of bright green salsa verde", "salsa", "cumin"),
 "greek-grandma": ("the juice of two lemons", "dried oregano", "our Greek lemon chicken soup", "Lemon", "vitamin C for your immune system",
    "fresh lemon juice squeezed from two lemon halves", "two fresh bright yellow lemons, one cut in half", "dried green oregano",
    "flecks of dried green oregano", "lemons", "oregano"),
 "american-2": ("a cup of chopped sweet Maui onion", "grated ginger", "a creamy Hawaiian chicken ginger soup", "Maui onion", "quercetin, an antioxidant",
    "a cup of chopped sweet white Maui onion", "one large sweet Maui onion, flat and pale golden, cut in half", "freshly grated pale yellow ginger",
    "soft pieces of sweet onion", "Maui", "ginger"),
 "american-10": ("a can of drained black beans", "jerk seasoning", "a creamy Caribbean jerk chicken soup", "Black beans", "extra fiber and plant protein",
    "a can of shiny drained black beans", "a small white bowl heaped with shiny drained black beans", "dark reddish-brown jerk seasoning",
    "shiny black beans", "beans", "jerk")}
I1W2, SPW2, DISHW, BSUBJ, BENW, I1IN, I1HELD, SPL2, SEXTRA, CUEI, CUES = AV[K]
BVERB = "give" if BSUBJ == "Black beans" else "gives"
APOT = "a large stainless steel pot on the stove"
HALVES = "two ripe avocado halves already scooped out of their skins: bare, smooth, bright green flesh, rounded on one side, NO skin, NO pit"
BROTH2 = "steaming hot clear golden chicken broth"
CREAM = "a smooth, thick, pale green creamy avocado soup"
WITHCH = CREAM + ", a heap of shredded rotisserie chicken on top"
SOUP2 = f"{CREAM} full of shredded rotisserie chicken and wilted dark green spinach, with {SEXTRA}"
ABOWL = "a wide white ceramic soup bowl"
fr = [T(1, f"He leans in very close to the camera and holds {HALVES} right up against the lens in his right hand, about to drop them: the avocado halves are huge in the frame, filling the bottom half of it, cut off by the side edges, much closer than his face (owner 2026-12-24, STOP 1: avocado larger and closer); {APOT} sits directly below at the bottom of the frame, full of {BROTH2}. His left hand holds the pot's handle.",
        "avocado halves", f"In his right hand: {HALVES}, large and close to the lens. In the pot below: {BROTH2}, nothing else in it.", "Excited, surprised look straight into the lens."),
      X(2, f"Looking straight down into {APOT}: a stick blender whirs in {BROTH2} and avocado, turning it into {CREAM}.", "holds the stick blender", "holds the pot's handle", "FOOD LOCK: only avocado and broth; no chicken yet."),
      T(3, f"He leans in very close to the camera behind {APOT} at the bottom of the frame right against the lens, full of {CREAM}. His right hand tips a white bowl of shredded rotisserie chicken into the soup; his left hand holds the pot's handle.",
        "pot of creamy soup", f"In the pot: {CREAM}, the shredded chicken falling into it."),
      X(4, f"Looking straight down into {APOT}: {WITHCH}; {I1IN} goes in.", "tips in the " + CUEI, "holds the pot's handle", "FOOD LOCK: no spinach yet."),
      T(5, f"He leans in very close to the camera behind {APOT} at the bottom of the frame right against the lens, full of {WITHCH} and {SEXTRA}. His right hand drops a big handful of fresh dark green spinach into the soup; his left hand holds the pot's handle.",
        "pot of creamy soup", f"In the pot: {WITHCH}, {SEXTRA}, a big handful of fresh spinach landing on top."),
      X(6, f"Looking straight down into {APOT}: {SOUP2}; a spoon of {SPL2} goes in over it.", "holds the spoon", "holds the pot's handle", "FOOD LOCK: one pot; the soup stays thick and pale green."),
      T(7, f"He holds {ABOWL} right up at the lens with his left hand, tilted toward it, full of {SOUP2}; his right hand lifts a spoonful of the thick soup.",
        "bowl of creamy soup", f"In the bowl: {SOUP2}. Steam rising." + SCALE("bowl"), "Convincing, delighted look straight into the lens."),
      T(8, f"He holds a spoon heaped with thick creamy green soup and shredded chicken right up at the lens with his right hand; the bowl of soup lower in the frame in his left hand.",
        "spoonful of soup", f"On the spoon: thick pale green soup with shredded chicken. The bowl below: {SOUP2}." + SCALE("spoon"), "Proud, warm look straight into the lens."),
      T(9, "He holds a whole golden-brown roasted rotisserie chicken on a small wooden board right up at the lens with both hands, tilted toward it.",
        "rotisserie chicken", "On the board: one whole golden-brown rotisserie chicken, nothing else." + SCALE("chicken"), "Confident look straight into the lens."),
      T(10, "He holds one ripe avocado cut in half right up at the lens, one half in each hand, the bright green flesh and the brown pit facing the camera.",
        "avocado halves", "In his hands: one ripe avocado, cut in half, bright green flesh, the pit in one half." + SCALE("avocado"), "Caring, knowing look straight into the lens."),
      T(11, "He holds a big handful of fresh dark green baby spinach leaves right up at the lens with his right hand; his left hand holds a small colander of more spinach lower in the frame.",
        "handful of spinach", "In his right hand: a big handful of fresh baby spinach leaves." + SCALE("spinach"), "Playful look straight into the lens."),
      T(12, f"He holds {I1HELD} right up at the lens with his right hand; the bowl of creamy soup lower in the frame in his left hand.",
        CUEI, f"In his right hand: {I1HELD}, nothing else. The bowl below: {SOUP2}." + SCALE("bowl" if "bowl" in I1HELD or "jar" in I1HELD else "food"), "Warm, knowing look straight into the lens."),
      X(13, f"Close view into {ABOWL} of {SOUP2}: a spoon lifts a thick, creamy spoonful with shredded chicken, the soup coating the spoon.", "lifts the spoon", "holds the rim of the bowl", "COUNT LOCK: one spoon, one bowl.")]
lines = [("a1", 1, f"Did you know in {PLACE} we use avocado to make soup?", lambda L: "He drops the avocado halves into the pot and the broth splashes up hard toward the camera while he speaks.", "His right hand lets go of the avocado halves; the left hand stays on the handle.", None),
         ("a2", 3, f"Add a pound of shredded rotisserie chicken, {I1W2},", ZT("pot"), "His right hand keeps the bowl tipped until it is empty; the left hand stays on the handle.", None),
         ("a3", 5, f"two big handfuls of spinach, and a spoon of {SPW2} and let it warm through for five minutes.", ZT("pot"), "His right hand lets the spinach fall and rests; the left hand stays on the handle.", None),
         ("a4", 7, f"You get a thick, creamy soup that tastes exactly like {DISHW} and there's not a drop of cream in it.", ZT("bowl"), "He holds the bowl still; the soup stays on the spoon; he does not eat it.", None),
         ("a5", 8, "And it's over 30 grams of protein in a bowl and it's done in 15 minutes.", ZT("spoon"), "He holds the spoon still; he does not eat it.", None),
         ("a6", 9, "The chicken feeds your muscles.", ZT("chicken"), STILLB("board"), None),
         ("a7", 10, "The avocados are loaded with fiber and healthy fats so it lowers your blood pressure.", ZT("avocado"), "He holds the avocado halves still.", None),
         ("a8", 11, "And the spinach costs you almost zero calories.", ZT("spinach"), "He holds the spinach still.", None),
         ("a9", 12, f"{BSUBJ} {BVERB} you {BENW}.", ZT(CUEI), "He holds it still the whole time; he does not eat it.", None)]
cs = [("blend", 2, 4, f"the stick blender turns the avocado and broth into a smooth green cream; {ZOOM('pot')}", "One pot, one blender; only avocado and broth."),
      ("ing", 4, 4, f"the {CUEI} slides into the creamy soup; {ZOOM('pot')}", "One pot; no spinach appears."),
      ("spice", 6, 4, f"the {CUES} goes into the creamy soup; {ZOOM('pot')}", "One pot, one spoon; the soup stays thick."),
      ("payoff", 13, 4, f"the spoon lifts the thick creamy soup slowly toward the lens; {ZOOM('soup')}", "One spoon; the soup coats it smoothly.")]
cues = [("blend", W("a1", "soup"), S("a2", 0.0), 0.3, "jf"), ("ing", W("a2", CUEI), S("a3", 0.0), 0.3, "jf"),
        ("spice", W("a3", CUES), S("a4", 0.0), 0.3, "jf"), ("payoff", W("a5", "protein"), S("a6", 0.0), 0.3, "jf")]
rows = [(1, "talking (avocado drop + splash)", lines[0][2], "drops avocado halves into the broth", "right: avocado, left: handle", "pot", "broth", "+ avocado"),
        (2, "food overlay", "make soup", "stick blender makes the cream", "right: blender, left: handle", "pot", "broth + avocado", "cream"),
        (3, "talking while preparing", lines[1][2], "tips in shredded chicken", "right: bowl, left: handle", "pot", "cream", "+ chicken"),
        (4, "food overlay", CUEI, f"{CUEI} goes in", "right: ingredient, left: handle", "pot", "+ chicken", f"+ {CUEI}"),
        (5, "talking while preparing", lines[2][2], "drops in spinach", "right: spinach, left: handle", "pot", f"+ {CUEI}", "+ spinach"),
        (6, "food overlay", CUES, f"{CUES} goes in", "right: spoon, left: handle", "pot", "+ spinach", f"+ {CUES}"),
        (7, "talking", lines[3][2], "holds the bowl, lifts a spoonful", "left: bowl, right: spoon", "bowl", "finished", "unchanged"),
        (8, "talking", lines[4][2], "holds a heaped spoon at the lens", "right: spoon, left: bowl", "bowl", "finished", "unchanged"),
        (9, "talking", lines[5][2], "holds a rotisserie chicken", "both: board", "board", "whole", "unchanged"),
        (10, "talking", lines[6][2], "holds an avocado cut in half", "both: halves", "none", "halved", "unchanged"),
        (11, "talking", lines[7][2], "holds a handful of spinach", "right: spinach, left: colander", "colander", "fresh", "unchanged"),
        (12, "talking", lines[8][2], f"holds the {CUEI}", "right: ingredient, left: bowl", "bowl", "finished", "unchanged"),
        (13, "payoff overlay", "protein", "spoon lifts thick soup", "right: spoon, left: bowl", "bowl", "finished", "spoonful")]
finish(f"avocado-{K}", "Avocado chicken soup", fr, lines, cs, cues,
       f"{PLACE.split()[-1]},avocado,soup,pound,rotisserie,chicken,{CUEI},spinach,{CUES},five,thick,creamy,cream,30,protein,15,muscles,fiber,fats,blood,pressure,zero,calories",
       rows, ("pot of avocado soup", "the stainless steel pot of the finished creamy soup", f"In the pot: {SOUP2}. Steam rising.", "pot"),
       ("bowl of avocado soup", ABOWL, f"In the bowl: {SOUP2}, one spoon resting in it, nothing else.", "bowl"))

# ---------------- SCRIPT 3: TUNA FISH STICKS ----------------
TU = {  # cheese word, spice 1, spice 2, benefit, cheese look, spice 1 look, spice 2 look
 "korean-chef": ("mozzarella", "gochugaru", "garlic powder", "capsaicin for a little metabolism boost", "shredded white mozzarella", "bright red gochugaru chili flakes", "pale cream garlic powder"),
 "japanese-grandma": ("cheddar", "ground ginger", "garlic powder", "gingerol, which helps calm your stomach", "shredded orange cheddar", "pale tan ground ginger", "pale cream garlic powder"),
 "mexican-grandma": ("Oaxaca cheese", "cumin", "chipotle powder", "a little extra iron", "shredded white Oaxaca cheese", "brown ground cumin", "dark red chipotle powder"),
 "greek-grandma": ("kasseri cheese", "dried oregano", "garlic powder", "antioxidants", "shredded pale yellow kasseri cheese", "dried green oregano", "pale cream garlic powder"),
 "american-2": ("cheddar", "furikake", "garlic powder", "iodine from the seaweed", "shredded orange cheddar", "furikake (black and white sesame seeds with small dark green flakes of seaweed)", "pale cream garlic powder"),
 "american-10": ("cheddar", "jerk seasoning", "garlic powder", "a big kick of flavor for almost zero calories", "shredded orange cheddar", "dark reddish-brown jerk seasoning", "pale cream garlic powder")}
CHW, SP1, SP2, BEN3, CHL, SP1L, SP2L = TU[K]
TBOWL = "a medium clear glass mixing bowl"
TUNA = "drained flaked canned tuna, pale pink-beige"
MIX3 = f"a thick, well-mixed tuna mixture of flaked tuna, {CHL}, egg and specks of {SP1L.split(' (')[0]}"
TTRAY = "a dark metal baking tray lined with white parchment paper"
RAWST = f"twelve little raw fish sticks, each about 8 cm long and 2 cm thick, rectangular with rounded edges, pale and flecked with cheese and spice, in neat rows of four"
BAKST = "twelve little fish sticks, each about 8 cm long and 2 cm thick, rectangular, deep golden-brown with crisp melted-cheese edges, NO breadcrumb or panko coating (the outside is baked tuna and cheese), in neat rows of four"
BIN = "a plain stainless steel kitchen bin with its lid open"
fr = [T(1, f"He leans in very close to the camera holding a plain tuna sandwich on soft white bread right up at the lens in his right hand, tuna mayo spilling at the edges; {BIN} stands at the bottom of the frame right below it; his left hand holds an open can of tuna.",
        "tuna sandwich", "In his right hand: one plain tuna mayo sandwich on white bread, cut in half. The bin below is empty.", "Playful, disapproving look straight into the lens."),
      T(2, f"He leans in very close to the camera behind {TBOWL} at the bottom of the frame right against the lens, full of {TUNA}. His right hand tips a cup of {CHL} into it; his left hand steadies the rim of the bowl.",
        "glass bowl of tuna", f"In the bowl: {TUNA}, the {CHL} falling onto it. No egg yet."),
      X(3, f"Looking straight down into {TBOWL}: {TUNA} with {CHL} on top; one raw egg drops in from a cracked shell.", "holds the cracked egg shell", "holds the rim of the bowl", "COUNT LOCK: one egg; nothing is mixed yet."),
      T(4, f"He leans in very close to the camera behind {TBOWL} at the bottom of the frame right against the lens, full of {TUNA}, {CHL} and one raw egg. His right hand tips a half teaspoon of {SP1L} over it; a small dish of {SP2L} beside the bowl; his left hand steadies the rim of the bowl.",
        "glass bowl of tuna", f"In the bowl: {TUNA}, {CHL}, one raw egg, the {SP1} falling on top. Not mixed yet."),
      X(5, f"Looking straight down into {TBOWL}: a fork mixes everything into {MIX3}.", "mixes with the fork", "holds the rim of the bowl", "FOOD LOCK: one bowl; a thick mixture, no liquid."),
      T(6, f"He leans in close to the camera behind {TTRAY} at the bottom of the frame right against the lens. His right hand sets one shaped raw fish stick down on the parchment; his left hand holds the edge of the tray.",
        "tray of raw fish sticks", f"On the tray: {RAWST}, the last row still being filled. Not baked."),
      T(7, f"He leans in close to the camera behind {TTRAY} at the bottom of the frame right against the lens, with {BAKST.replace('deep golden-brown', 'golden')}. His right hand turns one fish stick over with a thin metal spatula; his left hand holds the edge of the tray with an oven glove.",
        "tray of fish sticks", f"On the tray: {BAKST.replace('deep golden-brown', 'golden')}, one being flipped."),
      noperson(8, OVENV + TTRAY[0].upper() + TTRAY[1:] + ONRACK + f"; {BAKST.replace('deep golden-brown and crispy', 'turning golden')}, sizzling." + GLOW, OVENE),
      T(9, f"He holds one baked tuna fish stick snapped in half right up at the lens, one half in each hand, the inside flaky pinkish-tan tuna with strings of melted cheese, NOT white fish, steam rising; the tray lower in the frame.",
        "fish stick halves", f"In his hands: one fish stick broken in half, golden with crisp melted-cheese edges, NO breadcrumb or panko coating (the outside is baked tuna and cheese), the inside flaky pinkish-tan tuna with strings of melted cheese, NOT white fish. Below: {BAKST}." + SCALE("fish stick"), "Delighted look straight into the lens."),
      T(10, f"He holds a small white dish of {SP1L} right up at the lens with his right hand; a white plate of six baked tuna fish sticks, golden with crisp melted-cheese edges, NO breadcrumb or panko coating (the outside is baked tuna and cheese) lower in the frame in his left hand.",
        "dish of spice", f"In his right hand: a small white dish of {SP1L}, nothing else. The plate below: six of the same baked tuna fish sticks, golden with crisp melted-cheese edges, NO breadcrumb or panko coating (the outside is baked tuna and cheese)." + SCALE("dish"), "Warm, knowing look straight into the lens."),
      X(11, f"Close view over a white plate of the same baked tuna fish sticks as on the oven tray: rectangular, golden with crisp melted-cheese edges, NO breadcrumb or panko coating. Two hands slowly break one fish stick in half; the inside is flaky pinkish-tan tuna with strings of melted cheese, NOT white fish, steam rising.", "pulls one half", "pulls the other half", "COUNT LOCK: one fish stick, two halves; the others stay whole.")]
lines = [("t1", 1, f"Do you know what we do with canned tuna in {PLACE}? It's not a sandwich.", lambda L: "He drops the tuna sandwich into the bin below while he speaks, and the camera tilts down to follow it into the bin.", "His right hand lets go of the sandwich; the left hand holds the can.", None),
         ("t2", 2, f"Mix it with one cup of shredded {CHW}, one egg,", ZT("glass bowl"), "His right hand empties the cup and holds still; the left hand stays on the rim.", None),
         ("t3", 4, f"half a teaspoon each of {SP1} and {SP2}, and a pinch of salt and pepper,", ZT("glass bowl"), "His right hand empties the spoon and holds still; the left hand stays on the rim.", None),
         ("t4", 6, "shape it into little fish sticks on a parchment-lined tray,", ZT("baking tray"), "His right hand sets the stick down and lets go; the left hand stays on the tray.", None),
         ("t5", 7, "and bake at 400 degrees for about 20 minutes, flipping halfway.", ZT("baking tray"), "His right hand turns the fish stick over slowly once; the left hand stays on the tray.", None),
         ("t6", 9, "You get delicious, high-protein, almost no-carb crispy fish sticks.", ZT("fish stick"), "He holds the two halves still; he does not eat them.", None),
         ("t7", 10, f"The tuna gives you lean protein, and {SP1} gives you {BEN3}.", ZT("dish"), "He holds the dish and the plate still.", None)]
cs = [("egg", 3, 4, f"the egg slides slowly into the bowl; {ZOOM('bowl')}", "One egg, one bowl; nothing is mixed."),
      ("mix", 5, 4, f"the fork mixes the tuna slowly; {ZOOM('bowl')}", "One bowl, one fork; nothing else appears."),
      ("oven", 8, 4, f"the fish sticks sizzle and turn golden in the glowing oven, heat shimmering; {ZOOM('tray')}", "Twelve fish sticks; no hands; the door does not move; no reflection of a person."),
      ("payoff", 11, 4, f"the hands slowly break the cheesy baked tuna fish stick open, steam rising; {ZOOM('fish stick')}", "One fish stick, two halves; the others stay whole.")]
cues = [("egg", W("t2", "egg"), S("t3", 0.0), 0.3, "jf"), ("mix", W("t3", "pepper"), S("t4", 0.0), 0.3, "jf"),
        ("oven", W("t5", "400"), W("t5", "flipping"), 0.3, "jf"), ("payoff", W("t6", "crispy"), S("t7", 0.0), 0.3, "jf")]
rows = [(1, "talking (sandwich to the bin)", lines[0][2], "drops a tuna sandwich into the bin", "right: sandwich, left: can", "bin", "sandwich", "in the bin"),
        (2, "talking while preparing", lines[1][2], "tips cheese onto tuna", "right: cup, left: rim", "glass bowl", "tuna", "+ cheese"),
        (3, "food overlay", "one egg", "egg drops in", "right: shell, left: rim", "glass bowl", "+ cheese", "+ egg"),
        (4, "talking while preparing", lines[2][2], f"adds {SP1}", "right: spoon, left: rim", "glass bowl", "+ egg", "+ spices"),
        (5, "food overlay", "salt and pepper", "fork mixes", "right: fork, left: rim", "glass bowl", "unmixed", "mixed"),
        (6, "talking while preparing", lines[3][2], "sets fish sticks on the tray", "right: stick, left: tray", "baking tray", "most sticks", "all sticks"),
        (7, "talking while preparing", lines[4][2], "flips a fish stick", "right: spatula, left: tray (glove)", "baking tray", "half baked", "flipped"),
        (8, "food overlay", "400 degrees", "bakes, seen from inside the oven", "none", "baking tray", "raw", "golden"),
        (9, "talking", lines[5][2], "breaks a crispy fish stick at the lens", "both: halves", "none", "whole", "broken"),
        (10, "talking", lines[6][2], f"holds a dish of {SP1}", "right: dish, left: plate", "plate", "baked", "unchanged"),
        (11, "payoff overlay", "crispy", "hands break a fish stick", "both: halves", "plate", "whole", "broken")]
finish(f"tuna-{K}", "Tuna fish sticks", fr, lines, cs, cues,
       f"canned,tuna,{PLACE.split()[-1]},sandwich,cup,shredded,{CHW.split()[0]},egg,{SP1.split()[-1]},{SP2.split()[0]},salt,pepper,fish,sticks,tray,400,20,flipping,delicious,high-protein,no-carb,crispy,lean,protein",
       rows, ("tray of crispy fish sticks", "the dark metal baking tray of the baked fish sticks, his hands in thick oven gloves", f"On the tray: {BAKST}. Steam rising.", "tray"),
       ("plate of fish sticks", "a white dinner plate", f"On the plate: six baked tuna fish sticks, golden with crisp melted-cheese edges, NO breadcrumb or panko coating (the outside is baked tuna and cheese) in a neat stack, one broken open showing flaky pinkish-tan tuna and melted cheese inside, nothing else.", "plate"))

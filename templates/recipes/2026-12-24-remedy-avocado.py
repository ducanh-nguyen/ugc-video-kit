# Recipe file for tools/mkpacks.py: 2026-12-24, AVOCADO SEED TEA REMEDY (Georgian, Sardinian, Japanese Man).
# Own file name so it never clashes with the 2026-12-24 cookbook recipe file (two sessions on one server).
# Script word for word as the owner wrote it 2026-12-24 (owner edits: "fight" -> "support", "regulate" -> "help", "eliminate urinary tract infections" -> "protect urinary tract health").
# Build: python tools/mkpacks.py templates/recipes/2026-12-24-remedy-avocado.py /root/packs2026-12-24-remedy georgian-man,sardinian-man,japanese-man

POT, POTF, CUPW = {
 "georgian-man": ("small blackened iron pot", "over low glowing embers in a ring of stones", "a small rustic brown clay cup"),
 "sardinian-man": ("small blackened copper pot", "over low glowing embers in a ring of stones", "a small rustic terracotta cup"),
 "japanese-man": ("small dark clay donabe pot", "on a small charcoal brazier (shichirin) with low glowing coals", "a small handleless grey ceramic yunomi cup")}[K]
POTA = f"a {POT} {POTF}"
# REMEDY LOCK: one avocado seed; the tea goes pale orange-brown from the seed, then deep ruby red once the hibiscus is in.
SEED = "one whole peeled avocado seed, about 5 cm, smooth round and pale cream-yellow, the thin brown skin removed"
GRATED = "a small heap of freshly grated avocado seed, coarse pale cream shreds already turning orange at the edges"
SPICE = "two cinnamon sticks, a small pinch of whole dark brown cloves and one green sprig of fresh rosemary"
BOIL = f"water at a gentle boil, pale orange-brown from the grated avocado seed, with {SPICE} floating in it"
RED = "deep ruby-red tea, clear and glossy, a few dark red dried hibiscus flowers, the cinnamon sticks and the rosemary sprig floating in it"
CUPF = f"{CUPW} full to the brim with clear, deep ruby-red tea, light steam rising"
ONE = "Exactly one pot; nothing else in it."
DEEP = "a deep round cooking pot with tall straight sides and two loop handles, NEVER a frying pan or skillet, no long handle"
CT = ch["counter"]
fr = [T(1, f"Low angle: he leans in very close to the camera and holds {CUPW} right up at the lens with his left hand, tilted a little toward it; in his right hand, held up just beside the cup, {SEED}.",
        "cup of red tea and the avocado seed", f"In his left hand: {CUPF}. In his right hand: {SEED}. Exactly one cup and one seed." + SCALE("cup"), "Secretive, knowing look straight into the lens."),
      T(2, f"He leans in very close to the camera and holds a small flat metal hand grater right up at the lens with his left hand, over a small wooden bowl; his right hand rubs {SEED} down the grater, pale shreds falling into the bowl.",
        "grater and avocado seed", f"On the grater: {SEED}, partly grated. In the bowl below: {GRATED}." + SCALE("seed")),
      X(3, f"Looking straight down into a small wooden bowl: {SEED} rubbed down a small flat metal grater, coarse pale cream shreds falling into the bowl.", "rubs the seed down the grater", "holds the grater over the bowl", f"REMEDY LOCK: one seed, one grater; in the bowl only {GRATED}."),
      X(4, f"Looking straight down into the {POT}, {DEEP}: clear water just starting to boil with {GRATED} in it; {SPICE} drop in from the fingertips.", "drops the cinnamon, cloves and rosemary in", "holds one loop handle of the pot", f"REMEDY LOCK: {ONE} Only water, grated seed, cinnamon, cloves and rosemary."),
      T(5, f"Low angle from just beside the fire: he crouches very close to the camera behind {POTA}, {DEEP}, at the bottom of the frame right against the lens. His right hand drops a small handful of dark red dried hibiscus flowers into the pot; his left hand holds one loop handle of the pot.",
        "pot of steeping tea", f"In the pot: {BOIL}; the first dried hibiscus flowers just landing, deep red colour starting to spread from them. {ONE} The embers glow low and orange, no tall flames."),
      noperson(6, f"MACRO CLOSE-UP from slightly above, the phone 10 cm away: a {POT}, {DEEP}, fills the frame and is cut off by the left, right and bottom edges; in it {RED}, gently steaming. {ONE}",
               f"Outdoors, {POTF}; the background is only a thin soft blur, no person."),
      T(7, f"He leans in very close to the camera behind {CUPW} that sits on the {CT} at the bottom of the frame right against the lens. His right hand tips the {POT} and pours the red tea through a small fine metal strainer held over the cup by his left hand.",
        "cup and strainer", f"In the cup: deep ruby-red tea rising. " + LIQ("deep ruby-red tea", "pot") + " The strainer catches the hibiscus, spices and seed shreds."),
      X(8, f"Looking straight down into {CUPW}: a small fine metal strainer over it holds wet hibiscus flowers, cinnamon, cloves and seed shreds while clear deep ruby-red tea runs through into the cup.", "holds the pot and pours", "holds the strainer over the cup", "REMEDY LOCK: one cup, one strainer; only clear red tea in the cup."),
      T(9, f"He leans in very close to the camera and holds {CUPW} right up at the lens with both hands, tilted toward it, light steam rising.",
        "cup of red tea", f"In his hands: {CUPF}." + SCALE("cup"), "Caring, knowing look straight into the lens."),
      T(10, f"He holds {CUPW} right up at the lens with his left hand, tilted toward it; his right hand is a closed fist resting firmly on his chest.",
        "cup of red tea", f"In his hand: {CUPF}." + SCALE("cup"), "Strong, proud look straight into the lens."),
      noperson(11, f"MACRO CLOSE-UP from slightly above, the phone 10 cm away: {CUPF} fills the frame and is cut off by the left, right and bottom edges, a cinnamon stick resting against the rim.",
               f"Outdoors on the {CT}; the background is only a thin soft blur, no person.")]
lines = [("a1", 1, f"Believe it or not, in {PLACE} an avocado seed is worth more than any pill.", SUPER("deep ruby-red tea", "cup", "light steam rises from the tea", 1.5, 4), "His right hand holds the avocado seed still beside the cup; the left hand holds the cup still.", None),
         ("a2", 2, "Start by grating an avocado seed and then boil it with cinnamon, cloves, and rosemary.", ZT("grater"), "His right hand slowly rubs the seed down the grater; the left hand holds the grater still.", None),
         ("a3", 5, "Let the mixture steep for a few minutes before adding hibiscus flowers.", ZT("pot"), "His right hand lets the hibiscus flowers fall slowly into the pot; the left hand stays on the handle.", None),
         ("a4", 7, "Strain and serve warm.", ZT("cup"), "His right hand keeps pouring slowly; the left hand holds the strainer still.", None),
         ("a5", 9, "This preparation will help you support type 2 diabetes, lower blood sugar, reduce inflammation,", ZT("cup"), "He holds the cup still with both hands and does not drink.", None),
         ("a6", 10, "protect urinary tract health, improve heart health and cholesterol, and help blood pressure.", ZT("cup"), "He holds the cup still and does not drink; his right fist rests on his chest.", None)]
cs = [("grate", 3, 4, f"pale shreds fall slowly from the grater into the bowl; {ZOOM('bowl')}", "One seed, one grater, one bowl; nothing else appears."),
      ("spice", 4, 4, f"the cinnamon, cloves and rosemary sink into the gently boiling water; {ZOOM('pot')}", "One pot; only water, seed shreds, cinnamon, cloves and rosemary; no third hand."),
      ("steep", 6, 4, f"the red colour swirls slowly through the steaming tea; {ZOOM('pot')}", "One pot; no hands; the tea stays clear deep red."),
      ("strain", 8, 4, f"clear red tea runs through the strainer into the cup; {ZOOM('cup')}", "One cup, one strainer; nothing spills."),
      ("payoff", 11, 4, f"light steam rises slowly from the red tea; {ZOOM('cup')}", "One cup; no hands; the tea stays still and clear.")]
cues = [("grate", W("a2", "grating"), W("a2", "then"), 0.3, "jf"), ("spice", W("a2", "cinnamon"), S("a3", 0.0), 0.3, "jf"),
        ("steep", W("a3", "minutes"), S("a4", 0.0), 0.3, "jf"), ("strain", W("a4", "Strain"), S("a5", 0.0), 0.3, "jf"),
        ("payoff", W("a6", "heart"), S("cta1", 0.15), 0.3, "jf")]
rows = [(1, "super zoom + talking", lines[0][2], "holds the red tea and the avocado seed", "left: cup, right: seed", "cup", "red tea", "unchanged"),
        (2, "talking while preparing", lines[1][2], "grates the avocado seed", "left: grater, right: seed", "bowl", "whole seed", "grated seed"),
        (3, "remedy overlay", "grating an avocado seed", "shreds fall into the bowl", "right: seed, left: grater", "bowl", "whole seed", "grated seed"),
        (4, "remedy overlay", "cinnamon, cloves, and rosemary", "spices drop into the pot", "right: spices, left: handle", "pot", "water + seed", "+ spices"),
        (5, "talking while preparing", lines[2][2], "drops hibiscus into the pot", "right: hibiscus, left: handle", "pot", "orange-brown", "turning red"),
        (6, "remedy overlay", "a few minutes", "red tea steeps", "none", "pot", "turning red", "deep red"),
        (7, "talking while preparing", lines[3][2], "pours the tea through a strainer", "right: pot, left: strainer", "cup", "empty cup", "red tea"),
        (8, "remedy overlay", "Strain", "tea runs through the strainer", "right: pot, left: strainer", "cup", "empty cup", "red tea"),
        (9, "talking", lines[4][2], "holds the cup of tea at the lens", "both hands: cup", "cup", "red tea", "unchanged"),
        (10, "talking", lines[5][2], "holds the cup, fist on chest", "left: cup, right: fist", "cup", "red tea", "unchanged"),
        (11, "payoff overlay", "improve heart health", "steam rises from the red tea", "none", "cup", "red tea", "unchanged")]
finish(f"avocado-{K}", "Avocado seed hibiscus tea remedy", fr, lines, cs, cues,
       f"{PLACE},avocado,seed,worth,pill,grating,boil,cinnamon,cloves,rosemary,steep,minutes,hibiscus,flowers,Strain,warm,type,2,diabetes,blood,sugar,inflammation,urinary,tract,heart,cholesterol,pressure",
       rows, ("pot of red tea", f"the {POT}, off the fire, both hands wrapped in a thick folded cloth,", f"In the pot: {RED}, light steam rising. {ONE}", "pot"),
       ("cup of red tea", CUPW, f"In the cup: deep ruby-red tea, light steam rising, nothing else.", "cup"))

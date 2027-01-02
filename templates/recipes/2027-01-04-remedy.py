# Recipe file for tools/mkpacks.py: 2027-01-04 health batch (hibiscus chamomile tea, rosemary memory tea, lemongrass milk) for Japanese Man, Topknot Man, Herb Couple.
# Scripts word for word as the owner sent them 2027-01-02; only [NATIONALITY] is filled. CTA = presets.json cta, with the link line of the 2027-01-01 to 2027-01-03 health videos. Openings follow the owner's [visual notes].
CTA22[2] = "You can find it by clicking the blue link on my profile page with a discount, and if you're on Facebook it's down in the captions below."
LEAN = "He leans in very close to the camera"
def UP(what): return f"{LEAN} and holds {what} right up at the lens"
def BEHIND(what): return f"{LEAN} behind {what} at the bottom of the frame right against the lens"
def pack(slug, title, shots, lines, cs, cues, serif, dA, dB):
    talk = {}
    for l in lines: talk.setdefault(l[1], []).append(l[2])
    rows = [(f["n"], "talking" if f["n"] in talk else "overlay", " / ".join(talk.get(f["n"], [])) or next(c[0] for c in cs if c[1] == f["n"]),
             G(act), "as in the photo", "as in the photo", "as in the photo", "as in the action") for f, act in shots]
    finish(f"{slug}-{K}", title, [f for f, _ in shots], lines, cs, cues, serif, rows, dA, dB)
def HOOK(obj, act): return lambda L: f"[0-{L}s: {act}] [0-2.5s: one clear, steady push-in: the phone pushes in toward the {obj} until the {obj} is almost twice as big as at the start] [2.5-{L}s: the phone keeps creeping closer, slowly]. He speaks from the very first frame. It never pulls back and never stands still. One unbroken shot, no cut."
ND = "he does not drink"
CT = ch["counter"]
CUP = "a small clear glass cup"
HOBR = "one single portable black gas ring on the low wooden bench" if K == "japanese-man" else "one single black gas ring on the counter"
POT = "one wide, low dark metal pot, about 24 cm wide"
STILLP = " The pot stands still from the first frame to the last, as if screwed down: it never lifts, slides, tilts or floats; when the phone comes closer, it only grows in the picture."
ONEH = "the other hand holds the handle of the pot with a folded cloth"
DUO = "ONE UNBROKEN SHOT, no cut: the woman with the white hair stays at the picture-left side and the man with the moustache stays at the picture-right side from the first to the last frame, they never change places. " if K == "herb-couple" else ""
def INP(n, comp, food, look="Friendly, confident look straight into the lens."): return T(n, BEHIND(POT) + ". " + comp, "pot", "In the pot: " + food + " One pot.", look)
# ---------------- SCRIPT 1: CHAMOMILE, BAY LEAF, CINNAMON AND HIBISCUS ----------------
RED = "clear, deep ruby-red hibiscus tea"
HERBS = "small white and yellow chamomile flowers, green bay leaves and exactly one brown cinnamon stick"
s = [(T(1, f"{LEAN}. One hand pours ruby-red tea from a small clear glass teapot into {CUP} right up at the lens; the other hand holds the cup.", "glass cup and the pouring red tea", f"In the cup: {RED}, half full and rising, light steam. " + LIQ(RED, "small glass teapot"), "Tired but warm, secret-sharing look straight into the lens."), "pours glowing ruby-red tea into a glass cup"),
 (INP(2, f"One hand drops a big handful of chamomile flowers into it right up at the lens; {ONEH}.", f"clear steaming water with {HERBS} floating on it. From the hand: only small white and yellow chamomile flowers."), "drops chamomile, bay leaves and cinnamon into the pot"),
 (INP(3, f"One hand holds one wooden spoon in it right up at the lens; {ONEH}.", f"wildly boiling pale golden water with {HERBS}, white bubbles everywhere, steam. One spoon."), "lets it boil"),
 (T(4, BEHIND(POT) + ", which stands on the bare worktop, no fire under it. One hand drops dried hibiscus flowers into it right up at the lens; the other hand holds its handle with a folded cloth.", "pot of turning red tea", f"In the pot: still golden tea with {HERBS}, deep ruby-red clouds of colour spreading from the dark red dried hibiscus flowers on top. No bubbles. From the hand: only dark red dried hibiscus flowers."), "adds the hibiscus, the tea turns red"),
 (T(5, UP(f"{CUP} of {RED}") + " with one hand; his other hand rests flat on his own clothed belly.", "glass cup of red tea", f"In the cup: {RED}, light steam. His clothes stay closed over the belly." + SCALE("cup"), "Relieved, warm smile straight into the lens."), "holds the red tea, hand on the belly"),
 (T(6, UP("one wide wooden bowl heaped with chamomile flowers") + " with both hands, tilted toward it.", "bowl of chamomile flowers", "In the bowl: only a high heap of small white and yellow chamomile flowers." + SCALE("bowl"), "Calm, sleepy, gentle smile straight into the lens."), "shows the chamomile flowers"),
 (T(7, UP("one green bay leaf and one cinnamon stick") + ", the bay leaf in the fingertips of one hand, the cinnamon stick in the fingertips of the other.", "bay leaf and the cinnamon stick", "In his hands: exactly one big green bay leaf and exactly one thick brown cinnamon stick." + SCALE("leaf")), "shows the bay leaf and the cinnamon"),
 (T(8, UP("one open palm heaped with dried hibiscus flowers") + "; his other hand is open below it.", "dried hibiscus flowers", "On the palm: only a heap of big, dark ruby-red dried hibiscus flowers. The other hand is empty.", "Warm, lively smile straight into the lens."), "shows the hibiscus flowers")]
lines = [("h1", 1, f"If you feel like you're getting old and tired, this {WORD} remedy will help you feel fresh again, fast.", HOOK("red tea in the cup", "the ruby-red tea pours in one glowing stream into the cup, swirls and steams until the cup is full"), f"The cup stays in the same hand; {ND}. Exactly one cup and one teapot.", None),
 ("h2", 2, "Put chamomile flowers, bay leaves and a cinnamon stick in a pot", ZT("herbs in the pot"), "The flowers fall into the pot once and the hand is EMPTY from then on." + STILLP, None),
 ("h3", 3, "and let it boil for five minutes.", ZT("boiling herbs"), "The water boils wildly; the spoon turns once, slowly." + STILLP, None),
 ("h4", 4, "Then turn off the heat, add hibiscus flowers and let it steep for five minutes.", ZT("tea turning red"), "The flowers fall into the pot once and the hand is EMPTY from then on; the red colour spreads until the whole tea is ruby red." + STILLP, None),
 ("h5", 5, "This is the drink everyone is looking for to calm belly bloat and stomach gas, and it helps you sleep better.", ZT("cup of red tea"), f"The hand rests still on the belly; the cup stays still; {ND}.", None),
 ("h6", 6, "This is why. Chamomile relaxes your gut so trapped gas can pass, and it helps your body wind down for sleep.", ZT("chamomile flowers"), "Both hands hold the bowl still; no flower falls.", None),
 ("h7", 7, "Bay leaf and cinnamon help digestion,", ZT("bay leaf and cinnamon stick"), "Each hand holds its own piece still.", None),
 ("h8", 8, "and hibiscus helps your body let go of extra water.", ZT("hibiscus flowers"), "The palm stays still; the other hand stays open and empty.", None)]
pack("hibiscuscalm", "Hibiscus and chamomile tea", s, lines, [], [], f"old,tired,{WORD},remedy,fresh,fast,chamomile,flowers,bay,leaves,cinnamon,boil,five,minutes,heat,hibiscus,steep,belly,bloat,stomach,gas,sleep,better,why,gut,digestion,extra,water",
 ("cup of red tea", CUP, f"In the cup: {RED}, nothing else.", "cup"),
 ("tray with the red tea", "a small wooden tray", f"On the tray: one small clear glass cup of {RED}, a small pile of dried hibiscus flowers and a small pile of chamomile flowers, nothing else.", "tray"))
_s = f"hibiscuscalm-{K}"
near(_s, {1: ("glass cup filling with red tea", "tall"), 2: ("dark metal pot", "stove: " + HOBR), 3: ("dark metal pot", "stove: " + HOBR), 4: ("dark metal pot", "wide"), 5: ("glass cup of red tea", "tall"), 6: ("wooden bowl of chamomile flowers", "wide"), 7: ("bay leaf and the cinnamon stick", "small"), 8: ("palm of dried hibiscus flowers", "small"), 9: ("glass cup of red tea", "tall"), 10: ("wooden tray with the cup of red tea", "wide")})
sure(_s, every=DUO + KEEP)

# ---------------- SCRIPT 2: ROSEMARY, CINNAMON AND TURMERIC ----------------
GOLD = "clear, warm golden rosemary tea"
BRAIN = "one life-size anatomical model of a human brain on a low round black stand"
SICK = f"{BRAIN}, worn out and disgusting: shrunken, dried out and cracked, dirty brown and grey, its folds full of black grime, dusty junk and fuzzy green-grey mold"
WELL = f"{BRAIN}, completely clean and healthy: plump, smooth, glossy, fresh pink, every fold clean and wet, golden tea dripping from it"
s = [(T(1, f"{LEAN} behind {BRAIN}. One hand holds {CUP} of golden tea just above the brain right at the lens, tipping; the other hand steadies the stand.", "moldy brain model", f"On the stand: {SICK}. Exactly one brain. In the cup: {GOLD}, the first thin stream just touching the top of the brain.", "Serious, caring look straight into the lens."), "pours tea over a worn out, moldy brain, it turns healthy"),
 (INP(2, f"One hand drops one sprig of rosemary into it right up at the lens; {ONEH}.", "steaming, pale golden water with exactly one brown cinnamon stick and exactly one small piece of peeled orange turmeric root in it. In the hand: exactly one fresh green rosemary sprig."), "drops rosemary, cinnamon and turmeric into the pot"),
 (T(3, UP("one big fresh sprig of rosemary") + " with one hand; his other hand is open beside it.", "rosemary sprig", "In the one hand: exactly one thick, fresh, dark green rosemary sprig with tiny drops of water. The other hand is empty." + SCALE("sprig")), "shows the rosemary"),
 (T(4, UP("one turmeric root broken in half") + ", one half in the fingertips of each hand, the bright orange insides facing the camera.", "turmeric root", "In his hands: exactly two halves of one turmeric root, brown skin, glowing deep orange inside." + SCALE("root")), "shows the bright inside of the turmeric"),
 (T(5, UP("three cinnamon sticks") + " with one hand; the index finger of his other hand points at his own temple.", "cinnamon sticks", "In the one hand: exactly three thick brown cinnamon sticks side by side." + SCALE("sticks"), "Knowing look straight into the lens."), "holds cinnamon sticks, finger at the temple"),
 (T(6, UP(f"{CUP} of {GOLD}") + " with both hands.", "glass cup of golden tea", f"In the cup: {GOLD}, one tiny rosemary sprig, light steam." + SCALE("cup"), "Clear, awake, friendly look straight into the lens."), "holds the cup of golden tea"),
 (T(7, UP(f"{CUP} of {GOLD}") + " with one hand; his other hand rests on his own cheek.", "glass cup of golden tea", f"In the cup: {GOLD}, one tiny rosemary sprig, light steam." + SCALE("cup"), "Shy, dreamy, amused smile straight into the lens, remembering something sweet."), "shy smile, hand on the cheek")]
lines = [("r1", 1, "If you have a bad memory and want to remember even the best moments of your childhood", (lambda L: f"[0-{L-1}s: the golden tea pours from the cup in one steady stream over the brain from the very first moment; where it runs, the black grime, the junk and the mold wash off at once and the brown turns into fresh, glossy pink, from the top down, starting in the first second, until the whole brain is clean, plump and healthy] [0-2.5s: one clear, steady push-in: the phone pushes in toward the brain until it is almost twice as big as at the start] [2.5-{L}s: the phone keeps creeping closer, slowly]. He speaks from the very first frame. It never pulls back and never stands still. One unbroken shot, no cut."), f"The other hand stays on the stand; the brain stays in its place and keeps its shape; {ND}. Exactly one brain.", None),
 ("r2", 2, "Boil a sprig of rosemary with a cinnamon stick and a small piece of turmeric.", ZT("herbs in the pot"), "The one sprig drops into the pot once and the hand is EMPTY from then on; the water bubbles." + STILLP, None),
 ("r3", 3, "This is why. Rosemary has a compound called cineole that's linked to a sharper memory.", ZT("rosemary sprig"), "The hand turns the sprig slightly; the other hand stays open and empty.", None),
 ("r4", 4, "Turmeric helps calm inflammation,", ZT("turmeric root"), "Each hand holds its own half still; exactly two halves.", None),
 ("r5", 5, "and cinnamon keeps your blood sugar steady so your brain doesn't crash.", ZT("cinnamon sticks"), "The finger taps the temple once; exactly three sticks.", None),
 ("r6", 6, "Drink it on an empty stomach and your mind will feel sharper.", ZT("cup of golden tea"), f"Both hands hold the cup still; {ND}.", None),
 ("r7", 7, "You might even remember your very first crush back in kindergarten.", ZT("cup of golden tea"), f"The hand stays on the cheek; the cup stays still; {ND}.", None)]
pack("rosemarymemory", "Rosemary memory tea", s, lines, [], [], "bad,memory,remember,best,moments,childhood,Boil,sprig,rosemary,cinnamon,turmeric,why,compound,cineole,sharper,inflammation,blood,sugar,steady,brain,crash,empty,stomach,mind,first,crush,kindergarten",
 ("cup of golden tea", CUP, f"In the cup: {GOLD}, one tiny rosemary sprig, nothing else.", "cup"),
 ("tray with the golden tea", "a small wooden tray", f"On the tray: one small clear glass cup of {GOLD}, one rosemary sprig, one cinnamon stick and one turmeric root, nothing else.", "tray"))
_s = f"rosemarymemory-{K}"
addphoto(_s, T(10, f"END PICTURE OF THE OPENING SHOT, a few seconds after photo 1: the same place, the same pose, the same hands, the same stand, the same brain in the same spot. {LEAN} behind {BRAIN}. One hand holds the now EMPTY {CUP} just above the brain; the other hand steadies the stand.", "clean healthy brain model", f"On the stand: {WELL}. No mold, no dirt, no brown spot left. Exactly one brain. The cup is empty.", "Amazed, happy look straight into the lens."), "the brain is clean, pink and healthy", "end picture of the opening")
out[_s]["clips"][0]["end_image"] = 10
near(_s, {1: ("moldy brain model", "wide"), 10: ("healthy pink brain model", "wide"), 2: ("dark metal pot", "stove: " + HOBR), 3: ("rosemary sprig", "small"), 4: ("broken turmeric root", "small"), 5: ("bunch of cinnamon sticks", "small"), 6: ("glass cup of golden tea", "tall"), 7: ("glass cup of golden tea", "tall"), 8: ("glass cup of golden tea", "tall"), 9: ("wooden tray with the cup of golden tea", "wide")})
sure(_s, {n: "the WHOLE brain is in the picture, clearly a human brain with its folds, large in the middle of the lower part; the cup is just above it at the side, below the chin, never in front of the face." for n in (1, 10)}, every=DUO + KEEP)

# ---------------- SCRIPT 3: LEMONGRASS, STAR ANISE AND CLOVE MILK ----------------
MILK = "creamy, warm, ivory-white spiced milk"
BELLY = "one life-size beige mannequin torso, only the belly from the ribs to the hips, clearly a smooth display model with one navel"
FULL = f"{BELLY}, its round belly blown up like a tight balloon, hugely bloated, shiny and stretched, with small cracks around the navel"
FLAT = f"{BELLY}, its belly flat, soft and relaxed, one small open hole at the navel with the last thin wisp of pale green gas coming out"
SPM = "green lemongrass leaves, exactly two brown star anise and a few brown cloves"
s = [(T(1, f"{LEAN} behind {BELLY}. One hand holds {CUP} of warm milk tea just above the bloated belly right at the lens, tipping; the other hand rests on the side of the mannequin.", "bloated mannequin belly", f"On the {ch['counter']}: {FULL}. Exactly one mannequin belly. In the cup: {MILK}, the first thin stream just touching the top of the belly.", "Fed up, secret-sharing look straight into the lens."), "pours the drink on a bloated mannequin belly, it pops and lets the gas out"),
 (INP(2, f"One hand drops a few long lemongrass leaves into it right up at the lens; {ONEH}.", "warm white milk with light steam, a few long green lemongrass leaves floating on it, nothing else. From the hand: only green lemongrass leaves."), "warms the milk with lemongrass"),
 (INP(3, f"One hand drops spices into it from the open palm right up at the lens; {ONEH}.", "warm white milk with green lemongrass leaves. On the palm: exactly two brown eight-pointed star anise and a few brown cloves."), "adds star anise and cloves"),
 (T(4, UP(f"{CUP} of {MILK}") + " with one hand; his other hand rests flat on his own clothed belly.", "glass cup of spiced milk", f"In the cup: {MILK}, one star anise floating on top, light steam. His clothes stay closed over the belly." + SCALE("cup"), "Relieved, warm smile straight into the lens."), "holds the milk, hand on the belly"),
 (T(5, UP(f"{CUP} of {MILK}") + " with both hands.", "glass cup of spiced milk", f"In the cup: {MILK}, one star anise floating on top, light steam." + SCALE("cup"), "Knowing, slightly amused look straight into the lens."), "holds the cup at the lens"),
 (T(6, UP("a thick bundle of lemongrass") + " with both hands.", "bundle of lemongrass", "In his hands: only one thick bundle of fresh lemongrass, pale stalks and long green leaves." + SCALE("bundle")), "shows the lemongrass"),
 (T(7, UP("one big star anise") + " between two fingertips of one hand; his other hand is open below it.", "star anise", "In the fingertips: exactly one perfect brown star anise with eight points and shiny seeds. The other hand is empty."), "shows one star anise"),
 (T(8, UP("one open palm heaped with cloves") + "; his other hand rests on his own clothed stomach.", "palm of cloves", "On the palm: only a heap of whole brown cloves.", "Calm, content smile straight into the lens."), "shows the cloves, hand on the stomach")]
lines = [("l1", 1, "I threw out every bloating remedy I owned after I tried this.", (lambda L: f"[0-1s: the milk pours over the bloated belly in one stream from the very first moment, the belly trembles and swells a little more] [1-2s: it POPS at the navel with one loud, funny pop] [1.5-{L}s: a strong jet of pale green gas shoots up out of the navel and streams away to the side while the belly sinks down and gets flat] [0-2.5s: one clear, steady push-in: the phone pushes in toward the belly until it is almost twice as big as at the start] [2.5-{L}s: the phone keeps creeping closer, slowly]. He speaks from the very first frame. It never pulls back and never stands still. One unbroken shot, no cut."), f"The other hand stays at the side of the mannequin; the mannequin stays in its place, in one piece; the gas never hides his face; {ND}.", None),
 ("l2", 2, "Just warm your milk with a few lemongrass leaves.", ZT("milk in the pot"), "The leaves fall into the milk once and the hand is EMPTY from then on." + STILLP, None),
 ("l3", 3, "Then add two star anise and a few cloves.", ZT("spices over the pot"), "The palm tips once, the spices fall into the milk and the hand is EMPTY from then on. Exactly two star anise." + STILLP, None),
 ("l4", 4, "This helps with a stubborn, bloated belly.", ZT("cup of spiced milk"), f"The hand rests still on the belly; the cup stays still; {ND}.", None),
 ("l5", 5, "It helps push out the trapped gas in your stomach.", ZT("cup of spiced milk"), f"Both hands hold the cup still; {ND}.", None),
 ("l6", 6, "This is why. Lemongrass relaxes your gut,", ZT("lemongrass"), "Both hands hold the bundle still.", None),
 ("l7", 7, "star anise has a compound called anethole that helps release gas,", ZT("star anise"), "The fingertips turn the one star anise slowly; the other hand stays open and empty.", None),
 ("l8", 8, "and cloves calm your stomach.", ZT("cloves"), "The palm stays still, no clove falls; the other hand rests on the stomach.", None)]
pack("lemongrassmilk", "Lemongrass and star anise milk", s, lines, [], [], "threw,every,bloating,remedy,tried,warm,milk,lemongrass,leaves,two,star,anise,cloves,stubborn,bloated,belly,push,trapped,gas,stomach,why,relaxes,gut,compound,anethole,release,calm",
 ("cup of spiced milk", CUP, f"In the cup: {MILK}, one star anise floating on top, nothing else.", "cup"),
 ("tray with the spiced milk", "a small wooden tray", f"On the tray: one small clear glass cup of {MILK}, a few lemongrass leaves, two star anise and a small pile of cloves, nothing else.", "tray"))
_s = f"lemongrassmilk-{K}"
addphoto(_s, T(11, f"END PICTURE OF THE OPENING SHOT, a few seconds after photo 1: the same place, the same pose, the same hands, the same mannequin in the same spot. {LEAN} behind {BELLY}. One hand holds the now EMPTY {CUP} at the side; the other hand rests on the side of the mannequin.", "flat mannequin belly", f"On the {ch['counter']}: {FLAT}, a little white milk running down its side. Exactly one mannequin belly. The cup is empty.", "Amazed, relieved look straight into the lens."), "the belly is flat, the gas is out", "end picture of the opening")
out[_s]["clips"][0]["end_image"] = 11
near(_s, {1: ("bloated mannequin belly", "wide"), 11: ("flat mannequin belly", "wide"), 2: ("dark metal pot", "stove: " + HOBR), 3: ("dark metal pot", "stove: " + HOBR), 4: ("glass cup of spiced milk", "tall"), 5: ("glass cup of spiced milk", "tall"), 6: ("bundle of lemongrass", "small"), 7: ("star anise", "small"), 8: ("palm of cloves", "small"), 9: ("glass cup of spiced milk", "tall"), 10: ("wooden tray with the cup of spiced milk", "wide")})
sure(_s, {n: "the belly rises like a round hill in the bottom part, its navel clearly visible and facing the lens; it is a smooth beige display model, no real person, no hips or groin in the picture." if n == 1 else "the belly is clearly FLAT now, its navel visible and facing the lens; it is a smooth beige display model, no real person, no hips or groin in the picture." for n in (1, 11)}, every=DUO + KEEP)

for _p in out.values(): _p["edit"]["cam"] = "in"

# Recipe file for tools/mkpacks.py: 2027-01-02, the two approved scripts of 2027-01-01 for the seven new characters (owner 2027-01-01):
# clove and lemon tea for the remedy characters, mushrooms without salt for the cookbook characters. Words unchanged.
# From the owner's notes on 2027-01-01: pans and pots stand on a visible lit burner, the worms wriggle all the time, the juice fizzes up, every scene zooms in.
LEAN = "He leans in very close to the camera"
def UP(what): return f"{LEAN} and holds {what} right up at the lens"
def BEHIND(what): return f"{LEAN} behind {what} at the bottom of the frame right against the lens"
NIGHT = ""
def XX(n, comp, right, left, food): return X(n, comp, right, left, food + NIGHT)
def pack(slug, title, shots, lines, cs, cues, serif, dA, dB):
    talk = {}
    for l in lines: talk.setdefault(l[1], []).append(l[2])
    rows = [(f["n"], "talking" if f["n"] in talk else "overlay", " / ".join(talk.get(f["n"], [])) or next(c[0] for c in cs if c[1] == f["n"]),
             G(act), "as in the photo", "as in the photo", "as in the photo", "as in the action") for f, act in shots]
    finish(f"{slug}-{K}", title, [f for f, _ in shots], lines, cs, cues, serif, rows, dA, dB)
NOEAT = "he does not eat it"
HOB = ch.get("hob") or f"a {ch['stove']} on the {ch['counter']}"
def STOVE(v): return f" STOVE LOCK (owner note 2026-12-28, overrides the framing above): this is real cooking on a stove. The {v} stands on the black iron grate of {HOB}, over a LIT burner: small bright blue gas flames are clearly visible under its front rim. The stove top shows on the left, on the right and in a strip in front of the {v}, the bottom 10 percent of the picture. The {v} never stands on wood, on a counter or on a table. It is still very large, as wide as the picture."
def CLOSER(f, v):   # owner at STOP 1, 2026-12-30: "Move the object closer" (the counter strip of STAND LOCK pushed it away; cut off by three edges it cannot look like it floats)
    f["prompt"] += G(props(f" CLOSER (owner 2026-12-30, most important, overrides every framing above): the phone is only 10 cm from the {v.rstrip(',')}. The {v} is gigantic in the picture: it fills the bottom 65 percent of the picture, is WIDER than the picture and is cut off by the left, the right and the bottom edge. No counter, no table edge and no front side of it is visible below it. His face is right above and behind it, his chin almost touching it.")); return f
def onstove(f, v):
    f["prompt"] = f["prompt"].replace("is cut off by the bottom edge and both side edges,", "is cut off by both side edges, a narrow strip of the lit stove stays visible under its front rim,") + G(props(STOVE(v)))
    return f

def onstand(f, v):   # owner flags 2026-12-29: "The bowl looks like it's floating. Please make it rest properly on the table."
    f["prompt"] = f["prompt"].replace("is cut off by the left, right and bottom edges", "reaches the left and right edges, with the counter it stands on visible under it").replace("is cut off by the bottom edge and both side edges,", "reaches both side edges, a strip of the counter stays visible under it and in front of it,")
    f["prompt"] += G(props(f" STAND LOCK (overrides the framing above): the {v} stands firmly and flat on the {ch['counter']}, its whole base touching the surface. The counter top is clearly visible in front of the {v} and on both sides of its base, the bottom 12 percent of the picture, with a soft dark contact shadow right where the base meets the counter. The phone looks slightly down at it. The {v} never hovers, never hangs in the air and is not held up. It is still large, almost as wide as the picture."))
    return f
def rows_of(ACT, lines):
    talk = {}
    for l in lines: talk.setdefault(l[1], []).append(l[2])
    return [(i + 1, "talking" if i + 1 in talk else "overlay", " / ".join(talk.get(i + 1, ["cutaway"])), G(a), "as in the photo", "as in the photo", "as in the photo", "as in the action") for i, a in enumerate(ACT)]
PANLOCK = " The pan stands still on the stove from the first frame to the last, as if screwed down: it never lifts, slides, tilts, turns or floats, and it keeps touching the stove in every frame; when the phone comes closer, it and the stove grow together."
CTA22[2] = "You can find it by clicking the blue link on my profile page with a discount, and if you're on Facebook it's down in the captions below."   # same link line as 2027-01-01
if ch.get("remedy"):
    POT = "an old dark metal pot of water over a low open fire"
    # ---------------- SCRIPT 2: CLOVE AND LEMON TEA ----------------
    DISH = "one large round clear glass petri dish, about 20 cm wide, filled with whole dried brown cloves and swarming with parasites: about twenty big, fat, living worms, pale pinkish white, slimy and wet, each as thick as a finger and 10 to 15 cm long, with pointed ends, caught in the middle of WILD WRIGGLING: several rear their front half up into the air above the cloves, others are arched, coiled or whipping sideways with a little motion blur at their ends, all over the dish from edge to edge, dark cloves flying up a little between them; disgusting, clearly living worms and never like noodles"
    TEA = "clear, warm golden-orange clove and lemon tea"
    CUPC = "a small clear glass cup"
    TI = "whole cloves, lemon slices, one cinnamon stick, ginger slices"
    fr = [CLOSER(T(1, f"He sits behind {DISH}, standing on the {ch['counter']} large and close to the lens at the bottom of the frame, his face just above it. His right hand squeezes one lemon half just above the dish, one drop hanging from it.", "petri dish of worms and cloves and the lemon half", f"On the table: {DISH}. In his right hand: exactly one cut lemon half. No foam yet. One dish.", "Warning, secret-sharing look straight into the lens."), "petri dish of cloves and worms"),
     T(2, f"{LEAN} behind {POT} at the bottom of the frame right against the lens. His right hand holds a handful of whole dried cloves just above it; his left hand holds two lemon slices and one cinnamon stick right at the lens.", "handful of cloves, the lemon slices and the pot", "In the pot: clear steaming water, not coloured yet. In the right hand: whole dried cloves. In the left hand: exactly two lemon slices and one cinnamon stick."),
     X(3, f"Looking straight down into {POT} with {TI} floating in it: a pinch of bright yellow turmeric falls in and the water turns golden.", "drops a pinch of turmeric", "rests on the table beside the pot, away from the fire", f"REMEDY LOCK: only {TI} and turmeric; exactly one cinnamon stick; one pot."),
     T(4, f"{LEAN} behind an old dark metal pot over a low open fire at the bottom of the frame right against the lens. His right hand holds a wooden spoon in it; steam rises.", "simmering golden pot", f"In the pot: {TEA} with {TI}, gently simmering."),
     T(5, UP(f"{CUPC} of {TEA}") + " with his right hand.", "cup of golden tea", f"In the cup: {TEA}, one thin lemon slice, light steam, nothing else. His left hand is empty." + SCALE("cup"), "Warm, pleased look straight into the lens."),
     T(6, UP(f"{CUPC} of {TEA}") + " with his right hand, close beside his cheek; his left hand rests flat on his own clothed belly below.", "cup of golden tea", f"In the cup: {TEA}, one thin lemon slice, nothing else. His clothes stay closed over the belly." + SCALE("cup"), "Bright, lively smile straight into the lens.")]
    lines = [("c1", 1, "Never mix cloves and lemon together to kill parasites, because what it really does will surprise you.", lambda L: (f"Live worms, constantly wriggling. He speaks from the very first frame, with no pause before the first word. From second 0 to second 4 his hand keeps squeezing the lemon right over the dish and juice keeps pouring down in one thick stream onto the worms, clearly visible the whole time; where the juice hits, it FIZZES UP at once: thick white foam with hundreds of bubbles boils up between the worms and the cloves, hissing, spreads across the dish and keeps bubbling until the last frame, the worms stay clearly visible in the foam; where it hits them they jump, and all of them start to thrash and writhe violently: long pink bodies lash left and right, lift their heads up into the air, knot together, untie again and crawl across the cloves toward the rim. From second 4 to the end they get even wilder. Fast, chaotic, disgusting movement across the whole dish until the last frame, no worm lies still for even a moment. The camera pushes in on the writhing worms while he keeps talking. One unbroken shot, no cut; the worms stay in the dish and stay alive."), "The hand keeps the lemon low, right over the edge of the dish, below his chin, for the whole clip and never lifts it up beside his face; the lemon and his hand are solid.", None),
     ("c2", 2, "Drop a handful of whole cloves, some lemon slices, a stick of cinnamon, fresh ginger, and a pinch of turmeric into boiling water.", ZT("handful of cloves and the pot"), "His right hand lets the cloves fall into the pot; his left hand then lowers the lemon slices and the cinnamon stick into it.", None),
     ("c3", 4, "Let it gently simmer for about 10 minutes.", ZT("simmering golden pot"), "The spoon turns once, slowly.", None),
     ("c4", 5, "You get a warm herbal tea that helps flush out your system,", ZT("cup of golden tea"), "He holds the cup still; he does not drink.", None),
     ("c5", 6, "but it also flattens the bloated belly and keeps your energy up all day.", ZT("cup of golden tea"), "His left hand pats his clothed belly once, gently; the cup stays still.", None)]
    POTLOCK = PANLOCK.replace("The pan", "The pot")
    lines = [l if l[1] not in (2, 4) else (*l[:4], l[4] + POTLOCK, l[5]) for l in lines]
    cs = [("turmeric", 3, 4, f"the turmeric falls in and golden colour spreads through the water; {ZOOM('golden water')}", "One pot, one cinnamon stick.")]
    cues = [("turmeric", W("c2", "ginger"), S("c3", 0.0), 0.3, "jf")]
    finish(f"clovelemon-{K}", "Clove and lemon tea", fr, lines, cs, cues, "Never,cloves,lemon,parasites,really,surprise,handful,slices,cinnamon,ginger,turmeric,boiling,simmer,10,minutes,warm,herbal,tea,flush,system,flattens,bloated,belly,energy,day",
     rows_of(["squeezes lemon on a petri dish of worms and cloves, it fizzes up", "drops cloves into the pot, lemon and cinnamon in the other hand", "turmeric turns the water golden", "stirs the simmering golden pot", "holds the cup of tea", "holds the cup, hand on the belly"], lines),
     ("cup of golden tea", CUPC, f"In the cup: {TEA}, one thin lemon slice, nothing else.", "cup"),
     ("tray with the golden tea", "a small wooden tray", f"On the tray: one small clear glass cup of {TEA}, one lemon half and a small pile of whole cloves, nothing else.", "tray"))
    near(f"clovelemon-{K}", {4: ("dark metal pot", "stove: " + HOB), 1: ("petri dish swarming with worms", "wide"), 2: ("dark metal pot", "stove: " + HOB)})
else:
    # ---------------- SCRIPT 3: MUSHROOMS WITHOUT SALT ----------------
    MSH, MSHV, WINE, HRB, HRBV = {"jp": ("shimeji", "small brown-capped shimeji mushrooms with long white stems, separated", "sake", "chopped chives", "finely cut green chives"), "mx": ("oyster mushrooms", "pale grey oyster mushrooms torn into strips", "white wine", "oregano", "dried green oregano"), "gr": ("oyster mushrooms", "pale grey oyster mushrooms torn into strips", "dry white wine", "thyme", "small fresh green thyme leaves")}["jp"]
    CAPR = "whole raw white button mushroom caps without stems, about 4 cm wide"
    CAPG = "whole button mushroom caps, about 4 cm wide, fried deep golden brown and glossy"
    SKIL = "one large round stainless steel frying pan, about 30 cm wide"
    FILM = "a thin film of golden olive oil, about three tablespoons, the pan base visible everywhere, no pool"
    GMIX = f"{CAPG}, mixed with {MSHV.split(',')[0]} fried golden brown"
    CRMM = f"{GMIX}, in a silky, glossy pale cream sauce with specks of {HRBV}"
    s = [(CLOSER(T(1, f"{LEAN} and holds a big bowl heaped with raw mushrooms right up at the lens with one hand; his other hand is raised flat in front of it, saying no.", "bowl of raw mushrooms", f"In the bowl: a high heap of {CAPR}, clean and dry.", "Strict, head-shaking look straight into the lens."), "bowl of raw mushrooms"), "says no to a bowl of raw mushrooms"),
     (onstove(T(2, BEHIND(SKIL) + ". One hand tips a wooden board of mushroom caps over it right up at the lens, the first caps falling; the other hand holds the handle.", "board of mushroom caps and the pan", f"On the board: {CAPR}. In the pan: {FILM}, the first few caps sizzling. No salt anywhere."), "pan"), "tips the caps into hot olive oil"),
     (onstove(T(3, BEHIND(SKIL) + f". One hand drops a handful of {MSHV} into it right up at the lens; the other hand holds the handle.", f"handful of {MSH} and the pan", f"In the pan: {CAPG}, with {FILM}. From the hand: only {MSHV}, raw. No salt."), "pan"), f"adds {MSH} to the golden caps"),
     (onstove(T(4, BEHIND(SKIL) + ". One hand holds one wooden spoon resting in the pan; the index finger of his other hand is raised: wait.", "pan of mushrooms", f"In the pan: {CAPG} and {MSHV}, half golden, light steam. One spoon.", "Amused, one eyebrow raised, looking straight into the lens."), "pan"), "raises a finger: wait for it"),
     (onstove(T(5, BEHIND(SKIL) + ". One hand lifts a big heaped wooden spoon of mushrooms right up at the lens; the other hand holds the handle.", "spoon of golden mushrooms", f"On the spoon and in the pan: {GMIX}, deep golden brown, glossy, crisp edges. No sauce. One spoon."), "pan with the heaped spoon just above it"), "lifts deep golden mushrooms"),
     (onstove(T(6, BEHIND(SKIL) + ". One hand sprinkles a pinch of white salt over it right up at the lens; the other hand holds a small wooden pepper mill beside it.", "pinch of salt and the pan", f"In the pan: {GMIX}. Between the fingertips: only white salt. One pepper mill."), "pan"), "adds the salt and pepper now"),
     (onstove(T(7, BEHIND(SKIL) + ". One hand tips a small glass dish of minced garlic and shallot over it right up at the lens; the other hand holds one wooden spoon in the pan.", "dish of garlic and shallot and the pan", f"In the dish: two small heaps side by side, minced white garlic and finely minced pale purple shallot. In the pan: {GMIX}. One dish, one spoon."), "pan"), "adds garlic and shallot"),
     (onstove(XX(8, f"Looking down into {SKIL}: {GMIX} with minced white garlic and pale purple shallot is mixed gently.", "turns the mushrooms with one wooden spoon", "holds the handle", "FOOD LOCK: one pan, one spoon, no sauce."), "pan"), "mixes it gently"),
     (CLOSER(T(9, BEHIND("a clear glass mixing bowl") + f". One hand pours thick white heavy cream into it from a small glass jug right up at the lens; the other hand holds the rim of the bowl.", "jug of cream and the glass bowl", f"In the bowl: clear pale golden {WINE} with {HRBV} floating on it, white clouds of cream spreading. " + LIQ("thick white cream", "small glass jug")), "glass bowl with the jug of cream just above it"), "pours the cream into the wine and herbs"),
     (onstove(T(10, BEHIND(SKIL) + ". One hand pours a smooth pale cream sauce into it from the clear glass mixing bowl right up at the lens; the other hand holds the handle.", "glass bowl of sauce and the skillet", f"In the pan: {GMIX}. In the bowl: smooth pale cream sauce with specks of {HRBV}. " + LIQ("pale cream sauce", "glass bowl")), "pan"), "pours the sauce into the hot skillet"),
     (onstove(XX(11, f"Looking down into {SKIL}: {CRMM}, small slow bubbles.", "draws one wooden spoon slowly through the sauce", "holds the handle", "FOOD LOCK: one pan, one spoon."), "pan"), "the sauce simmers"),
     (T(12, UP("a big spoonful of creamy mushrooms") + " with one hand; his other hand holds a white plate of the same just below.", "spoon of creamy mushrooms", f"On the spoon and on the plate: {CRMM}, the sauce dripping slowly. One spoon." + SCALE("spoon"), "Amazed 'look at that' look straight into the lens."), "lifts creamy golden mushrooms"),
     (T(13, UP("a small wooden bowl of white salt") + " with one hand; the index finger of his other hand wags beside it: no.", "bowl of salt", "In the bowl: only white salt. Exactly one bowl." + SCALE("bowl"), "Knowing, teasing smile straight into the lens."), "wags a finger beside the salt"),
     (T(14, UP("one single golden mushroom cap cut in half") + ", one half in the fingertips of each hand, the juicy cut faces toward the camera.", "mushroom cut in half", "In his hands: exactly two halves of one mushroom cap: deep golden brown skin outside, pale, moist and juicy inside. No sauce." + SCALE("mushroom")), "shows the juicy inside"),
     (T(15, UP("a white plate of creamy mushrooms") + " with one hand; his other hand rests flat on his belly.", "plate of creamy mushrooms", f"On the plate: {CRMM}, a generous heap covering almost the whole plate." + SCALE("plate"), "Warm, caring look straight into the lens."), "hand on the belly, plate at the lens"),
     (T(16, UP("a white plate of creamy mushrooms on a thick slice of toasted bread") + " with both hands, tilted toward it.", "toast with creamy mushrooms", f"On the plate: one thick slice of golden toasted bread heaped with {CRMM}." + SCALE("plate"), "Satisfied, happy smile straight into the lens."), "holds mushrooms on toast")]
    lines = [("c1", 1, f"In {PLACE}, we never eat mushrooms.", ZT("raw mushrooms"), "The flat hand moves slowly from side to side once; the bowl stays still.", None),
     ("c2", 2, "Instead, we fry them in hot olive oil for ten minutes with no salt at all.", SUPER("mushroom caps and the pan", "pan", "the caps slide into the oil and sizzle", 1, 3), "The camera pushes into the pan. The caps slide off the board into the pan once; the board is EMPTY from then on and leaves the picture; the other hand stays on the handle.", None),
     ("c3", 3, f"Start with the caps, then add {MSH} once the caps turn golden.", ZT("pan"), "The handful drops into the pan once, only when he says its name; the hand is EMPTY from then on.", None),
     ("c4", 4, "Your family will think you lost your mind, but wait for it.", ZT("pan of mushrooms"), "The raised finger stays up; the spoon rests still in the pan; the mushrooms sizzle.", None),
     ("c5", 5, "Cook them until they turn deep golden brown.", ZT("golden mushrooms"), f"He holds the heaped spoon still at the lens; no mushroom falls; {NOEAT}.", None),
     ("c6", 6, "Now add salt and pepper,", ZT("pan"), "The pinch of salt falls into the pan once; the pepper mill turns once.", None),
     ("c7", 7, "two cloves of minced garlic and one minced shallot, and gently mix it all together.", ZT("pan"), "The dish tips once into the pan and is EMPTY from then on; then the one spoon turns the mushrooms slowly.", None),
     ("c8", 9, f"Half a cup of {WINE}, one teaspoon of {HRB}, and one cup of heavy cream.", ZT("glass bowl"), "The cream pours slowly in one stream; the other hand stays on the rim.", None),
     ("c9", 10, "Mix it all together, pour it into a hot skillet and simmer it on low for five minutes.", ZT("skillet"), "The sauce pours slowly over the mushrooms in one stream; the other hand stays on the handle.", None),
     ("c10", 12, "You get creamy, golden mushrooms with no flour, no butter and no cheese.", ZT("creamy mushrooms"), f"He holds the spoon still, the sauce drips slowly; {NOEAT}.", None),
     ("c11", 13, "And no, you won't miss the salt at the start.", ZT("bowl of salt"), "The finger wags twice; the bowl stays still.", None),
     ("c12", 14, "Salting at the end keeps the water inside until they're golden, so they brown instead of steam.", ZT("juicy inside of the mushroom"), f"He holds the two halves still, close to the lens; {NOEAT}.", None),
     ("c13", 15, "Mushrooms are full of fiber that helps feed the good bacteria in your gut,", ZT("plate of mushrooms"), "The hand rests still on the belly; the plate stays still.", None),
     ("c14", 16, "so you stay full for longer.", ZT("toast with mushrooms"), f"He holds the plate still with both hands; {NOEAT}.", None)]
    lines = [l if l[1] not in (2, 3, 4, 5, 6, 7, 10) else (*l[:4], l[4] + PANLOCK, l[5]) for l in lines]
    cs = [("mix", 8, 4, f"the spoon turns the mushrooms slowly; {ZOOM('mushrooms')}", "One pan, one spoon."), ("simmer", 11, 4, f"the sauce bubbles gently and thickens; {ZOOM('sauce')}", "One pan, one spoon.")]
    cues = [("mix", W("c7", "gently"), S("c8", 0.0), 0.3, "jf"), ("simmer", W("c9", "simmer"), S("c10", 0.0), 0.3, "jf")]
    pack("nosaltmushrooms", "Golden mushrooms without salt", s, lines, cs, cues, f"{PLACE},never,mushrooms,Instead,olive,oil,ten,no,salt,caps,{MSH.split()[0]},golden,family,mind,wait,deep,brown,pepper,two,garlic,one,shallot,Half,{WINE.split()[-1]},{HRB.split()[-1]},heavy,cream,skillet,low,five,creamy,flour,butter,cheese,start,end,water,brown,steam,fiber,gut,full,longer",
     ("plate of creamy mushrooms", "a white plate", f"On the plate: {CRMM}, a generous heap covering almost the whole plate, nothing else.", "plate"),
     ("skillet of creamy mushrooms", SKIL, f"In the pan: {CRMM}, nothing else.", "pan"))
    near(f"nosaltmushrooms-{K}", {**{n: ("pan of mushrooms", "stove: " + HOB) for n in (2, 3, 4, 5, 6, 7, 10)}, 9: ("glass bowl", "wide"), 18: ("pan of mushrooms", "wide"), 17: ("white plate of mushrooms", "wide")})

for _p in out.values(): _p["edit"]["cam"] = "in"

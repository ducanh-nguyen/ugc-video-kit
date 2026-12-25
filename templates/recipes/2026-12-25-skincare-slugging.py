# Recipe file for tools/mkpacks.py: skincare 2026-12-25, SLUGGING (CLAIRE, JOON, NAOMI). Script word for word as the owner sent it 2026-12-25;
# only [COUNTRY] changes (WHO: French women / Koreans / Black people). Build as slugging-<key>. CTA = presets.json cta (skincare book).
# Real product with its real label (REAL LOGOS rule): Vaseline Original Healing Jelly.
JARV = ("one jar of VASELINE ORIGINAL HEALING JELLY (the real product with its real label): a short round clear plastic tub of clear golden petroleum jelly with a blue screw lid, "
        "the blue front label reading 'Vaseline' in white letters; the label faces the camera, sharp and readable, spelled exactly 'Vaseline'")
OPEN = JARV.replace("with a blue screw lid", "with its blue lid off, the smooth glossy jelly showing")
# owner 2026-12-25 board flag: "Have a branded moisturizer" (REAL LOGOS rule: the real product with its real label)
MOIST = ("one tub of CERAVE MOISTURIZING CREAM (the real product with its real label): a wide round white plastic tub, lid off, thick white cream inside, "
         "the white front label with the blue 'CeraVe' logo and 'MOISTURIZING CREAM' in blue letters; the label faces the camera, sharp and readable, spelled exactly 'CeraVe'")
GLASS = "smooth, clear, dewy, glowing 'glass skin' with a natural soft sheen, real pores still visible, no makeup"
CT = ch["counter"]
def CU(n, comp):
    return photo(n, "MACRO CLOSE-UP, the phone only 15-20 cm away: " + comp + " Exactly two hands at most, five normal fingers each; nothing floats. Soft natural window light. Vertical 9:16.", "cutaway")
def TT(n, comp, state, look="Warm, friendly look straight into the lens."):
    p = talkphoto(n, comp + HEADR + " " + look)
    p["prompt"] += G("\n\nPRODUCT STATE: " + state); return p
fr = [T(1, f"He leans in close to the camera and holds {OPEN} right up at the lens with his right hand; a thick, messy, greasy glob of the jelly is smeared on one cheek.",
        "jar of Vaseline", f"In his right hand: {OPEN}, a big scoop missing. A thick shiny glob of jelly sits on his cheek." + SCALE("jar"), "Wincing, 'don't do this' look straight into the lens."),
      TT(2, f"Close-up of his face, clean and fresh, with {GLASS}; he lightly touches his cheekbone with two fingertips.", f"No jelly on his face. {GLASS}. Nothing in his hands.", "Confident, glowing smile straight into the lens."),
      T(3, f"He holds {OPEN} up close to the lens in his left hand and dips his right index fingertip into it.", "jar of Vaseline", f"In his left hand: {OPEN}. His fingertip touches the jelly." + SCALE("jar"), "Playful, excited look straight into the lens."),
      TT(4, f"He smooths white moisturizing cream over his cheek with his right fingertips; {MOIST} is held in his left hand close to the lens; his face is fresh and slightly damp from washing, a towel over his shoulder.",
         f"On his cheek: a thin layer of white cream being rubbed in. In his left hand: {MOIST}."),
      CU(5, f"At a white bathroom sink: two cupped hands splash clear water up onto a face, drops flying, the tap running."),
      T(6, f"He holds {JARV} right up at the lens in his left hand, the jar big and close like in photo 1 (owner 2026-12-25: Vaseline larger and closer); right beside the jar he holds up his right index fingertip with a tiny pea-sized dab of clear glossy jelly on it.",
        "jar of Vaseline and the fingertip with a dab of jelly", f"On his fingertip: a tiny pea-sized dab of jelly, no more. In his left hand: {JARV}." + SCALE("fingertip"), "Knowing, 'this much only' look straight into the lens."),
      TT(7, "He gently pats a very thin, even layer of clear jelly over his cheek with his right fingertips, the skin turning softly glossy.",
         "A very thin, even, glossy layer on his cheek, not thick, not white. Nothing else in his hands."),
      CU(8, "Side view of a cheek: two fingertips press and pat a very thin layer of clear jelly over the skin, the skin turning softly glossy, not thick or greasy."),
      T(9, f"He holds {JARV} up close to the lens in his right hand and raises his left index finger as if making a point.", "jar of Vaseline", f"In his right hand: {JARV}, lid on." + SCALE("jar"), "Teaching, matter-of-fact look straight into the lens."),
      TT(10, "Evening, soft warm lamp light in the bathroom: he gently presses his palms to his softly glossy face and smiles, ready for bed, hair pulled back.",
          "His face has a thin soft sheen. Nothing in his hands.", "Calm, cosy look straight into the lens."),
      TT(11, "He raises his right index finger as if saying wait, his face fresh and clean.", "Nothing in his hands except the raised finger.", "Serious, caring look straight into the lens."),
      TT(12, "He dabs a tiny bit of clear jelly only on the dry skin beside his nose and at the corners of his lips with his right fingertip.",
         "Only tiny glossy dabs beside his nose and at his lips; the rest of his face is bare. Nothing else in his hands."),
      TT(13, f"Morning, bright soft daylight from a window: he touches his cheek with his fingertips and looks pleased, his skin {GLASS}.", f"{GLASS}. Nothing in his hands.", "Delighted, surprised look straight into the lens."),
      T(14, f"He leans in close with his face fresh and {GLASS}, and holds {JARV} up near his cheek with his right hand.", "jar of Vaseline", f"In his right hand: {JARV}. His skin: {GLASS}." + SCALE("jar"), "Proud, glowing smile straight into the lens."),
      CU(15, f"Side view of a cheek in soft morning window light: {GLASS}, the light gliding across it.")]
lines = [("k1", 1, f"{WHO} will never tell you, don't put Vaseline on your skin like this.", ZT("jar of Vaseline"), "He holds the jar still; the glob on his cheek stays the same.", None),
         ("k2", 2, "If you want glass skin, try this instead.", lambda L: f"[0-{L}s: the camera zooms in slowly toward his face].", "His fingertips stay lightly on his cheekbone.", None),
         ("k3", 3, "It's called slugging. Let's go.", ZT("jar of Vaseline"), "His fingertip stays on the jelly; he holds the jar still.", None),
         ("k4", 4, "Step one: first wash your face, then apply your moisturizer.", lambda L: f"[0-{L}s: the camera zooms in slowly toward his cheek and his face].", "His fingertips keep smoothing the cream slowly.", None),
         ("k5", 6, "Step two: you only need this much Vaseline.", ZT("fingertip"), "He holds the fingertip still at the lens.", None),
         ("k6", 7, "Spread it out in layers over your moisturizer.", lambda L: f"[0-{L}s: the camera zooms in slowly toward his cheek].", "His fingertips keep patting slowly.", None),
         ("k7", 9, "Vaseline doesn't add moisture. It locks it in.", ZT("jar of Vaseline"), "He holds the jar still; his finger stays raised.", None),
         ("k8", 10, "Step three: leave it overnight.", lambda L: f"[0-{L}s: the camera zooms in slowly toward his face].", "His palms rest gently on his face.", None),
         ("k9", 11, "But wait, if you have acne-prone skin, don't slug your whole face.", lambda L: f"[0-{L}s: the camera zooms in slowly toward his face].", "His finger stays raised.", None),
         ("k10", 12, "Focus on the dry areas.", lambda L: f"[0-{L}s: the camera zooms in slowly toward his nose and lips].", "He keeps dabbing gently.", None),
         ("k11", 13, "Then check your skin the next morning.", lambda L: f"[0-{L}s: the camera zooms in slowly toward his cheek and his face].", "His fingertips stay on his cheek.", None),
         ("k12", 14, "This is my glass skin secret.", ZT("jar of Vaseline"), "He holds the jar still.", None)]
cs = [("wash", 5, 4, f"water splashes up onto the face; {ZOOM('sink')}", "Two hands, one sink; nothing else appears."),
      ("layer", 8, 4, f"the fingertips pat a thin glossy layer over the cheek; {ZOOM('cheek')}", "Two fingertips; the layer stays thin."),
      ("payoff", 15, 4, f"soft light glides across the glowing skin; {ZOOM('cheek')}", "No hands; nothing else appears.")]
cues = [("wash", W("k4", "wash"), W("k4", "then"), 0.3), ("layer", W("k6", "layers"), S("k7", 0.0), 0.3, "jf"),
        ("payoff", W("k11", "morning"), S("k12", 0.0), 0.3, "jf")]
rows = [(1, "talking", lines[0][2], "holds an open jar, glob on cheek", "right: jar", "jar", "open", "unchanged"),
        (2, "talking", lines[1][2], "glass skin face", "fingertips on cheekbone", "none", "glowing", "unchanged"),
        (3, "talking", lines[2][2], "dips a finger in the jar", "left: jar, right: finger", "jar", "open", "dipped"),
        (4, "talking", lines[3][2], "rubs in moisturizer", "right: cream, left: jar", "cream jar", "fresh face", "moisturized"),
        (5, "overlay", "wash", "splashes water at the sink", "both: water", "sink", "dry", "splashed"),
        (6, "talking", lines[4][2], "shows a pea-sized dab", "right: fingertip, left: jar", "jar", "dab", "unchanged"),
        (7, "talking", lines[5][2], "pats a thin layer on the cheek", "right: fingertips", "none", "moisturized", "thin layer"),
        (8, "overlay", "layers", "fingertips pat a thin layer", "fingertips", "none", "bare", "thin layer"),
        (9, "talking", lines[6][2], "holds the jar, finger raised", "right: jar, left: finger", "jar", "closed", "unchanged"),
        (10, "talking (evening)", lines[7][2], "palms on glossy face at night", "both palms", "none", "thin layer", "overnight"),
        (11, "talking", lines[8][2], "raises a finger: wait", "right: finger", "none", "clean", "unchanged"),
        (12, "talking", lines[9][2], "dabs only dry areas", "right: fingertip", "none", "bare", "dabbed"),
        (13, "talking (morning)", lines[10][2], "touches glowing cheek", "fingertips on cheek", "none", "glowing", "unchanged"),
        (14, "talking", lines[11][2], "holds the jar by the glowing cheek", "right: jar", "jar", "closed", "unchanged"),
        (15, "payoff overlay", "morning", "light glides on glass skin", "none", "none", "glowing", "unchanged")]
finish(f"slugging-{K}", "Slugging for glass skin", fr, lines, cs, cues,
       f"{WHO.split()[0]},never,tell,Vaseline,skin,glass,instead,slugging,Step,wash,face,moisturizer,much,Spread,layers,moisture,locks,overnight,wait,acne-prone,slug,whole,dry,areas,morning,secret",
       rows, ("jar of Vaseline", "the jar of Vaseline", f"The jar: {JARV}, nothing else.", "jar"),
       ("woven tray with the Vaseline and moisturizer", "a small round woven tray with the jar of Vaseline and the tub of CeraVe moisturizing cream on it",
        f"On the tray: {JARV} and {MOIST.replace(', lid off, thick white cream inside', ', lid on')}, nothing else.", "tray"))

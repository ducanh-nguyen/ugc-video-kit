# Recipe file for tools/mkpacks.py: 2026-12-26 FIVE KOREAN CREAMS (JOON, CLAIRE, NAOMI). Copy of the owner's inspo (Song Of Skin DdwuwhYBBIV): voice-over with closed lips over quick shots.
# Lines: the owner's script 2026-12-25 with the transcript mistakes repaired (approved the same day; "Botox Peptide Cream" stays). Then the skincare CTA, spoken to camera.
# Photo 1 = the last shot (no product in it), because photo 1 may only attach the face; every other photo copies the room from it. The grey layout guides are blurred stills of the inspo.
PRD = {"celdot": ("the slim brushed-silver CelDot tube with a shiny silver cap", "celdot-cream"), "perfexin": ("the white and light-blue Repairon PERFEXIN GF CREAM tube", "repairon-perfexin"),
       "silisca": ("the white silisca ointment tube with the red block", "silisca-ointment"), "exsidin": ("the white EXSIDIN tube with the red ring", "exsidin-cream"), "veloof": ("the white VELOOF SUPER VARRIEL cream tube", "veloof-cream")}
P = {k: v[0] for k, v in PRD.items()}
SKN = "skin glassy, dewy and shiny in the warm light, real pores, fine lines and age still visible, no makeup"
EV = ch["env"] + " Evening: only the warm, dim amber bathroom light is on, softly reflecting on the skin, the back of the room darker."
def lock(ks): return "" if not ks else " PRODUCT LOCK: " + "; ".join(f"{P[k]} is EXACTLY the attached product photo '{k}': same shape, colours and label, every large word sharp and spelled the same" for k in ks) + ". A tube is about 15 cm long in real life."
def V(n, t, comp, ks=(), look="Lips closed, calm look straight into the lens."):
    """a shot of the inspo with the face in it"""
    f = photo(n, f"SELFIE FRAMING OF THE INSPO (owner 2026-12-25: script 5 copies the inspo): phone held at arm's length at eye level, head and shoulders, the face large in the middle, hair pushed back off the face, a small strip of ceiling above the hair. {comp} {look} {SKN}.{lock(ks)} Exactly two hands at most, five normal fingers each, short natural nails, no rings, no bracelet. Vertical 9:16.", "talking", env=EV)
    return tag(f, t, ks)
def M(n, t, comp, ks=()):
    """an extreme close-up of the inspo"""
    f = photo(n, f"EXTREME CLOSE-UP of skin, the phone 10 cm away, the skin fills the whole frame edge to edge. {comp} {SKN}.{lock(ks)} At most one hand, five normal fingers, short natural nails, no rings. Same person as the attached face photo. Vertical 9:16.", "cutaway", env=EV)
    return tag(f, t, ks)
def tag(f, t, ks):
    f["prompt"] += "\n\nTUBE COUNT: " + ("no tube, no bottle, no jar and no packaging in his hands or near his face." if not ks else f"exactly {len(ks)} tube{'s' if len(ks) > 1 else ''} in the whole foreground, only the attached one{'s' if len(ks) > 1 else ''}.")
    f["framing"] = "inspo"; f["attach"] += [f"product {k}" for k in ks]
    if t is not None: f["comp"] = f"comp inspo {t}"; f["attach"].append(f["comp"]); f["prompt"] += "\n\nLAYOUT GUIDE: the blurred grey image is only a layout guide: copy the position and size of the face, hand and tube from it, never its person, clothes, jewellery, nails or room. Any floating text or floating small tube in the guide is NOT part of the scene: leave it out."
    return f
CR = "white cream"
shots = [(V(1, "44.0", f"He turns his face to the side so his cheek faces the lens and presses one index fingertip into it; a bright ring of light bends around the fingertip on the glassy skin. Nothing else in his hands.", (), "Lips closed, eyes to the side, serene."), "presses a finger into the glassy cheek"),
 (V(2, "0.3", f"In front of him at the bottom of the frame, very close to the lens, five tubes stand upright in a row on the vanity, from left to right: {P['celdot']}, {P['veloof']}, {P['exsidin']}, {P['perfexin']}, {P['silisca']}. One hand touches the first tube, the other the last. Exactly five tubes.", ("celdot", "veloof", "exsidin", "perfexin", "silisca")), "all five creams in a row at the lens"),
 (V(3, "1.9", f"He holds {P['perfexin']} upright, open, right at the lens in one fist and squeezes {CR} from its tip onto the index fingertip of the other hand.", ("perfexin",)), "squeezes the Repairon cream onto a fingertip"),
 (M(4, "2.6", f"One index fingertip spreads a thick stroke of {CR} across the cheek beside the nose."), "cream goes on the cheek, extreme close-up"),
 (V(5, "3.5", f"He tilts his head and spreads {CR} over his cheek with three fingertips.", (), "Lips closed, eyes on the lens."), "spreads the cream over the cheek"),
 (V(6, "4.8", f"A stroke of {CR} sits on his cheek; he reaches one hand forward, a dab of {CR} on the fingertip close to the lens.", (), "Lips closed, looking down at the fingertip."), "shows a dab of cream on the fingertip"),
 (V(7, "5.8", f"His face very close to the lens; he dabs {CR} beside his nose with two fingertips."), "dabs cream beside the nose"),
 (V(8, "9.2", f"Small strokes of {CR} on his forehead and cheeks; he spreads the cream on his forehead with the fingertips of one hand."), "spreads cream over the forehead"),
 (M(9, "10.6", f"The neck and collarbones from the chin down: the fingers of one hand smooth a thin layer of {CR} up the neck."), "smooths cream up the neck"),
 (V(10, "12.2", "He turns his cheek to the lens and presses the round end of a small thin metal beauty spatula into it; a bright ring of light bends around it on the glassy skin.", (), "Lips closed, eyes on the lens from the side."), "presses a metal stick into the shiny cheek"),
 (V(11, "14.2", f"He holds {P['celdot']} sideways right at the lens with both hands, covering his mouth, his eyes just above it.", ("celdot",)), "holds the CelDot tube under the eyes"),
 (V(12, "15.9", f"He turns his face a little and draws a stroke of {CR} on his cheek with one index fingertip.", (), "Lips closed, eyes up."), "draws a stroke of cream on the cheek"),
 (V(13, "18.1", "He has just lifted a thin white cotton facial cloth off his face and holds it in both hands at chest height close to the lens, his face fresh and shining.", (), "Lips closed, calm look into the lens."), "lifts a cotton cloth off the shining face"),
 (V(14, "20.1", "He turns his other cheek to the lens and presses one fingertip into it, a ring of light around the fingertip. No cream left on the skin.", (), "Lips closed, eyes on the lens from the side."), "presses the glowing cheek"),
 (V(15, "21.4", f"He holds {P['silisca']} sideways right at the lens in one hand, covering his mouth, his eyes just above it; the other hand points at it.", ("silisca",)), "holds the Silisca tube across the mouth"),
 (V(16, "22.9", f"His face very close to the lens, turned a little; one fingertip draws a thick glossy stroke of {CR} down his cheek."), "a thick white stroke on the cheek"),
 (V(17, "24.7", f"He smooths the last thin film of cream along his jaw with the fingers of one hand, chin raised.", (), "Lips closed, eyes up."), "smooths cream along the jaw"),
 (V(18, "25.9", f"He holds {P['exsidin']} sideways right at the lens with both hands, covering his mouth, his eyes just above it.", ("exsidin",)), "holds the Exsidin tube at the lens"),
 (V(19, "27.3", f"He squeezes {CR} from {P['exsidin']} onto the back of his other hand, held right at the lens.", ("exsidin",), "Lips closed, looking down at the cream."), "cream goes on the back of the hand"),
 (V(20, "28.7", f"His face very close to the lens, turned a little; two fingertips rub a round patch of {CR} into his cheek."), "rubs the cream into the cheek"),
 (V(21, "31.3", "He pats his forehead with the flat fingertips of one hand, no cream left on the skin."), "pats the forehead"),
 (M(22, "32.4", "The cheek and ear from the side: one fingertip presses into the glassy cheek, a ring of light around it."), "presses the shiny cheek, extreme close-up"),
 (V(23, "33.5", f"His face very close to the lens; small dabs of {CR} under both eyes, one fingertip dabbing beside the nose."), "dabs cream under tired eyes"),
 (V(24, "36.8", f"He holds {P['veloof']} sideways right at the lens in one hand, just below his nose; the other hand unscrews its small cap.", ("veloof",)), "holds the Veloof tube at the lens"),
 (V(25, "38.8", f"He holds {P['veloof']} beside his face, its open tip just off his cheek, a small dot of {CR} on the cheek.", ("veloof",)), "dots cream straight from the tube on the cheek"),
 (V(26, "41.6", f"Small dots of {CR} on his forehead and cheek; he holds {P['veloof']} with its open tip at his chin.", ("veloof",)), "dots cream on the forehead and chin")]
NOTALK = "His lips stay closed the whole time."
ZF = lambda L: f"[0-{L}s: very slow, small push-in toward his face]."
lines = [("k1", 2, "The five creams that do more than moisturize your skin.", ZF, "His hands slide the five tubes a little toward the lens; no tube falls or changes.", None),
 ("k2", 3, "It's a Botox Peptide Cream. It helps smooth the fine lines of your skin.", ZF, "The cream comes slowly out onto the fingertip.", None),
 ("k3", 6, "It's very peptide heavy, so it's good for anti-aging.", ZF, "The fingertip moves slowly toward his cheek.", None),
 ("k4", 8, "It has a high concentration of EGF, so it makes your skin super plump.", ZF, "His fingertips keep spreading the cream slowly.", None),
 ("k5", 11, "When your skin looks really tired instead of glassy, this is the perfect cream.", ZF, "He holds the tube still and turns it a tiny bit in the light.", None),
 ("k6", 13, "It also contains EGF and diamond for that reflection light skin.", ZF, "He lowers the cloth slowly.", None),
 ("k7", 15, "This cream is like an intensive EGF treatment.", ZF, "He holds the tube still; one finger taps it once.", None),
 ("k8", 16, "When your skin's in need of a savior, using this, you're gonna have good skin the next day.", ZF, "The fingertip draws the stroke slowly down the cheek.", None),
 ("k9", 18, "It's Exsidin Cream. The SOS cream for angry skin.", ZF, "He holds the tube still.", None),
 ("k10", 20, "Acne, post laser, microneedling.", ZF, "Two fingertips keep rubbing the cream in slowly.", None),
 ("k11", 21, "Or if you just have really stressed skin, it's really good to use to take your skin out of that stressed state.", ZF, "He keeps patting softly.", None),
 ("k12", 23, "Tired, dull, overworked.", ZF, "The fingertip keeps dabbing gently.", None),
 ("k13", 24, "The Veloof Cream is super nice.", ZF, "He unscrews the small cap slowly.", None),
 ("k14", 25, "It's like skin rescue. Helps with anti-aging.", ZF, "He moves the tip slowly off his cheek.", None),
 ("k15", 1, "The five Korean creams I recommend.", ZF, "The fingertip presses gently and lets go, the ring of light moving.", None)]
def QS(what): return f"{what}; the camera stays close with natural handheld micro-shake"
cs = [("cheek", 4, 4, QS("the fingertip spreads the stroke of cream"), "One hand; the skin stays the same."), ("spread", 5, 4, QS("the fingertips spread the cream over the cheek"), NOTALK),
 ("nose", 7, 4, QS("two fingertips dab beside the nose"), NOTALK), ("neck", 9, 4, QS("the fingers smooth the cream up the neck"), "One hand only."), ("stick", 10, 4, QS("the metal spatula presses and lets go, the ring of light moving"), NOTALK),
 ("cel", 12, 4, QS("the fingertip draws the stroke of cream"), NOTALK), ("press", 14, 4, QS("the fingertip presses and lets go, the ring of light moving"), NOTALK), ("jaw", 17, 4, QS("the fingers glide along the jaw"), NOTALK),
 ("hand", 19, 4, QS("the cream comes slowly out onto the back of the hand"), NOTALK), ("ecu", 22, 4, QS("the fingertip presses and lets go, the ring of light moving"), "One finger only."), ("chin", 26, 4, QS("a small dot of cream goes on the chin"), NOTALK)]
cues = [("cheek", W("k2", "helps"), W("k2", "fine"), 0.3), ("spread", W("k2", "fine"), S("k3", 0.0), 0.3, "jf"), ("nose", W("k3", "good"), S("k4", 0.0), 0.3, "jf"),
 ("neck", W("k4", "EGF"), W("k4", "skin"), 0.3), ("stick", W("k4", "skin"), S("k5", 0.0), 0.3, "jf"), ("cel", W("k5", "glassy"), S("k6", 0.0), 0.3, "jf"), ("press", W("k6", "reflection"), S("k7", 0.0), 0.3, "jf"),
 ("jaw", W("k8", "good"), S("k9", 0.0), 0.3, "jf"), ("hand", W("k9", "SOS"), S("k10", 0.0), 0.3, "jf"), ("ecu", W("k11", "good"), S("k12", 0.0), 0.3, "jf"), ("chin", W("k14", "Helps"), S("k15", 0.0), 0.3, "jf")]
talk = {l[1]: l[2] for l in lines}
rows = [(f["n"], "voice-over" if f["n"] in talk else "voice-over cutaway", talk.get(f["n"], "cutaway"), G(a), "as in the photo", "as in the photo", "as in the photo", "as in the action") for f, a in shots]
slug = f"fivecreams-{K}"
finish(slug, "Five Korean creams", [f for f, _ in shots], lines, cs, cues, "creams,more,moisturize,skin", rows,
 ("woven tray with the five creams", "a small round woven tray with the five tubes lying side by side", "On the tray: exactly five tubes: " + ", ".join(P.values()) + "." + lock(P), "tray"),
 ("CelDot and Exsidin tubes", "two tubes side by side, one in each hand,", f"Exactly two tubes: {P['celdot']} and {P['exsidin']}." + lock(("celdot", "exsidin")), "tubes"))
p = out[slug]
for f in p["frames"]:
    if f.get("cta_dish") == 0: f["attach"] += [f"product {k}" for k in P]
    if f.get("cta_dish") == 1: f["attach"] += ["product celdot", "product exsidin"]
    if f.get("comp"): p["files"][f["comp"]] = f"batches/2026-12-26-refs/inspo_creams_{f['comp'].split()[-1].replace('.', '_')}.png"
for k, v in PRD.items(): p["files"][f"product {k}"] = f"assets/brand/{v[1]}.png"
VO = G("VOICE-OVER (owner 2026-12-25, as in the inspo): the line is his voice off-camera. VOICE-OVER ONLY: HE DOES NOT SPEAK ON CAMERA, HIS LIPS STAY CLOSED AND DO NOT MOVE from the first frame to the last. ")
for c in p["clips"]:
    if c["kind"] == "talking" and c["n"] <= len(lines): c["voiceover"] = True; c["prompt"] = c["prompt"].replace("\n\nMotion: ", "\n\n" + VO + "\n\nMotion: ", 1)
# on-screen text of the inspo, made in the edit (thin white; names and benefits slanted; tube cut-out at chest height); word captions only on the CTA
p["overlays"] = [{"lines": ["k1"], "title": "5 KOREAN CREAMS THAT ARE MORE THAN JUST MOISTURIZER"}, {"lines": ["k2", "k3"], "name": "REPAIRON CREAM", "text": "Botox peptide cream that helps fine lines", "tube": "repairon-perfexin"},
 {"lines": ["k5"], "name": "CELDOT CREAM", "text": "Dull skin cream to get glass skin", "tube": "celdot-cream"}, {"lines": ["k7", "k8"], "name": "SILISCA OINTMENT", "text": "EGF skin treatment cream to plump skin", "tube": "silisca-ointment"},
 {"lines": ["k9", "k10"], "name": "EXSIDIN CREAM", "text": "SOS skin savior cream", "tube": "exsidin-cream"}, {"lines": ["k13", "k14"], "name": "VEMONTES VELOOF SUPER VARRIEL CREAM", "text": "Reverse aging cream", "tube": "veloof-cream"}]

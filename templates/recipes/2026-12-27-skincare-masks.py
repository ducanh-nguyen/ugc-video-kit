# Recipe file for tools/mkpacks.py: 2026-12-27 SKIN PROBLEMS -> MASKS (JOON, CLAIRE, NAOMI). Copy of the owner's inspo (Krystal beauty wellness DXbKb6iBW7b): selfie, one quick shot per line, speaking to camera.
# Overlays of the inspo (built in the edit): "Solutions by Skin Problems" 0-1.9 s at the top; caption per phrase at y 1340; skin close-up card under the caption on "Large pores", "Acne and redness", "Dehydrated skin".
SKN = "real skin at his age, pores and fine lines visible, no makeup, never smoothed"
def V(n, t, comp, look="Looking straight into the lens, speaking."):
    f = photo(n, f"SELFIE FRAMING OF THE INSPO: phone held at arm's length at eye level, head and shoulders, the phone is only 25 cm from the face. HEADROOM LOCK (owner 2026-12-26, most important: NO dead space above the head): the top edge of the picture cuts straight through the top of the hair, so a strip of the hair is outside the picture; no ceiling, no wall and no empty space at all above the head. The face alone, from chin to forehead, is about 45 percent of the picture height and the eyes sit in the top third; the shoulders are cut off by both side edges and the picture ends at the upper chest; no arm holding a phone is visible, never a waist-up or wide view of the room. {comp} {look} {SKN}. Exactly two hands at most, five normal fingers each, short natural nails, no rings. Vertical 9:16.", "talking")
    f["framing"] = "inspo"  # no layout guide attached: Flow copied the headroom of photo 1 and of the guide; only photo 1 may be attached
    f["prompt"] += "\n\nFINAL FRAMING CHECK: the top edge of the picture cuts through the hair just above the forehead; no ceiling, wall or empty space is visible above the head."
    return f
RM = "thick, creamy white rice mask"
EGG = "stiff, foamy white whipped egg white"
ALOE = 'a green Fruit of the Earth Aloe Vera 100% Gel squeeze bottle, green flip cap, its real label facing the camera with ONLY these three lines on it, large, sharp and spelled correctly: "Fruit of the Earth", "ALOE VERA", "100% GEL"; no small print, no badge and no other text anywhere on the bottle'
RP = "a small strip of soft, wet, see-through rice paper"
shots = [(V(1, "0.3", "One hand is raised beside his chest, index finger up, as if giving a reminder. Nothing in his hands."), "one finger up: remember"),
 (V(2, "1.4", "One index finger points at his glowing cheek. Nothing in his hands."), "points at the glowing cheek"),
 (V(3, "2.5", f"One hand spreads {RM} on his cheek with a small flat spatula; a small glass bowl of {RM} is just visible at the bottom edge.", "Eyes on the lens, speaking."), "spreads the rice mask on the cheek"),
 (V(4, "3.6", "One index finger points at the pores beside his nose. Nothing in his hands."), "points at the pores"),
 (V(5, "4.6", f"One hand holds a small dark bowl of {EGG} at the bottom of the frame; the fingertips of the other hand dab a little of the foam on the side of his nose. The foam stays away from the eyes and mouth."), "dabs egg white foam beside the nose"),
 (V(6, "6.0", "Both index fingers point at his jawline, one on each side. Nothing in his hands. His own skin is normal, only a little natural redness."), "points at the jawline"),
 (V(7, "7.0", f"One hand tips {ALOE}; clear gel runs from it into the open palm of the other hand, close to the lens."), "squeezes aloe gel into the palm"),
 (V(8, "9.0", "Both index fingers point at the fine lines beside his eyes, one on each side. Nothing in his hands."), "points at the dry skin beside the eyes"),
 (V(9, "9.9", f"Each hand holds up {RP}, one on each side of his face at cheek height. Exactly two strips."), "holds up two strips of rice paper")]
ZF = lambda L: f"[0-{L}s: the phone is held by hand and stays close, natural micro-shake]."
txt = [("m1", 1, "Remember!", "His finger makes one small tap in the air."), ("m2", 2, "Glowing skin?", "His finger taps the cheek once."), ("m3", 3, "Rice mask.", "The spatula glides slowly down the cheek."),
 ("m4", 4, "Large pores?", "His finger taps beside the nose once."), ("m5", 5, "Egg white mask.", "The fingertips dab the foam once; the bowl stays still."), ("m6", 6, "Acne and redness?", "Both fingers tap the jaw once."),
 ("m7", 7, "Aloe vera gel.", "The clear gel runs slowly into the palm."), ("m8", 8, "Dehydrated skin?", "Both fingers tap beside the eyes once."), ("m9", 9, "Rice paper mask.", "He moves the two strips a little toward his cheeks.")]
lines = [(k, n, t, ZF, h + " He says the line at once, clearly, right at the start of the clip.", None) for k, n, t, h in txt]
rows = [(f["n"], "talking", txt[i][2], G(a), "as in the photo", "as in the photo", "as in the photo", "as in the action") for i, (f, a) in enumerate(shots)]
finish(f"skinmasks-{K}", "Solutions by skin problems", [f for f, _ in shots], lines, [], [], "Remember,Glowing,Rice,pores,Egg,white,Acne,redness,Aloe,vera,Dehydrated,paper", rows,
 ("woven tray with the masks", "a small round woven tray", f"On the tray: one small glass bowl of {RM}, one small dark bowl of {EGG}, {ALOE}, and a few sheets of dry white rice paper, nothing else.", "tray"),
 ("aloe gel bottle", "one bottle", f"Exactly one bottle: {ALOE}. The top edge of the picture cuts through the hair just above the forehead; no ceiling, wall or empty space above the head.", "bottle"))
p = out[f"skinmasks-{K}"]
# As made on 2026-12-27: clip 1 uses an extra photo 12 (photo 1 re-made with the hair cut by the top edge); photos 13 and 14 are the skin close-ups for the square cards (large pores, dry eye area); the acne card is the slugging job's.
# Left-over space above the head: clip "topcrop": F, F = (eye height - 0.29) / 0.71, so every shot matches the tightest one.
# Edit: {"cuts": [], "pool": [], "cta_clip": 10, "plain": True}, one full-frame PNG per clip 1-9 in edit.cards (title on 1-2, one lower-case label at y 1340, square card 476 px at y 1396 on 4, 6, 8), captions.from_clip 10.

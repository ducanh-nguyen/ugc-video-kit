# Recipe file for tools/mkpacks.py: 2026-12-29 AZELAIC ACID + TRETINOIN (CLAIRE, JOON, NAOMI). Owner's inspo video 2026-12-28 with the note
# "80/20 the overlays, dont remake it as identical": same idea (speaker cut out over full-screen charts, product shelf, cream shots), our own pictures, chart design and order.
# Photos 2-4 are shot on a green backdrop: the speaker is keyed out and laid over the charts in the edit; every other shot is the home bathroom.
SKN = "real skin at his age, pores and fine lines visible, no makeup, never smoothed"
# owner 2026-12-28: "Add full branding to the skincare products": the real labels, as in the inspo video
AZ = 'one white aluminium prescription tube with a white ribbed screw cap and a flat crimped end, the real TARO label printed lengthwise along the tube, sharp and spelled exactly: "Azelaic Acid" in big bold black, under it "Gel" in green inside a thin green rounded outline and "15%" in bold black, a small line "For Topical Use Only", "Rx only" in small red, "50 g", a wide solid red band near the crimped end with the brand name "TARO" in bold black on white, and a thin green stripe along the lower edge; no other words'
TR = 'one white aluminium prescription tube with a white ribbed screw cap and a flat crimped end, the real Padagis label printed lengthwise along the tube, sharp and spelled exactly: "Tretinoin Cream, USP" in big bold dark grey, right after it "0.025%" in white on a grey box, small "Rx Only", small "NET WT 45 g", the brand name "Padagis" in navy blue italics with a small navy sail-shaped logo near the crimped end, and a dark blue stripe along the lower edge; no other words'
CI = 'one off-white plastic tube with a wide white flip cap, the real La Roche-Posay label printed lengthwise along the tube, sharp and spelled exactly: one solid bright blue square, under it "LA ROCHE-POSAY" in thin dark capitals and very small "LABORATOIRE DERMATOLOGIQUE"; then "CICAPLAST BALM" in dark grey capitals with a larger light blue "B5+", under it "SOOTHING THERAPEUTIC MULTI-PURPOSE CREAM" in small grey capitals and "DIMETHICONE SKIN PROTECTANT" in small bold capitals; no other words'
GREEN = ("A plain chroma-key studio: one flat, even, bright green backdrop fills everything behind him from edge to edge, no shadow on it, no wrinkle, no room, no furniture, no object. "
         "Soft neutral light on him, NO green light or green reflection on his skin, hair or clothes.")
def V(n, comp, look="Looking straight into the lens, speaking.", held=False):
    # 2026-12-28: "selfie at arm's length, top edge cuts the hair" gave wall above the head in 4 of 4; the close text of tools/framing.py works
    D = ("FRAMING FIRST (owner: NO dead space above the head): the phone is held much too close, about 20 cm from his face. The top edge of the frame cuts across the top of his forehead at the hairline, so the top of his head and most of his hair are completely outside the picture; "
         "there is no wall, mirror, shelf or ceiling above him. His eyes are in the top fifth of the frame" + (" and his chin is above the middle. The held item is even closer to the lens than his face: it covers his chest and fills the bottom half of the frame. " if held else ", his face from hairline to chin fills more than half of the picture height, his cheeks nearly reach the side edges and the picture ends at his collarbones. "))
    f = photo(n, D + f"{comp} {look} {SKN}. Only a thin strip of the bathroom shows left and right. Exactly two hands at most, five normal fingers each, short natural nails, no rings. Vertical 9:16.", "talking")
    f["framing"] = "inspo"
    f["prompt"] += "\n\nFINAL FRAMING CHECK: the top edge of the picture cuts across the hairline; the top of the head is NOT in the picture and nothing of the room is visible above it."
    return f
def GS(n, comp, look="Looking straight into the lens, speaking."):   # to be cut out: the WHOLE head must be in the picture
    f = photo(n, f"CUT-OUT SHOT for a chart video: head, shoulders and chest, straight on at eye level. The WHOLE head and all of the hair are inside the picture with a hand's width of plain green above the hair and plain green on both sides; the elbows and the lower chest are cut off only by the bottom edge. Hair neat, no loose flying strands. {comp} {look} {SKN}. Exactly two hands at most, five normal fingers each, short natural nails, no rings. Nothing held in the hands. Vertical 9:16.", "talking", env=GREEN)
    f["framing"] = "inspo"; f["attach"].append("photo 1"); f["master"] = 1
    f["prompt"] += G("\n\nSAME PERSON, NEW BACKDROP: the SECOND attached image is photo 1 of this same video. Copy from it ONLY his hair, clothes and jewellery. Do NOT copy its room, its light, its tubes, its pose or its framing: behind him is only the flat green backdrop.")
    return f
def CU(n, comp):
    return photo(n, "MACRO CLOSE-UP, the phone only 10-15 cm away, the subject fills the whole picture edge to edge: " + comp + " Exactly two hands at most, five normal fingers each, short natural nails, no rings; nothing floats. Soft natural window light. Vertical 9:16.", "cutaway")
def WOMAN(n, who, comp, env, outfit):   # owner 2026-12-28: "use a different woman in the overlay": the full-screen picture behind the cut-out speaker is never the speaker
    f = photo(n, "UGC PHONE SELFIE of a skincare routine, front camera, vertical, very close: " + comp + " Mouth closed, she is not talking. Natural skin with visible pores, no makeup, never smoothed. Exactly two hands at most, five normal fingers each, short natural nails, no rings. No text anywhere. Vertical 9:16.", "cutaway", outfit=outfit, env=env)
    a, b = f["prompt"].split("\n\nIMAGE QUALITY:", 1)
    f["prompt"] = f"Photo {n}:\n\nIDENTITY:\nThe person in this picture is NOT the person in the attached photo. Ignore the attached photo completely: do not copy its face, hair, skin, age, gender, clothes or room. Draw a completely different, invented person: {who}. An ordinary woman, nobody famous.\n\nIMAGE QUALITY:" + b
    return f
NEAR = "right up at the lens, large in the lower half of the picture, the whole label facing the camera and readable"
shots = [(V(1, f"He holds two tubes side by side {NEAR}, one in each hand: in one hand {AZ}; in the other hand {TR}. Exactly two tubes.", "Bright, convinced look straight into the lens, speaking.", held=True), "holds the two tubes at the lens"),
 (GS(2, "One open hand is raised beside his chest, palm up, as if presenting something next to him; the other arm hangs down."), "open hand, over the charts"),
 (GS(3, "One index finger is raised at shoulder height, making a point; the other arm hangs down."), "finger up, over the charts"),
 (GS(4, "Both hands are held loosely together in front of his chest, relaxed, explaining."), "hands together, over the charts"),
 (V(5, "One hand is held beside his mouth as if telling a secret. Nothing in his hands.", "Leaning in, secret-sharing look straight into the lens, speaking."), "tells the secret, hand by the mouth"),
 (WOMAN(12, "a woman of about 30 with deep dark brown skin, full lips, thick natural eyebrows and a round face, her hair completely wrapped in a mint green towel", "she looks into the phone and pats a thin layer of white cream onto both cheeks with her fingertips; soft white streaks of cream are visible on her cheeks. Her face fills the picture, the towel touches the top edge.", "A small home bathroom late at night, dark window, one warm yellow lamp at the side, softly blurred.", "A plain cream-coloured cotton bathrobe."), "another woman pats the balm on at night"),
 (noperson(13, f"PHONE PHOTO of a real bathroom counter, looking down at an angle, the phone 30 cm away. Exactly three tubes LIE flat on the pale stone counter, one under the other, caps on the left, crimped ends on the right, almost as wide as the picture, slightly crooked like someone just put them down: on top {AZ}; in the middle {TR}; at the bottom {CI}. The three tubes fill the band from the middle of the picture down to three quarters of its height. Above and behind them, softly blurred: a folded white towel, a glass with a toothbrush and a small green plant. Below them only the empty counter. All labels read from left to right, upright for the camera. Soft window light.", ch["env"]), "the three tubes on the counter"),
 (WOMAN(14, "a woman of about 27 with warm light brown skin, dark brown eyes, a slim face and long dark curly hair pulled back with a claw clip", "she turns her face a little to the side to show her cheek to the phone. On the cheek and jaw: uneven texture, open pores, a few small pimples and several small flat brown dark spots, ordinary and healthy. No cream, no hands. Her face fills the right two thirds of the picture, her hair touches the top edge.", "A simple bedroom in soft daylight, a pale curtain and an unmade bed softly blurred behind her.", "A plain heather-grey T-shirt."), "another woman shows texture and dark spots"),
 (WOMAN(15, "a woman of about 35 with light skin, many freckles, green eyes, a square jaw and short copper-red hair held back by a wide sky-blue terry headband", "she spreads a thick layer of white balm over one cheek with the fingertips of one hand; the white balm is clearly visible on both cheeks and on her nose. She looks calmly at herself in the phone. Her face fills the picture, the headband touches the top edge.", "A bright home bathroom in the morning, white wall and a green plant softly blurred.", "A plain white cotton T-shirt."), "another woman spreads the balm on her cheeks"),
 (CU(16, f"ONLY two hands and one tube, filling the whole picture, seen from slightly above: NO face, no head, no hair, no body and no room in the picture, behind the hands only a soft blurred black shirt. One hand squeezes {CI}; its label faces the camera and reads clearly along the tube; a short ribbon of thick white balm comes out of its open tip onto the index fingertip of the other hand. Exactly one tube."), "squeezes the balm onto a fingertip")]
ZF = lambda L: f"[0-{L}s: the phone is held by hand and stays close, natural micro-shake]."
FX = lambda L: f"[0-{L}s: the camera is fixed on a tripod: no zoom, no pan, no shake]."
GH = "The flat green backdrop stays plain and even from the first frame to the last; the whole head stays inside the picture; small natural hand gestures at chest height, the hands never touch the edges or cover the face."
# Owner's script 2026-12-28, word for word ("keep as is word for word"); only three transcript slips are fixed and told: s2 "works should take", "clear as gloves"; s14 "tolerance choosing".
lines = [("s1", 2, "Finally, a viral skincare trend I can actually get behind as a skincare researcher who's been practicing for nine years.", FX, GH, None),
 ("s2", 4, "I am going to explain exactly how this azelaic acid and tretinoin combination works to take your skin from textured with dark spots to clear as glass.", FX, GH, None),
 ("s3", 2, "Then I will explain how to incorporate these into your daily skincare routine.", FX, GH, None),
 ("s4", 3, "Azelaic acid prevents pigment from being created in the first place because it blocks the tyrosinase enzyme.", FX, GH, None),
 ("s5", 2, "Tretinoin fades dark spots by a different but complementary mechanism. It enhances turnover and shedding of already pigmented cells.", FX, GH, None),
 ("s6", 4, "Now, both azelaic acid and tretinoin prevent acne by preventing skin cells from clogging up pores.", FX, GH, None),
 ("s7", 3, "But azelaic acid also has the benefit of killing acne-causing bacteria.", FX, GH, None),
 ("s8", 5, "And here's the part no one talks about.", ZF, "His hand stays beside his mouth.", None),
 ("s9", 2, "Tretinoin actually enhances penetration of the azelaic acid into your skin so you get the most bang for your buck.", FX, GH, None),
 ("s10", 4, "And on top of all of that, while these are fading dark spots and targeting acne, Tretinoin is boosting your collagen, so you get an anti-aging effect too.", FX, GH, None),
 ("s11", 4, "First off, the most common side effect is irritation.", FX, GH, None),
 ("s12", 3, "So we want to reduce this by just starting azelaic acid in the morning every morning.", FX, GH, None),
 ("s13", 2, "After a few weeks, once you feel like your skin has acclimated to the azelaic acid, you can start introducing tretinoin every third night.", FX, GH, None),
 ("s14", 4, "Build up tolerance to using tretinoin nightly.", FX, GH, None),
 ("s15", 3, "And it's okay if you don't get to that point and you could only tolerate it every third night or every other night.", FX, GH, None),
 ("s16", 2, "Follow both with moisturizer of choice.", FX, GH, None),
 ("s17", 3, "Azelaic acid seals moisture into the skin to heal a damaged skin barrier. It also has a soothing effect.", FX, GH, None),
 ("s18", 4, "This can be helpful when your skin's first getting acclimated to tretinoin.", FX, GH, None),
 ("s19", 2, "I would apply it nightly on your non-tretinoin nights to combat any tretinoin-induced irritation.", FX, GH, None)]
def QS(what): return f"{what}; the camera stays close with natural handheld micro-shake"
cs = [("shelf", 13, 8, "the camera glides very slowly closer to the three tubes on the counter", "Exactly three tubes; every label stays as in the photo; no hands, no person."),
 ("spots", 14, 8, QS("she turns her cheek a little more to the phone"), "She does not talk, her mouth stays closed; her skin and its spots stay exactly the same."),
 ("gel", 15, 6, QS("her fingertips spread the white balm slowly over her cheek"), "She does not talk, her mouth stays closed; one hand only."),
 ("night", 12, 8, QS("her fingertips pat the white cream softly onto her cheeks"), "She does not talk, her mouth stays closed; two hands only."),
 ("balm", 16, 8, QS("the white balm comes slowly out onto the fingertip"), "One tube, two hands; the label stays as in the photo.")]
cues = []   # the five cream shots are not cutaways: they run full screen BEHIND the cut-out speaker (edit.keyed, tools/ugc_scenes.py)
shots[0][0]["ref_only"] = 1   # photo 1 = the look of the video: attached to the others, no clip of its own
talk = {}
for l in lines: talk.setdefault(l[1], []).append(l[2])
rows = [(f["n"], "talking" if f["n"] in talk else "overlay", " / ".join(talk.get(f["n"], [])) or "cutaway", G(a), "as in the photo", "as in the photo", "as in the photo", "as in the action") for f, a in shots]
slug = f"azelaic-{K}"
finish(slug, "Azelaic acid and tretinoin", [f for f, _ in shots], lines, cs, cues,
 "Finally,viral,azelaic,acid,tretinoin,textured,dark,spots,clear,glass,routine,pigment,blocks,tyrosinase,turnover,shedding,acne,pores,bacteria,penetration,bang,buck,collagen,anti-aging,irritation,morning,third,night,nightly,tolerance,moisturizer,Cicaplast,barrier,soothing,helpful", rows,
 ("woven tray with the three tubes", "a small round woven tray", f"On the tray: exactly three tubes lying side by side, {AZ}; {TR}; {CI}, nothing else.", "tray"),
 ("two tubes", "two tubes side by side, one in each hand,", f"Exactly two tubes: {AZ}; and {TR}.", "tubes"))
# Overlays (owner 2026-12-28: "should have a UGC style like the inspiration video", then "for the claires overlay are all good"): the speaker is cut out SMALL over a full-screen moving picture or chart in every
# line except s8 (photo 5, full screen) and the CTA. Scene plan and drawings: tools/ugc_scenes.py. Photos 6-11 were dropped with it.

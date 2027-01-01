"""closer: the object really close to the lens (owner 2026-12-31, 34 flags "Move the object closer" on batch 2027-01-01).
A CLOSER note added at the end of the prompt was flagged again: the old framing, scale and stove texts above it kept pushing the camera back.
apply(f, his, top): takes those texts out and puts ONE new framing text at the start. Used by mkpacks.py for every photo a recipe marks with
near(slug, {photo number: ("the object", kind)}); kinds: wide (bowl, board, plate, tray), "stove: <what it stands on>" (pan or pot on a lit burner, burner and flames visible), tall (bottle, jar), small (one treat), oven."""
import re
OUT = [r"DISTANCE \(owner 2026-12-25\):.*?Extreme close camera framing\. ", r"FRAMING FIRST \(user 2026-12-22, redone.*?Extreme close camera framing\. ",
       r"FRAMING FIRST \(owner: NO dead space above the head\):.*?(?:fills the bottom half of the frame\. |ends at (?:his|her) collarbones\. |cut off by the bottom edge\. )",
       r" ?CLOSE-UP LOCK:.*?face sits just above it\.", r" ?REAL-WORLD SCALE LOCK:.*?hand holding it\.", r" ?STOVE LOCK \(.*?as wide as the picture\.",
       r" ?STAND LOCK \(.*?almost as wide as the picture\.", r" ?CLOSER \(owner 2026-12-30, most important.*?almost touching it\.", r" ?CLOSER \(owner 2026-12-30, overrides.*?the right and the bottom edge\.", r" ?SELFIE-TOO-CLOSE FRAMING \(user.*?above (?:his|her) head\.",
       r" ?HEADROOM LOCK[^:]*:.*?above (?:his|her) head\.", r"\n\nFINAL FRAMING CHECK.*?(?=\n\n|$)"]
def apply(f, his, top, pet=False):
    v, kind = f.pop("near"); t = f["prompt"]; He = "He" if his == "his" else "She"; him = "him" if his == "his" else "her"
    for r in OUT: t = re.sub(r, "", t, flags=re.S)
    who = f"{his} face and right beside it the dog's face, both completely visible" if pet else f"{his} face"
    chin = "their chins are" if pet else "the chin is"
    cut = f"the picture BEGINS in the middle of the forehead, right above the eyebrows; everything higher up ({his} {top}, the top of the head, wall, ceiling, lamps) is cut away and not in the picture"
    if pet and kind == "wide": t = re.sub(r"only its head and bandana showing above the counter edge, chin resting on the counter, everything below its bandana completely hidden behind the counter", f"only its head showing right above the far rim of the {v}, close beside {his} chin, everything below its head hidden behind the {v}", t)
    if kind == "wide":
        a = (f"FRAMING FIRST (owner 2026-12-31, most important): an extreme wide-angle phone selfie with the {v} right in the lens. The lens is only 6 cm from the near side of the {v}, and {his} face leans in directly behind it. The picture has two parts and nothing else. "
             f"TOP 40 PERCENT: {who}, very large too, because {his} forehead almost touches the phone: the picture BEGINS in the middle of the forehead, right above the eyebrows. Everything higher up ({his} {top}, the top of the head, wall, sky, trees, lamps) is cut away and not in the picture. {chin[0].upper() + chin[1:]} at the height of the middle of the picture. Left and right of the face a little of the shoulders with the clothes from OUTFIT shows. "
             f"BOTTOM 60 PERCENT: only the {v}, gigantic through the short distance, much wider than the head and WIDER THAN THE PICTURE: its left side, its right side and its near side run out of the picture at the left, the right and the bottom. Its far edge is right under the chin and hides the neck, the chest and the clothes. The phone looks down at a slant, so the inside with its content fills this part and none of the outer front side shows. What lies in it is very large, every detail sharp. "
             f"What it stands on and any fire or burner are below the picture and not visible. ")
        z = f"if the chest, or the near side of the {v}, or anything below the {v} can be seen, or if the top of the head or anything above it can be seen, the picture is wrong: move the phone closer."
    elif kind.startswith("stove"):   # owner flags 2027-01-01 "the pan is floating": "wide" cuts the stove away, so a pan looked held up in the air
        hob = kind.split(":", 1)[1].strip()
        a = (f"FRAMING FIRST (owner 2026-12-31, most important): an extreme wide-angle phone selfie with the {v} right in the lens, {his} face leans in directly behind it. The picture has two parts and nothing else. "
             f"TOP 40 PERCENT: {who}, very large too, because {his} forehead almost touches the phone: {cut}. {chin[0].upper() + chin[1:]} at the height of the middle of the picture. Left and right of the face a little of the shoulders with the clothes from OUTFIT shows. "
             f"BOTTOM 60 PERCENT: the {v}, so close that only its MIDDLE PART fits in the picture, like a close-up photo of the food (owner flags 2027-01-01 \"move the object closer\"): its left third and its right third are outside the picture, its round shape cannot be seen, its rim enters at the left edge and leaves at the right edge. What lies in it is huge: every piece in front is as large as {his} eye together with the eyebrow. It fills this whole part from the left edge to the right edge, every detail sharp. The far rim runs as an almost straight line right under the chin and hides the neck, the chest and the clothes. "
             f"At the very bottom edge the near rim runs almost straight across the whole picture width, and under it only a thin line of small blue gas flames and black grate of {hob}, no higher than 6 percent of the picture. It rests with its full weight on the grate, level and firm; it never hangs in the air and is not held up. ")
        z = f"if the whole round {v} can be seen, the picture is wrong: move the phone much closer until the left and the right side of the {v} are cut off. If no grate and no blue flame can be seen under its near rim, or if the top of the head can be seen, the picture is wrong too."
    elif kind == "tall":
        a = (f"FRAMING FIRST (owner 2026-12-31, most important): a phone selfie with the {v} right in the lens. The {v} is only 8 cm from the lens, far in front of {his} face, and gigantic through the short distance: it is taller than {his} face, more than half as wide as the picture, reaches from the bottom edge up to the lips, and its foot is cut off by the bottom edge. The front is turned straight to the lens, sharp and easy to read. "
             f"It is firmly held: the fingers go around it from the side and from below and never cover the front. {who[0].upper() + who[1:]} behind and above it, large; {cut}. The {v} and the hands hide the neck and the chest. ")
        z = f"if the {v} is smaller than half of the picture height, or hangs in the air without a hand holding it, the picture is wrong: hold it closer to the lens. If the top of the head can be seen, move the phone closer to the face."
    elif kind == "small":
        a = (f"FRAMING FIRST (owner 2026-12-31, most important): a phone macro selfie with the {v} right in the lens. The {v} is only 4 cm from the lens and gigantic through the short distance: it is as large as {his} face, more than half as wide as the picture, in the middle of the lower half, every detail of its surface sharp. The fingers holding it are just as large and run out of the picture at the bottom. "
             f"{who[0].upper() + who[1:]} right behind it in the upper half; {cut}. Nothing of the chest shows. ")
        z = f"if the {v} is smaller than {his} face, or if the top of the head can be seen, the picture is wrong: move everything closer to the lens."
    else:   # oven: "sheet near the lens" alone kept the camera far back (2026-12-31), so the oven shot gets the same two-part picture, lit by the oven
        a = (f"FRAMING FIRST (owner 2026-12-31, most important): the lens stands inside a hot, lit oven, only 6 cm from the near side of the {v}, and {his} face leans in at the oven door directly behind it. The picture has two parts and nothing else. "
             f"TOP 40 PERCENT: {who}, very large, cheek to cheek, lit warm orange by the oven; {cut}. {chin[0].upper() + chin[1:]} right above the far edge of the {v}; the chest, the dog's body, the floor and the room are not visible. Only a narrow dark strip of the oven wall shows at the far left and right. "
             f"BOTTOM 60 PERCENT: only the {v}, gigantic and WIDER THAN THE PICTURE: its left, right and near side run out of the picture, so no oven rack and no rim shows in front. What lies on it is very large, every detail sharp. ")
        t = re.sub(r"VIEW FROM INSIDE THE OVEN:.*?warm orange oven light on both faces\.", f"{He} slides the {v} into the oven toward the lens, thick oven gloves at its far left and right corner. The small dog of the attached photo is right beside {him}, only its head showing above the far edge of the {v}, looking into the oven too.", t, flags=re.S)
        t = re.sub(r"very large in the bottom 45 percent of the picture", "gigantic", t)
        z = f"if the chest, the dog's body, the room, an oven rack or the near rim of the {v} can be seen, or if the top of the head can be seen, the picture is wrong: move the lens closer."
    k = "CAMERA + COMPOSITION + LIGHTING + SCENE:\n"; assert k in t, f["n"]
    t = t.replace(k, k + a, 1)
    f["prompt"] = t + "\n\nFINAL FRAMING CHECK (most important): " + z

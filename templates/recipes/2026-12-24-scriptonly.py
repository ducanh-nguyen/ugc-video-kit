# Recipe file for tools/mkpacks.py: Japanese Grandma avocado chicken soup, SCRIPT ONLY (owner 2026-12-24:
# "build japanese grandma avocado video base on script only with no inspo video. Because i think it might come better").
# Same words as the 2026-12-24 avocado script (word for word). Every shot is planned from what the line says, not from the
# inspo reels: she cooks at her own stove, camera at chest height in front of her, her face and the food both in the picture;
# no food thrust at the lens, no macro 0-5 cm shots, no zooms (one plain Motion sentence per clip). CTA = presets.json cta.
APOT = "a large stainless steel pot on the stove"
BROTH2 = "steaming hot clear golden chicken broth"
CREAM = "a smooth, thick, pale green creamy avocado soup"
WITHCH = CREAM + " with shredded rotisserie chicken stirred through it"
SOUP2 = f"{CREAM} full of shredded rotisserie chicken, slices of brown shiitake mushroom and wilted dark green spinach"
ABOWL = "a wide white ceramic soup bowl"
NAT = (" CAMERA (script-only version, owner 2026-12-24): the phone stands on the counter in front of him at chest height, facing him straight on, "
       "about 50 cm away; natural medium close-up from the top of his head (cut by the top edge) down to the stovetop or counter in front of him. "
       "His face and what his hands are doing are both clearly in the picture. Real home-cooking moment, not posed for the lens; "
       "nothing is held up at the lens. Warm natural kitchen light from a window, soft and even on his face.")
TOPD = (" CAMERA (script-only version): looking down into the pot from about 40 cm above, the whole pot rim in the picture, "
        "his hands at work; a little of the stove and counter around the pot. Soft natural window light. ")
def N(n, comp, look="Warm, friendly look straight into the lens."):
    return photo(n, comp + NAT + HEADR + " " + look, "talking")
def O(n, comp, food):
    return photo(n, "TRUE FIRST-PERSON VIEW: he holds the phone himself, looking down at the pot. " + TOPD + comp + " " + food + " " + CUT_TAIL, "cutaway",
                 env=f"Only the pot, a little of the stovetop ({ch['stove']}) and the counter ({ch['counter']}) around it.")
fr = [N(1, f"He stands at his stove behind {APOT} full of {BROTH2}, steam rising. In his right hand, at chest height beside his face, he holds one ripe avocado cut in half, "
           "the bright green flesh turned toward the camera; his left hand rests on the pot's handle.", "Curious, playful look straight into the lens, eyebrows raised."),
      O(2, f"Inside the pot: {BROTH2} with scooped avocado flesh; a stick blender held in his right hand whirs in it, turning it into {CREAM}; his left hand holds the pot's handle.",
           "FOOD LOCK: only avocado and broth; no chicken yet."),
      N(3, f"He stands at his stove behind {APOT} full of {CREAM}. His right hand tips a white bowl of shredded rotisserie chicken into the soup; his left hand holds the pot's handle."),
      O(4, f"Inside the pot: {WITHCH}; his right hand tips a small white bowl of sliced brown shiitake mushrooms into it; his left hand holds the pot's handle.", "FOOD LOCK: no spinach yet."),
      N(5, f"He stands at his stove behind {APOT} full of {WITHCH} and sliced shiitake. His right hand drops a big handful of fresh dark green spinach into the soup; his left hand holds the pot's handle."),
      O(6, f"Inside the pot: {SOUP2}; his right hand stirs a heaped spoon of pale golden white miso paste into it with a wooden spoon; his left hand holds the pot's handle.",
           "FOOD LOCK: one pot; the soup stays thick and pale green."),
      N(7, f"He stands at his stove behind {APOT} full of {SOUP2}. His right hand lifts a ladle of the thick soup a little above the pot so its creamy thickness shows; his left hand holds the pot's handle.",
           "Proud, delighted look straight into the lens."),
      N(8, f"He sits at his small kitchen table with {ABOWL} of {SOUP2} on the table in front of him, steam rising, a spoon in his right hand resting in the bowl; his left hand on the table.",
           "Happy, satisfied look straight into the lens."),
      N(9, "He stands at his counter with one whole golden-brown roasted rotisserie chicken on a small wooden board in front of him; his right hand pulls off a piece of the meat with a fork, his left hand steadies the board."),
      N(10, "He stands at his counter holding one ripe avocado cut in half at chest height, one half in each hand, the bright green flesh and the brown pit facing the camera.", "Caring, knowing look straight into the lens."),
      N(11, "He stands at his counter beside a small colander of fresh baby spinach; his right hand holds a handful of the dark green leaves at chest height.", "Playful look straight into the lens."),
      N(12, f"He stands at his counter holding a small white bowl heaped with sliced brown shiitake mushrooms at chest height in his right hand. Nothing else in front of him: no other bowl, no pot and no soup in the picture."),
      O(13, f"Inside {ABOWL} of {SOUP2}: his right hand lifts a thick, creamy spoonful with shredded chicken, the soup coating the spoon; his left hand holds the rim of the bowl.", "COUNT LOCK: one spoon, one bowl.")]
CAM = lambda act: (lambda L: f"{act} The camera stays still at chest height, natural handheld micro-shake only, no zoom.")
lines = [("a1", 1, f"Did you know in {PLACE} we use avocado to make soup?", CAM("He turns the avocado half a little toward the camera while he speaks."), "His left hand stays on the handle.", None),
         ("a2", 3, "Add a pound of shredded rotisserie chicken, a cup of sliced shiitake mushrooms,", CAM("He tips the bowl and the shredded chicken falls into the soup while he speaks."), "His left hand stays on the handle.", None),
         ("a3", 5, "two big handfuls of spinach, and a spoon of white miso and let it warm through for five minutes.", CAM("He lets the spinach fall into the soup, then rests his empty right hand on the pot rim while he speaks; he never picks up a spoon or anything else."), "His left hand stays on the handle.", None),
         ("a4", 7, "You get a thick, creamy soup that tastes exactly like a creamy miso ramen broth and there's not a drop of cream in it.", CAM("He lifts the ladle slowly and lets the thick soup run back into the pot while he speaks."), "His left hand stays on the handle.", None),
         ("a5", 8, "And it's over 30 grams of protein in a bowl and it's done in 15 minutes.", CAM("He stirs the soup in the bowl once and speaks; he does not eat it."), "His left hand stays on the table.", None),
         ("a6", 9, "The chicken feeds your muscles.", CAM("He pulls a piece of chicken free with the fork and speaks."), "His left hand steadies the board.", None),
         ("a7", 10, "The avocados are loaded with fiber and healthy fats so it lowers your blood pressure.", CAM("He holds the avocado halves still and speaks."), "Both hands stay steady.", None),
         ("a8", 11, "And the spinach costs you almost zero calories.", CAM("He holds the spinach still and speaks."), "His left hand stays down.", None),
         ("a9", 12, "Shiitake gives you B vitamins for steady energy.", CAM("He holds the bowl of mushrooms still and speaks."), "He does not eat anything.", None)]
cs = [("blend", 2, 4, "the stick blender turns the avocado and broth into a smooth green cream", "One pot, one blender; only avocado and broth."),
      ("ing", 4, 4, "the sliced shiitake slide into the creamy soup", "One pot; no spinach appears."),
      ("spice", 6, 4, "the miso melts into the creamy soup as the wooden spoon stirs", "One pot, one spoon; the soup stays thick."),
      ("payoff", 13, 4, "the spoon lifts the thick creamy soup slowly out of the bowl", "One spoon; the soup coats it smoothly.")]
cues = [("blend", W("a1", "soup"), S("a2", 0.0), 0.3, "jf"), ("ing", W("a2", "sliced"), S("a3", 0.0), 0.3, "jf"),
# cue words the speech check hears reliably (2026-12-24: it wrote "shitake" and "meso", so both cutaways fell back to the clip start)
        ("spice", W("a3", "spoon"), S("a4", 0.0), 0.3, "jf"), ("payoff", W("a5", "protein"), S("a6", 0.0), 0.3, "jf")]
rows = [(1, "talking at the stove", lines[0][2], "shows a cut avocado beside the pot", "right: avocado, left: handle", "pot", "broth", "unchanged"),
        (2, "food overlay (top-down)", "make soup", "stick blender makes the cream", "right: blender, left: handle", "pot", "broth + avocado", "cream"),
        (3, "talking while cooking", lines[1][2], "tips in shredded chicken", "right: bowl, left: handle", "pot", "cream", "+ chicken"),
        (4, "food overlay (top-down)", "shiitake", "shiitake go in", "right: bowl, left: handle", "pot", "+ chicken", "+ shiitake"),
        (5, "talking while cooking", lines[2][2], "drops in spinach", "right: spinach, left: handle", "pot", "+ shiitake", "+ spinach"),
        (6, "food overlay (top-down)", "miso", "miso stirred in", "right: spoon, left: handle", "pot", "+ spinach", "+ miso"),
        (7, "talking while cooking", lines[3][2], "lifts a ladle of thick soup", "right: ladle, left: handle", "pot", "finished", "unchanged"),
        (8, "talking at the table", lines[4][2], "sits with a bowl of soup", "right: spoon, left: table", "bowl", "finished", "unchanged"),
        (9, "talking at the counter", lines[5][2], "pulls chicken off a rotisserie chicken", "right: fork, left: board", "board", "whole", "unchanged"),
        (10, "talking at the counter", lines[6][2], "holds an avocado cut in half", "both: halves", "none", "halved", "unchanged"),
        (11, "talking at the counter", lines[7][2], "holds a handful of spinach", "right: spinach, left: down", "colander", "fresh", "unchanged"),
        (12, "talking at the counter", lines[8][2], "holds a bowl of shiitake", "right: bowl", "bowl", "sliced", "unchanged"),
        (13, "payoff overlay (top-down)", "protein", "spoon lifts thick soup", "right: spoon, left: bowl", "bowl", "finished", "spoonful")]
finish(f"avocadoscript-{K}", "Avocado chicken soup (script only)", fr, lines, cs, cues,
       f"{PLACE.split()[-1]},avocado,soup,pound,rotisserie,chicken,shiitake,spinach,miso,five,thick,creamy,cream,30,protein,15,muscles,fiber,fats,blood,pressure,zero,calories",
       rows, ("pot of avocado soup", "the stainless steel pot of the finished creamy soup", f"In the pot: {SOUP2}. Steam rising.", "pot"),
       ("bowl of avocado soup", ABOWL, f"In the bowl: {SOUP2}, one spoon resting in it, nothing else.", "bowl"))

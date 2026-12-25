"""Close framing for every talking photo (owner, 2026-12-25: "Why did all of the Korean photos pass with so much dead space above the head").
One distance text only: the old text asked for "face 45 percent" and "food 60-65 percent" at once, so the photo model backed away.
tight(prompt) swaps it; deco(prompt) keeps one New Year / holiday decoration in view, which the close crop had pushed out. Used by mkpacks.py."""
import re
NEW=("FRAMING FIRST (user 2026-12-22, redone after the owner's note 2026-12-25: NO dead space above the head, food bigger and closer): the phone is held much too close, about 20 cm from {his} face. "
 "The top edge of the frame cuts across the top of {his} forehead, so {his} {top} is almost completely outside the picture and there is no wall, shelf or ceiling above {him}. {His} eyes are in the top fifth of the frame and {his} chin is above the middle. "
 "The food or its container is even closer to the lens than {his} face: it covers {his} chest and collar completely, fills the whole bottom 60 percent of the frame from side to side and is cut off by the left, right and bottom edges. ")
HAT=("The top edge of the frame cuts across {his} {top} just above {his} eyebrows: only the lower front rim of it is still in the picture, the rest is outside the frame, and there is no wall, sky, shelf or ceiling above {him}. {His} clothes from OUTFIT still show at both shoulders. ")
def tight(t):
    if "redone after the owner's note 2026-12-25" in t: return t
    if "ENVIRONMENT:" in t and "bathroom" in t.split("ENVIRONMENT:")[1].split("CAMERA +")[0]: return t   # skincare: a selfie like the inspo, no food
    m=re.search(r"cuts straight through the top of (his|her) ([^,]+),",t)
    if not m: return t
    h=m.group(1); top=m.group(2)
    n=NEW.replace("{his}",h).replace("{His}",h.capitalize()).replace("{him}","him" if h=="his" else "her").replace("{top}",top)
    if re.search('scarf|cap|hat',top): n=re.sub(r'The top edge of the frame cuts across the top of (his|her) forehead.*?above (him|her)\. ',lambda _:HAT.replace('{his}',h).replace('{His}',h.capitalize()).replace('{him}','him' if h=='his' else 'her').replace('{top}',top),n,count=1)
    t=re.sub(r"DISTANCE \(owner 2026-12-25\):.*?FRAMING FIRST \(user 2026-12-22\):.*?close to the lens\. ",lambda _:n,t,count=1,flags=re.S)
    t=re.sub(r" ?SELFIE-TOO-CLOSE FRAMING \(user 2026-12-16\):.*?Never a gap or any wall above (his|her) head\."," ",t,flags=re.S)
    t=re.sub(r" ?HEADROOM LOCK[^:]*(\([^)]*\))?[^:]*:.*?above (his|her) head\."," ",t,count=1,flags=re.S)
    return t

DECO="\n\nDECORATION IN VIEW: in the strip of room right beside the head, at eye height, one decoration from ENVIRONMENT hangs clearly recognisable, only slightly out of focus and not cut off."
def deco(t):
    env=t.split("ENVIRONMENT:")[1].split("CAMERA +")[0] if "ENVIRONMENT:" in t else ""
    return t+DECO if re.search("New Year|Christmas|Decorated",env) and "DECORATION IN VIEW" not in t else t

#!/usr/bin/env python3
"""final_check.py JOBDIR : owner 2026-12-24 - the finished video must say the script, word for word, with no dead space.
Reads edit/auto_report.json (heard text + pauses left) and edit/script.txt.
  SCRIPT_OK / SCRIPT_BAD  - added words (ad-libs, 3+ words in a row), missing words (3+), a phrase said twice
  DEAD_OK / DEAD_BAD      - pauses over 0.2 s left in the final (before the CTA zone)
Exit 1 when either is BAD: bin/finalize then prints FINAL_BAD and the video never reaches the board."""
import difflib, json, re, sys
J = sys.argv[1]; MAXGAP = float(next((a.split("=")[1] for a in sys.argv if a.startswith("--gap=")), 0.2))
r = json.load(open(f"{J}/edit/auto_report.json"))
norm = lambda t: re.sub(r"[^a-z0-9' ]", " ", t.lower().replace("-", " ")).split()
U = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
T = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90}
def canon(ws):
    """number words -> digits ("four hundred and twenty five" -> "425", "half" stays), so the script's 425 matches"""
    out, i = [], 0
    while i < len(ws):
        if ws[i] in U or ws[i] in T:
            tot, cur, j = 0, 0, i
            while j < len(ws) and (ws[j] in U or ws[j] in T or ws[j] in ("hundred", "thousand") or (ws[j] == "and" and j + 1 < len(ws) and (ws[j + 1] in U or ws[j + 1] in T))):
                w = ws[j]
                if w in U: cur += U.index(w)
                elif w in T: cur += T[w]
                elif w == "hundred": cur = max(cur, 1) * 100
                elif w == "thousand": tot += max(cur, 1) * 1000; cur = 0
                j += 1
            out.append(str(tot + cur)); i = j
        else: out.append(ws[i]); i += 1
    return out
script = canon(norm(open(f"{J}/edit/script.txt", encoding="utf-8").read()))
heard = canon(norm(r.get("heard", "")))
bad = []
for op, a0, a1, b0, b1 in difflib.SequenceMatcher(None, script, heard, autojunk=False).get_opcodes():
    if op in ("insert", "replace") and (b1 - b0) - (a1 - a0) >= 3:
        bad.append(f"ADDED \"{' '.join(heard[b0:b1])}\" (script: \"{' '.join(script[a0:a1])}\")")
    if op in ("delete", "replace") and (a1 - a0) - (b1 - b0) >= 3:
        bad.append(f"MISSING \"{' '.join(script[a0:a1])}\"")
for n in (1, 2, 3):   # a word or phrase said twice in a row ("the eggs the eggs"), not in the script that way
    for i in range(len(heard) - 2 * n + 1):
        if heard[i:i + n] == heard[i + n:i + 2 * n] and " ".join(heard[i:i + 2 * n]) not in " ".join(script):
            bad.append(f"SAID TWICE \"{' '.join(heard[i:i + n])}\"")
import os
cw = f"{J}/edit/captions/cove_words.json"   # the words the viewer READS, against the script (2026-12-25: "the softest" was shown as "a soft. This")
if os.path.exists(cw):
    import caption_words
    bad += ["CAPTION " + x for x in caption_words.check(json.load(open(cw, encoding="utf-8")), open(f"{J}/edit/script.txt", encoding="utf-8").read())]
cta = r.get("caption_zones") or ""
cta0 = float(cta.split("-")[0]) if cta else 10 ** 6
gaps = [(t, d) for t, d in r.get("pauses_left") or r.get("pauses_over_0.3s_left") or [] if d > MAXGAP and t < cta0]
print("SCRIPT_BAD " + " | ".join(dict.fromkeys(bad)) if bad else "SCRIPT_OK")
print(f"DEAD_BAD {len(gaps)} pause(s) over {MAXGAP}s: " + ", ".join(f"{t:.1f}s ({d:.2f})" for t, d in gaps) if gaps else "DEAD_OK")
sys.exit(1 if bad or gaps else 0)

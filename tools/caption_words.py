"""caption_words.py JOBDIR... : the words SHOWN in the captions (edit/captions/cove_words.json) against the script, word by word (2026-12-25).
final_check's SCRIPT_OK reads what the recogniser heard; this reads what the viewer sees. Prints CAPTIONS_OK or CAPTIONS_BAD; exit 1 on a difference."""
import sys, re, os, json, difflib
n = lambda t: re.findall(r"[a-z0-9]+(?:'[a-z]+)?", t.lower().replace("\u2019", "'").replace("-", " "))
def check(words, script):
    s, h = n(script), n(" ".join(words))
    return [f'shown "{" ".join(h[max(0, c - 2):d + 2])}" script "{" ".join(s[max(0, a - 2):b + 2])}"' for op, a, b, c, d in difflib.SequenceMatcher(None, s, h, autojunk=False).get_opcodes() if op != "equal"]
if __name__ == "__main__":
    rc = 0
    for J in sys.argv[1:]:
        f = os.path.join(J, "edit/captions/cove_words.json")
        if not os.path.exists(f): print(os.path.basename(J), "no caption word list (rendered before 2026-12-25 11:00)"); continue
        r = check(json.load(open(f, encoding="utf-8")), open(os.path.join(J, "edit/script.txt"), encoding="utf-8").read())
        rc |= bool(r); print(os.path.basename(J), "CAPTIONS_BAD " + "; ".join(r) if r else "CAPTIONS_OK")
    sys.exit(rc)
